#!/usr/bin/env python3
"""Her satırın birincil kaynağını yeniden okur, belirteçleri arar, veri/dogrulama_kaydi.csv yazar.

Kullanım:  python3 betik/dogrula.py [--yaz]
  --yaz   veri/takvim.csv ve veri/yukumlulukler.csv içindeki dogrulandi ve erisim_tarihi alanlarını günceller.
Gereksinim: curl, pdftotext (poppler). Yalnız standart kütüphane.
dogrulandi=true: kaynak o gün okunabildi ve satırın belirteçleri (tarihli satırlarda tarihin kaynakta basılı biçimi dahil) metinde bulundu. Tarih kesin ya da aralık olabilir.
Tahmini, doğrulanmamış ya da beklenen/belirsiz durumlu satırlar (tarih_kesinligi=tahmini|doğrulanmadı, durum=bekleniyor|belirsiz) her zaman false kalır.
Okuma: yalnız herkese açık sayfalar; belirteç yok, giriş yok.
"""
import csv, html, json, os, re, subprocess, sys, tempfile, time, unicodedata, datetime, concurrent.futures as cf
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = "Mozilla/5.0 (compatible; yz-duzenleme-takvimi-dogrulama)"

def katla(s):
    s = unicodedata.normalize("NFKD", s.replace("ı", "i").replace("İ", "I"))
    return "".join(c for c in s if not unicodedata.combining(c)).lower()

def oku(url):
    """(http_kodu, metin) döndürür. Metin okunamazsa ''."""
    with tempfile.NamedTemporaryFile(delete=False) as f:
        yol = f.name
    try:
        for deneme in range(5):  # 202 = sunucu botu bekletiyor; kısa beklemeyle yeniden dene
            r = subprocess.run(["curl", "-sS", "-L", "--compressed", "-m", "60", "-A", UA, "-o", yol, "-w", "%{http_code}", url],
                               capture_output=True, text=True)
            kod = r.stdout.strip() or "000"
            if kod != "202":
                break
            time.sleep(6 * (deneme + 1))
        if kod != "200":
            return kod, ""
        ham = open(yol, "rb").read()
        if ham.startswith(b"%PDF"):
            t = subprocess.run(["pdftotext", "-layout", yol, "-"], capture_output=True, text=True).stdout
        else:
            try: s = ham.decode("utf-8")
            except UnicodeDecodeError: s = ham.decode("cp1254", "replace")
            s = re.sub(r"(?is)<(script|style).*?</\1>", " ", s)
            t = html.unescape(re.sub(r"<[^>]+>", " ", s))
        return kod, re.sub(r"\s+", " ", t)
    finally:
        os.remove(yol)

def denetle(url, belirtecler, onbellek):
    if url not in onbellek:
        onbellek[url] = oku(url)
    kod, metin = onbellek[url]
    if len(metin) < 1500:
        return kod, "okunamadi"
    k = katla(metin)
    aranan = [b for b in belirtecler if b != "TARIH_YOK"]
    if not all(re.search(b, k) for b in aranan):
        return kod, "belirtec_yok"
    # TARIH_YOK: tarih kaynakta basılı değil, kuraldan hesaplanıyor; kaynak okunur ama satır doğrulanmış sayılmaz
    return kod, "tarih_kaynakta_yok" if "TARIH_YOK" in belirtecler else "ok"

def calistir(satirlar, belirtecler, bugun=None):
    """satirlar: [(kimlik, url)], belirtecler: {kimlik: [regex]} -> kayıt listesi"""
    bugun = bugun or datetime.date.today().isoformat()
    onb = {}
    urls = sorted({u for _, u in satirlar})
    with cf.ThreadPoolExecutor(4) as ex:
        for u, v in zip(urls, ex.map(oku, urls)):
            onb[u] = v
    kayit = []
    for kimlik, url in satirlar:
        kod, sonuc = denetle(url, belirtecler[kimlik], onb)
        kayit.append({"kimlik": kimlik, "kaynak_url": url, "http_kodu": kod, "sonuc": sonuc, "erisim_tarihi": bugun})
    return kayit

def yaz_kayit(kayit, yol):
    with open(yol, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["kimlik", "kaynak_url", "http_kodu", "sonuc", "erisim_tarihi"])
        w.writeheader(); w.writerows(kayit)

def main():
    belirtec = json.load(open(os.path.join(KOK, "betik", "belirtecler.json"), encoding="utf-8"))
    satirlar = []
    dosyalar = {}
    for ad in ("takvim", "yukumlulukler"):
        yol = os.path.join(KOK, "veri", ad + ".csv")
        dosyalar[ad] = list(csv.DictReader(open(yol, encoding="utf-8")))
        satirlar += [(r["kimlik"], r["kaynak_url"]) for r in dosyalar[ad]]
    kayit = calistir(satirlar, belirtec)
    yaz_kayit(kayit, os.path.join(KOK, "veri", "dogrulama_kaydi.csv"))
    sonuc = {k["kimlik"]: k for k in kayit}
    if "--yaz" in sys.argv:
        for ad, satir in dosyalar.items():
            for r in satir:
                k = sonuc[r["kimlik"]]
                tahmin = r.get("durum") in ("bekleniyor", "belirsiz") or r.get("tarih_kesinligi") in ("tahmini", "doğrulanmadı")
                r["dogrulandi"] = "true" if k["sonuc"] == "ok" and not tahmin else "false"
                r["erisim_tarihi"] = k["erisim_tarihi"]
            with open(os.path.join(KOK, "veri", ad + ".csv"), "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=list(satir[0].keys())); w.writeheader(); w.writerows(satir)
    print("tamam:", len(kayit), "satır")

if __name__ == "__main__":
    main()
