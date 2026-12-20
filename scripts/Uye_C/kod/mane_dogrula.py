from pathlib import Path
import os
os.chdir(Path(__file__).resolve().parents[1])
Path("yerel").mkdir(exist_ok=True)
import csv,gzip
from Bio import SeqIO
with gzip.open('veri/MANE.GRCh38.v1.5.summary.txt.gz','rt') as f:
 m={r['RefSeq_nuc']:(r['Ensembl_Gene'].split('.')[0],r['Ensembl_nuc']) for r in csv.DictReader(f,delimiter='\t') if r['MANE_status']=='MANE Select'}
d={r.description.split()[1]: (r.id,str(r.seq)) for r in SeqIO.parse(gzip.open('veri/human_mane_clean_cds.fa.gz','rt'),'fasta')}
print(len(d),len(m),flush=True)
from collections import Counter
c=Counter()
with gzip.open('yerel/MANE.GRCh38.v1.5.refseq_rna.gbff.gz','rt') as f,open('yerel/ref.csv','w',newline='') as g:
 w=csv.writer(g);w.writerow(['gen','transkript','refseq','kontrol'])
 for r in SeqIO.parse(f,'genbank'):
  if r.id not in m:continue
  gene,t=m[r.id];a=t.split('.')[0]
  if a not in d:continue
  cds=[str(x.extract(r.seq)) for x in r.features if x.type=='CDS']
  result='ayni' if d[a][1] in cds else 'fark'
  if gene!=d[a][0]:result='gen_farki'
  c[result]+=1
  w.writerow([gene,t,r.id,result])
print(c)

if c != Counter(ayni=len(d)): raise ValueError("Bütün kayıtlar eşleşmedi.")
