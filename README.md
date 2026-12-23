# Genetik Kodun Lehçeleri
## Bakteri, maya, sıtma paraziti ve insanda kodon kullanım yanlılığı

**Grup 5 · MBG403 Biyoinformatik · 2026–2027 Güz**  
Sivas Cumhuriyet Üniversitesi · Fen Fakültesi · Moleküler Biyoloji ve Genetik

[Veri sözlüğü](VERI_SOZLUGU.md) · [Yapay zekâ günlüğü](YZ_GUNLUGU.md) · [Toplantı notları](toplantilar/TOPLANTI_NOTLARI.md) · [Ortak filtre akışı](results/tables/ortak_filtre_akisi.csv) · [Üye A notları](docs/Arda.md) · [Üye B RSCU notları](docs/UyeB_Maya_RSCU.md)

**21 Aralık 2026 · Ortak kalite kontrolü.** Beş türde 42.835 temiz CDS var. E. coli ve mayada ham verilerden QC tekrarlandı. Diğer üç türde üye raporlarındaki eleme sayıları kullanıldı ve temiz diziler ortak betikten geçirildi. [Ayrıntılı yöntem](docs/Arda.md)

## Taslak rapor

[PDF’yi oku](docs/rapor/Grup5_Taslak_Rapor.pdf) · [Düzenlenebilir Word dosyası](docs/rapor/Grup5_Taslak_Rapor.docx)

19 Aralık 2026 tarihli taslak, `ae39b0d` sürümündeki sonuçlara dayanır. Ortak tablo kesinleşince Word dosyasındaki sayıları, şekilleri, yorumları ve katkı tablosunu güncelleyin. PDF’yi güncel Word dosyasından yeniden oluşturup iki dosyayı birlikte kaydedin.

## Araştırma sorusu

Aynı amino asidi kodlayan farklı kodonlar beş organizmada ne sıklıkta kullanılıyor? Bu farklılıkların GC içeriğiyle ilişkisini ve ribozomal protein genlerinin genel dağılımdan nasıl ayrıldığını inceliyoruz. Ribozomal protein genlerini yüksek ifadeli genler için bir referans olarak kullanıyoruz. Proje doğrudan gen ifadesi ölçmüyor.

## Görev dağılımı ve veri kaynakları

Her üye kendi organizmasının protein kodlayan dizilerini (CDS), kalite kontrolünü (QC) ve kodon sayımını üstlenir. Son sütun, üyelerin karşılaştırmalı çalışmadaki sorumluluğunu gösterir.

