# Genetik Kodun Lehçeleri
## Bakteri, maya, sıtma paraziti ve insanda kodon kullanım yanlılığı

**Grup 5 · MBG403 Biyoinformatik · 2026–2027 Güz**  
Sivas Cumhuriyet Üniversitesi · Fen Fakültesi · Moleküler Biyoloji ve Genetik

[Veri sözlüğü](VERI_SOZLUGU.md) · [Yapay zekâ günlüğü](YZ_GUNLUGU.md) · [Filtre akış taslağı](results/tables/ortak_filtre_taslak.csv) · [E. coli çalıştırma notları](docs/Arda.md)

**19 Aralık 2026 · Taslak sonuçlar.** E. coli için 4.318 kayıttan 4.291’i kalite kontrolünü geçti. İnsan için MANE Select seçiminin ardından 19.231 gen bildirildi. Beş türün karşılaştırılması için insan analiz dosyalarının depoda doğrulanması ve aşağıdaki sayım farklarının açıklanması gerekiyor.

## Taslak rapor

[PDF’yi oku](docs/rapor/Grup5_Taslak_Rapor.pdf) · [Düzenlenebilir Word dosyası](docs/rapor/Grup5_Taslak_Rapor.docx)

19 Aralık 2026 tarihli taslak, `ae39b0d` sürümündeki sonuçlara dayanır. Ortak tablo kesinleşince Word dosyasındaki sayıları, şekilleri, yorumları ve katkı tablosunu güncelleyin. PDF’yi güncel Word dosyasından yeniden oluşturup iki dosyayı birlikte kaydedin.

## Araştırma sorusu

Aynı amino asidi kodlayan farklı kodonlar beş organizmada ne sıklıkta kullanılıyor? Bu farklılıkların GC içeriğiyle ilişkisini ve ribozomal protein genlerinin genel dağılımdan nasıl ayrıldığını inceliyoruz. Ribozomal protein genlerini yüksek ifadeli genler için bir referans olarak kullanıyoruz. Proje doğrudan gen ifadesi ölçmüyor.

## Görev dağılımı ve veri kaynakları

Her üye kendi organizmasının protein kodlayan dizilerini (CDS), kalite kontrolünü (QC) ve kodon sayımını üstlenir. Son sütun, üyelerin karşılaştırmalı çalışmadaki sorumluluğunu gösterir.

