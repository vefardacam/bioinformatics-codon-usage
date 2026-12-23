# Grup 5 – Toplantı Tutanakları

**Üniversite:** Sivas Cumhuriyet Üniversitesi  
**Fakülte:** Fen Fakültesi  
**Bölüm:** Moleküler Biyoloji ve Genetik  
**Ders:** MBG403 Biyoinformatik  
**Dönem:** 2026–2027 Güz Dönemi  
**Grup:** 5  
**Proje:** Genetik Kodun Lehçeleri – Bakteri, Maya, Sıtma Paraziti ve İnsanda Kodon Kullanım Yanlılığı

---

## 1. TOPLANTI – Proje Planlaması ve Görev Dağılımı

**Tarih:** 20.11.2026  
**Toplantı ortamı:** WhatsApp  
**Katılım durumu:** Tam katılım

### Katılımcılar

- Vefa Arda Çam
- Feyza Ünal
- Büşra Karaman
- Semanur Orak
- Nur Şimşek

### Toplantının amacı

Proje yönergesinin incelenmesi, araştırma konusunun değerlendirilmesi, grup üyelerinin sorumluluklarının belirlenmesi ve ortak çalışma planının oluşturulması.

### Gündem maddeleri

1. Proje konusu ve araştırma sorularının değerlendirilmesi.
2. İncelenecek organizmaların belirlenmesi.
3. Grup üyeleri arasında görev dağılımının yapılması.
4. Kullanılacak veri tabanlarının ve programların belirlenmesi.
5. Ortak veri formatının oluşturulması.
6. Proje takviminin değerlendirilmesi.

### Görüşülen konular

Proje kapsamında farklı organizmalarda kodon kullanım yanlılığının nasıl karşılaştırılacağı görüşüldü. GC içeriğinin kodon tercihleri üzerindeki etkisinin ve organizmalar arasındaki farklılıkların araştırılması üzerinde duruldu.

Organizmaların farklı genom özelliklerine sahip olması nedeniyle karşılaştırmalı analizlerde ortak kalite kontrol kurallarının uygulanmasının önemli olduğu değerlendirildi.

Verilerin hangi kaynaklardan temin edileceği, analizlerin hangi programlama diliyle gerçekleştirileceği ve çalışmaların GitHub üzerinden nasıl paylaşılacağı görüşüldü.

### Görev dağılımı

| Üye | Ad Soyad | Organizma | Sorumluluk |
|---|---|---|---|
| Üye A | Vefa Arda Çam | Escherichia coli | Ortak kalite kontrol betiği ve filtre akışı |
| Üye B | Feyza Ünal | Saccharomyces cerevisiae | RSCU hesaplamaları ve ısı haritaları |
| Üye C | Büşra Karaman | Homo sapiens | MANE Select seçimi ve GC analizleri |
| Üye D | Semanur Orak | Streptomyces coelicolor | ENC, GC3s ve CAI analizleri |
| Üye E | Nur Şimşek | Plasmodium falciparum | Amino asit bileşimi ve GC içeriğiyle ilişkisi |

### Alınan kararlar

- Her üyenin kendi organizmasına ait ham verileri temin etmesine karar verildi.
- Veri kaynakları olarak NCBI ve Ensembl veri tabanlarının kullanılmasına karar verildi.
- Analizlerin Python programlama dili kullanılarak gerçekleştirilmesi kararlaştırıldı.
- Ortak bir GitHub deposu üzerinden çalışılması kararlaştırıldı.
- Veri temizleme işlemlerinde ortak kalite kontrol kurallarının uygulanmasına karar verildi.
- Kodon sayım tablolarında ortak sütun isimlerinin kullanılması kararlaştırıldı.
- Kullanılan veri kaynaklarının ve yapay zekâ desteklerinin belgelenmesine karar verildi.

### Ortak veri formatı

| Sütun | Açıklama |
|---|---|
| gen_id | Gen veya kayıt kimliği |
| organizma | Organizmanın bilimsel adı |
| kodon | Üç nükleotitten oluşan kodon |
| sayi | İlgili kodonun gözlenme sayısı |

### Bir sonraki toplantıya kadar yapılacaklar

Her üyenin kendi organizmasına ait ham verileri indirmesi, veri kaynaklarını belgelemesi, kalite kontrol işlemlerine başlaması ve karşılaşılan sorunları grup içerisinde paylaşması kararlaştırıldı.

---

## 2. TOPLANTI – Veri Kontrolü ve Karşılaşılan Sorunların Değerlendirilmesi

**Tarih:** 12.12.2026  
**Toplantı ortamı:** WhatsApp  
**Katılım durumu:** Tam katılım

### Katılımcılar

- Vefa Arda Çam
- Feyza Ünal
- Büşra Karaman
- Semanur Orak
- Nur Şimşek

### Toplantının amacı

Grup üyelerinin bireysel çalışmalarındaki ilerlemeyi değerlendirmek, veri temizleme sürecinde karşılaşılan sorunları görüşmek ve analiz yöntemlerinin birbiriyle uyumlu olmasını sağlamak.

