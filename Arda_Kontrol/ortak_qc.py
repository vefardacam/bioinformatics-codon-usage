"""Eski komut yolu için uyumluluk. Asıl betik depo kökündedir."""
from pathlib import Path
import runpy
import sys

if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    for flag, name in [("--cds", "ecoli_CDS.fna"), ("--gff", "genomic.gff"),
                       ("--rapor", "ecoli_qc_sonuclari.csv"), ("--temiz-fasta", "ecoli_CDS_temiz.fna")]:
        if not any(a == flag or a.startswith(flag + "=") for a in sys.argv):
            sys.argv.extend([flag, str(here / name)])
    runpy.run_path(str(here.parent / "ortak_qc.py"), run_name="__main__")