| Üye | Organizma | Kaynak ve sürüm | Sorumluluk |
|---|---|---|---|
| A | *Escherichia coli* K-12 MG1655 | [NCBI GCF_000005845.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000005845.2/) | Ortak QC kuralları ve filtre akışı |
| B | *Saccharomyces cerevisiae* S288C | [NCBI GCF_000146045.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000146045.2/) | Göreli eş anlamlı kodon kullanımı (RSCU) ve ısı haritaları |
| C | *Homo sapiens* | GRCh38 · [Ensembl](https://www.ensembl.org/Homo_sapiens/Info/Index) ve [MANE Select](https://www.ncbi.nlm.nih.gov/refseq/MANE/) v1.5 | Gen başına tek transkript seçimi, genom ve CDS GC, GC1/2/3 |
| D | *Streptomyces coelicolor* A3(2) | [NCBI GCF_000203835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000203835.1/) | Etkin kodon sayısı (ENC), Wright eğrisi ve kodon uyum indeksi (CAI) |
| E | *Plasmodium falciparum* 3D7 | [NCBI GCF_000002765.6](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002765.6/) | Amino asit bileşimi ve GC ilişkisi, özellikle Ala, Gly, Pro ve Arg |

## Filtre akışı

Girdi sayısı ilgili kaynak tabloda izlenen ilk aşamaya aittir. Türler arasında başlangıç aşamaları farklı olabileceği için şu an ortak bir toplam verilmiyor.

| Organizma | Girdi | Elenen | Kalan | Kaynak ve doğrulama durumu |
|---|---:|---:|---:|---|
| E. coli | 4.318 | 27 | 4.291 | [Filtre akışı](results/tables/ecoli_filtre_akisi.csv) kayıt bazında doğrulandı. |
| Maya | 6.008 | 6 | 6.002 | [QC raporu](yeast_qc_report.csv) esas alındı. 6.027 ham kayıttan 19 mitokondri kaydı ayrıldı. Grup özetindeki 6.004 için [inceleme](docs/Arda.md). |
| İnsan | 19.293 | 62 | 19.231 | MANE Select eşleşmesinden sonraki kalite kontrolü. [Seçim ve hesaplama ayrıntıları](#insan-gc) |
| S. coelicolor | 8.188 | 229 | 7.959 | [Üye D filtre tablosundan](streptomyces_filtre_akisi.csv) aktarıldı. |
| P. falciparum | 5.356 | 4 | 5.352 | [Ortak taslaktaki](results/tables/ortak_filtre_taslak.csv) sayılar grup özetinden aktarıldı. Kaynak çıktılarla teyit bekliyor. |

<a id="insan-gc"></a>

## İnsan verileri ve GC sonuçları

[Üye C’nin ayrıntılı yöntem, dosya ve doğrulama notları](https://github.com/vefardacam/bioinformatics-codon-usage/blob/29c8d0ab974aff8dc32e04846b3e47ee01c9d979/README.md) önceki sürümde korunuyor. Aşağıdaki sayılar bu notlardan aktarıldı. `Uye_C/kontrol.py` ve beklenen klasör yapısı ana dalda henüz bulunmadığı için bu bölümdeki sonuçlar depodan bağımsız olarak yeniden üretilmedi.

### Ham veriler

| Kaynak | İndirme bağlantısı | Kullanım |
|---|---|---|
| Ensembl 116 · GRCh38 | [İnsan CDS dizileri](https://ftp.ensembl.org/pub/release-116/fasta/homo_sapiens/cds/Homo_sapiens.GRCh38.cds.all.fa.gz) | Protein kodlayan diziler |
| Ensembl 116 · GRCh38 | [Birincil genom derlemesi](https://ftp.ensembl.org/pub/release-116/fasta/homo_sapiens/dna/Homo_sapiens.GRCh38.dna.primary_assembly.fa.gz) | Genom genelinde GC hesabı |
| NCBI MANE v1.5 | [MANE özet tablosu](https://ftp.ncbi.nlm.nih.gov/refseq/MANE/MANE_human/release_1.5/MANE.GRCh38.v1.5.summary.txt.gz) | Gen başına bir MANE Select transkripti seçimi |

### Seçim ve kalite kontrolü

382.428 ham CDS kaydından 19.293’ü MANE Select temel transkript kimliğiyle eşleşti. Bu eşleşme tek başına transkript sürümünü doğrulamaz. Eşleşmeyen 363.135 kayıt kalite kontrolünde elenen 62 kayıttan ayrı tutuldu. Kalite kontrolünde uzunluk nedeniyle 1, başlangıç kodonu nedeniyle 37 ve iç stop nedeniyle 24 kayıt elendi.

Kalan 19.231 genin her biri için 64 kodon sayıldığında 1.230.784 satır elde edilir. Kodon sayımına son stop dahil edildi. Gen başına GC hesaplarında son stop çıkarıldı ve her gene eşit ağırlık verildi.

| Genom GC | Ortalama CDS GC | Ortalama GC1 | Ortalama GC2 | Ortalama GC3 |
|---:|---:|---:|---:|---:|
| %40,869 | %53,08 | %56,26 | %42,73 | %60,26 |

GC3 ortancası %60,92 ve standart sapması 16,60 yüzde puanıdır. Genler arasındaki bu değişkenlik tek başına izokor etkisini kanıtlamaz.

## E. coli sonuçlarını yeniden üretme

VS Code'da `ecoli_CDS.fna`, `genomic.gff` ve `scripts` klasörünün birlikte göründüğü depo kökünü açın. Python 3, Biopython ve grafik için Matplotlib gerekir. Terminalde komutları sırayla çalıştırın.

```powershell
python -m pip install biopython matplotlib
python scripts/hazirla.py
python scripts/dogrula.py
python scripts/gc3_grafik.py
```

[hazirla.py](scripts/hazirla.py) ara dosyaları geçici bir dizinde üretir. Depo kökündeki eski QC raporunu karşılaştırma için okur. Beş CSV dosyasını [results/tables](results/tables) altında yeniler. Doğrulamadan sonra grafik [results/figures](results/figures) altına kaydedilir. Bu dosyalara elle eklediğiniz notları önce ayrı kaydedin.

| Çıktı | Nasıl okunur? |
|---|---|
| [ecoli_filtre_akisi.csv](results/tables/ecoli_filtre_akisi.csv) | 18 psödogen, 6 başlangıç kodonu ve 3 iç stop uyarısı ilk eleme nedenine göre sayıldı. |
| [ecoli_kodon_ortak.csv](results/tables/ecoli_kodon_ortak.csv) | Her CDS için 64 satır bulunur. Sıfır değerler ve son stop kodonu dahildir. |
| [ortak_filtre_taslak.csv](results/tables/ortak_filtre_taslak.csv) | Diğer türler için mevcut dosyalardaki sayıları aktarır. İnsan satırı MANE seçimi sonrası bildirilen geçici değerleri gösterir. |

Beklenen kontrol çıktısı `Doğrulanan satır: 274624` şeklindedir. Bu sayı 4.291 × 64 satırı ifade eder. Tablodaki `sayi` sütununun toplamı 1.330.151 kodondur.

**Ortak kontrol** — [Kökteki betik](ortak_qc.py) E. coli ve maya için aynı kontrol kurallarını iki ayrı profille uygular. Eski maya betiği karşılaştırma için korunmuştur. [Doğrulama adımları ve maya incelemesi](docs/Arda.md) iki profilin kapsamını açıklar.

**Karşılaştırmaya hazır E. coli verileri** — [Gen bazlı GC](results/tables/ecoli_gc_ortak.csv) · [Özet](results/tables/ecoli_gc_ozet.csv) · [GC3 grafiği](results/figures/ecoli_gc3_ortak.png). Son stop hariç tutuldu ve her gene eşit ağırlık verildi.

## Karşılaştırmalı analizlerin durumu

| Analiz | Depodaki çalışma | Son kontrolde yapılacak iş |
|---|---|---|
| Kodon kullanımı | [E. coli RSCU](ecoli_rscu.csv) ve [maya RSCU](yeast_rscu.csv) | Ortak RSCU dosyasında başlık ve bazı kodonlar eksik. Tam tabloyu kaynak çıktıyla karşılaştırıp ribozomal genler ile tüm genlerin farkını doğrulayın. |
| GC dağılımları | [E. coli gen bazlı GC sonuçları](results/tables/ecoli_gc_ortak.csv) | Son stopun dahil edilmesi ve gen ortalamalarının ağırlıklandırılması için aynı yöntemi kullanın. İnsan için bildirilen sonuçları gen düzeyindeki verilerle doğrulayıp beş türün grafiklerini yenileyin. |
| ENC ve CAI | [Üye D defteri](UyeD_Streptomyces_Analiz.ipynb) ve [gen düzeyindeki sonuçlar](streptomyces_enc_cai_ozet.csv) | Ribozomal gen sayısı bireysel tabloda 63, [grup özetinde](03_organizma_ozet_istatistikler.csv) 64. Kullanılan gen listesini ve ortalamaları karşılaştırın. |
| Amino asit bileşimi | [Amino asit tablosu](04_amino_asit_bilesimi_ve_gc_korelasyon.csv) ve [karşılaştırma grafiği](fig06_plasmodium_uc_gc_profili.png) | Tablo başlığını ve eksik Arjinin satırını orijinal çıktıdan geri yükleyin. |

## Teslim öncesi kontrol

- [ ] İnsan analizi için `Uye_C/` klasöründeki betikleri, tabloları ve grafikleri kontrol et. Doğrulanan sayıları ortak filtre tablosuna aktar.
- [ ] Her tür için indirme tarihini, erişim numarasını ve kullanılan sürümü kaynak kaydından teyit et.
- [ ] Ortak sayım biçimini kontrol et. Alanlar `gen_id`, `organizma`, `kodon` ve `sayi` olmalı. Geniş biçimdeki maya tablosunu birleştirmeden önce dönüştür.
- [ ] Eksik CSV ve JSON dosyalarını tam sürümleriyle değiştir. Nihai tablo, şekil ve rapor sayılarını karşılaştır.
- [ ] Windows'ta çakışan `Plasmodium` ve `plasmodium` dosyalarına, içerikleri korunarak farklı adlar ver.
- [ ] Ekip üyelerinin katkılarını, akran kod incelemelerini, toplantı notlarını ve yapay zekâ kullanım kayıtlarını tamamla.
- [ ] 24 Aralık 2026 saat 23.59'a kadar 8–12 sayfalık PDF raporu, GitHub deposunu ve sunumu teslim et. Her üye akran değerlendirmesini ayrı ve gizli gönderir.
- [ ] 25 Aralık 2026 için 10 dakikalık sunumu ve 5 dakikalık soru-cevabı prova et.
