
import csv
from pathlib import Path

import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--calisma", type=Path,
                    default=Path(__file__).resolve().parents[1] / "results" / "tables")
klasor = parser.parse_args().calisma

girdi = klasor / "ecoli_qc_sonuclari.csv"
cikti = klasor / "ecoli_filtre_akisi.csv"

with open(girdi, encoding="utf-8-sig", newline="") as f:
    kayitlar = list(csv.DictReader(f))

filtreler = [
    ("Psödogen", "psodogen"),
    ("Belirsiz baz", "belirsiz_baz"),
    ("Uzunluk", "uzunluk"),
    ("Başlangıç kodonu", "baslangic"),
    ("Stop kodonu", "stop"),
    ("İç stop kodonu", "ic_stop")
]

kalanlar = kayitlar.copy()

tablo = [{
    "asama": "Başlangıç",
    "cikarilan": 0,
    "kalan": len(kalanlar)
}]

for asama, neden in filtreler:
    yeni_kalanlar = []
    cikarilan = 0

    for kayit in kalanlar:
        nedenler = kayit["nedenler"].split(";")

        if neden in nedenler:
            cikarilan += 1
        else:
            yeni_kalanlar.append(kayit)

    kalanlar = yeni_kalanlar

    tablo.append({
        "asama": asama,
        "cikarilan": cikarilan,
        "kalan": len(kalanlar)
    })

with open(cikti, "w", newline="",
          encoding="utf-8-sig") as f:
    yazici = csv.DictWriter(
        f,
        fieldnames=["asama", "cikarilan", "kalan"], lineterminator="\n"
    )
    yazici.writeheader()
    yazici.writerows(tablo)

print("E. coli Filtre Akış Tablosu")
print("---------------------------")

for satir in tablo:
    print(
        satir["asama"],
        "| Çıkarılan:", satir["cikarilan"],
        "| Kalan:", satir["kalan"]
    )

print("\nDosya oluşturuldu:", cikti.name)
