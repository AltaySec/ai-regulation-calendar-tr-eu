#!/usr/bin/env python3
"""veri/*.csv dosyalarını sema.json'a göre denetler (alan adları, izinli değerler, tarih biçimi, bağlantı)."""
import csv, datetime, json, os, re, sys
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sema = json.load(open(os.path.join(KOK, "sema.json"), encoding="utf-8"))
hata = []
for t in sema["tables"]:
    satirlar = list(csv.DictReader(open(os.path.join(KOK, t["path"]), encoding="utf-8")))
    alanlar = t["schema"]["fields"]
    adlar = [a["name"] for a in alanlar]
    if list(satirlar[0].keys()) != adlar:
        hata.append(f'{t["name"]}: sütunlar şemayla uyuşmuyor')
    gor = set()
    for r in satirlar:
        if r["kimlik"] in gor: hata.append(f'{t["name"]}: yinelenen kimlik {r["kimlik"]}')
        gor.add(r["kimlik"])
        for a in alanlar:
            v = r[a["name"]]
            if a["type"] == "date" and v:
                try: datetime.date.fromisoformat(v)
                except ValueError: hata.append(f'{r["kimlik"]}.{a["name"]}: tarih biçimi {v}')
            if a["type"] == "boolean" and v not in ("true", "false"): hata.append(f'{r["kimlik"]}.{a["name"]}: mantıksal değil')
            if "constraints" in a and v not in a["constraints"]["enum"]: hata.append(f'{r["kimlik"]}.{a["name"]}: izinsiz değer {v}')
        if not re.match(r"https?://", r["kaynak_url"]): hata.append(f'{r["kimlik"]}: kaynak_url yok')
        if t["name"] == "takvim" and (r["tarih_kesinligi"] == "aralık") != bool(r["tarih_bitis"]):
            hata.append(f'{r["kimlik"]}: tarih_bitis yalnız aralık satırlarında olmalı')
print("\n".join(hata) or "şema denetimi temiz")
sys.exit(1 if hata else 0)
