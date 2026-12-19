"""Karşılaştırma tablosundan son stop hariç GC3 dağılımını çizer."""
from pathlib import Path
import csv
from statistics import mean, median
import matplotlib.pyplot as plt

sonuclar = Path(__file__).resolve().parents[1] / "results"
(sonuclar / "figures").mkdir(parents=True, exist_ok=True)
with (sonuclar / "tables" / "ecoli_gc_ortak.csv").open(encoding="utf-8-sig") as f:
    gc3 = [float(r["GC3"]) for r in csv.DictReader(f)]
fig, ax = plt.subplots(figsize=(9, 5), layout="constrained")
ax.set_axisbelow(True)
ax.grid(axis="y", color="#e4e9ef")
ax.hist(gc3, bins=range(0, 101, 2), color="#157674", edgecolor="white")
for x, ad, renk, stil in [(mean(gc3), "Ortalama", "#b44314", "--"),
                           (median(gc3), "Ortanca", "#172f50", ":")]:
    ax.axvline(x, color=renk, linestyle=stil, lw=2, label=f"{ad} %{x:.2f}".replace(".", ","))
ax.set(xlim=(0, 100), xlabel="GC3 (%)", ylabel="CDS sayısı")
ax.set_title(f"E. coli K-12 MG1655  |  GC3 dağılımı\n{len(gc3)} CDS · Son stop hariç · Aralık genişliği 2 yüzde puanı",
             loc="left", pad=12)
ax.legend(frameon=False)
fig.savefig(sonuclar / "figures" / "ecoli_gc3_ortak.png", dpi=180)
