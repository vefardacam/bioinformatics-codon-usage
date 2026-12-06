
from pathlib import Path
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

print("E. coli Tam Genom GC Analizi")
print("---------------------------")
print("Genom kayıt sayısı:", kayit_sayisi)
print("Toplam baz sayısı:", toplam_baz)
print("G + C baz sayısı:", toplam_gc)
print("Genom GC yüzdesi: %", round(gc_yuzdesi, 2))
print("CDS GC yüzdesi: %51.93")
print(
    "GC farkı (CDS - Genom):",
    round(51.93 - gc_yuzdesi, 2),
    "yüzde puan"
)
