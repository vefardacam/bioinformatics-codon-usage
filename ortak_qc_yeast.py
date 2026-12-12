
from pathlib import Path
from Bio import SeqIO
from urllib.parse import unquote
import argparse
import csv
import re
import gzip

klasor = Path(__file__).resolve().parent

parser = argparse.ArgumentParser(description="CDS kalite kontrolü")
parser.add_argument("--cds", type=Path, default=klasor / "ecoli_CDS.fna")
parser.add_argument("--gff", type=Path, default=klasor / "genomic.gff")
parser.add_argument("--rapor", type=Path, default=klasor / "ecoli_qc_sonuclari.csv")
parser.add_argument("--temiz-fasta", type=Path, default=klasor / "ecoli_CDS_temiz.fna")
args = parser.parse_args()

def open_text(path):
    if str(path).endswith(".gz"):
        return gzip.open(path, "rt", encoding="utf-8")
    return open(path, encoding="utf-8")


def parse_fasta(path):
    with open_text(path) as handle:
        yield from SeqIO.parse(handle, "fasta")



fasta = args.cds
gff = args.gff

baslangiclar = {"ATG"}
stoplar = {"TAA", "TAG", "TGA"}

# GFF dosyasındaki psödogen etiketleri
pseudo_locus = set()

with open_text(gff) as f:
    for satir in f:
        if satir.startswith("#"):
            continue

        alanlar = satir.rstrip("\n").split("\t")

        if len(alanlar) < 9:
            continue

        ozellikler = {}

        for parca in alanlar[8].split(";"):
            if "=" in parca:
                anahtar, deger = parca.split("=", 1)
                ozellikler[anahtar] = unquote(deger)

        if (
            alanlar[2].lower() == "pseudogene"
            or ozellikler.get("pseudo", "").lower() == "true"
            or "pseudogene" in ozellikler
        ):
            locus = ozellikler.get("locus_tag")
            if locus:
                pseudo_locus.add(locus)

# Kalite kontrol sonuçları
sonuclar = []
temiz_kayitlar = []

for kayit in parse_fasta(fasta):
    dna = str(kayit.seq).upper()

    seqid_eslesme = re.search(
        r"lcl\|([^|]+?)_cds_",
        kayit.description
    )

    if seqid_eslesme and seqid_eslesme.group(1) == "NC_001224.1":
        continue


    eslesme = re.search(
        r"\[locus_tag=([^\]]+)\]",
        kayit.description
    )
    locus = eslesme.group(1) if eslesme else ""

    baslik = kayit.description.lower()

    nedenler = []

    if (
        locus in pseudo_locus
        or "pseudo=true" in baslik
        or "pseudogene=" in baslik
        or "[pseudo]" in baslik
    ):
        nedenler.append("psodogen")

    if len(dna) % 3 != 0:
        nedenler.append("uzunluk")

    if dna[:3] not in baslangiclar:
        nedenler.append("baslangic")

    if dna[-3:] not in stoplar:
        nedenler.append("stop")

    if len(dna) % 3 == 0:
        kodonlar = [
            dna[i:i+3]
            for i in range(0, len(dna), 3)
        ]

        if any(k in stoplar for k in kodonlar[:-1]):
            nedenler.append("ic_stop")

    durum = "UYARI" if nedenler else "GECTI"

    sonuclar.append({
        "gen_id": kayit.id,
        "locus_tag": locus,
        "uzunluk": len(dna),
        "durum": durum,
        "nedenler": ";".join(nedenler)
    })

    if not nedenler:
        temiz_kayitlar.append(kayit)

# Sonuç dosyalarını oluştur
with open(
        args.rapor,
    "w",
    newline="",
    encoding="utf-8-sig"
) as f:
    yazici = csv.DictWriter(
        f,
        fieldnames=[
            "gen_id", "locus_tag",
            "uzunluk", "durum", "nedenler"
        ]
    )
    yazici.writeheader()
    yazici.writerows(sonuclar)

SeqIO.write(
    temiz_kayitlar,
        str(args.temiz_fasta),
    "fasta"
)

print("CDS Kalite Kontrol Sonuçları")
print("Toplam CDS:", len(sonuclar))
print("Uyarılı CDS:", sum(x["durum"] == "UYARI" for x in sonuclar))
print("Kontrolleri geçen CDS:", len(temiz_kayitlar))

print("\nDosyalar oluşturuldu:")
print(args.rapor)
print(args.temiz_fasta)