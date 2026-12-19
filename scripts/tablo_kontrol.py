"""Dört sütunlu uzun CSV veya CSV.GZ dosyasını değiştirmeden denetler."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import argparse
import csv
import gzip

KODONLAR = {"".join(k) for k in product("ACGT", repeat=3)}
ALANLAR = ["gen_id", "organizma", "kodon", "sayi"]


def denetle(dosya, beklenen=None):
    ac = gzip.open if dosya.suffix == ".gz" else open
    genler = defaultdict(set)
    toplam = 0
    with ac(dosya, "rt", newline="", encoding="utf-8-sig") as f:
        rows = csv.reader(f)
        if next(rows, None) != ALANLAR:
            raise ValueError("Beklenen başlık: " + ",".join(ALANLAR))
        for no, row in enumerate(rows, 2):
            if len(row) != 4:
                raise ValueError(f"Satır {no}: dört alan gerekli")
            gen, tur, kodon, sayi = row
            if not gen.strip() or not tur.strip() or kodon not in KODONLAR or not sayi.isdecimal():
                raise ValueError(f"Satır {no}: kimlik, organizma, kodon veya sayı geçersiz")
            grup = genler[tur, gen]
            if kodon in grup:
                raise ValueError(f"Satır {no}: tekrarlanan kodon {kodon} ({gen})")
            grup.add(kodon)
            toplam += int(sayi)
    if not genler or (beklenen is not None and len(genler) != beklenen):
        raise ValueError(f"Gen sayısı {len(genler)}, beklenen {beklenen or 'en az 1'}")
    for anahtar, grup in genler.items():
        if grup != KODONLAR:
            raise ValueError(f"{anahtar} eksik kodonlar: {sorted(KODONLAR - grup)}")
    print(f"{len(genler)} gen, {64 * len(genler)} satır, {toplam} kodon")
    return len(genler), toplam


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dosya", type=Path)
    parser.add_argument("--gen", type=int)
    args = parser.parse_args()
    denetle(args.dosya, args.gen)
