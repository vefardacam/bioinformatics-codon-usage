"""Ortak filtre tablosu. scripts/hazirla.py içinden çağrılır."""
import csv
import gzip
import subprocess
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NEDEN = ("psodogen", "belirsiz_baz", "uzunluk", "baslangic", "stop", "ic_stop")


def oku(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def dagilim(rapor):
    # Aynı kayıt birden çok kontrolü geçemiyorsa ilk nedeni say.
    say = Counter()
    for r in rapor:
        neden = r["nedenler"].split(";")[0]
        if neden and neden not in NEDEN:
            raise ValueError(f"Bilinmeyen uyarı {neden}")
        if r["durum"] != ("UYARI" if neden else "GECTI"):
            raise ValueError(f"Tutarsız QC kaydı {r['gen_id']}")
        say[neden] += 1
    return [say[k] for k in NEDEN]


def dene(d, profil, cds, gff=None):
    rapor = d / f"{profil}.csv"
    cmd = [sys.executable, str(ROOT / "ortak_qc.py"), "--profil", profil,
           "--cds", str(cds), "--rapor", str(rapor),
           "--temiz-fasta", str(d / f"{profil}.fna")]
    if gff:
        cmd.extend(["--gff", str(gff)])
    subprocess.run(cmd, check=True)
    return oku(rapor)


def olustur(d):
    tablo = [["organizma", "ham", "on_ayrim", "qc_girdi", *NEDEN,
              "qc_elenen", "kalan", "kaynak", "kapsam"]]

    def ekle(ad, ham, on, nedenler, kalan, kaynak, kapsam):
        if (len(nedenler) != 6 or min(ham, on, *nedenler) < 0 or kalan <= 0
                or ham - on - sum(nedenler) != kalan):
            raise ValueError(f"{ad} filtre toplamları tutarsız")
        tablo.append([ad, ham, on, ham-on, *nedenler, sum(nedenler), kalan, kaynak, kapsam])

    e = oku(d / "ecoli_qc_sonuclari.csv")
    ekle("E. coli", len(e), 0, dagilim(e), sum(r["durum"] == "GECTI" for r in e),
         "ecoli_CDS.fna + genomic.gff", "Ham CDS ve GFF ile tekrarlandı")

    cds, = ROOT.glob("GCF_000146045.2_R64_cds*.fna.gz")
    gff, = ROOT.glob("GCF_000146045.2_R64_genomic*.gff.gz")
    with gzip.open(cds, "rt") as f:
        ham = sum(s.startswith(">") for s in f)
    y = dene(d, "maya", cds, gff)
    if y != oku(ROOT / "yeast_qc_report.csv"):
        raise ValueError("Maya QC raporu değişti")
    ekle("S. cerevisiae", ham, ham-len(y), dagilim(y),
         sum(r["durum"] == "GECTI" for r in y), "yeast_qc_report.csv",
         "Ham CDS ve GFF ile tekrarlandı. Ön ayrım mitokondri")

    def temiz(profil, path):
        rows = dene(d, profil, ROOT / path)
        if any(r["durum"] != "GECTI" for r in rows):
            raise ValueError(f"{profil} temiz CDS dosyasında QC uyarısı var")
        return len(rows)

    # Üç türde ham eleme sayılarını temiz FASTA'dan çıkarmıyoruz.
    not_ = "Eleme sayıları üye kaydından. Sadece temiz CDS tekrar kontrol edildi"
    kaynak = "scripts/Uye_C/sonuclar/insan_filtre_akisi.csv"
    h = {r["asama"]: r for r in oku(ROOT / kaynak)}
    n = temiz("insan", "scripts/Uye_C/veri/human_mane_clean_cds.fa.gz")
    if n != int(h["Ic stop"]["kalan"]):
        raise ValueError("İnsan temiz kayıt sayısı farklı")
    ekle("H. sapiens", int(h["Ham Ensembl CDS"]["kalan"]),
         int(h["MANE Select temel kimlik filtresi"]["cikarilan"]),
         [int(h[k]["cikarilan"]) for k in ("Psodogen etiketi", "Belirsiz baz",
          "Uzunluk", "Baslangic", "Son stop", "Ic stop")], n, kaynak,
         not_ + ". Ön ayrım MANE Select eşleşmesi dışında kalanlar")

    kaynak = "streptomyces_filtre_akisi.csv"
    t = oku(ROOT / kaynak)
    if len(t) != 7 or any(not r["Asama"].startswith(f"{i}.") for i,r in enumerate(t)):
        raise ValueError("Streptomyces aşamalarını kontrol edin")
    n = temiz("streptomyces", "streptomyces_CDS_temiz.fna")
    if n != int(t[-1]["Kalan_Dizi"]):
        raise ValueError("Streptomyces temiz kayıt sayısı farklı")
    ekle("S. coelicolor", int(t[0]["Kalan_Dizi"]), 0,
         [int(t[i]["Elenen_Dizi"]) for i in (1,5,2,3,4,6)], n, kaynak, not_)

    kaynak = "nur_simsek_kalite_kontrol_raporu 5.md"
    p = {}
    for line in (ROOT / kaynak).read_text(encoding="utf-8-sig").splitlines():
        fields = [v.strip(" *") for v in line.split("|")]
        if len(fields) == 5 and fields[2].replace(",", "").isdigit():
            p[fields[1]] = int(fields[2].replace(",", ""))

    def miktar(ad):
        value, = [v for k,v in p.items() if k.startswith(ad)]
        return value

    n = temiz("plasmodium", "plasmodium_temiz_cds.fna55.gz")
    if n != miktar("Temiz analiz"):
        raise ValueError("Plasmodium temiz kayıt sayısı farklı")
    ekle("P. falciparum", miktar("Başlangıç ham"), 0,
         [miktar(k) for k in ("Psödogen", "Belirsiz baz", "Uzunluk /",
          "Geçersiz başlangıç", "Geçersiz sonlandırma", "İç stop")], n, kaynak, not_)

    with (d / "ortak_filtre_akisi.csv").open("w", encoding="utf-8-sig", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(tablo)
