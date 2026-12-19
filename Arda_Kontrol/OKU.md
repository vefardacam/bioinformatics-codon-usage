# Üye A • 18 Aralık taslağı

**Görev sorumlusu — Arda (Üye A)**

Arda, *E. coli* verilerinin kalite kontrolünden, kodon sayımından ve ortak kalite kontrol betiğinden sorumludur. [#2 kapsamındaki dosyaların](https://github.com/vefardacam/bioinformatics-codon-usage/pull/2) hazırlanması, denenmesi ve GitHub’a aktarılması sırasında grup dışından teknik destek alındı. İlk commit’in yazarı bu teknik desteği veren kişidir. Ayrıntılar [yapay zekâ kullanım günlüğünde](../YZ_GUNLUGU.md) yer alır.

## Çalıştırma

Arda_Kontrol klasörünü ecoli_CDS.fna ve genomic.gff dosyalarının bulunduğu depo köküne koyun. VS Code'da depo kökünü açın. Python 3 ve Biopython gerekir. Terminalde iki komutu ayrı ayrı çalıştırın.

```powershell
python -m pip install biopython
python .\Arda_Kontrol\hazirla.py
```

hazirla.py diğer üç Python dosyasını geçici klasörde çalıştırır. Yalnız bu klasördeki üç CSV yenilenir. Ana depodaki dosyalar değişmez. Buradaki ortak_qc.py, E. coli K-12 MG1655 için denenmiş bir öneridir. Diğer türler için onaylanmış ortak sürüm olarak kullanmayın. Bu sürüm ACGT dışı bazları ve altı bazdan kısa dizileri de işaretler. Filtre akışında birden fazla gerekçesi olan her kayıt ilk uygun aşamada bir kere sayılır.

## Çıktılar

- ecoli_filtre_akisi.csv aşamalara göre elenen ve kalan kayıtları verir.
- ecoli_kodon_ortak.csv gen_id, organizma, kodon, sayi sütunlarını içerir. Son stop dahildir. Kaynak tabloda locus_tag korunur. Gen kimliği olarak depodaki kayit.id kullanılır.
- ortak_filtre_taslak.csv diğer türler için yalnız mevcut özetleri aktarır. İnsan verisi gelince kaynağı ve filtre aşamalarını kontrol edip betikteki bekleme satırını güncelleyin. Elle düzenlenen çıktı yeniden çalıştırmada yenilenir. Maya QC raporunda 6008 giriş ve 6002 geçen var. Grup özetindeki 6027 ve 6004 ile farkı çözmeden kesin sonuç yazmayın.

## Rapor taslağı

E. coli K-12 MG1655 (GCF_000005845.2) için incelenen 4.318 CDS kaydının 18'i psödogen, 6'sı başlangıç kodonu ve 3'ü iç stop kodonu nedeniyle elendi. Kalan 4.291 kaydın her biri için 64 kodon sayıldı. Sıfır sayımların da korunduğu uzun biçimli tablo 274.624 veri satırı içerdi.

Kaynak depo vefardacam/bioinformatics-codon-usage. İncelenen sürüm 1c4ed63. Gerçek indirme tarihini ve veri kaynağını proje kaydından ekleyin. YZ_GUNLUGU.md dosyasına kod desteğini ve kendi doğrulamanızı yazın. Grup kabul ederse ortak betiğin tek sürümünü ana klasörde birleştirin.