"""E. coli çıktıları için ayrı çalışma dizini. Asıl betik depo kökündedir."""
from pathlib import Path
import argparse
import runpy
import sys

if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    secim = argparse.ArgumentParser(add_help=False)
    secim.add_argument("--profil", default="ecoli")
    args, _ = secim.parse_known_args()
    if args.profil != "ecoli":
        runpy.run_path(str(root / "ortak_qc.py"), run_name="__main__")
        sys.exit(0)
    tables = root / "results" / "tables"
    tables.mkdir(parents=True, exist_ok=True)
    for flag, name in [("--cds", "ecoli_CDS.fna"), ("--gff", "genomic.gff"),
                       ("--rapor", "ecoli_qc_sonuclari.csv"), ("--temiz-fasta", "ecoli_CDS_temiz.fna")]:
        if not any(a == flag or a.startswith(flag + "=") for a in sys.argv):
            folder = root if flag in ("--cds", "--gff") else tables
            sys.argv.extend([flag, str(folder / name)])
    runpy.run_path(str(root / "ortak_qc.py"), run_name="__main__")
