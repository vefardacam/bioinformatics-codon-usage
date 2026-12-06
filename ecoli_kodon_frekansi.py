
from pathlib import Path
from collections import Counter
import csv

klasor = Path(__file__).resolve().parent

girdi = klasor / "ecoli_kodon_sayimlari.csv"
cikti = klasor / "ecoli_kodon_frekanslari.csv"

# Bütün genlerdeki kodon sayılarını topla
toplamlar = Counter()

with open(girdi, encoding="utf-8-sig", newline="") as f:
    okuyucu = csv.DictReader(f)

    for satir in okuyucu:
        kodon = satir["kodon"]
        sayi = int(satir["sayi"])

        toplamlar[kodon] += sayi

# Toplam kodon sayısı
genel_toplam = sum(toplamlar.values())

# Sonuçları kaydet
with open(cikti, "w", newline="",
          encoding="utf-8-sig") as f:

    yazici = csv.writer(f)

    yazici.writerow([
        "kodon", "toplam_sayi",
        "frekans", "yuzde"
    ])

    for kodon in sorted(toplamlar):
        sayi = toplamlar[kodon]
        frekans = sayi / genel_toplam

        yazici.writerow([
            kodon,
            sayi,
            round(frekans, 6),
            round(frekans * 100, 4)
        ])

print("E. coli Genel Kodon Frekansları")
print("--------------------------------")
print("Toplam kodon sayısı:", genel_toplam)
print("Kodon çeşidi:", len(toplamlar))
print("Dosya oluşturuldu:", cikti.name)

print("\nEn sık kullanılan 10 kodon:")

for kodon, sayi in toplamlar.most_common(10):
    print(kodon, ":", sayi)
