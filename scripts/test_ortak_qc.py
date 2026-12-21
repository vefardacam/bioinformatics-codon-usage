"""Depo kökünden python scripts/test_ortak_qc.py ile çalıştırın."""
import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class OrtakQC(unittest.TestCase):
    def test_profiller(self):
        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            fasta, gff = d / "ornek.fa", d / "ornek.gff"
            fasta.write_text(
                ">normal\nATGAAATAA\n>alternatif\nGTGAAATAA\n"
                ">hata [pseudo=true]\nATGTAGTAA\n>kisa\nATGA\n"
                ">belirsiz\nATGNNNTAA\n>son\nATGAAAAGA\n"
                ">lcl|NC_001224.1_cds_test\nATGAAATAA\n", encoding="ascii")
            gff.write_text("##gff-version 3\n", encoding="ascii")
            rapor, temiz = d / "qc.csv", d / "temiz.fa"
            for profil in ("ecoli", "maya", "insan", "streptomyces", "plasmodium"):
                with self.subTest(profil=profil):
                    cmd = [sys.executable, str(ROOT / "ortak_qc.py"), "--profil", profil,
                           "--cds", str(fasta), "--rapor", str(rapor),
                           "--temiz-fasta", str(temiz)]
                    if profil in ("ecoli", "maya"):
                        cmd.extend(["--gff", str(gff)])
                    subprocess.run(cmd, check=True, stdout=subprocess.PIPE)
                    with rapor.open(encoding="utf-8-sig") as f:
                        r = {x["gen_id"]: x["nedenler"] for x in csv.DictReader(f)}
                    self.assertEqual(r["normal"], "")
                    self.assertEqual(r["alternatif"], "baslangic" if profil in ("insan", "maya") else "")
                    self.assertEqual(r["hata"], "psodogen;ic_stop")
                    self.assertIn("uzunluk", r["kisa"])
                    self.assertEqual(r["belirsiz"], "belirsiz_baz")
                    self.assertEqual(r["son"], "stop")
                    self.assertEqual("lcl|NC_001224.1_cds_test" in r, profil != "maya")

    def test_eksik_yollar(self):
        for script in ("ortak_qc.py", "scripts/ortak_qc.py"):
            run = subprocess.run([sys.executable, str(ROOT / script), "--profil", "insan"],
                                 capture_output=True, text=True)
            self.assertEqual(run.returncode, 2)
            self.assertIn("--cds", run.stderr)


if __name__ == "__main__":
    unittest.main()