### Gündem maddeleri

1. Ham verilerin indirilme durumunun değerlendirilmesi.
2. Kalite kontrol işlemlerinin karşılaştırılması.
3. Veri temizleme sırasında karşılaşılan problemlerin görüşülmesi.
4. İnsan verilerinde transkript seçiminin değerlendirilmesi.
5. Kodon sayım tablolarının ortak formata uygunluğunun görüşülmesi.
6. GitHub dosya paylaşımında karşılaşılan sorunların değerlendirilmesi.
7. Taslak sonuçların hazırlanması için çalışma planının oluşturulması.

### Görüşülen konular

Grup üyeleri kendi organizmalarına ait verilerin temin edilmesi ve temizlenmesi sürecinde karşılaştıkları sorunları paylaştı.

Farklı veri tabanlarından elde edilen FASTA dosyalarının başlık yapılarının ve kayıt kimliklerinin farklılık göstermesinin ortak analizlerde sorun oluşturabileceği değerlendirildi.

İnsan genomunda bir gene ait birden fazla transkript bulunması nedeniyle temsilci transkript seçiminin önemi görüşüldü. MANE Select verilerinin kullanılması üzerinde duruldu.

Bakterilerde alternatif başlangıç kodonlarının bulunabilmesi nedeniyle kalite kontrol kurallarının organizmaların biyolojik özellikleri dikkate alınarak uygulanması gerektiği değerlendirildi.

Ayrıca büyük boyutlu genom dosyalarının GitHub üzerinden paylaşılmasında karşılaşılabilecek güçlükler ve diğer üyelerin analiz çıktılarına nasıl ulaşabileceği görüşüldü.

### Alınan kararlar

- Ortak kalite kontrol kurallarının kullanılması ve organizmaya özgü farklılıkların belgelenmesi kararlaştırıldı.
- Her organizma için ayrı bir filtre akış tablosu hazırlanmasına karar verildi.
- İnsan verilerinde MANE Select kayıtlarının esas alınması kararlaştırıldı.
- Kodon sayım tablolarında 64 kodonun tamamının gösterilmesine karar verildi.
- Gözlenmeyen kodonların sayım değerinin sıfır olarak belirtilmesi kararlaştırıldı.
- Büyük ham veri dosyalarının kaynak bağlantılarının belgelenmesine karar verildi.
- Analizlerde kullanılan dosya yollarının düzenlenmesi kararlaştırıldı.
- Karşılaştırmalı analizlerde kullanılacak temizlenmiş verilerin grup üyeleriyle paylaşılmasına karar verildi.

### Kalite kontrol kapsamında değerlendirilecek ölçütler

- Psödogen kayıtlarının kontrolü
- Belirsiz nükleotitlerin kontrolü
- Dizi uzunluğunun üçün katı olması
- Başlangıç kodonunun uygunluğu
- Bitiş kodonunun uygunluğu
- İç stop kodonlarının kontrolü

### Bir sonraki toplantıya kadar yapılacaklar

| Sorumlu | Yapılacak çalışma |
|---|---|
| Vefa Arda Çam | Ortak kalite kontrol betiğini geliştirmek ve E. coli sonuçlarını doğrulamak |
| Feyza Ünal | Maya kodon sayımını ve RSCU analizlerini hazırlamak |
| Büşra Karaman | İnsan verisini temizlemek ve GC1, GC2, GC3 değerlerini hesaplamak |
| Semanur Orak | ENC–GC3s ve CAI grafiklerini hazırlamak |
| Nur Şimşek | Plasmodium kalite kontrolünü gerçekleştirmek ve amino asit bileşimini incelemek |

18 Aralık 2026 tarihindeki taslak sonuç aşamasına kadar temel analizlerin, tabloların ve grafiklerin hazırlanması planlandı.

---

## 3. TOPLANTI – Sonuçların Karşılaştırılması ve Final Tesliminin Planlanması

**Tarih:** 21.12.2026  
**Toplantı ortamı:** WhatsApp  
**Katılım durumu:** Tam katılım

### Katılımcılar

- Vefa Arda Çam
- Feyza Ünal
- Büşra Karaman
- Semanur Orak
- Nur Şimşek

### Toplantının amacı

Bireysel analiz sonuçlarının değerlendirilmesi, organizmalar arası karşılaştırmaların gözden geçirilmesi, eksikliklerin belirlenmesi ve final teslimi öncesindeki çalışmaların planlanması.

### Gündem maddeleri

1. Taslak raporun değerlendirilmesi.
2. Beş organizmaya ait analiz sonuçlarının karşılaştırılması.
3. Sonuç tablolarındaki tutarsızlıkların belirlenmesi.
4. Grafiklerin ve biyolojik yorumların değerlendirilmesi.
5. GitHub deposunun düzenlenmesi.
6. Eksik belgelerin belirlenmesi.
7. Final raporu ve sunum hazırlıklarının planlanması.

