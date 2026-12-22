# Grup 5 yapay zekâ kullanım günlüğü

## Üye A çalışmasına verilen destek

Araçlar ChatGPT ve Codex. Aşağıdaki istemler konuşmalardan özetlenmiştir. Grup dışından bir yardımcı, yapay zekâ desteğiyle dosyaları hazırladı ve VS Code üzerinden deneme yaptı. Bu kayıt doğrulanabilen çalışmaları kapsar. Üyenin bireysel kod incelemesi ayrıca belgelenmelidir.

### 12 Aralık 2026 — Dosya yollarının seçilmesi

- **Amaç ve istem** — Ortak kalite kontrol betiğinde CDS ve GFF girdileri ile CSV ve FASTA çıktılarını komut satırından seçilebilir hâle getirme adımlarını göster.
- **Sonuç** — Betiğe dosya yolu seçenekleri eklendi. [Değişiklik kaydı #1](https://github.com/vefardacam/bioinformatics-codon-usage/pull/1).
- **Doğrulama** — Deneme adlarıyla iki çıktı oluşturuldu. PowerShell ile dosyaların varlığı ve boyutları kontrol edildi. Terminal 4.318 girdi, 27 uyarı ve 4.291 geçen kayıt bildirdi.

### 18 Aralık 2026 — E. coli sonuçlarının kontrolü ve ortak tablo

- **Amaç ve istem** — İnsan verisini beklemeden E. coli kalite kontrolünü gözden geçir, ortak dört sütunlu tabloyu ve filtre taslağını hazırla.
- **Sonuç** — [Arda_Kontrol](https://github.com/vefardacam/bioinformatics-codon-usage/tree/ae39b0daac2e997262410ab7d574cb6a26b6f53e/Arda_Kontrol) içindeki deneme sürümüne belirsiz baz ve altı bazdan kısa dizi kontrolleri eklendi. Kaynak sayım tablosu korundu. Dört sütunlu çıktı ve geçici grup özeti oluşturuldu. [Değişiklik kaydı #2](https://github.com/vefardacam/bioinformatics-codon-usage/pull/2).
- **Doğrulama** — VS Code çalıştırmasında önceki raporla kayıt kimliği, durum ve gerekçeler eşleşti. Temiz FASTA üzerinden 4.291 kayıt için 64'er kodon satırı kontrol edildi. Terminal 274.624 satırı doğruladı. Üç aşamadaki eleme toplamı 18 + 6 + 3 = 27.
- **Sınır** — Bu deneme E. coli verisiyle yapıldı. Diğer türlerin sonuçları aynı betikle yeniden doğrulanmadı. İnsan satırı boş bırakıldı. Maya QC raporundaki 6.002 geçen kayıt ile grup özetindeki 6.004 arasındaki fark açık kaldı.

### 18 Aralık 2026 — Belgeleme

- **Amaç ve istem** — Üye A için veri sözlüğünü ve yapay zekâ kullanım günlüğünü hazırla.
- **Sonuç** — [Veri sözlüğüne](VERI_SOZLUGU.md) kaynak dosyalar, sütun adları, birimler ve sayım kuralları eklendi. Bu günlük yapay zekâ tarafından konuşma ve depo kayıtlarından derlendi.
- **Doğrulama** — [23955f1](https://github.com/vefardacam/bioinformatics-codon-usage/tree/23955f1) sürümündeki CSV başlıkları ile filtre aşamaları karşılaştırıldı. Kontrol çalıştırmasındaki dört sütunlu tablonun toplamı 1.330.151 kodon ve 4.291 son stop olarak hesaplandı.
- **Açık noktalar** — Diğer oturumlar ve üyenin kendi inceleme notları kaynak kayıtlarından tamamlanmalıdır.


### 19 Aralık 2026 — Üye A için otomatik kontrol

- **Amaç ve istem** — Diğer üyelerin yeni yüklemelerini beklemeden ortak QC, tablo denetimi ve GC karşılaştırma dosyalarını hazırla.
- **Araç ve sonuç** — ChatGPT/Codex iki QC profili, uzun tablo denetimi, E. coli GC tablosu, özet ve grafik hazırladı. İnsan sayıları yalnızca bildirilmiş sonuç olarak işlendi.
- **Doğrulama** — E. coli sayımları FASTA ile karşılaştırıldı. 274.624 satır doğrulandı. Eksik kodon, yinelenen kodon, negatif sayı ve eksik başlık denemeleri reddedildi. Son stop hariç GC değerleri 4.291 kayıt için yeniden hesaplandı. Maya QC raporunda 6.008 durum ve uyarı eşleşti. Üye A’nın kişisel incelemesi ve diğer türlerin doğrulaması bekleniyor.

### Üye A dosyalarının taşınması

- **Amaç** — Kodları, sonuçları ve çalıştırma notlarını ayırmak.
- **İşlem** — ChatGPT/Codex betiklerin yollarını, [çalıştırma notlarını](docs/Arda.md) ve belge bağlantılarını güncelledi. Ortak QC betiği kökte kaldı.
- **Denetim** — Boş bir sonuç diziniyle yapılan denemede beş CSV ve GC3 grafiği yeniden üretildi. Altı dosya da önceki sürümle bayt düzeyinde eşleşti.

## Beş Organizma Karşılaştırmalı Analiz (ENC–GC3s ve CAI) — Yapay Zekâ Kullanım Kaydı

- **Tarih:** 19 Aralık 2026
- **Kullanılan Araç:** Gemini
- **Kullanım Amacı:**
  - *P. falciparum* 3D7, *S. cerevisiae* S288C, *E. coli* K-12, *H. sapiens* (MANE Select) ve *S. coelicolor* A3(2) için karşılaştırmalı ENC–GC3s ve CAI analiz betiğinin (`scripts/bes_organizma_enc_cai_analiz.py`) geliştirilmesi ve hata ayıklaması.
  - Grafik ve özet istatistik çıktılarının (Mann–Whitney U testi, Wright eğrisi ve CAI dağılımları) yorumlanması ve `bes_organizma_biyolojik_yorum.md` ile `VERI_SOZLUGU.md` metinlerinin düzenlenmesi.
- **Doğrulama ve Manuel Düzeltmeler:**
  - Filtreleme kuralları (mitokondriyal CDS ayrımı, alternatif başlangıç kodonları, ribozomal gen seçimi) kontrol edilerek organizma gen sayıları (`5352`, `6002`, `4291`, `19231`, `7959`) tüm tablo ve metinlerde eşitlendi.
  - Toplam `GC` hesabında yöntem birliği sağlamak için son durdurma (stop) kodonu çıkarılacak şekilde (`s[:-3]`) betik güncellendi.
  - Çıktı yolları proje klasör düzenine (`results/tables/` ve `results/figures/`) uyarlandı ve GitHub üzerindeki bozuk görsel yüklemeleri tek tek doğrulanarak yenilendi.

## 21 Aralık 2026 · Üye A görevlerine teknik destek

ChatGPT/Codex ile ortak QC betiğine üç profil eklendi ve beş tür için filtre tablosu oluşturuldu. E. coli ve maya ham girdileriyle çalışıldı. İnsan, Streptomyces ve Plasmodium için üye raporları ve temiz FASTA dosyaları kullanıldı. Çalıştırma adımları ve sınırlılıklar [Üye A notlarında](docs/Arda.md) yer alıyor. Bu otomatik kontrol üyelerin bireysel çalıştırma veya akran inceleme beyanı değildir.

Ekip, Arda’nın E. coli CDS dosyasını 14 Kasım 2026 tarihinde indirdiğini bildirdi. Tarih README, veri sözlüğü ve Üye A notlarına işlendi.

### Üye D (Semanur) – 22 Aralık 2026
- **Kullanılan araç:** Gemini
- **Amaç:** `streptomyces_CDS_temiz.fna` dosyasının dışa aktarılması, güncel `ortak_qc.py --profil streptomyces` betiğinin ham NCBI verisiyle çalıştırılıp karşılaştırılması, `scripts/bes_organizma_enc_cai_analiz.py` betiğinin beş organizmada uyumlu başlangıç kodonu ve ENC eksik-veri kuralıyla güncellenmesi, ribozomal gen listesi ve GC3s gerekçesi belgesinin hazırlanması.
- **Doğrulama:** Kodlar Google Colab'da çalıştırıldı. `ortak_qc.py` çıktısı ile `streptomyces_CDS_temiz.fna` dosyasının 7.959/7.959 birebir örtüştüğü, güncellenen *S. coelicolor* değerlerinin (`ENC: 31,72 -> 31,58`, `CAI: 0,6277 -> 0,6254`) tutarlı olduğu ve elenen 26 `"ribosomal"` kaydının yapısal ribozomal protein olmadığı konsol çıktısıyla doğrulandı.
- 
- ### Üye C (Büşra) – 22 Aralık 2026
- **Kullanılan araç:** Claude (claude.ai)
- **Amaç:** Üye C betiklerinin (`kontrol.py`, `gc.analizleri.py`) depoda neden çalışmadığını bulmak ve düzeltmek; Üye C README'sini depo düzenine uyarlamak.
- **İstem:** Üye C klasörünü, ödev sayfasını ve ekip arkadaşlarının geri bildirimini yükledim, betiklerin neden çöktüğünü ve nasıl düzeltileceğini sordum.
- **Sonuç:** `kontrol.py` GC özet tablosunu `veri/` altında arıyordu ve tablonun son satırını alıyordu. Tablo ise `sonuclar/` altında ve beş organizmalıydı. Dosya yolu düzeltildi, satır `H. sapiens` etiketine göre seçildi. `gc.analizleri.py` çalışma dizinini değiştirip dosyalara kendi klasöründen ulaşmaya çalışıyordu. Dosya `gc_analizleri.py` olarak yeniden adlandırıldı, yollar depo köküne göre verildi, eksik girdi dosyası artık hata veriyor. README yolları ve dosya tablosu güncellendi. [PR #12](https://github.com/vefardacam/bioinformatics-codon-usage/pull/12).
- **Doğrulama:** İki betiği kendi Windows bilgisayarımda (Python 3.15.2) çalıştırdım. `kontrol.py`: 19.231 tekil gen, 1.230.784 sayım satırı, 11.190.111 kodon, genom GC %40,869. `gc_analizleri.py`: E. coli 4.291, maya 6.002, insan 19.231, S. coelicolor 7.959, P. falciparum 5.352 gen. Özet tablo depodaki `gc_ozet_istatistikler.csv` ile aynı çıktı.
- **Sınır:** Ham Ensembl CDS dosyasından MANE seçimi (382.428 → 19.293) ve ham genom sayımı bu çalışmada yeniden yapılmadı.
