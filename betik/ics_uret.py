#!/usr/bin/env python3
"""veri/takvim.csv -> takvim.ics (yalnız tarihi kesin olan satırlar; tahmini ve aralık satırlar yazılmaz)."""
import csv, os, datetime
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def kacis(s):
    return s.replace("\\", "\\\\").replace(";", "\;").replace(",", "\\,").replace("\n", "\\n")

def katla(satir, genislik=73):
    """RFC 5545: 75 sekizliyi aşan satırlar katlanır (UTF-8 sınırına dikkat)."""
    ham = satir.encode("utf-8")
    if len(ham) <= 75:
        return satir
    parcalar, mevcut = [], b""
    for ch in satir:
        b = ch.encode("utf-8")
        if len(mevcut) + len(b) > (75 if not parcalar else 74):
            parcalar.append(mevcut); mevcut = b
        else:
            mevcut += b
    parcalar.append(mevcut)
    return "\r\n ".join(p.decode("utf-8") for p in parcalar)

def uret():
    satirlar = list(csv.DictReader(open(os.path.join(KOK, "veri", "takvim.csv"), encoding="utf-8")))
    damga = max(r["erisim_tarihi"] for r in satirlar).replace("-", "") + "T000000Z"
    cikti = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//AltaySec//YZ Duzenleme Takvimi TR-AB//TR",
             "CALSCALE:GREGORIAN", "METHOD:PUBLISH",
             "X-WR-CALNAME:YZ Düzenleme Takvimi: Türkiye ve AB", "X-WR-TIMEZONE:Europe/Istanbul",
             "X-WR-CALDESC:" + kacis("Hukuki görüş değildir. Her olayın kaynak bağlantısı, kaynak türü ve doğrulama durumu açıklamadadır.")]
    for r in satirlar:
        if r["tarih_kesinligi"] != "kesin":
            continue
        gun = datetime.date.fromisoformat(r["tarih"])
        son = gun + datetime.timedelta(days=1)
        acik = f'{r["belge"]} ({r["madde"]}). {r["ozet"]} Kaynak: {r["kaynak_url"]} Kaynak türü: {r["kaynak_turu"]}. Durum: {r["durum"]}. ' \
               f'Doğrulandı: {"evet" if r["dogrulandi"] == "true" else "hayır"} ({r["erisim_tarihi"]}). Hukuki görüş değildir.'
        cikti += ["BEGIN:VEVENT", f'UID:{r["kimlik"]}@yz-duzenleme-takvimi', f"DTSTAMP:{damga}",
                  f'DTSTART;VALUE=DATE:{gun:%Y%m%d}', f'DTEND;VALUE=DATE:{son:%Y%m%d}',
                  "SUMMARY:" + kacis(f'{r["kurum"]}: {r["olay_turu"]}, {r["belge"]}'),
                  "DESCRIPTION:" + kacis(acik), "URL:" + r["kaynak_url"], "TRANSP:TRANSPARENT", "END:VEVENT"]
    cikti.append("END:VCALENDAR")
    with open(os.path.join(KOK, "takvim.ics"), "w", encoding="utf-8", newline="") as f:
        f.write("\r\n".join(katla(s) for s in cikti) + "\r\n")

if __name__ == "__main__":
    uret()
