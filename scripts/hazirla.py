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
def yaz(p, rows):
    with p.open("w", encoding="utf-8-sig", newline="") as f:
        w=csv.writer(f, lineterminator="\n")
        w.writerows(rows)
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
    rows=[["organizma","girdi","elenen","kalan","kaynak","durum"]]
    def ekle(ad,n,k,src,note):
        rows.append([ad,n,n-k if n!="" else "",k,src,note])
    ekle("E. coli",len(qc),len(clean),"ecoli_filtre_akisi.csv","E. coli tekrar çalıştırıldı")
    p=root/"yeast_qc_report.csv"
    if p.exists():
        y=oku(p)
        ekle("S. cerevisiae",len(y),sum(r["durum"]=="GECTI" for r in y),p.name,"Mitokondri ayrıldıktan sonra. Grup özetiyle farkı teyit edin")
    else: ekle("S. cerevisiae","","","","QC raporu bekleniyor")
    # Yalnızca bildirilen değerler. Kaynak sürümü değişmeden izlenebilir.
    ekle("H. sapiens",19293,19231,"README.md (4116b56b)",
         "MANE seçimi sonrası bildirildi. Üye C dosyalarıyla doğrulama bekleniyor")
    p=root/"streptomyces_filtre_akisi.csv"
    if p.exists():
        t=oku(p)
        ekle("S. coelicolor",int(t[0]["Kalan_Dizi"]),int(t[-1]["Kalan_Dizi"]),p.name,"Üye tablosundan aktarıldı")
    else: ekle("S. coelicolor","","","","Filtre tablosu bekleniyor")
    p=next(iter(sorted(root.glob("01_filtre_akis_tablosu.csv*"))),None)
    row=next((r for r in oku(p) if r.get("organism_key")=="plasmodium"),None) if p else None
    if row: ekle("P. falciparum",int(row["ham_kayit"]),int(row["temiz_kayit"]),p.name,"Grup özetinden aktarıldı, teyit bekleniyor")
    else: ekle("P. falciparum","","","","Özet bekleniyor")
    yaz(d/"ortak_filtre_taslak.csv",rows)
    from tablo_kontrol import denetle
    denetle(d/"ecoli_kodon_ortak.csv", len(clean))
    from gc_ortak import hesapla
    hesapla(d/"ecoli_CDS_temiz.fna", d)
    tables.mkdir(parents=True, exist_ok=True)
    for name in ("ecoli_gc_ortak.csv","ecoli_gc_ozet.csv","ecoli_kodon_ortak.csv","ortak_filtre_taslak.csv","ecoli_filtre_akisi.csv"):
        shutil.copyfile(d/name,tables/name)
    print("Tamamlandı. Çıktılar:",tables)
with tempfile.TemporaryDirectory() as temp:
    hazirla(Path(temp))
