import gzip
from pathlib import Path
from Bio import SeqIO
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# Yollar bu dosyanın konumundan türetilir; çalışma dizini değiştirilmez.
REPO_ROOT = Path(__file__).resolve().parents[3]
CIKTI = REPO_ROOT / "scripts" / "Uye_C" / "sonuclar"
CIKTI.mkdir(parents=True, exist_ok=True)

# 5 organizmanın birebir dosya adları
organizma_dosyalari = {
    "E. coli": REPO_ROOT / "ecoli_CDS_temiz.fna",
    "S. cerevisiae": REPO_ROOT / "yeast_cds_clean.fna",
    "H. sapiens": REPO_ROOT / "scripts/Uye_C/veri/human_mane_clean_cds.fa.gz",
    "S. coelicolor": REPO_ROOT / "streptomyces_CDS_temiz.fna",
    "P. falciparum": REPO_ROOT / "nur_simsek_plasmodium_temiz_cds 12.fna",
}

stop_codons = {"TAA", "TAG", "TGA"}


def hesapla_gc_yuzde(dizi):
  if not dizi:
    return np.nan
  gc = dizi.count("G") + dizi.count("C")
  return (gc / len(dizi)) * 100.0


veriler = []
print("5 organizma için GC analizleri başlatılıyor...\n")

for org_adi, dosya_adi in organizma_dosyalari.items():
  if not dosya_adi.exists():
    # Eksik girdi sessizce atlanmaz: sonuç tablosu yanlış olur.
    raise FileNotFoundError(f"{dosya_adi} bulunamadı ({org_adi}).")

  toplam_okunan = 0
  gecerli = 0

  acici = (gzip.open(dosya_adi, "rt", encoding="utf-8")
           if dosya_adi.suffix == ".gz" else open(dosya_adi, encoding="utf-8"))
  with acici as fh:
   kayitlar = list(SeqIO.parse(fh, "fasta"))
  for record in kayitlar:
    toplam_okunan += 1
    seq = str(record.seq).upper().strip()

    # Sıkı CDS kalite kontrolü (uzunluk, belirsiz baz, stop kodonu)
    if len(seq) < 6 or len(seq) % 3 != 0:
      continue
    if set(seq) - {"A", "T", "G", "C"}:
      continue
    if seq[-3:] not in stop_codons:
      continue

    # Stop kodonu hariç kodlama dizisi (GC1/GC2/GC3 hesabı)
    coding_seq = seq[:-3]

    pos1 = coding_seq[0::3]
    pos2 = coding_seq[1::3]
    pos3 = coding_seq[2::3]

    veriler.append({
        "Organizma": org_adi,
        "Gen_ID": record.id,
        "CDS_GC": hesapla_gc_yuzde(coding_seq),
        "GC1": hesapla_gc_yuzde(pos1),
        "GC2": hesapla_gc_yuzde(pos2),
        "GC3": hesapla_gc_yuzde(pos3),
    })
    gecerli += 1

  print(
      f"[TAMAM] {org_adi:<15} | Okunan: {toplam_okunan:>6} | Geçerli:"
      f" {gecerli:>6}"
  )

if not veriler:
  raise ValueError(
      "Hiçbir geçerli veri okunamadı! Dosya adlarını kontrol edin."
  )

df = pd.DataFrame(veriler)

# 1. Tüm organizmalar ham GC metrikleri tablosu
df.to_csv(CIKTI / "tum_organizmalar_gc_metrikleri.csv", index=False)

# 2. Özet istatistikler tablosu (mean, std, median)
ozet = (
    df.groupby("Organizma")[["CDS_GC", "GC1", "GC2", "GC3"]]
    .agg(["mean", "std", "median"])
    .round(2)
)
ozet.to_csv(CIKTI / "gc_ozet_istatistikler.csv")

print("\n--- ÖZET İSTATİSTİKLER ---")
print(ozet.to_string())

# Grafik teması
sns.set_theme(style="whitegrid")

# Grafik 1: 5 Organizmanın GC3 Dağılımı (Violin Plot)
plt.figure(figsize=(11, 6))
siralama = (
    df.groupby("Organizma")["GC3"].median().sort_values(ascending=True).index
)
sns.violinplot(
    data=df,
    x="Organizma",
    y="GC3",
    order=siralama,
    hue="Organizma",
    palette="Set2",
    legend=False,
    inner="box",
)
plt.title(
    "Organizmalarda Protein Kodlayan Genlerin GC3 Dağılımı",
    fontsize=13,
    fontweight="bold",
)
plt.xlabel("Organizma", fontsize=11)
plt.ylabel("GC3 İçeriği (%)", fontsize=11)
plt.ylim(0, 105)
plt.tight_layout()
plt.savefig(CIKTI / "grafik1_gc3_dagilim_violin.png", dpi=300)
plt.close()

# Grafik 2: Kodon Pozisyonlarına Göre Ortalama GC İçeriği (GC1, GC2, GC3)
df_melted = df.melt(
    id_vars=["Organizma"],
    value_vars=["GC1", "GC2", "GC3"],
    var_name="Kodon Pozisyonu",
    value_name="GC_Yuzde",
)

plt.figure(figsize=(11, 6))
sns.barplot(
    data=df_melted,
    x="Organizma",
    y="GC_Yuzde",
    hue="Kodon Pozisyonu",
    order=siralama,
    errorbar="sd",
    palette="viridis",
)
plt.title(
    "Kodon Pozisyonlarına Göre Ortalama GC İçeriği (GC1, GC2, GC3)",
    fontsize=13,
    fontweight="bold",
)
plt.xlabel("Organizma", fontsize=11)
plt.ylabel("Ortalama GC (%)", fontsize=11)
plt.ylim(0, 105)
plt.legend(title="Kodon Pozisyonu", loc="upper left")
plt.tight_layout()
plt.savefig(CIKTI / "grafik2_gc1_gc2_gc3_karsilastirma.png", dpi=300)
plt.close()

# Grafik 3: İnsan (GRCh38 MANE Select) GC3 Histogramı
df_insan = df[df["Organizma"] == "H. sapiens"]
if not df_insan.empty:
  ortalama_gc3 = df_insan["GC3"].mean()
  plt.figure(figsize=(8, 5))
  sns.histplot(
      df_insan["GC3"],
      bins=40,
      kde=True,
      color="#4daf4a",
      edgecolor="black",
      linewidth=0.5,
  )
  plt.axvline(
      ortalama_gc3,
      color="red",
      linestyle="--",
      linewidth=1.5,
      label=f"Ortalama: %{ortalama_gc3:.1f}",
  )
  plt.title(
      "İnsan (GRCh38 MANE Select) Genlerinde GC3 Dağılımı",
      fontsize=12,
      fontweight="bold",
  )
  plt.xlabel("GC3 İçeriği (%)", fontsize=11)
  plt.ylabel("Gen Sayısı", fontsize=11)
  plt.legend()
  plt.tight_layout()
  plt.savefig(CIKTI / "grafik3_insan_gc3_histogram.png", dpi=300)
  plt.close()

print(
    "\nİşlem başarıyla tamamlandı! Tüm tablolar ve grafikler 'gc analizleri'"
    " klasörüne (scripts/Uye_C/sonuclar) kaydedildi."
)
