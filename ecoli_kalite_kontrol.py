
from pathlib import Path
from Bio import SeqIO

# DNA dosyamız
dosya = Path(__file__).resolve().parent / "ecoli_CDS.fna"

# Sayaçlarımız
toplam = 0
uygun = 0
uygun_degil = 0

# FASTA dosyasındaki dizileri oku
for kayit in SeqIO.parse(str(dosya), "fasta"):
    toplam += 1

    dna = str(kayit.seq).upper()

    # DNA uzunluğu 3'ün katı mı?
    if len(dna) % 3 == 0:
        uygun += 1
    else:
        uygun_degil += 1

# Sonuçları yazdır
print("E. coli CDS Kalite Kontrol")
print("-------------------------")
print("Toplam CDS:", toplam)
print("Uzunluğu 3'ün katı olan:", uygun)
print("Uzunluğu 3'ün katı olmayan:", uygun_degil)