### Görüşülen konular

Grup üyeleri tarafından hazırlanan analiz sonuçları ve taslak rapor değerlendirildi. Farklı veri sürümlerinin kayıt sayılarında oluşturabileceği farklılıklar üzerinde duruldu.

Özellikle insan ve maya verilerine ait kodon sayım tablolarının güncel kalite kontrol sonuçlarıyla karşılaştırılması gerektiği görüşüldü.

Ribozomal protein genlerinin belirlenmesinde kullanılan ölçütlerin RSCU ve CAI analizlerine etkisi değerlendirildi. Karşılaştırmalı analizlerde aynı organizma için ortak bir ribozomal referans listesi kullanılmasının önemi görüşüldü.

Organizmalar arasındaki GC içeriği farklılıkları, insan genlerindeki geniş GC3 dağılımı, ENC–GC3s ilişkisi ve amino asit bileşimindeki farklılıkların biyolojik açıdan nasıl yorumlanacağı değerlendirildi.

GitHub deposunda bulunan eski ve güncel dosyaların karışıklığa yol açabileceği görüşüldü. Dosya isimlerinin, klasör yapısının ve Python betiklerinde kullanılan dosya yollarının düzenlenmesi gerektiği değerlendirildi.

### Alınan kararlar

- Beş organizmanın kalite kontrol sonuçlarının yeniden gözden geçirilmesine karar verildi.
- Karşılaştırmalı analizlerde doğrulanmış ve güncel verilerin kullanılması kararlaştırıldı.
- Ortak filtre akış tablosunun kontrol edilmesine karar verildi.
- Ribozomal protein genlerinin belirlenmesinde ortak referansların esas alınması kararlaştırıldı.
- GC3 ve GC3s hesaplamaları arasındaki farkın raporda açıklanmasına karar verildi.
- Grafik başlıklarının, eksen isimlerinin ve açıklamalarının kontrol edilmesi kararlaştırıldı.
- Eski ve tekrarlanan dosyaların düzenlenmesine karar verildi.
- Python betiklerinin başka bilgisayarlarda da çalıştırılabilir olmasının kontrol edilmesi kararlaştırıldı.
- Her üyenin en az bir başka üyenin kodunu incelemesine ve bu incelemeyi belgelemesine karar verildi.
- Veri sözlüğünün ve yapay zekâ günlüğünün tamamlanması kararlaştırıldı.
- Final raporunun sonunda katkı tablosuna yer verilmesine karar verildi.

### Final teslimi öncesi görev dağılımı

| Sorumlu | Yapılacak çalışma |
|---|---|
| Vefa Arda Çam | Ortak filtre akışını son kez kontrol etmek ve GitHub deposunu düzenlemek |
| Feyza Ünal | RSCU tablolarını, ısı haritalarını ve ribozomal karşılaştırmaları tamamlamak |
| Büşra Karaman | Beş organizmanın GC analizlerini ve grafiklerini kontrol etmek |
| Semanur Orak | ENC–GC3s ve CAI sonuçlarını ve ribozomal referans listelerini doğrulamak |
| Nur Şimşek | Amino asit bileşimini ve GC korelasyon analizlerini kontrol etmek |
| Tüm üyeler | Rapor, sunum, kod incelemesi ve biyolojik yorumlara katkı sağlamak |

### Teslim takvimi

| Tarih | Planlanan çalışma |
|---|---|
| 22.12.2026 | Bireysel analizlerdeki eksikliklerin giderilmesi |
| 23.12.2026 | Ortak sonuçların kontrol edilmesi ve raporun düzenlenmesi |
| 24.12.2026 | PDF raporu, GitHub deposu ve sunum dosyasının saat 23.59'a kadar teslim edilmesi |
| 25.12.2026 | 10 dakikalık grup sunumu ve 5 dakikalık soru-cevap oturumu |

### Toplantı sonucu

Final teslimi öncesinde tüm grup üyelerinin kendi sorumluluk alanlarındaki eksiklikleri gidermesi, ortak analizlerin tutarlılığını kontrol etmesi ve rapor ile sunum hazırlıklarına katkı sağlaması kararlaştırıldı.

Her üyenin akran değerlendirme formunu ayrı ve gizli olarak göndermesi ve sunum sırasında kendi sorumluluk alanına ilişkin sorulara hazırlanması kararlaştırıldı.

---

## Toplantı Özeti

| Toplantı | Tarih | Konu | Platform | Katılım |
|---|---|---|---|---|
| 1 | 20.11.2026 | Proje planlaması ve görev dağılımı | WhatsApp | 5/5 |
| 2 | 12.12.2026 | Veri kontrolü ve karşılaşılan sorunlar | WhatsApp | 5/5 |
| 3 | 21.12.2026 | Sonuçların karşılaştırılması ve final teslimi | WhatsApp | 5/5 |

**Toplam toplantı sayısı:** 3  
**Toplam grup üyesi:** 5  
**Katılım oranı:** %100
