
from pathlib import Path
from Bio import SeqIO
import csv

klasor = Path(__file__).resolve().parent

girdi = klasor / "ecoli_CDS_temiz.fna"
cikti = klasor / "ecoli_gc_sonuclari.csv"

def gc_yuzdesi(dizi):
    if not dizi:
        return 0
    gc = dizi.count("G") + dizi.count("C")
    return 100 * gc / len(dizi)

sonuclar = []

toplam_gc = [0, 0, 0]
toplam_baz = [0, 0, 0]

for kayit in SeqIO.parse(str(girdi), "fasta"):
    dna = str(kayit.seq).upper()

    # Kodon pozisyonlarına ayır
    poz1 = dna[0::3]
    poz2 = dna[1::3]
    poz3 = dna[2::3]

    gc = gc_yuzdesi(dna)
    gc1 = gc_yuzdesi(poz1)
    gc2 = gc_yuzdesi(poz2)
    gc3 = gc_yuzdesi(poz3)

    sonuclar.append({
        "gen_id": kayit.id,
        "GC": round(gc, 3),
        "GC1": round(gc1, 3),
        "GC2": round(gc2, 3),
        "GC3": round(gc3, 3)
    })

    for i, poz in enumerate([poz1, poz2, poz3]):
        toplam_gc[i] += poz.count("G") + poz.count("C")
        toplam_baz[i] += len(poz)

# Sonuçları CSV dosyasına yaz
with open(cikti, "w", newline="",
          encoding="utf-8-sig") as f:
    yazici = csv.DictWriter(
        f,
        fieldnames=["gen_id", "GC", "GC1", "GC2", "GC3"]
    )
    yazici.writeheader()
    yazici.writerows(sonuclar)

# Organizma genelinde ağırlıklı GC değerleri
genel_gc = [
    100 * toplam_gc[i] / toplam_baz[i]
    for i in range(3)
]

print("E. coli CDS GC Analizi")
print("----------------------")
print("Analiz edilen CDS:", len(sonuclar))
print("CDS GC1: %", round(genel_gc[0], 2))
print("CDS GC2: %", round(genel_gc[1], 2))
print("CDS GC3: %", round(genel_gc[2], 2))
print(
    "Toplam CDS GC: %",
    round(sum(genel_gc) / 3, 2)
)
print("Dosya oluşturuldu:", cikti.name)
