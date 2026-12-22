# Beş Organizmada Kodon Kullanım Yanlılığı: ENC–GC3s ve CAI Karşılaştırmalı Biyolojik Yorumu

Bu belge, *Plasmodium falciparum* 3D7, *Saccharomyces cerevisiae* S288C, *Escherichia coli* K-12, *Homo sapiens* (MANE Select) ve *Streptomyces coelicolor* A3(2) genomları üzerinde yürütülen **Etkin Kodon Sayısı (ENC)**, **GC3s** ve **Kodon Uyum İndeksi (CAI)** analizlerinin karşılaştırmalı biyolojik değerlendirmesini içerir.

## Yöntemsel Not: Başlangıç Kodonu ve GC3s Tercihi

Beş organizmanın tamamında tutarlılık sağlamak amacıyla başlangıç ve bitiş kodonları `ENC`, `GC3s`, `CAI` ve ribozomal referans kodon sayımlarının dışında bırakılmıştır (`s[3:-3]`). ENC dağılımının değerlendirilmesinde genel GC3 yerine **GC3s** tercih edilmiştir; çünkü Wright (1990) eğrisi teorik olarak yalnızca eşanlamlı kodon kullanımına sahip 18 amino asidin üçüncü kodon pozisyonundaki G+C oranını temel alır. Genel GC3 hesabına eşanlamlı kodonu bulunmayan Met (`ATG`) ve Trp (`TGG`) kodonları da dahil olabildiğinden, teorik eğriyle yöntemsel uyum için yalnızca sinonim kodonlarla hesaplanan **GC3s** kullanılmıştır.

## Özet Karşılaştırma Tablosu

| Organizma | Gen Sayısı | Ribozomal Gen | GC3s Ort. (%) | ENC (Genel) | ENC (Ribozomal) | CAI (Diğer) | CAI (Ribozomal) | ΔCAI (Ribo − Diğer) | Mann–Whitney U (p) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| *P. falciparum* 3D7 | 5352 | 104 | 15,70 | 38,12 | 36,43 | 0,7185 | 0,7106 | −0,0079 | 4,57 × 10⁻² |
| *S. cerevisiae* S288C | 6002 | 138 | 37,35 | 50,28 | 28,73 | 0,2157 | 0,7662 | +0,5505 | 1,17 × 10⁻⁸⁷ |
| *E. coli* K-12 | 4291 | 57 | 52,52 | 47,12 | 35,56 | 0,4207 | 0,7045 | +0,2838 | 4,10 × 10⁻³³ |
| *H. sapiens* (MANE) | 19231 | 159 | 58,79 | 48,23 | 50,00 | 0,7692 | 0,7769 | +0,0077 | 8,82 × 10⁻² |
| *S. coelicolor* A3(2) | 7959 | 63 | 92,29 | 31,58 | 29,86 | 0,6244 | 0,7540 | +0,1296 | 1,98 × 10⁻¹⁸ |

---

## 1. Wright Eğrisinden Sapmalar

Wright eğrisi (`ENC = 2 + S + 29 / (S² + (1 − S)²)`), bir gende kodon kullanım yanlılığının **yalnızca mutasyonel baskı ve GC3s bileşimi** tarafından belirlendiği nötr beklentiyi gösterir. Genlerin eğri üzerinde veya çok yakınında toplanması mutasyonel/bileşimsel baskının ağırlığına, eğrinin belirgin biçimde **altına inmesi** ise translasyonel seçilim gibi ek evrimsel etkenlerin katkıda bulunabileceğine işaret eder.

