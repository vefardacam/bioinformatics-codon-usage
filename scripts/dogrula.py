"""Depo kökünde python scripts/dogrula.py. Kaynakları değiştirmez."""
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
import gzip
import subprocess
import sys
from Bio import SeqIO
from tablo_kontrol import denetle

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TABLES = ROOT / "results" / "tables"


def oku(p):
    with p.open(encoding="utf-8-sig", newline="") as f:
        yield from csv.DictReader(f)


def kontrol(kosul, mesaj):
    if not kosul:
        raise ValueError(mesaj)


def maya(tmp):
    cds, = ROOT.glob("GCF_000146045.2_R64_cds*.fna.gz")
    gff, = ROOT.glob("GCF_000146045.2_R64_genomic*.gff.gz")
    rapor = tmp / "maya.csv"
    subprocess.run([sys.executable, str(ROOT / "ortak_qc.py"), "--profil", "maya",
                    "--cds", str(cds), "--gff", str(gff), "--rapor", str(rapor),
                    "--temiz-fasta", str(tmp / "maya.fna")], check=True)

    def durum(p):
        return Counter((r["gen_id"], r["durum"], r["nedenler"]) for r in oku(p))

    kontrol(durum(rapor) == durum(ROOT / "yeast_qc_report.csv"), "Maya QC farkı")
    temiz = Counter(r["gen_id"] for r in oku(rapor) if r["durum"] == "GECTI")
    kontrol(temiz == Counter(r["gen_id"] for r in oku(ROOT / "yeast_codon_counts.csv")),
            "Maya sayım tablosu kimlik farkı")
    # Sadece eski özetle sayı farkını araştırır. Mitokondriyi analize eklemez.
    fark = Counter()
    with gzip.open(cds, "rt") as f:
        for rec in SeqIO.parse(f, "fasta"):
            if not rec.id.startswith("lcl|NC_001224.1_cds_"):
                continue
            dna = str(rec.seq).upper()
            if dna[:3] != "ATG":
                fark["başlangıç"] += 1
            elif "*" in str(rec.seq[:-3].translate(table=1)):
                fark["iç stop"] += 1
            else:
                fark["bu iki uyarı yok"] += 1
    print("Maya raporu ve sayım kimlikleri eşleşti. Ayrılan kayıtlar (standart kodla tanısal kontrol):", dict(fark))


def ecoli():
    denetle(TABLES / "ecoli_kodon_ortak.csv", 4291)
    satirlar = list(oku(TABLES / "ecoli_gc_ortak.csv"))
    oran = {r["Gen_ID"]: r for r in satirlar}
    kontrol(len(oran) == len(satirlar) == 4291, "GC kayıt sayısı veya tekillik hatası")
    for rec in SeqIO.parse(ROOT / "ecoli_CDS_temiz.fna", "fasta"):
        r = oran.pop(rec.id)
        s = str(rec.seq).upper()[:-3]
        for i, k in enumerate(("CDS_GC", "GC1", "GC2", "GC3")):
            bazlar = s if i == 0 else s[i-1::3]
            beklenen = 100 * sum(b in "GC" for b in bazlar) / len(bazlar)
            kontrol(abs(float(r[k]) - beklenen) < 1e-6, f"{rec.id} {k} farklı")
    kontrol(not oran, "Fazladan GC kaydı")
    print("E. coli GC değerleri temiz FASTA ile eşleşti.")


if __name__ == "__main__":
    ecoli()
    with TemporaryDirectory() as tmp:
        maya(Path(tmp))
