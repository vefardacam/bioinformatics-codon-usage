"""Depo kökünde python scripts/hazirla.py ile çalıştırın."""
from pathlib import Path
from itertools import product
from collections import Counter
import csv, sys, subprocess, tempfile, shutil
from Bio import SeqIO

here = Path(__file__).resolve().parent
root = here.parent
tables = root / "results" / "tables"
def oku(p):
    with p.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))
def kontrol(ok, mesaj):
    if not ok:
        raise ValueError(mesaj)

def hazirla(d):
    for name in ("ecoli_CDS.fna","genomic.gff"):
        kontrol((root/name).is_file(), f"{root/name} yok. Girdi dosyalarını depo kökünde kontrol edin.")
    for name in ("ortak_qc.py","ecoli_filtre_akisi.py","ecoli_kodon_sayimi.py"):
        script = (root if name == "ortak_qc.py" else here) / name
        args=["--cds",str(root/"ecoli_CDS.fna"),"--gff",str(root/"genomic.gff"),
              "--rapor",str(d/"ecoli_qc_sonuclari.csv"),"--temiz-fasta",str(d/"ecoli_CDS_temiz.fna")] if name=="ortak_qc.py" else ["--calisma", str(d)]
        subprocess.run([sys.executable,str(script),*args],check=True)
    qc=oku(d/"ecoli_qc_sonuclari.csv")
    flow=oku(d/"ecoli_filtre_akisi.csv")
    clean={r["gen_id"] for r in qc if r["durum"]=="GECTI"}
    kontrol(len(clean)==int(flow[-1]["kalan"])==sum(r["durum"]=="GECTI" for r in qc),"QC ve filtre tablosu uyuşmuyor")
    ref=root/"ecoli_qc_sonuclari.csv"
    if ref.exists():
        def status(rows):
            return Counter((r["gen_id"],r["durum"],r["nedenler"]) for r in rows)
        kontrol(status(qc)==status(oku(ref)), "QC raporu referanstan farklı, çıktılar değiştirilmedi")
    all64={"".join(x) for x in product("ACGT",repeat=3)}
    seen=set()
    count=0
    fields=["gen_id","organizma","kodon","sayi"]
    with (d/"ecoli_kodon_sayimlari.csv").open(encoding="utf-8-sig",newline="") as f, (d/"ecoli_kodon_ortak.csv").open("w",encoding="utf-8-sig",newline="") as g:
        reader=csv.DictReader(f)
        w=csv.writer(g, lineterminator="\n")
        w.writerow(fields)
        for record in SeqIO.parse(d/"ecoli_CDS_temiz.fna","fasta"):
            kontrol(record.id in clean and record.id not in seen,"Kimlik hatası: "+record.id)
            seen.add(record.id)
            s=str(record.seq).upper()
            c=Counter(s[i:i+3] for i in range(0,len(s),3))
            found=set()
            for _ in range(64):
                r=next(reader,None)
                kontrol(r and r["gen_id"]==record.id,"Eksik veya sırasız satır")
                k=r["kodon"]
                kontrol(int(r["sayi"])==c[k],"Hatalı sayım: "+record.id)
                found.add(k)
                w.writerow([r[x] for x in fields])
                count+=1
            kontrol(found==all64,"Tekrar veya eksik kodon")
        kontrol(next(reader,None) is None and seen==clean and len(clean)>0,"Tablo ile FASTA uyuşmuyor")
    print("Doğrulanan satır:",count)
    from ortak_akis import olustur
    olustur(d)
    from tablo_kontrol import denetle
    denetle(d/"ecoli_kodon_ortak.csv", len(clean))
    from gc_ortak import hesapla
    hesapla(d/"ecoli_CDS_temiz.fna", d)
    tables.mkdir(parents=True, exist_ok=True)
    for name in ("ecoli_gc_ortak.csv","ecoli_gc_ozet.csv","ecoli_kodon_ortak.csv","ortak_filtre_akisi.csv","ecoli_filtre_akisi.csv"):
        shutil.copyfile(d/name,tables/name)
    print("Tamamlandı. Çıktılar:",tables)
with tempfile.TemporaryDirectory() as temp:
    hazirla(Path(temp))