* ***S. cerevisiae* ve *E. coli*:** Genel genlerin çoğu eğrinin tepe bölgesine yakın veya hafif altında dağılırken, ribozomal protein genleri Wright eğrisinin belirgin biçimde altında konumlanmaktadır (`ENC_ribo`: 28,73 ve 35,56). Bu gözlem, yüksek ifade edilen genlerde translasyonel seçilimin kodon kullanım yanlılığına katkıda bulunabileceği görüşüyle uyumludur.
* ***S. coelicolor*:** Genlerin tamamına yakını aşırı GC içeriğiyle ilişkili olarak eğrinin sağ alt ucuna sıkışmıştır (`ENC_ort = 31,58`). Bununla birlikte gen bulutunun ve özellikle ribozomal genlerin (`ENC_ribo = 29,86`) eğrinin altında yer alması, yüksek GC bileşiminin üzerine eklenen bir seçilim baskısının bulunabileceğini düşündürmektedir.
* ***P. falciparum*:** Genler eğrinin sol alt (aşırı AT-zengin) kolu boyunca ve eğriye oldukça yakın dizilmiştir (`ENC_ort = 38,12`; `ENC_ribo = 36,43`); belirgin bir aşağı sapma görülmemesi, kodon yanlılığında mutasyonel/bileşimsel baskının baskın olabileceğini düşündürmektedir.
* ***H. sapiens*:** Genler çok geniş bir GC3s aralığında Wright eğrisini izleyen bir yay oluşturur; ribozomal genler de eğrinin altına inmek yerine genel dağılımla birlikte eğriye yakın konumlanır (`ENC_ribo = 50,00`).

![Beş Organizmada ENC–GC3s Karşılaştırması](results/figures/bes_organizma_enc_gc3s_karsilastirma.png)

---

## 2. GC İçeriğinin Kodon Kullanımına Etkisi

İncelenen beş organizma biyolojik GC3s spektrumunun büyük bölümünü kapsar: aşırı AT-zengin ***P. falciparum*** (%15,70) ile aşırı GC-zengin ***S. coelicolor*** (%92,29) iki uçta yer alırken; ***S. cerevisiae*** (%37,35), ***E. coli*** (%52,52) ve ***H. sapiens*** (%58,79) orta bölgede konumlanır.

* **Uç bileşimlerde sınırlı kodon çeşitliliği:** Hem *P. falciparum*'da (A/T ile biten kodonlara yığılma) hem de *S. coelicolor*'da (G/C ile biten kodonlara yığılma) üçüncü kodon pozisyonundaki aşırı nükleotit yanlılığı, genom genelinde gözlenen etkin kodon sayısının düşük kalmasıyla yakından ilişkilidir (`ENC_ort` sırasıyla 38,12 ve 31,58).
* **Orta GC3s düzeyinde daha dengeli dağılım:** *S. cerevisiae* (50,28), *H. sapiens* (48,23) ve *E. coli* (47,12) genom genelinde daha yüksek `ENC` ortalamalarına sahiptir; bu durum eş anlamlı kodonların genom genelinde daha dengeli kullanıldığına işaret eder.
* **İnsanda izokor yapısı ile uyum:** *H. sapiens*'te GC3s değerlerinin çok geniş bir aralığa yayılması, memeli genomlarındaki bölgesel GC heterojenliği (**izokor yapısı**) ve GC-yanlı gen dönüşümü (gBGC) literatürüyle örtüşmektedir; bu örüntü, kodon tercihinde genin bulunduğu kromozomal bölgenin GC içeriğinin önemli bir rol oynayabileceğini düşündürmektedir.

---

## 3. Ribozomal Genlerin Farklı Davranması

Ribozomal protein genleri, hücrede yüksek düzeyde ifade edilmeleri nedeniyle literatürde translasyon hızı ve doğruluğuna yönelik kodon tercihini incelemek için yaygın biçimde referans grup olarak kullanılmaktadır.

