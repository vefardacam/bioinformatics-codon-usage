
from pathlib import Path
from Bio import SeqIO
from urllib.parse import unquote

klasor = Path(__file__).resolve().parent

fasta = klasor / "ecoli_CDS.fna"
gff = klasor / "genomic.gff"

# FASTA kayıtlarının locus_tag bilgilerini al
fasta_locus = set()

for kayit in SeqIO.parse(str(fasta), "fasta"):
    baslik = kayit.description

    if "[locus_tag=" in baslik:
        locus = baslik.split(
            "[locus_tag="
        )[1].split("]")[0]

        fasta_locus.add(locus)

# GFF içindeki psödogenlerin locus_tag
# bilgilerini topla
gff_pseudo_locus = set()

with open(gff, encoding="utf-8") as f:
    for satir in f:
        if satir.startswith("#"):
            continue

        alanlar = satir.rstrip("\n").split("\t")

        if len(alanlar) < 9:
            continue

        tur = alanlar[2].lower()
        ozellikler = {}

        for parca in alanlar[8].split(";"):
            if "=" in parca:
                anahtar, deger = parca.split("=", 1)
                ozellikler[anahtar] = unquote(deger)

        if tur == "pseudogene":
            locus = ozellikler.get("locus_tag")

            if locus:
                gff_pseudo_locus.add(locus)

# İki veri kümesini karşılaştır
ortak = fasta_locus & gff_pseudo_locus

print("GFF - FASTA Psödogen Karşılaştırması")
print("-----------------------------------")
print("FASTA locus_tag sayısı:",
      len(fasta_locus))
print("GFF psödogen locus_tag sayısı:",
      len(gff_pseudo_locus))
print("İki dosyada ortak psödogen:",
      len(ortak))

print("\nOrtak locus_tag kayıtları:")
for locus in sorted(ortak):
    print(locus)
