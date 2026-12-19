# Beş Organizmada Kodon Kullanım Yanlılığı: ENC–GC3s ve CAI Karşılaştırmalı Biyolojik Yorumu

Bu belge, *Plasmodium falciparum* 3D7, *Saccharomyces cerevisiae* S288C, *Escherichia coli* K-12, *Homo sapiens* (MANE Select) ve *Streptomyces coelicolor* A3(2) genomları üzerinde yürütülen **Etkin Kodon Sayısı (ENC)**, **GC3s** ve **Kodon Uyum İndeksi (CAI)** analizlerinin karşılaştırmalı biyolojik değerlendirmesini içerir.

## Özet Karşılaştırma Tablosu

| Organizma | Gen Sayısı | Ribozomal Gen | GC3s Ort. (%) | ENC (Genel) | ENC (Ribozomal) | CAI (Diğer) | CAI (Ribozomal) | ΔCAI (Ribo − Diğer) | Mann–Whitney U (p) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| *P. falciparum* 3D7 | 5352 | 104 | 15,70 | 38,12 | 36,43 | 0,7185 | 0,7106 | −0,0079 | 4,57 × 10⁻² |
| *S. cerevisiae* S288C | 6002 | 138 | 37,35 | 50,28 | 28,73 | 0,2157 | 0,7662 | +0,5505 | 1,17 × 10⁻⁸⁷ |
| *E. coli* K-12 | 4291 | 57 | 52,52 | 47,12 | 35,56 | 0,4207 | 0,7045 | +0,2838 | 4,10 × 10⁻³³ |
| *H. sapiens* (MANE) | 19231 | 159 | 58,79 | 48,23 | 50,00 | 0,7692 | 0,7769 | +0,0077 | 8,82 × 10⁻² |
| *S. coelicolor* A3(2) | 7959 | 63 | 92,29 | 31,72 | 30,38 | 0,6267 | 0,7539 | +0,1272 | 3,98 × 10⁻¹⁸ |

---

## 1. Wright Eğrisinden Sapmalar

Wright eğrisi (`ENC = 2 + S + 29 / (S² + (1 − S)²)`), bir gende kodon kullanım yanlılığının **yalnızca mutasyonel baskı ve GC3s bileşimi** tarafından belirlendiği nötr beklentiyi gösterir. Genlerin eğri üzerinde veya çok yakınında toplanması mutasyon baskısının, eğrinin belirgin biçimde **altına inmesi** ise translasyonel seçilim gibi ek evrimsel baskıların etkili olabileceğini işaret eder.

* ***S. cerevisiae* ve *E. coli*:** Genel genlerin çoğu eğrinin tepe bölgesine yakın veya hafif altında dağılırken, ribozomal protein genleri Wright eğrisinin belirgin biçimde altına düşmektedir (`ENC_ribo`: 28,73 ve 35,56). Bu bulgu, translasyonel seçilimin kodon kullanım yanlılığına katkıda bulunabileceğini düşündürmektedir.
* ***S. coelicolor*:** Genlerin tamamına yakını aşırı GC içeriği nedeniyle eğrinin sağ alt ucuna sıkışmıştır (`ENC_ort = 31,72`). Yine de gen bulutunun ve özellikle ribozomal genlerin (`ENC_ribo = 30,38`) eğrinin altında konumlanması, yüksek GC mutasyon baskısının üzerine eklenen bir seçilim etkisine işaret etmektedir.
* ***P. falciparum*:** Genler eğrinin sol alt (aşırı AT-zengin) kolu boyunca ve eğriye oldukça yakın dizilmiştir (`ENC_ort = 38,12`; `ENC_ribo = 36,43`); belirgin bir aşağı sapma görülmemesi mutasyon baskısının baskınlığını düşündürmektedir.
* ***H. sapiens*:** Genler çok geniş bir GC3s aralığında Wright eğrisini izleyen bir yay oluşturur; ribozomal genler de eğrinin altına inmek yerine genel dağılımla birlikte eğriye yakın kalır (`ENC_ribo = 50,00`).

![Beş Organizmada ENC–GC3s Karşılaştırması](results/figures/bes_organizma_enc_gc3s_karsilastirma.png)

---

## 2. GC İçeriğinin Kodon Kullanımına Etkisi

İncelenen beş organizma biyolojik GC3s spektrumunun neredeyse tamamını kapsar: aşırı AT-zengin ***P. falciparum*** (%15,70) ile aşırı GC-zengin ***S. coelicolor*** (%92,29) iki uçta yer alırken; ***S. cerevisiae*** (%37,35), ***E. coli*** (%52,52) ve ***H. sapiens*** (%58,79) orta bölgede konumlanır.

