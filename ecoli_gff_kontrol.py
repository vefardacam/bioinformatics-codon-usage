
from pathlib import Path

dosya = Path(__file__).resolve().parent / "genomic.gff"

if not dosya.exists():
    print("HATA: genomic.gff bulunamadı!")
else:
    print("GFF dosyası başarıyla bulundu!")

    gen = 0
    cds = 0
    pseudogene = 0

    with open(dosya, encoding="utf-8") as f:
        for satir in f:
            if satir.startswith("#"):
                continue

            alanlar = satir.rstrip("\n").split("\t")

            if len(alanlar) < 9:
                continue

            tur = alanlar[2].lower()

            if tur == "gene":
                gen += 1
            elif tur == "cds":
                cds += 1
            elif tur == "pseudogene":
                pseudogene += 1

    print("Gene anotasyonu:", gen)
    print("CDS anotasyonu:", cds)
    print("Pseudogene anotasyonu:", pseudogene)
