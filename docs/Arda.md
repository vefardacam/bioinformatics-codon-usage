# Üye A · 21 Aralık 2026 ortak kalite kontrolü

**Görev sorumlusu — Arda (Üye A)**

Arda, *E. coli* verilerinin kalite kontrolünden, kodon sayımından ve ortak kalite kontrol betiğinden sorumludur. [#2 kapsamındaki dosyaların](https://github.com/vefardacam/bioinformatics-codon-usage/pull/2) hazırlanması, denenmesi ve GitHub’a aktarılması sırasında grup dışından teknik destek alındı. İlk commit’in yazarı bu teknik desteği veren kişidir. Ayrıntılar [yapay zekâ kullanım günlüğünde](../YZ_GUNLUGU.md) yer alır.

## Çalıştırma

Depo kökünde Python 3 ile aşağıdaki komutları sırayla çalıştırın. İlk iki betik için Biopython yeterli. Grafik için Matplotlib gerekir.

```powershell
python -m pip install biopython matplotlib
python scripts/hazirla.py
python scripts/dogrula.py
python scripts/gc3_grafik.py
```

`hazirla.py` geçici klasörde E. coli sonuçlarını üretir. Kök raporu varsa her kaydın kimliğini, durumunu ve uyarılarını karşılaştırır. Fark bulursa çıktıları kopyalamadan durur. Beş CSV [results/tables](../results/tables) içinde yenilenir. Ayrı grafik komutu [results/figures](../results/figures) dizinine yazar. Çıktı klasörleri otomatik oluşturulur. Kök dizindeki eski GC tablosu ve grafiği son stopu içerdiği için karşılaştırmada kullanılmamalıdır.

## E. coli sonuçları

| Dosya | Kontrol |
|---|---|
| [Filtre akışı](../results/tables/ecoli_filtre_akisi.csv) | 4.318 girdiden ilk eleme nedenine göre 18 psödogen, 6 başlangıç ve 3 iç stop kaydı ayrıldı. 4.291 CDS kaldı. |
| [Kodon sayımı](../results/tables/ecoli_kodon_ortak.csv) | 4.291 × 64 = 274.624 satır. Sıfırlar ve son stop dahil 1.330.151 kodon. Gen kimliği FASTA kayıt kimliğidir. |
| [Ortak filtre akışı](../results/tables/ortak_filtre_akisi.csv) | [Betik](../scripts/ortak_akis.py) ilk eleme nedenlerini ve ön ayrımı ayrı tutar. Sayılar uyuşmazsa işlem durur. |
| [GC tablosu](../results/tables/ecoli_gc_ortak.csv) ve [özet](../results/tables/ecoli_gc_ozet.csv) | Son stop hariç, her gen eşit ağırlıklı. Ortalama CDS GC %51,02, GC1 %58,18, GC2 %40,21 ve GC3 %54,67. |
| [GC3 dağılımı](../results/figures/ecoli_gc3_ortak.png) | Ortanca %55,93. Dağılım tek başına kodon tercihinin nedenini göstermez. |

## Ortak QC ve tablo kuralları

Kökteki `ortak_qc.py` tek uygulamadır. Ana işlem bu betiği geçici dosya yollarıyla çağırır. Yardımcı betikleri ayrı denemek isteyenler için `scripts/ortak_qc.py` varsayılan E. coli girdilerini kökten okur ve ara dosyaları `results/tables/` içine yazar. Girdiler FASTA ve GFF biçiminde, düz metin veya gzip olabilir. Çıktılar düz metindir. Beş profil de psödogen etiketlerini, belirsiz bazları, uzunluğu (en az altı baz ve üçün katı), başlangıcı, son stopu ve iç stopu kontrol eder. Bir kayıt birden fazla uyarı alabilir.

- `--profil ecoli` varsayılandır. ATG, GTG ve TTG kabul edilir.
- `--profil maya` ATG kabul eder ve NC_001224.1 mitokondri kayıtlarını QC öncesinde ayırır. Dört dosya yolunu da açıkça belirtin. `dogrula.py` depodaki sıkıştırılmış maya girdileriyle bunu geçici klasörde yapar.
- `--profil insan` MANE Select seçimi yapılmış CDS bekler. ATG kabul edilir. Seçimi Üye C yapar.
- `--profil streptomyces` ve `--profil plasmodium` üye raporlarındaki ATG, GTG ve TTG kuralını kullanır. Plasmodium için bu, Üye E'nin bildirdiği proje kuralıdır.
- Son üç profilde `--cds`, `--rapor` ve `--temiz-fasta` gerekir. GFF verilmezse psödogen kontrolü başlık etiketleriyle sınırlıdır. Temiz dosyalarda bu etiketler kaybolmuş olabilir.

### 21 Aralık kontrolünün kapsamı

`python scripts/hazirla.py` E. coli ve maya için ham CDS ve GFF dosyalarını kullanır. İnsan, Streptomyces ve Plasmodium için yalnızca depodaki temiz FASTA dosyalarını yeniden denetler. Bu üç türde elenen kayıtları üye raporlarından okur. Temiz dosyalarla ham eleme nedenleri bağımsız biçimde doğrulanamaz. Her üye kendi çalıştırmasını ayrıca kaydetmelidir.

Aşağıdaki örnek insanın temiz dosyasını ayrı bir klasörde tekrar kontrol eder. Her üye kendi profili ve girdi yollarını kullanmalıdır.

```powershell
python ortak_qc.py --profil insan --cds scripts/Uye_C/veri/human_mane_clean_cds.fa.gz --rapor yerel/insan_qc.csv --temiz-fasta yerel/insan_kontrol.fa
python scripts/test_ortak_qc.py
```

Test betiğindeki yapay örnekler yalnızca yazılım kontrollerinde kullanılır. Sonuç tablolarına girmez. Test ortamı Python 3.12.16 ve Biopython 1.89.

### E. coli veri kaydı

`ncbi_dataset.zip` içindeki GFF ile kökteki `genomic.gff` birebir aynı. ZIP girdilerinin zaman damgası 14.11.2026. Bu arşivde `ecoli_CDS.fna` bulunmuyor. Arda, `ecoli_CDS.fna` dosyasını 14 Kasım 2026 tarihinde indirdi. Bu tarih ekip beyanına dayanır.

Yeni sayım tablosunu değiştirmeden kontrol etmek için aşağıdaki komutta yolu ve beklenen gen sayısını değiştirin. CSV ve CSV.GZ desteklenir.

```powershell
python scripts/tablo_kontrol.py results/tables/ecoli_kodon_ortak.csv --gen 4291
```

Sütun sırası `gen_id,organizma,kodon,sayi` olmalıdır. Her organizma ve gen çifti için 64 farklı kodon ve negatif olmayan tam sayılar beklenir. Fazladan sütun içeren kaynakları koruyun ve ayrı bir ortak çıktı üretin. Şema denetimi tek başına sayımların dizilere uyduğunu kanıtlamaz.

## Maya kodu incelemesi · otomatik kontrol

`ortak_qc_yeast.py` mitokondri kayıtlarını rapordan önce ayırıyor. 6.027 − 19 = 6.008. Altı kayıtta hem psödogen hem iç stop uyarısı bulunuyor. Her kayıt bir kez sayılınca 6.002 kalır. Ortak profilin tüm durum ve uyarıları bireysel raporla, geçen kimlikler de maya sayım tablosuyla eşleşti.

Standart kodla yalnızca sayı farkını araştırdığımızda 19 mitokondri kaydında 1 başlangıç ve 16 iç stop uyarısı görüldü. Kalan 2 kayıt eski özetteki 6.004 sayısıyla farkı açıklayabilir. Bu gözlem eski betiğin yöntemini kanıtlamaz. Mitokondri kayıtlarını çekirdek analizine eklemedik.

**Üye A için kalan doğrulama** — Maya sorumlusuyla kapsamı ve 6.004 sayısının kaynağını kontrol edin. Kendi incelemenizi tarih ve bulguyla kaydedin. Bu otomatik kontrol bireysel akran incelemesinin yerine geçmez.
