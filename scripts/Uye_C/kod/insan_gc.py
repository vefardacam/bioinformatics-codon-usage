import os
from Bio import SeqIO

import numpy as np
import pandas as pd


# Çalışma dizinini otomatik olarak bu kodun bulunduğu klasör yap
klasor_yolu = os.path.dirname(os.path.abspath(__file__))
from pathlib import Path
import gzip
root = Path(klasor_yolu).parent
out = root / "yerel"
out.mkdir(exist_ok=True)
os.chdir(out)
def calculate_gc_metrics(seq):
  """Bir CDS dizisi için toplam CDS GC, GC1, GC2 ve GC3 yüzdelerini hesaplar."""
  seq = seq.upper()

  # Doğrulama kontrolleri
  if len(seq) < 6 or len(seq) % 3 != 0:
    raise ValueError("Geçersiz CDS uzunluğu.")

  if set(seq) - {"A", "T", "G", "C"}:
    raise ValueError("Belirsiz baz bulundu.")

  if seq[-3:] not in {"TAA", "TAG", "TGA"}:
    raise ValueError("Son stop kodonu bulunamadı.")

  # Sondaki stop kodonunu (son 3 baz) hariç tutarak kodlayan bölgeyi al
  coding_seq = seq[:-3]
  total_len = len(coding_seq)
  if total_len == 0:
    return np.nan, np.nan, np.nan, np.nan

  gc_total = (coding_seq.count("G") + coding_seq.count("C")) / total_len * 100

  pos1 = coding_seq[0::3]  # 1. kodon pozisyonları
  pos2 = coding_seq[1::3]  # 2. kodon pozisyonları
  pos3 = coding_seq[2::3]  # 3. kodon pozisyonları (wobble)

  gc1 = (pos1.count("G") + pos1.count("C")) / len(pos1) * 100
  gc2 = (pos2.count("G") + pos2.count("C")) / len(pos2) * 100
  gc3 = (pos3.count("G") + pos3.count("C")) / len(pos3) * 100

  return gc_total, gc1, gc2, gc3


# Hangi girdinin kullanıldığı açıkça seçilir.
import sys
if "--hamdan" in sys.argv:
    f = open(out/"human_mane_clean_cds.fa",encoding="utf-8")
else:
    f = gzip.open(root/"veri/human_mane_clean_cds.fa.gz","rt")
print("Kaynak:",f.name)
with f:
    df_gc = pd.DataFrame([("H. sapiens",r.id,*calculate_gc_metrics(str(r.seq))) for r in SeqIO.parse(f,"fasta")],
        columns=["Organizma","Gen_ID","CDS_GC","GC1","GC2","GC3"])
if df_gc.empty or df_gc.Gen_ID.duplicated().any():
    raise ValueError("Boş tablo veya tekrarlanan gen.")
df_gc.to_csv("human_gc_metrikleri.csv",index=False)
summary_table = (
    df_gc.groupby("Organizma")[["CDS_GC", "GC1", "GC2", "GC3"]]
    .agg(["mean", "std", "median"])
    .round(2)
)
print("\n--- ORGANİZMA BAZLI GC ÖZET TABLOSU (%) ---")
print(summary_table.to_string())
summary_table.to_csv("gc_ozet_istatistikler.csv")

