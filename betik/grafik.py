#!/usr/bin/env python3
"""Yaklaşan kesin tarihli olayların dikey zaman çizelgesi -> grafik/yaklasan.svg ve .png.
Sayı içermez; yalnız tarih ve ad. Gereksinim: matplotlib."""
import csv, os, datetime
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RENK = {"AB": "#1f5fbf", "TR": "#c0392b", "ABD-NIST": "#2e7d32", "uluslararası": "#6a4c93"}
def uret(baslangic="2026-12-12"):
    s = [r for r in csv.DictReader(open(os.path.join(KOK, "veri", "takvim.csv"), encoding="utf-8"))
         if r["tarih_kesinligi"] == "kesin" and r["tarih"] >= baslangic]
    s.sort(key=lambda r: r["tarih"])
    n = len(s)
    fig, ax = plt.subplots(figsize=(11, 0.55 * n + 1.6))
    ax.set_xlim(0, 1); ax.set_ylim(-n - 0.5, 0.8); ax.axis("off")
    ax.plot([0.16, 0.16], [0.2, -n + 0.6], color="#bbbbbb", lw=2, zorder=1)
    for i, r in enumerate(s):
        y = -i
        c = RENK.get(r["yargi"], "#444444")
        ax.scatter([0.16], [y], s=90, color=c, zorder=2)
        d = datetime.date.fromisoformat(r["tarih"])
        ax.text(0.14, y, f"{d.day:02d}.{d.month:02d}.{d.year}", ha="right", va="center", fontsize=10, family="monospace")
        b = r["belge"] if len(r["belge"]) <= 58 else r["belge"][:57].rsplit(" ", 1)[0] + "…"
        ax.text(0.18, y, f'{r["kurum"]}: {r["olay_turu"]}, {b}', ha="left", va="center", fontsize=9.5, color="#222")
    ax.text(0.0, 0.7, "Yaklaşan tarihler (kesin tarihli satırlar)", fontsize=13, weight="bold", va="center")
    ax.text(1.0, 0.7, "Mavi: AB   Kırmızı: Türkiye   Yeşil: ABD-NIST", fontsize=9, ha="right", va="center", color="#555")
    for e in ("svg", "png"):
        fig.savefig(os.path.join(KOK, "grafik", f"yaklasan.{e}"), bbox_inches="tight", dpi=160)
if __name__ == "__main__":
    uret()
