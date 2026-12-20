"""İnsan grafikleri. Diğer türlerin doğrulanmış gen bazlı GC tabloları isteğe bağlıdır."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
import numpy as np
root=Path(__file__).resolve().parents[1]
out=root/'sonuclar'
out.mkdir(exist_ok=True)
df=pd.read_csv(root/'veri/human_gc_metrikleri.csv')
cols=['CDS_GC','GC1','GC2','GC3']
tables=[df]+[pd.read_csv(p) for p in sorted((root/'ek_gc').glob('*.csv'))]
all_gc=pd.concat(tables,ignore_index=True)
if all_gc[['Organizma','Gen_ID']+cols].isna().any().any() or all_gc.duplicated(['Organizma','Gen_ID']).any():
    raise ValueError("Eksik bilgi veya yinelenen kayıt")
if not all_gc[cols].apply(lambda c:c.between(0,100)).all().all():
    raise ValueError("GC değerleri 0–100 aralığında olmalı.")
groups=list(all_gc.groupby('Organizma',sort=False))
if any(len(t)<2 for _,t in groups): raise ValueError("Her tür için en az iki kayıt gerekli.")
suffix='insan' if len(groups)==1 else 'karsilastirma'
labels=[k for k,t in groups]
if len(groups)>1 and set(labels)!={'H. sapiens','P. falciparum','E. coli','S. cerevisiae','S. coelicolor'}:
    suffix='kismi'
title='İnsan · MANE Select' if len(groups)==1 else f'{len(groups)} organizma'
plt.rcParams.update({'font.size':11,'axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.edgecolor':'#c7d3db','text.color':'#173148','axes.labelcolor':'#173148'})
def canvas(heading,note):
    fig,ax=plt.subplots(figsize=(10,5.6))
    fig.subplots_adjust(left=.105,right=.96,bottom=.16,top=.79)
    fig.text(.06,.90,heading,fontsize=18,weight='bold')
    fig.text(.06,.835,note,fontsize=11,color='#50667a')
    ax.grid(axis='y',color='#e1e9ed')
    ax.set_axisbelow(True)
    return fig,ax
def save(f,name):
    f.savefig(out/name,dpi=200,facecolor='white')
    plt.close(f)
def fmt(x):return f'{x:.2f}'.replace('.',',')
x=np.arange(len(labels))
f,a=canvas('GC3 dağılımı  ·  '+title,'Genişlik gen yoğunluğunu, koyu çizgi ortancayı gösterir. Son stop hariçtir.')
v=a.violinplot([t.GC3 for _,t in groups],positions=x,widths=.65,showmedians=True,showextrema=False)
for b in v['bodies']:b.set_facecolor('#118b89');b.set_alpha(.72)
v['cmedians'].set_color('#132e4e')
a.set(xticks=x,xticklabels=[k+'\n'+f'n = {len(t):,}'.replace(',','.') for k,t in groups],ylabel='GC3 (%)',ylim=(0,103),xlim=(-.6,len(x)-.4))
save(f,'01_gc3_'+suffix+'.png')
f,a=canvas('Kodon konumuna göre GC  ·  '+title,'Her genin ağırlığı eşittir. Hata çubukları ±1 standart sapmayı gösterir.')
for i,(col,color) in enumerate(zip(cols[1:],['#244767','#14867f','#da8744'])):
    ys=[t[col].mean() for _,t in groups]
    bars=a.bar(x+.24*(i-1),ys,.22,yerr=[t[col].std() for _,t in groups],capsize=4,color=color,ecolor='#23364a',label=col)
    if len(groups)==1:
        for bar,y in zip(bars,ys):a.text(bar.get_x()+bar.get_width()/2,6,fmt(y),ha='center',color='white',weight='bold')
a.set(xticks=x,xticklabels=labels,ylabel='Ortalama GC (%)',ylim=(0,110))
a.legend(loc='upper left',ncol=3,frameon=False)
save(f,'02_konum_'+suffix+'.png')
f,a=canvas('İnsan genlerinde GC3 dağılımı',f'GRCh38 · MANE Select  |  {len(df):,} gen  |  Ortalama %{fmt(df.GC3.mean())}  ·  Ortanca %{fmt(df.GC3.median())}'.replace('19,231','19.231'))
a.hist(df.GC3,bins=np.arange(0,102,2),color='#13827d',edgecolor='white')
a.axvline(df.GC3.mean(),color='#c45522',ls='--',lw=2,label='Ortalama')
a.legend(frameon=False,loc='upper left')
a.set(xlabel='GC3 (%)',ylabel='Gen sayısı',xlim=(0,100))
save(f,'03_insan_histogram.png')
print("Grafikler:",out,labels)
