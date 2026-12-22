"""Sadece paket içindeki dosyaları okur. Ek kütüphane gerekmez."""
from pathlib import Path
from collections import Counter
from itertools import product
from statistics import mean, stdev, median
import gzip, csv, math

base = Path(__file__).resolve().parent
data = base/'veri'
def test(ok, error):
    if not ok:
        raise ValueError(error)

def rows(name):
    path=data/name
    reader=gzip.open if path.suffix=='.gz' else open
    with reader(path,'rt',encoding='utf-8-sig',newline='') as f:
        yield from csv.DictReader(f,delimiter='\t' if '.txt.' in name else ',')

def fasta():
    with gzip.open(data/'human_mane_clean_cds.fa.gz','rt') as f:
        key=None
        for line in f:
            if line.startswith('>'):
                if key: yield (key[0],key[1],''.join(parts))
                key=line[1:].split()
                parts=[]
            else:
                parts.append(line.strip().upper())
        if key: yield (key[0],key[1],''.join(parts))

mane={(r['Ensembl_Gene'].split('.')[0],r['Ensembl_nuc'].split('.')[0])
      for r in rows('MANE.GRCh38.v1.5.summary.txt.gz') if r['MANE_status']=='MANE Select'}
stats={r['Asama']:int(r['Sayi']) for r in rows('human_filtre_akis_tablosu.csv')}
n=stats['Gecerli_Gen_Sayisi']
sel=stats['2_MANE_Select_Secilen']
test(sel-sum(v for k,v in stats.items() if k.startswith('Elendi_'))==n,'Filtre toplamı')
print("MANE Select listesi, seçilen kayıt, temiz kayıt:",len(mane),sel,n)
codons={''.join(x) for x in product('ACGT',repeat=3)}
stop={'TAA','TGA','TAG'}
table=rows('human_kodon_sayimlari.csv.gz')
metrics=list(rows('human_gc_metrikleri.csv'))
byid={r['Gen_ID']:r for r in metrics}
test(len(metrics)==len(byid)==n,'GC tablosundaki kimlikler')
seen=set()
tx=set()
values=[[],[],[],[]]
tot=0
for gene,t,s in fasta():
    test((gene,t) in mane and gene not in seen and t not in tx,gene+' kimlik veya tekrar')
    seen.add(gene)
    tx.add(t)
    test(len(s)>=6 and not len(s)%3 and s.startswith('ATG') and s[-3:] in stop and not set(s)-set('ACGT'),gene+' CDS')
    c=Counter(s[i:i+3] for i in range(0,len(s),3))
    test(sum(c[k] for k in stop)==1,gene+' iç stop')
    found=set()
    for _ in range(64):
        r=next(table,None)
        test(r and r['gen_id']==gene and r['organizma']=='Homo_sapiens',gene+' satır sırası')
        k=r['kodon']
        test(int(r['sayi'])==c[k],gene+' '+k)
        found.add(k)
    test(found==codons,gene+' 64 kodon')
    tot+=sum(c.values())
    body=s[:-3]
    test(byid[gene]['Organizma']=='H. sapiens',gene+' tür')
    for j,key in enumerate(['CDS_GC','GC1','GC2','GC3']):
        part=body if j==0 else body[j-1::3]
        v=100*(part.count('G')+part.count('C'))/len(part)
        test(abs(v-float(byid[gene][key]))<1e-8,gene+' '+key)
        values[j].append(v)
test(len(seen)==n and next(table,None) is None,'FASTA veya sayım satır sayısı')
print('Tekil gen:',len(seen),'Doğrulanan satır:',64*n,'Kodon toplamı:',tot)
with open(base/'sonuclar'/'gc_ozet_istatistikler.csv',encoding='utf-8-sig') as f:
    summary=next(row for row in csv.reader(f) if row and row[0]=='H. sapiens')[1:]
calc=[round(func(v),2) for v in values for func in (mean,stdev,median)]
test(calc==list(map(float,summary)),'GC özetinde fark')
print('CDS GC, GC1, GC2, GC3 ortalamaları (%):',calc[::3])
g=next(rows('human_genom_gc.csv'))
size=sum(int(g[k]) for k in 'ACGT')
pct=100*(int(g['G'])+int(g['C']))/size
test(size==int(g['Toplam_Gecerli_Baz']) and round(pct,4)==float(g['Genom_GC_Yuzde']),'Genom hesabı')
print('Genom GC (%), bildirilen baz sayılarından:',round(pct,4))
print('Paketin iç tutarlılığı doğrulandı. Ham veriler tekrar okunmadı.')
