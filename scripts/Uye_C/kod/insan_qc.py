from collections import Counter
import gzip
import os
import re
from Bio import SeqIO
import pandas as pd

# Çalışma dizinini otomatik olarak bu kodun bulunduğu klasör yap
klasor_yolu = os.path.dirname(os.path.abspath(__file__))
from pathlib import Path
root = Path(klasor_yolu).parents[0]
out = root / "yerel"
out.mkdir(exist_ok=True)
os.chdir(out)

cds_fasta = "Homo_sapiens.GRCh38.cds.all.fa"
mane_summary_gz = root / "veri" / "MANE.GRCh38.v1.5.summary.txt.gz"

if not os.path.exists(mane_summary_gz):
  raise FileNotFoundError("MANE v1.5 dosyası bulunamadı.")

print("MANE GRCh38 v1.5 kullanılıyor.")

if not os.path.exists(cds_fasta):
  raise FileNotFoundError(
      f"'{cds_fasta}' dosyası bulunamadı. Lütfen kodla aynı klasöre koyun."
  )

# MANE Select Ensembl transkript ID'lerini oku
mane_enst_ids = {}
with gzip.open(mane_summary_gz, "rt", encoding="utf-8") as f:
  header_line = f.readline().strip().split("\t")
  gen_idx = header_line.index("Ensembl_Gene")
  enst_idx = header_line.index("Ensembl_nuc")
  status_idx = header_line.index("MANE_status")
  for line in f:
    parts = line.strip().split("\t")
    if len(parts) > max(enst_idx, status_idx):
      if parts[status_idx] == "MANE Select":
        enst_id = parts[enst_idx].split(".")[0]
        mane_enst_ids[enst_id] = (parts[gen_idx].split(".")[0], parts[enst_idx])

print(f"MANE Select listesinde {len(mane_enst_ids)} transkript bulundu.")

# 64 kodon listesi
bases = ["A", "C", "G", "T"]
all_codons = [a + b + c for a in bases for b in bases for c in bases]
stop_codons = {"TAA", "TAG", "TGA"}

stats = {
    "1_Toplam_CDS_Kaydi": 0,
    "2_MANE_Select_Secilen": 0,
    "Elendi_Psodogen": 0,
    "Elendi_Uzunluk_3_Kati_Degil": 0,
    "Elendi_Baslangic_ATG_Degil": 0,
    "Elendi_Stop_Kodonu_Eksik": 0,
    "Elendi_Ic_Stop_Kodonu": 0,
    "Elendi_Belirsiz_Baz_N": 0,
    "Gecerli_Gen_Sayisi": 0,
}

seen = set()
versions = []
clean_records = []
codon_rows = []

print("CDS dosyası okunuyor ve QC filtreleri uygulanıyor...")

for record in SeqIO.parse(cds_fasta, "fasta"):
  stats["1_Toplam_CDS_Kaydi"] += 1
  enst_id = record.id.split(".")[0]

  if enst_id not in mane_enst_ids:
    continue

  stats["2_MANE_Select_Secilen"] += 1
  header = record.description

  # Psödogen eleme
  if re.search(
      r"(?:gene_biotype:|transcript_biotype:)\S*pseudogene"
      r"|pseudo=true|pseudogene=|\[pseudo\]",
      header,
      re.IGNORECASE,
  ):
    stats["Elendi_Psodogen"] += 1
    continue

  seq = str(record.seq).upper()

  # QC Kontrolleri
  if len(seq) < 6 or len(seq) % 3 != 0:
    stats["Elendi_Uzunluk_3_Kati_Degil"] += 1
    continue

  if set(seq) - {"A", "T", "G", "C"}:
    stats["Elendi_Belirsiz_Baz_N"] += 1
    continue

  if not seq.startswith("ATG"):
    stats["Elendi_Baslangic_ATG_Degil"] += 1
    continue

  if seq[-3:] not in stop_codons:
    stats["Elendi_Stop_Kodonu_Eksik"] += 1
    continue

  # Kodonlara ayır
  codons = [seq[i : i + 3] for i in range(0, len(seq), 3)]
  internal_codons = codons[:-1]

  if any(c in stop_codons for c in internal_codons):
    stats["Elendi_Ic_Stop_Kodonu"] += 1
    continue



  # Ensembl Gen ID (ENSG...) çek
  gene_match = re.search(r"gene:(ENSG\d+)", header)
  expected_gene, expected_transcript = mane_enst_ids[enst_id]
  if not gene_match or gene_match.group(1) != expected_gene:
    raise ValueError("Gen ve MANE kaydı uyuşmuyor: " + record.id)
  gene_id = expected_gene
  if gene_id in seen:
    raise ValueError("Tekrarlanan gen: " + gene_id)
  seen.add(gene_id)
  versions.append((gene_id, record.id, expected_transcript, record.id == expected_transcript))
  stats["Gecerli_Gen_Sayisi"] += 1

  record.id = gene_id
  record.description = f"{enst_id}"
  clean_records.append(record)

  # Kodon sayımı
  counts = Counter(codons)
  for codon in all_codons:
    codon_rows.append({
        "gen_id": gene_id,
        "organizma": "Homo_sapiens",
        "kodon": codon,
        "sayi": counts[codon],
    })

if not seen:
  raise ValueError("MANE eşleşmesi bulunamadı.")
pd.DataFrame(versions, columns=["gen_id","kaynak_enst","mane_enst","surum_ayni"]).to_csv("surum_kontrol.csv",index=False)
print("Tam sürüm eşleşmesi olmayanlar:", sum(not x[-1] for x in versions))
# 1. Temiz FASTA dosyasını kaydet
SeqIO.write(clean_records, "human_mane_clean_cds.fa", "fasta")

# 2. Filtre akış tablosunu kaydet
df_stats = pd.DataFrame(list(stats.items()), columns=["Asama", "Sayi"])
df_stats.to_csv("human_filtre_akis_tablosu.csv", index=False)

# 3. Kodon sayımları tablosunu kaydet
df_codons = pd.DataFrame(codon_rows)
df_codons.to_csv("human_kodon_sayimlari.csv", index=False)

print("\n--- QC FİLTRE AKIŞ TABLOSU ---")
print(df_stats.to_string(index=False))
print(f"\nToplam kodon satır sayısı: {len(df_codons)}")
print("İşlem tamamlandı! Çıktılar 'yerel' klasörüne kaydedildi.")