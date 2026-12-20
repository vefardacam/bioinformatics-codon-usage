from collections import Counter
import csv
import gzip
from pathlib import Path

# Python dosyasının bulunduğu klasör
klasor = Path(__file__).resolve().parents[1] / "yerel"

# İnsan genom dosyası
genom_dosyasi = klasor / "Homo_sapiens.GRCh38.dna.primary_assembly.fa.gz"

# Dosya kontrolü
if not genom_dosyasi.exists():
  raise FileNotFoundError("Genom dosyası bulunamadı!")

# Baz sayılarını tutacak sayaç
sayac = Counter()

print("İnsan genomu okunuyor...")

# Sıkıştırılmış FASTA dosyasını oku
with gzip.open(genom_dosyasi, "rt") as dosya:
  for satir in dosya:
    # FASTA başlıklarını atla
    if satir.startswith(">"):
      continue

    dizi = satir.strip().upper()
    sayac.update(dizi)

# Baz sayılarını hesapla
A = sayac["A"]
T = sayac["T"]
G = sayac["G"]
C = sayac["C"]
N = sayac["N"]

# Geçerli bazların toplamı
toplam_baz = A + T + G + C

if toplam_baz == 0:
  raise ValueError("Geçerli baz bulunamadı.")

# Genom GC yüzdesi
genom_gc = ((G + C) / toplam_baz) * 100

# Sonuçları ekrana yazdır
print("\nİNSAN GENOM GC ANALİZİ")
print("----------------------")
print("A sayısı:", A)
print("T sayısı:", T)
print("G sayısı:", G)
print("C sayısı:", C)
print("N sayısı:", N)
print("Toplam geçerli baz:", toplam_baz)
print("Genom GC (%):", round(genom_gc, 4))

# Sonuçları CSV dosyasına kaydet
cikti = klasor / "human_genom_gc.csv"

with open(cikti, "w", newline="", encoding="utf-8-sig") as dosya:
  yazici = csv.writer(dosya)
  yazici.writerow([
      "Organizma",
      "A",
      "T",
      "G",
      "C",
      "N",
      "Toplam_Gecerli_Baz",
      "Genom_GC_Yuzde",
  ])
  yazici.writerow(
      ["Homo_sapiens", A, T, G, C, N, toplam_baz, round(genom_gc, 4)]
  )

print("\nAnaliz tamamlandı.")
print("Oluşturulan dosya:", cikti.name)