from pathlib import Path
from statistics import mean

from Bio import SeqIO

klasor = Path(__file__).resolve().parent

dosya = klasor / "GCF_000005845.2_ASM584v2_genomic.fna"

toplam_baz = 0
toplam_gc = 0
kayit_sayisi = 0

for kayit in SeqIO.parse(str(dosya), "fasta"):
    dna = str(kayit.seq).upper()

    toplam_baz += len(dna)
    toplam_gc += dna.count("G") + dna.count("C")
    kayit_sayisi += 1

if toplam_baz == 0:
    raise ValueError("Genom dosyasında DNA dizisi bulunamadı.")

gc_yuzdesi = 100 * toplam_gc / toplam_baz

# scripts/gc_ortak.py ile aynı yöntem: son stop hariç, her gene eşit ağırlık.
cds_oranlari = []
for kayit in SeqIO.parse(klasor / "ecoli_CDS_temiz.fna", "fasta"):
    dizi = str(kayit.seq).upper()
    if (len(dizi) < 6 or len(dizi) % 3 or set(dizi) - set("ACGT")
            or dizi[-3:] not in {"TAA", "TAG", "TGA"}):
        raise ValueError(f"Geçersiz CDS: {kayit.id}")
    govde = dizi[:-3]
    cds_oranlari.append(100 * (govde.count("G") + govde.count("C")) / len(govde))

if not cds_oranlari:
    raise ValueError("Temiz CDS dosyasında kayıt bulunamadı.")

cds_gc = mean(cds_oranlari)
fark = cds_gc - gc_yuzdesi

print("E. coli Tam Genom GC Analizi")
print("---------------------------")
print("Genom kayıt sayısı:", kayit_sayisi)
print("Toplam baz sayısı:", toplam_baz)
print("G + C baz sayısı:", toplam_gc)
print(f"Genom GC yüzdesi: %{gc_yuzdesi:.2f}")
print("Temiz CDS sayısı:", len(cds_oranlari))
print(f"Gen başına ortalama CDS GC (son stop hariç): %{cds_gc:.2f}")
print(f"GC farkı (ortalama CDS − genom): {fark:+.2f} yüzde puan")
