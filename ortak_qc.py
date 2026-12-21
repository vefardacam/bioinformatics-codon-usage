
from pathlib import Path
from Bio import SeqIO
from urllib.parse import unquote
import gzip
import argparse
import csv
import re

klasor = Path(__file__).resolve().parent

parser = argparse.ArgumentParser(allow_abbrev=False, description="CDS kalite kontrolü")
parser.add_argument("--cds", type=Path, default=klasor / "ecoli_CDS.fna")
parser.add_argument("--gff", type=Path, help="E. coli ve maya için GFF gereklidir.")
parser.add_argument("--rapor", type=Path, default=klasor / "ecoli_qc_sonuclari.csv")
parser.add_argument("--temiz-fasta", type=Path, default=klasor / "ecoli_CDS_temiz.fna")
# Türlere ait izinler, grubun mevcut QC raporlarına göre tanımlandı.
profiller = {
    "ecoli": {"ATG", "GTG", "TTG"},
    "maya": {"ATG"},
    "insan": {"ATG"},  # MANE Select eşleştirmesi QC'den önce yapılır.
    "streptomyces": {"ATG", "GTG", "TTG"},
    "plasmodium": {"ATG", "GTG", "TTG"},
}
parser.add_argument("--profil", choices=profiller, default="ecoli")
args = parser.parse_args()
if args.profil == "ecoli" and args.gff is None:
    args.gff = klasor / "genomic.gff"
if args.profil == "maya" and args.gff is None:
    parser.error("Maya için --gff belirtin.")
if args.profil != "ecoli" and any(
    p.resolve() == (klasor / ad).resolve() for p, ad in [
        (args.cds, "ecoli_CDS.fna"), (args.rapor, "ecoli_qc_sonuclari.csv"),
        (args.temiz_fasta, "ecoli_CDS_temiz.fna")
    ]
):
    parser.error("Bu profil için --cds, --rapor ve --temiz-fasta belirtin.")
yollar = [p.resolve() for p in (args.cds, args.gff, args.rapor, args.temiz_fasta) if p]
if len(set(yollar)) != len(yollar):
    parser.error("Girdi ve çıktı yolları farklı olmalı.")
if args.gff is None:
    print("GFF verilmedi. Psödogen kontrolü yalnız FASTA başlıklarına dayanır.")

def ac(path):
    opener = gzip.open if path.suffix == ".gz" else open
    return opener(path, "rt", encoding="utf-8-sig")

def kayitlar(path):
    with ac(path) as f:
        yield from SeqIO.parse(f, "fasta")


fasta = args.cds
gff = args.gff

baslangiclar = profiller[args.profil]
stoplar = {"TAA", "TAG", "TGA"}

# GFF dosyasındaki psödogen etiketleri
pseudo_locus = set()

if gff is not None:
    with ac(gff) as f:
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

ayrilan = 0
for kayit in kayitlar(fasta):
    if args.profil == "maya" and kayit.id.startswith("lcl|NC_001224.1_cds_"):
        ayrilan += 1
        continue
    dna = str(kayit.seq).upper()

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
        or re.search(r"(?:gene_biotype:|transcript_biotype:)\S*pseudogene", baslik)
    ):
        nedenler.append("psodogen")

    if set(dna) - set("ACGT"):
        nedenler.append("belirsiz_baz")

    if len(dna) < 6 or len(dna) % 3 != 0:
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

if not sonuclar:
    parser.error("QC için kayıt bulunamadı.")
print("QC öncesi ayrılan kayıt:", ayrilan)
for yol in (args.rapor, args.temiz_fasta):
    yol.parent.mkdir(parents=True, exist_ok=True)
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
