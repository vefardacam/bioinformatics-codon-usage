"""E. coli için son stop hariç GC yüzdeleri. Her gen eşit ağırlıktadır."""
import csv
from statistics import mean, median, stdev
from Bio import SeqIO


def hesapla(fasta, klasor):
    alanlar = ["CDS_GC", "GC1", "GC2", "GC3"]
    degerler = []
    with (klasor / "ecoli_gc_ortak.csv").open("w", newline="", encoding="utf-8-sig") as f:
        yaz = csv.writer(f, lineterminator="\n")
        yaz.writerow(["Organizma", "Gen_ID", *alanlar])
        for kayit in SeqIO.parse(fasta, "fasta"):
            s = str(kayit.seq).upper()
            if len(s) < 6 or len(s) % 3 or s[-3:] not in {"TAA", "TGA", "TAG"} or set(s)-set("ACGT"):
                raise ValueError("Geçersiz CDS " + kayit.id)
            dna = s[:-3]
            oranlar = [100 * (p.count("C")+p.count("G")) / len(p)
                       for p in (dna, dna[::3], dna[1::3], dna[2::3])]
            degerler.append(oranlar)
            yaz.writerow(["E. coli", kayit.id, *[round(x, 6) for x in oranlar]])
    with (klasor / "ecoli_gc_ozet.csv").open("w", newline="", encoding="utf-8-sig") as f:
        yaz = csv.writer(f, lineterminator="\n")
        yaz.writerow(["olcum", "gen_sayisi", "ortalama", "ortanca", "orneklem_ss"])
        for alan, grup in zip(alanlar, zip(*degerler)):
            yaz.writerow([alan, len(grup), round(mean(grup), 6), round(median(grup), 6),
                          round(stdev(grup), 6) if len(grup) > 1 else ""])
