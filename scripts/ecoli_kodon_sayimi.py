
from pathlib import Path
from Bio import SeqIO
from itertools import product
from collections import Counter
import csv
import re

import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--calisma", type=Path,
                    default=Path(__file__).resolve().parents[1] / "results" / "tables")
klasor = parser.parse_args().calisma

girdi = klasor / "ecoli_CDS_temiz.fna"
cikti = klasor / "ecoli_kodon_sayimlari.csv"

# 64 farklı DNA kodonunu oluştur
kodonlar = [
    "".join(k)
    for k in product("ATGC", repeat=3)
]

sonuclar = []

for kayit in SeqIO.parse(str(girdi), "fasta"):
    dna = str(kayit.seq).upper()

    eslesme = re.search(
        r"\[locus_tag=([^\]]+)\]",
        kayit.description
    )
    locus = eslesme.group(1) if eslesme else kayit.id

    sayac = Counter(
        dna[i:i+3]
        for i in range(0, len(dna), 3)
    )

    for kodon in kodonlar:
        sonuclar.append({
            "gen_id": kayit.id,
            "locus_tag": locus,
            "organizma": "E_coli_K12_MG1655",
            "kodon": kodon,
            "sayi": sayac[kodon]
        })

with open(
    cikti, "w",
    newline="",
    encoding="utf-8-sig"
) as f:
    yazici = csv.DictWriter(
        f,
        fieldnames=[
            "gen_id",
            "locus_tag",
            "organizma",
            "kodon",
            "sayi"
        ]
    )
    yazici.writeheader()
    yazici.writerows(sonuclar)

print("E. coli Kodon Sayımı")
print("-------------------")
print("Analiz edilen CDS:", len(sonuclar) // 64)
print("Kodon çeşidi:", len(kodonlar))
print("Toplam tablo satırı:", len(sonuclar))
print("Dosya oluşturuldu:", cikti.name)
