
from pathlib import Path
from collections import Counter, defaultdict
from Bio.Data import CodonTable
import csv

klasor = Path(__file__).resolve().parent

girdi = klasor / "ecoli_kodon_frekanslari.csv"
cikti = klasor / "ecoli_rscu.csv"

# E. coli için bakteriyel genetik kod (NCBI tablo 11)
tablo = CodonTable.unambiguous_dna_by_id[11]

# Kodonların hangi amino asidi kodladığını bul
kodon_aminoasit = tablo.forward_table

# Her amino asidin eş anlamlı kodonlarını grupla
aminoasit_kodonlari = defaultdict(list)

for kodon, aminoasit in kodon_aminoasit.items():
    aminoasit_kodonlari[aminoasit].append(kodon)

# Önceki sayım sonuçlarını oku
sayimlar = Counter()

with open(girdi, encoding="utf-8-sig", newline="") as f:
    okuyucu = csv.DictReader(f)

    for satir in okuyucu:
        sayimlar[satir["kodon"]] = int(satir["toplam_sayi"])

sonuclar = []

for aminoasit, kodonlar in aminoasit_kodonlari.items():
    toplam = sum(sayimlar[k] for k in kodonlar)
    kodon_cesidi = len(kodonlar)

    for kodon in kodonlar:
        if toplam > 0:
            beklenen = toplam / kodon_cesidi
            rscu = sayimlar[kodon] / beklenen
        else:
            rscu = None

        sonuclar.append({
            "aminoasit": aminoasit,
            "kodon": kodon,
            "toplam_sayi": sayimlar[kodon],
            "RSCU": round(rscu, 4)
                    if rscu is not None else ""
        })

# Stop kodonları RSCU hesabına dahil edilmez
with open(cikti, "w", newline="",
          encoding="utf-8-sig") as f:
    yazici = csv.DictWriter(
        f,
        fieldnames=[
            "aminoasit", "kodon",
            "toplam_sayi", "RSCU"
        ]
    )
    yazici.writeheader()
    yazici.writerows(sonuclar)

print("E. coli RSCU Analizi")
print("--------------------")
print("Analiz edilen kodon:", len(sonuclar))
print("Dosya oluşturuldu:", cikti.name)

print("\nLösin (L) kodonlarının RSCU değerleri:")

for satir in sonuclar:
    if satir["aminoasit"] == "L":
        print(
            satir["kodon"],
            "Sayı:", satir["toplam_sayi"],
            "RSCU:", satir["RSCU"]
        )