* **Uç bileşimler kodon çeşitliliğini sınırlar:** Hem *P. falciparum*'da (A/T ile biten kodonlara yığılma) hem de *S. coelicolor*'da (G/C ile biten kodonlara yığılma) üçüncü kodon pozisyonundaki aşırı nükleotit yanlılığı, genom genelinde kullanılabilecek etkin kodon sayısını doğrudan aşağı çeker (`ENC_ort` sırasıyla 38,12 ve 31,72).
* **Orta GC3s daha dengeli kodon kullanımına izin verir:** *S. cerevisiae* (50,28), *H. sapiens* (48,23) ve *E. coli* (47,12) genom genelinde yüksek `ENC` ortalamalarına sahiptir; bu da eş anlamlı kodonların daha dengeli kullanılabildiğini gösterir.
* **İnsanda izokor etkisi:** *H. sapiens*'te GC3s değerlerinin çok geniş bir aralığa yayılması, memeli genomlarındaki bölgesel GC farklılıklarını (**izokor yapısı**) ve GC-yanlı gen dönüşümünü (gBGC) yansıtır; kodon tercihini belirleyen temel etken genin bulunduğu kromozomal bölgenin GC içeriğidir.

---

## 3. Ribozomal Genlerin Farklı Davranması

Ribozomal protein genleri hücrede sürekli ve çok yüksek düzeyde ifade edildiği için translasyon hızını ve doğruluğunu artıran optimal kodonlara (bol bulunan tRNA'larla eşleşen kodonlara) yönelik seçilimin en net gözlendiği referans gruptur.

* **Güçlü ayrışma (*S. cerevisiae* ve *E. coli*):** Hızlı bölünen ve etkin popülasyon büyüklüğü (Ne) yüksek olan bu iki tek hücreli organizmada ribozomal genler genomun geri kalanından keskin biçimde ayrılır. *S. cerevisiae*'de ribozomal genlerin `CAI` ortalaması diğer genlerden **+0,5505** daha yüksektir (`p = 1,17 × 10⁻⁸⁷`); *E. coli*'de bu fark **+0,2838** düzeyindedir (`p = 4,10 × 10⁻³³`).
* **Yüksek GC arka planında anlamlı ayrışma (*S. coelicolor*):** Genomun %92,29 GC3s ile neredeyse doygunluğa ulaşmasına rağmen *S. coelicolor* ribozomal genleri diğer genlerden istatistiksel olarak anlamlı derecede daha yüksek `CAI` değerine sahiptir (0,7539 vs. 0,6267; fark **+0,1272**, `p = 3,98 × 10⁻¹⁸`). Bu sonuç, aşırı GC baskısı altında bile özellikle tercih edilen G/C sonlu kodonlar üzerinde translasyonel seçilimin etkili olabileceğini göstermektedir.
* **Ayrışmanın zayıf veya yok olması (*H. sapiens* ve *P. falciparum*):** *H. sapiens*'te ribozomal ve diğer genlerin `CAI` dağılımları neredeyse tamamen çakışır (0,7769 vs. 0,7692; `p = 0,0882`, istatistiksel olarak anlamsız). Memelilerde düşük etkin popülasyon büyüklüğü nedeniyle tekil eş anlamlı kodonlar üzerindeki zayıf seçilim genetik sürüklenmeyi yenemez. *P. falciparum*'da ise aşırı AT mutasyon baskısı tüm genomu aynı AT-sonlu kodonlara zorladığından ribozomal genler farklılaşamaz (0,7106 vs. 0,7185; fark −0,0079, `p = 0,0457`).

![Beş Organizmada CAI Dağılımları](results/figures/bes_organizma_cai_dagilimi.png)

---

## 4. ENC ve CAI Sonuçlarının Birlikte Anlamı

`ENC` bir genin eş anlamlı kodonları ne kadar tek yönlü kullandığını referanssız ölçer, ancak bu yanlılığın **mutasyondan mı yoksa seçilimden mi** kaynaklandığını tek başına söylemez. `CAI` ise genin, kendi organizmasının yüksek ifade edilen ribozomal referans genlerine ne kadar uyum sağladığını ölçer.

Bu iki metriğin birlikte yorumlanması kritik bir bulgu ortaya koyar: **Genel `CAI` ortalamasının yüksek olması, tek başına güçlü translasyonel seçilim anlamına gelmez.** Örneğin *H. sapiens* (0,7693) ve *P. falciparum* (0,7184), genel `CAI` ortalaması bakımından *S. cerevisiae* (0,2284) ve *E. coli*'den (0,4245) daha yüksek görünür. Bunun nedeni insan ve sıtma parazitinde seçilimin güçlü olması değil, tam tersine ribozomal genlerle diğer genlerin benzer kodon profiline sahip olmasıdır; referans set genom ortalamasına benzediği için neredeyse tüm genler yüksek `CAI` puanı alır ve iki grup arasındaki fark (ΔCAI) sıfıra yaklaşır.

Buna karşılık *S. cerevisiae* ve *E. coli*'de translasyonel seçilim ribozomal genleri dar ve özelleşmiş bir kodon setine çektiği için, diğer genler referanstan uzaklaşır (düşük `CAI_diger`) ve ribozomal–diğer gen farkı büyür. *S. coelicolor* ise her iki mekanizmanın kesişimini temsil eder: düşük `ENC` değeri büyük ölçüde GC mutasyon baskısının ürünüdür, ancak ribozomal genlerdeki belirgin `CAI` artışı bu baskının üzerinde çalışan ek bir translasyonel seçilime işaret etmektedir.