* **Belirgin ayrışma (*S. cerevisiae* ve *E. coli*):** Bu iki tek hücreli organizmada ribozomal genler genomun geri kalanından istatistiksel olarak güçlü biçimde ayrışmaktadır. *S. cerevisiae*'de ribozomal genlerin `CAI` ortalaması diğer genlerden **+0,5505** daha yüksektir (`p = 1,17 × 10⁻⁸⁷`); *E. coli*'de bu fark **+0,2838** düzeyindedir (`p = 4,10 × 10⁻³³`). Bu örüntü, hızlı bölünen ve etkin popülasyon büyüklüğü ($N_e$) görece yüksek organizmalarda translasyonel seçilimin daha belirgin olabileceği hipoteziyle uyumludur.
* **Yüksek GC arka planında anlamlı ayrışma (*S. coelicolor*):** Genomun %92,29 GC3s düzeyine ulaşmasına karşın *S. coelicolor* ribozomal genleri diğer genlerden istatistiksel olarak anlamlı derecede daha yüksek `CAI` değerine sahiptir (0,7540 vs. 0,6244; fark **+0,1296**, `p = 1,98 × 10⁻¹⁸`). Bu bulgu, aşırı GC arka planında bile belirli G/C sonlu kodonlar lehine ek bir translasyonel seçilim etkisinin bulunabileceğine işaret etmektedir.
* **Zayıf veya gözlenmeyen ayrışma (*H. sapiens* ve *P. falciparum*):** *H. sapiens*'te ribozomal ve diğer genlerin `CAI` dağılımları büyük ölçüde örtüşmektedir (0,7769 vs. 0,7692; `p = 0,0882`, istatistiksel olarak anlamsız). Bu sonuç, memelilerde etkin popülasyon büyüklüğünün ($N_e$) görece düşük olması nedeniyle tekil eş anlamlı kodonlar üzerindeki zayıf seçilimin genetik sürüklenme karşısında sınırlı kalabileceği görüşüyle uyumludur. *P. falciparum*'da ise ribozomal genler diğer genlerden daha yüksek `CAI` göstermemektedir (0,7106 vs. 0,7185; fark −0,0079, `p = 0,0457`); bu durum aşırı AT-zengin bileşimsel baskının genom genelindeki kodon kullanımını büyük ölçüde domine edebileceğini düşündürmektedir.

![Beş Organizmada CAI Dağılımları](results/figures/bes_organizma_cai_dagilimi.png)

---

## 4. ENC ve CAI Sonuçlarının Birlikte Anlamı

`ENC` bir genin eş anlamlı kodonları ne kadar tek yönlü kullandığını referanssız ölçer, ancak bu yanlılığın **mutasyonel baskıdan mı yoksa seçilimden mi** kaynaklandığını tek başına ayırt etmez. `CAI` ise genin, kendi organizmasının ribozomal referans genlerine olan kodon uyumunu ölçer.

Bu iki metriğin birlikte değerlendirilmesi önemli bir yöntemsel noktayı öne çıkarır: **Genel `CAI` ortalamasının yüksek olması, tek başına güçlü translasyonel seçilim göstergesi değildir.** Örneğin *H. sapiens* (0,7693) ve *P. falciparum* (0,7184), genel `CAI` ortalaması bakımından *S. cerevisiae* (0,2284) ve *E. coli*'den (0,4245) daha yüksek görünmektedir. Bu durum, insan ve sıtma parazitinde güçlü seçilim olmasından ziyade, ribozomal genlerle diğer genlerin benzer kodon kullanım profillerine sahip olmasıyla açıklanabilir; referans set genom ortalamasına benzediğinde çoğu gen yüksek `CAI` değeri almakta ve iki grup arasındaki fark (ΔCAI) sıfıra yaklaşmaktadır.

Buna karşılık *S. cerevisiae* ve *E. coli*'de ribozomal genlerin daha dar ve özelleşmiş bir kodon setinde yoğunlaşması, diğer genlerin referanstan uzaklaşmasına (düşük `CAI_diger`) ve ribozomal–diğer gen farkının büyümesine yol açmaktadır. *S. coelicolor* ise her iki etkinin birlikte gözlenebildiği bir ara örüntü sergilemektedir: düşük `ENC` değeri büyük ölçüde aşırı GC bileşimsel baskısıyla ilişkili görünmekle birlikte, ribozomal genlerdeki anlamlı `CAI` artışı bu arka plan üzerinde ek bir translasyonel seçilim etkisine işaret etmektedir. Kesin nedensel çıkarımlar için bu dizi tabanlı bulguların tRNA gen kopya sayıları ve doğrudan gen ifade (transkriptom/proteom) verileriyle birlikte değerlendirilmesi gerekmektedir.
