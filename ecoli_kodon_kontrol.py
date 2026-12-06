
from pathlib import Path
from Bio import SeqIO

dosya = Path(__file__).resolve().parent / "ecoli_CDS.fna"

baslangic_kodonlari = {"ATG", "GTG", "TTG"}
stop_kodonlari = {"TAA", "TAG", "TGA"}

toplam = 0
baslangic_sorunu = []
stop_sorunu = []
ic_stop_sorunu = []
uzunluk_sorunu = []

for kayit in SeqIO.parse(str(dosya), "fasta"):
    toplam += 1
    dna = str(kayit.seq).upper()
    gen = kayit.id

    if len(dna) % 3 != 0:
        uzunluk_sorunu.append(gen)

    if dna[:3] not in baslangic_kodonlari:
        baslangic_sorunu.append(gen)

    if dna[-3:] not in stop_kodonlari:
        stop_sorunu.append(gen)

    # Tam kodonları kontrol et
    if len(dna) % 3 == 0:
        kodonlar = [
            dna[i:i+3]
            for i in range(0, len(dna), 3)
        ]

        if any(k in stop_kodonlari for k in kodonlar[:-1]):
            ic_stop_sorunu.append(gen)

print("E. coli Kodon Kalite Kontrolü")
print("----------------------------")
print("Toplam CDS:", toplam)
print("Uzunluk sorunu:", len(uzunluk_sorunu))
print("Başlangıç kodonu sorunu:", len(baslangic_sorunu))
print("Stop kodonu sorunu:", len(stop_sorunu))
print("İç stop kodonu sorunu:", len(ic_stop_sorunu))

print("\nUzunluk sorunu olan kayıtlar:")
for gen in uzunluk_sorunu:
    print(gen)
    
print("\nBaşlangıç kodonu sorunu olan kayıtlar:")
for gen in baslangic_sorunu:
    print(gen)

print("\nStop kodonu sorunu olan kayıtlar:")
for gen in stop_sorunu:
    print(gen)

print("\nİç stop kodonu sorunu olan kayıtlar:")
for gen in ic_stop_sorunu:
    print(gen)

# Birden fazla sorunu olan kayıtları tekilleştir
tum_sorunlu = set(
    uzunluk_sorunu
    + baslangic_sorunu
    + stop_sorunu
    + ic_stop_sorunu
)

print("\nEn az bir kontrolde sorunlu görünen")
print("benzersiz CDS sayısı:", len(tum_sorunlu))
