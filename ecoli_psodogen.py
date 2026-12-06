
from pathlib import Path
from Bio import SeqIO

dosya = Path(__file__).resolve().parent / "ecoli_CDS.fna"

toplam = 0
psodogenler = []

for kayit in SeqIO.parse(str(dosya), "fasta"):
    toplam += 1

    baslik = kayit.description.lower()

    if (
        "pseudo=true" in baslik
        or "pseudogene=" in baslik
        or "[pseudo]" in baslik
    ):
        psodogenler.append(kayit.id)

print("E. coli Psödogen Ön Taraması")
print("----------------------------")
print("Toplam CDS:", toplam)
print("Başlıkta psödogen işareti:", len(psodogenler))

print("\nPsödogen işaretli kayıtlar:")
for gen in psodogenler:
    print(gen)
