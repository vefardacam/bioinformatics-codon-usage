
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

klasor = Path(__file__).resolve().parent

# Önceki GC analizi sonuçlarını oku
dosya = klasor / "ecoli_gc_sonuclari.csv"
veri = pd.read_csv(dosya, encoding="utf-8-sig")

# GC3 değerlerini al
gc3 = veri["GC3"].dropna()

# Grafik oluştur
plt.figure(figsize=(10, 6))

plt.hist(
    gc3,
    bins=30,
    color="steelblue",
    edgecolor="black",
    alpha=0.8
)

# Ortalama ve medyan çizgileri
plt.axvline(
    gc3.mean(),
    color="red",
    linestyle="--",
    linewidth=2,
    label=f"Mean GC3 = {gc3.mean():.2f}%"
)

plt.axvline(
    gc3.median(),
    color="green",
    linestyle=":",
    linewidth=2,
    label=f"Median GC3 = {gc3.median():.2f}%"
)

plt.title("E. coli K-12 MG1655 - GC3 Distribution")
plt.xlabel("GC3 Content (%)")
plt.ylabel("Number of CDS")
plt.legend()
plt.grid(axis="y", alpha=0.2)

plt.tight_layout()

# Grafiği kaydet
cikti = klasor / "ecoli_gc3_dagilimi.png"

plt.savefig(
    cikti,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("E. coli GC3 Dağılım Analizi")
print("--------------------------")
print("Analiz edilen CDS:", len(gc3))
print("Ortalama GC3: %", round(gc3.mean(), 2))
print("Medyan GC3: %", round(gc3.median(), 2))
print("Minimum GC3: %", round(gc3.min(), 2))
print("Maksimum GC3: %", round(gc3.max(), 2))
print("Grafik oluşturuldu:", cikti.name)
