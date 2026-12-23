# Üye C • İnsan CDS ve GC analizleri

## 1. Doğrulama

1. Depoyu indirin (GitHub'da Code → Download ZIP) ve depo kökünü VS Code'da açın. Depo kökü, içinde `scripts` klasörü görünen klasördür.
2. Terminalde (Windows'ta `cmd` veya PowerShell) depo kökünde aşağıdaki komutu çalıştırın.

```powershell
python scripts\Uye_C\kontrol.py
```

Python 3 yeterlidir, ek paket gerekmez. Bir hata çıkarsa son satırı okuyun. Başarılı çalıştırmada 19.231 tekil gen, 1.230.784 sayım satırı ve 11.190.111 kodon beklenir. Arşivdeki .gz dosyalarını açmadan bırakın.

`kontrol.py` yalnız paket içindeki dosyaları okur. GC özetini `sonuclar/gc_ozet_istatistikler.csv` içindeki `H. sapiens` satırından alır.

**Beş organizma için GC tabloları ve grafikler** (E. coli, S. cerevisiae, H. sapiens, S. coelicolor, P. falciparum): önce `python -m pip install biopython pandas matplotlib seaborn numpy scipy` komutuyla paketleri kurun, sonra depo kökünde çalıştırın.

```powershell
python scripts\Uye_C\kod\gc_analizleri.py
```

Betik, depo kökündeki temiz CDS dosyalarını ve `scripts/Uye_C/veri/human_mane_clean_cds.fa.gz` dosyasını okur. Çıktılar `scripts/Uye_C/sonuclar/` klasörüne yazılır. Beklenen gen sayıları: E. coli 4.291, S. cerevisiae 6.002, H. sapiens 19.231, S. coelicolor 7.959, P. falciparum 5.352. Eksik bir girdi dosyası varsa betik hata verip durur.

`kontrol.py` ve `gc_analizleri.py` 22 Aralık 2026'da Windows'ta (Python 3.15.2) çalıştırıldı. İkisi de hatasız tamamlandı ve yukarıdaki sayıları verdi.

## 2. Dosyalar ve hesaplama

| Yol | Kullanım |
|---|---|
| veri/human_mane_clean_cds.fa.gz | Temiz FASTA, her başlıkta ENSG ve ENST temel kimliği |
| veri/human_kodon_sayimlari.csv.gz | gen_id, organizma, kodon, sayi. Sıfırlar ve son stop dahil. pandas.read_csv sıkıştırmayı tanır. |
| veri/human_gc_metrikleri.csv | Kaynaktaki tum_organizmalar_gc_metrikleri.csv yalnız insan içerdiği için adı değiştirildi. Gen başına CDS_GC, GC1, GC2 ve GC3 yüzdeleri. |
| veri/human_genom_gc.csv | A, T, G, C ve N sayıları. GC yüzdesinin paydası yalnız A+C+G+T. |
| veri/human_filtre_akis_tablosu.csv | Özgün filtre sayıları |
| sonuclar/insan_filtre_akisi.csv | Ham girdiden başlayarak ilk elenme nedenlerine göre aşamalı tablo |
| sonuclar/mane_karsilastirma.csv.gz | Sürümlü MANE transkriptleri, karşılık gelen RefSeq kimlikleri ve dizi karşılaştırması |
| sonuclar/gc_ozet_istatistikler.csv | Beş organizma için CDS GC, GC1, GC2 ve GC3 ortalama, örneklem standart sapması ve ortanca (gc_analizleri.py üretir) |
| sonuclar/tum_organizmalar_gc_metrikleri.csv | Beş organizmanın gen başına CDS_GC, GC1, GC2 ve GC3 yüzdeleri |
| sonuclar/grafik1_gc3_dagilim_violin.png | Beş organizmada GC3 dağılımı |
| sonuclar/grafik2_gc1_gc2_gc3_karsilastirma.png | Kodon konumuna göre ortalama GC. Hata çubukları ±1 standart sapmadır. |
| sonuclar/grafik3_insan_gc3_histogram.png | İnsan genlerinde GC3 dağılımı |
| kod/gc_analizleri.py | Beş organizma için GC tablolarını ve üç grafiği üretir |
| kontrol.py | Paketin iç tutarlılığını doğrular |

## 3. Bulgular ve sınırlar

[Ensembl GRCh38](https://www.ensembl.org/Homo_sapiens/Info/Index) için bildirilen 382.428 ham kaydın 19.293'ü MANE Select temel kimlik filtresini geçti. Bu aşamada 363.135 kayıt ayrıldı. Uzunluk (1), başlangıç (37) ve iç stop (24) nedeniyle 62 kayıt daha elendi. Geriye 19.231 tekil gen kaldı. Seçimden önceki ve sonraki elenmeler farklı aşamalardır.

[NCBI MANE](https://www.ncbi.nlm.nih.gov/refseq/MANE/) v1.5 özet listesinde 19.363 farklı Select eşleşmesi var. Kaynak kod ENST sürüm ekini kaldırdığı için 19.293 sayısı sürüm doğrulaması anlamına gelmez. Ayrı kontrolde 19.231 temiz kaydın tamamı, aynı MANE sürümündeki karşılık gelen RefSeq CDS dizisiyle birebir eşleşti. Dosyada olmayan ham satırların hangi nedenle eksik olduğu çıkarılamaz. Yeni kod temel kimlikle seçim yapar, sürüm farkını ayrıca raporlar ve tekrarlanan gen veya gen-transkript uyuşmazlığı saptarsa durur. Psödogen taraması başlıktaki açık etiketlerle sınırlıdır.

Gen başına eşit ağırlıklı ortalamalar CDS GC %53,08, GC1 %56,26, GC2 %42,73 ve GC3 %60,26. Son stop bu hesaplardan çıkarıldı. GC3 standart sapması 16,60 yüzde puanı, ortancası %60,92. GC3 dağılımı tek başına izokor etkisini kanıtlamaz. Genom GC değeri bildirilen baz sayılarından %40,8690 olarak hesaplandı. Ham genom ve ham CDS bu pakette bulunmadığı için ilk seçim ve genom sayımı baştan doğrulanmadı. Ensembl sürüm numarası, gerçek indirme bağlantıları ve tarihleri kaynak kayıtlarından tamamlanmalıdır.

## 4. İsteğe bağlı yeniden hesaplama

Komutları depo kökünde çalıştırın. İlk iki analiz için büyük ham dosyalara gerek yoktur.

```powershell
python -m pip install biopython pandas matplotlib seaborn numpy scipy
python scripts\Uye_C\kod\insan_gc.py
python scripts\Uye_C\kod\gc_analizleri.py
```

`insan_gc.py` yalnız insan için GC tablosunu hesaplar ve çıktıları `yerel` klasörüne yazar. `gc_analizleri.py` beş organizmanın güncel tablolarını ve grafiklerini `sonuclar` klasörüne yazar. `grafikler.py`, yalnız insan verisinin üç grafiğini (`01_`, `02_`, `03_` ön ekleriyle) çizen önceki betiktir. Güncel beş organizmalı grafikler `gc_analizleri.py` ile üretilir.

Ham dosyalardan yeniden çalışmak isterseniz `scripts/Uye_C` içinde `yerel` klasörünü oluşturun. Aşağıdaki her komut sadece kendi girdisini gerektirir. `yerel` klasörünü GitHub'a yüklemeyin.

| yerel içine konacak dosya | Depo kökünden çalıştırılacak komut |
|---|---|
| Homo_sapiens.GRCh38.cds.all.fa | `python scripts/Uye_C/kod/insan_qc.py` |
| Önceki komutun ürettiği human_mane_clean_cds.fa | `python scripts/Uye_C/kod/insan_gc.py --hamdan` |
| Homo_sapiens.GRCh38.dna.primary_assembly.fa.gz | `python scripts/Uye_C/kod/genom_gc.py` |
| MANE.GRCh38.v1.5.refseq_rna.gbff.gz | `python scripts/Uye_C/kod/mane_dogrula.py` |

Son komut paket içindeki temiz FASTA'yı karşılaştırır. `yerel/ref.csv` oluşur. Ham veriden yeni sürüm üretildiğinde eski dosyaları değiştirmeden önce farkları kontrol edin.

## 5. Grup tablosuyla ilişki

İnsan satırı, grubun ortak filtre tablosunda (`results/tables/ortak_filtre_akisi.csv`) şöyle yer alır: 382.428 ham kayıt, 363.135 kayıt MANE Select eşleşmesi dışında ayrıldı, 19.293 kayıt QC girdisi, 62 elenen, 19.231 kalan. Bu sayılar `sonuclar/insan_filtre_akisi.csv` ile aynıdır.

`03_organizma_ozet_istatistikler.csv` içinde insan için 19.235 kayıt görünür. Bu sayı 19.231 ile uyuşmaz ve farkın kaynağı gen listeleri karşılaştırılmadan belirlenemez. Türetilmiş ölçümleri elle değiştirmeyin. Tabloyu üreten betik yeniden çalıştırılmalıdır.

## 6. GitHub ve günlük

Büyük ham kaynak dosyaları depoya yüklenmez. `.gitignore` dosyası `yerel/` klasörünü ve `Homo_sapiens*.fa*`, `*.gbff.gz` dosyalarını dışarıda bırakır. Tarayıcıdan dosya yüklerken bu klasörleri seçmeyin.

Yapay zekâ günlüğüne aktarılabilecek kayıt — 18 Aralık 2026. Amaç, mevcut insan sonuçlarını denetlemek ve depoya uygun boyutta paylaşmak. ChatGPT/Codex desteğiyle sayımlar ve GC tabloları temiz dizilerle karşılaştırıldı. MANE v1.5 RefSeq karşılaştırması yapıldı. Betikler düzenlendi ve grafikler yeniden çizildi. Ham genomun yeniden sayımı ile ilk seçim aşaması açık kaldı. Üye kendi çalıştırma sonucunu ve gözlemlerini ayrıca eklemelidir.