| Üye | Organizma | Kaynak ve sürüm | Sorumluluk |
|---|---|---|---|
| A | *Escherichia coli* K-12 MG1655 | [NCBI GCF_000005845.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000005845.2/) · CDS indirme tarihi 14 Kasım 2026 | Ortak QC kuralları ve filtre akışı |
| B | *Saccharomyces cerevisiae* S288C | [NCBI GCF_000146045.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000146045.2/) | Göreli eş anlamlı kodon kullanımı (RSCU) ve ısı haritaları |
| C | *Homo sapiens* | GRCh38 · [Ensembl](https://www.ensembl.org/Homo_sapiens/Info/Index) ve [MANE Select](https://www.ncbi.nlm.nih.gov/refseq/MANE/) v1.5 | Gen başına tek transkript seçimi, genom ve CDS GC, GC1/2/3 |
| D | *Streptomyces coelicolor* A3(2) | [NCBI GCF_000203835.1](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000203835.1/) | Etkin kodon sayısı (ENC), Wright eğrisi ve kodon uyum indeksi (CAI) |
| E | *Plasmodium falciparum* 3D7 | [NCBI GCF_000002765.6](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000002765.6/) | Amino asit bileşimi ve GC ilişkisi, özellikle Ala, Gly, Pro ve Arg |

## Filtre akışı

Tabloda girdi, ön ayrımdan sonra QC’ye giren kayıt sayısıdır. Ham sayılar, ön ayrım ve eleme nedenleri [ortak filtre akışında](results/tables/ortak_filtre_akisi.csv) bulunur.

| Organizma | Girdi | Elenen | Kalan | Kaynak ve doğrulama durumu |
|---|---:|---:|---:|---|
| E. coli | 4.318 | 27 | 4.291 | [Filtre akışı](results/tables/ecoli_filtre_akisi.csv) kayıt bazında doğrulandı. |
| Maya | 6.008 | 6 | 6.002 | [QC raporu](yeast_qc_report.csv) esas alındı. 6.027 ham kayıttan 19 mitokondri kaydı ayrıldı. Grup özetindeki 6.004 için [inceleme](docs/Arda.md). |
| İnsan | 19.293 | 62 | 19.231 | MANE Select eşleşmesinden sonraki kalite kontrolü. [Seçim ve hesaplama ayrıntıları](#insan-gc) |
| S. coelicolor | 8.188 | 229 | 7.959 | [Üye D filtre tablosundan](streptomyces_filtre_akisi.csv) aktarıldı. |
| P. falciparum | 5.356 | 4 | 5.352 | [Üye E raporunda](nur_simsek_kalite_kontrol_raporu%205.md) dört iç stop kaydı bildirildi. Temiz CDS sayısı doğrulandı. |

<a id="insan-gc"></a>

## İnsan verileri ve GC sonuçları

[Üye C dosyaları](scripts/Uye_C/) insan verilerinin seçim ve analiz adımlarını içerir. Temiz CDS sayısı [filtre kaydıyla](scripts/Uye_C/sonuclar/insan_filtre_akisi.csv) eşleşti. Ham Ensembl CDS verisinden MANE seçimi bu kontrolde tekrarlanmadı.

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

## E. coli sonuçlarını ve ortak filtre tablosunu yeniden üretme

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
| [ortak_filtre_akisi.csv](results/tables/ortak_filtre_akisi.csv) | Beş türde ön ayrım, QC nedenleri, kalan CDS sayısı ve doğrulama kapsamı. |

Beklenen kontrol çıktısı `Doğrulanan satır: 274624` şeklindedir. Bu sayı 4.291 × 64 satırı ifade eder. Tablodaki `sayi` sütununun toplamı 1.330.151 kodondur.

**Ortak kontrol** · [Tek betik](ortak_qc.py) beş tür profili kullanır. [Çalıştırma ve test adımları](docs/Arda.md) her profilin kapsamını gösterir.

**Karşılaştırmaya hazır E. coli verileri** — [Gen bazlı GC](results/tables/ecoli_gc_ortak.csv) · [Özet](results/tables/ecoli_gc_ozet.csv) · [GC3 grafiği](results/figures/ecoli_gc3_ortak.png). Son stop hariç tutuldu ve her gene eşit ağırlık verildi.

## Karşılaştırmalı analizlerin durumu

| Analiz | Depodaki çalışma | Son kontrolde yapılacak iş |
|---|---|---|
| Kodon kullanımı | [Beş türün RSCU tablosu](02_organizma_kodon_rscu.csv) · [Üye B notları](docs/UyeB_Maya_RSCU.md) | 61 anlamlı kodon ve başlık doğrulandı; 6.002 çekirdek maya CDS'si esas alındı. |
| GC dağılımları | [Beş türün GC sonuçları](scripts/Uye_C/sonuclar/) | Genom GC kaynaklarını ve betiklerin girdi yollarını kontrol edin. |
| ENC ve CAI | [Gen düzeyindeki sonuçlar](results/tables/bes_organizma_enc_cai_ozet.csv) | Başlangıç kodonu ve ribozomal gen seçimini karşılaştırın. |
| Amino asit bileşimi | [20 amino asit tablosu](04_amino_asit_bilesimi_ve_gc_korelasyon.csv) · [Özet tablo](03_organizma_ozet_istatistikler.csv) · [Analiz defteri](nur_simsek_plasmodium_ve_amino_asit_analizi.ipynb) | 20 AA (R dahil), geçerli JSON ve nihai beş tür sayılarıyla eşitlendi. |

## Teslim öncesi kontrol

- [ ] Üye C betiklerinin girdi yollarını ve MANE seçim kaydını kontrol et.
- [ ] Her tür için indirme tarihini, erişim numarasını ve kullanılan sürümü kaynak kaydından teyit et.
- [ ] Nihai sayım dosyalarında ortak şemayı koru (`gen_id,organizma,kodon,sayi`).
- [x] Eksik CSV ve JSON dosyalarını tam sürümleriyle değiştir (`02_organizma_kodon_rscu.csv`, `03_organizma_ozet_istatistikler.csv`, `04_amino_asit_bilesimi_ve_gc_korelasyon.csv`, `05_key_findings_summary.json` onarıldı ve eşitlendi).
- [x] Windows'ta çakışan `Plasmodium` ve `plasmodium` dosyalarına, içerikleri korunarak farklı adlar ver (PR #11 ile `docs/taslak_plasmodium_not1.md` ve `docs/taslak_plasmodium_not2.md` olarak ayrıştırıldı).
- [ ] Ekip üyelerinin katkılarını, akran kod incelemelerini, toplantı notlarını ve yapay zekâ kullanım kayıtlarını tamamla.
- [ ] 24 Aralık 2026 saat 23.59'a kadar 8–12 sayfalık PDF raporu, GitHub deposunu ve sunumu teslim et. Her üye akran değerlendirmesini ayrı ve gizli gönderir.
- [ ] 25 Aralık 2026 için 10 dakikalık sunumu ve 5 dakikalık soru-cevabı prova et.
