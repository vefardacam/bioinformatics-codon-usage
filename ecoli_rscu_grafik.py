
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

klasor = Path(__file__).resolve().parent

veri = pd.read_csv(
    klasor / "ecoli_rscu.csv",
    encoding="utf-8-sig"
)

# Kodonları amino asitlerine göre grupla
veri = veri.sort_values(
    ["aminoasit", "kodon"]
)

# Her amino asidin kodonlarını sıralı göster
veri["sira"] = veri.groupby(
    "aminoasit"
).cumcount() + 1

tablo = veri.pivot(
    index="aminoasit",
    columns="sira",
    values="RSCU"
)

# Daha kompakt bir ısı haritası
plt.figure(figsize=(10, 11))

sns.heatmap(
    tablo,
    cmap="coolwarm",
    center=1,
    annot=True,
    fmt=".2f",
    linewidths=0.5,
    mask=tablo.isna(),
    cbar_kws={"label": "RSCU"}
)

plt.title(
    "E. coli K-12 MG1655 - RSCU by Amino Acid",
    fontsize=14
)

plt.xlabel("Synonymous Codon Number")
plt.ylabel("Amino Acid")

plt.tight_layout()

plt.savefig(
    klasor / "ecoli_rscu_heatmap_duzenli.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
