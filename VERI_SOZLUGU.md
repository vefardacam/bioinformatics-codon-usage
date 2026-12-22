# Grup 5 veri sözlüğü

## 1. Üye A — E. coli K-12 MG1655

Bu bölüm 19 Aralık kontrolündeki dosyaları tanımlar. Dosya adları depo köküne göredir. CSV dosyalarında ayraç virgüldür. Bir tabloyu okurken ilk satırdaki sütun adlarını kullanın.

### Kaynaklar ve kalite kontrolü

[NCBI RefSeq GCF_000005845.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000005845.2/) derlemesi ASM584v2, kromozom erişimi NC_000913.3. `ecoli_CDS.fna` dosyasının indirme tarihi 14 Kasım 2026 (ekip beyanı).

| Dosya | İçerik |
|---|---|
| `ecoli_CDS.fna` | Protein kodlayan 4.318 ham CDS kaydı |
| `genomic.gff` | Gen anotasyonları ve psödogen işaretleri |
| `GCF_000005845.2_ASM584v2_genomic.fna` | Genom GC hesabının dizisi |
| `ecoli_qc_sonuclari.csv` | Her girdi kaydının kontrol sonucu |
| `ecoli_CDS_temiz.fna` | Kontrolden geçen 4.291 CDS |
| `results/tables/ecoli_filtre_akisi.csv` | Belirsiz baz aşamasını da gösteren sıralı eleme tablosu |

| Sütun | Tür veya birim | Anlam |
|---|---|---|
| `gen_id` | Metin | FASTA kaydının kimliği. Satırları birleştirirken bu değeri koruyun. |
| `locus_tag` | Metin | Anotasyondaki lokus etiketi. QC raporunda bulunamazsa boş kalabilir. |
| `uzunluk` | Tam sayı, baz | Girdi dizisinin toplam uzunluğu |
| `durum` | Kategori | QC raporunda GECTI veya UYARI |
| `nedenler` | Metin | Birden çok gerekçe noktalı virgülle ayrılır. Geçen kayıtta boştur. |
| `asama` | Metin | Başlangıç veya uygulanan filtre |
| `cikarilan`, `kalan` | Tam sayı, kayıt | O aşamada ilk kez elenen ve işlem sonunda kalan kayıt sayıları |

Akış tablosunda her kayıt ilk elendiği aşamada bir kez sayılır. 18 psödogen, 6 başlangıç ve 3 iç stop uyarısı toplam 27 kaydın elenmesine yol açtı. Kalan oranı %99,37 oldu. Bu sonuç E. coli için doğrulandı.

### Kodon sayımları ve ölçümler

`ecoli_kodon_sayimlari.csv` lokus etiketini de saklar. [Dört sütunlu ortak tablo](results/tables/ecoli_kodon_ortak.csv) her CDS için gözlenmeyen kodonlara da sıfır yazar. Bir satırın anahtarı `organizma + gen_id + kodon` birleşimidir.

| Sütun | Tür veya birim | Anlam |
|---|---|---|
| `organizma` | Metin | Bu tabloda E_coli_K12_MG1655 |
| `kodon` | Üç harf | DNA kodonu |
| `sayi` | Negatif olmayan tam sayı | İlgili CDS içindeki tekrar sayısı. Son stop dahildir. |
| `toplam_sayi` | Tam sayı | Kodonun tüm temiz kayıtlardaki sayısı |
| `frekans`, `yuzde` | Oran ve yüzde | `ecoli_kodon_frekanslari.csv` içinde tüm kodonlara oran ve bu oranın 100 katı |
| `aminoasit`, `RSCU` | Tek harf ve birimsiz oran | `ecoli_rscu.csv` içinde amino asit ve eş anlamlı kodonların eşit kullanımına göre göreli sıklık. Stoplar hariçtir. |
| `GC`, `GC1`, `GC2`, `GC3` | Yüzde | `ecoli_gc_sonuclari.csv` içinde her CDS'nin tamamı ve sırasıyla üç kodon konumundaki G+C yüzdesi |

**Satır sayısı ile kodon toplamı farklıdır.** 4.291 × 64 = 274.624 veri satırı vardır. `sayi` toplamı 1.330.151 olup bunun 4.291'i son stop kodonudur.

Kökteki `ecoli_gc_analizi.py` son stopu dahil eder ve genel konum yüzdelerini baz sayısıyla ağırlıklandırır. Aşağıdaki genel şemada stop hariç tutulur. Türler karşılaştırılırken aynı stop kuralı ve ortalama yöntemi kullanılmalıdır.

### E. coli karşılaştırma dosyaları

`results/tables/ecoli_gc_ortak.csv` içindeki `Organizma` tür etiketidir. `Gen_ID` sayım tablosundaki `gen_id` ile eşleşir. `CDS_GC`, `GC1`, `GC2`, `GC3` son stop hariç yüzde değerleridir. `ecoli_gc_ozet.csv` her ölçüm için gen sayısı, eşit ağırlıklı ortalama, ortanca ve örneklem standart sapması (yüzde puanı) verir.

### Beş türün ortak filtre akışı

[Ortak filtre tablosunda](results/tables/ortak_filtre_akisi.csv) her satır bir organizmayı gösterir. Sayıların birimi CDS kaydıdır.

- `ham` ilk kayıt sayısıdır. `on_ayrim` mayada mitokondri, insanda MANE eşleştirmesi dışında kalan kayıtları gösterir.
- `qc_girdi = ham − on_ayrim`. `psodogen`, `belirsiz_baz`, `uzunluk`, `baslangic`, `stop` (son stop yok) ve `ic_stop` ayrı eleme sayılarıdır. Çoklu uyarılar bir defa sayılır.
- `qc_elenen` altı eleme sütununun toplamıdır. `kalan = qc_girdi − qc_elenen`.
- `kaynak` sayının hangi dosyadan geldiğini, `kapsam` hangi aşamaların yeniden çalıştırıldığını belirtir. `ortak_filtre_taslak.csv` önceki sürümdür.

## 2. Grup analizlerinde kullanılan genel alanlar

| Alan | Tür | Birim veya değer | Tanım |
|---|---|---|---|
| `organism_key` | Metin (`str`) | `plasmodium`, `yeast`, `human`, `ecoli`, `streptomyces` | Kısa organizma anahtarı |
| `organism` | Metin (`str`) | — | Tam akademik organizma etiketi |
| `gene_id` | Metin (`str`) | — | Benzersiz gen/transkript kimliği |
| `gene_symbol` | Metin (`str`) | — | Gen sembolü (varsa) |
| `is_ribosomal` | Mantıksal (`bool`) | `True` / `False` | Sitoplazmik/çekirdek ribozomal protein geni mi? |
| `length_bp` | Tam sayı (`int`) | baz çifti (bp) | Stop kodonu dâhil toplam CDS uzunluğu (3'ün katı) |
| `n_codons` | Tam sayı (`int`) | kodon sayısı | Stop kodonu hariç anlamlı kodon (= amino asit) sayısı |
| `gc_cds` | Ondalıklı (`float`) | `%` (0–100) | Stop hariç CDS'in toplam G+C oranı |
| `gc1`, `gc2`, `gc3` | Ondalıklı (`float`) | `%` (0–100) | 1., 2. ve 3. kodon pozisyonlarındaki G+C oranları |
| `gc12` | Ondalıklı (`float`) | `%` (0–100) | $(GC1 + GC2) / 2$; nötralite grafiği y-ekseni |
| `enc` | Ondalıklı (`float`) | 20.0–61.0 | Wright (1990) Etkin Kodon Sayısı ($\ge 50$ kodonlu genlerde) |
| `cai` | Ondalıklı (`float`) | 0.0–1.0 | Sharp & Li (1987) Kodon Adaptasyon İndeksi (ribozomal referans) |
| `garp_pct` | Ondalıklı (`float`) | `%` (0–100) | GC-zengin kodonlu amino asitlerin (Gly, Ala, Arg, Pro) oranı |
| `fymink_pct` | Ondalıklı (`float`) | `%` (0–100) | AT-zengin kodonlu amino asitlerin (Phe, Tyr, Met, Ile, Asn, Lys) oranı |
| `asn_pct`, `lys_pct` | Ondalıklı (`float`) | `%` (0–100) | Genin Asparajin (N) ve Lizin (K) yüzdesi |
| `has_poly_asn5` | Mantıksal (`bool`) | `True` / `False` | Proteinde $\ge 5$ ardışık Asparajin (`NNNNN+`) tekrarı var mı? |
| `max_asn_run` | Tam sayı (`int`) | amino asit | Proteindeki en uzun kesintisiz Asparajin dizisi uzunluğu |

---

## 3. Sonuç Tabloları (`results/tables/`)

| Dosya | İçerik |
|---|---|
| `01_filtre_akis_tablosu.csv` | Her organizma için ham kayıt sayısı, kural bazında elenen sayılar ve temiz kayıt korunma oranı |
| `02_organizma_kodon_rscu.csv` | 61 anlamlı kodon × 5 organizma için tüm genler RSCU, ribozomal genler RSCU ve $\Delta$RSCU |
| `03_organizma_ozet_istatistikler.csv` | Organizma bazında GC, GC1/2/3, ENC, CAI, Mann-Whitney U $p$-değeri, GARP/FYMINK ve nötralite eğimi |
| `04_amino_asit_bilesimi_ve_gc_korelasyon.csv` | 20 amino asidin 5 organizmadaki frekansı, kodon GC12 oranı, CDS GC ile Pearson $r$, Spearman $\rho$ ve eğimi |
| `05_key_findings_summary.json` | Rapor ve sunumun doğrudan okuduğu doğrulanmış anahtar istatistikler ve bonus kodon optimizasyonu sonucu |

## Beş Organizma Karşılaştırmalı Analiz Çıktıları

### Dosya Konumları

| Dosya Adı | Konum | İçerik |
| :--- | :--- | :--- |
| `bes_organizma_enc_cai_ozet.csv` | `results/tables/` | Beş organizmadaki filtrelenmiş tüm genlerin ENC, GC, GC3, GC3s ve CAI değerleri |
| `bes_organizma_karsilastirma_ozet.csv` | `results/tables/` | Organizma bazında gen sayısı ve temel ortalama metriklerin özeti |
| `bes_organizma_cai_istatistik.csv` | `results/tables/` | Ribozomal ve diğer genler arasındaki CAI farkları ve Mann–Whitney U testi sonuçları |
| `bes_organizma_enc_gc3s_karsilastirma.png` | `results/figures/` | Beş organizma için ENC–GC3s dağılımları ve Wright eğrisi karşılaştırması |
| `bes_organizma_cai_dagilimi.png` | `results/figures/` | Ribozomal ve diğer genlerin CAI yoğunluk histogramları ile kutu grafiği |

### Sütun Tanımları

#### `bes_organizma_enc_cai_ozet.csv`
- `organizma`: Analiz edilen organizma adı (*P. falciparum* 3D7, *S. cerevisiae* S288C, *E. coli* K-12, *H. sapiens* MANE, *S. coelicolor* A3(2)).
- `gen_id`: İlgili CDS veya transkript kimliği.
- `ribozomal_mi`: Genin referans ribozomal protein setinde yer alıp almadığı (`True` / `False`).
- `uzunluk_bp`: Filtrelenmiş CDS dizisinin baz çifti cinsinden toplam uzunluğu.
- `GC`: Son durdurma (stop) kodonu hariç kodlayıcı dizideki G+C oranı (`0–1`).
- `GC3`: Durdurma kodonu hariç tüm kodonların üçüncü pozisyonundaki G+C oranı (`0–1`).
- `GC3s`: Başlangıç/durdurma kodonları ve tek kodonlu amino asitler (Met, Trp) hariç eş anlamlı kodonların üçüncü pozisyonundaki G+C oranı (`0–1`).
- `ENC`: Wright (1990) yöntemiyle hesaplanan Etkin Kodon Sayısı (`20–61`).
- `CAI`: Her organizmanın kendi ribozomal protein genleri referans alınarak hesaplanan Kodon Uyum İndeksi (`0–1`).

#### `bes_organizma_karsilastirma_ozet.csv`
- `Organizma`: Organizma etiketi.
- `Gen`: Filtrelemeden geçen toplam gen sayısı.
- `Ribo`: Referans olarak seçilen ribozomal gen sayısı.
- `GC3s_ort(%)`: Ortalama GC3s yüzdesi.
- `ENC_ort` / `ENC_ribo`: Tüm genler ve ribozomal genler için ortalama ENC değerleri.
- `CAI_genel` / `CAI_ribo`: Tüm genler ve ribozomal genler için ortalama CAI değerleri.

#### `bes_organizma_cai_istatistik.csv`
- `Organizma`, `Gen_sayisi`, `Ribo_sayisi`: Organizma adı, toplam gen sayısı ve ribozomal gen sayısı.
- `CAI_genel_ort`, `CAI_diger_ort`, `CAI_diger_medyan`: Genel ve ribozomal olmayan genlerin CAI ortalama/medyan değerleri.
- `CAI_ribo_ort`, `CAI_ribo_medyan`: Ribozomal genlerin CAI ortalama/medyan değerleri.
- `Fark_ribo_diger`: Ribozomal ve diğer genlerin ortalama CAI farkı (`CAI_ribo_ort - CAI_diger_ort`).
- `MWU_p`: İki yönlü Mann–Whitney U testi p-değeri.

### Üye D (Semanur) – Nihai Dosyalar

| Dosya | Açıklama |
| --- | --- |
| `streptomyces_CDS_temiz.fna` | *S. coelicolor* A3(2) (`GCF_000203835.1`) temizlenmiş 7.959 CDS dizisi (nihai sürüm; `ortak_qc.py` çıktısıyla birebir aynı). |
| `scripts/bes_organizma_enc_cai_analiz.py` | Beş organizmada aynı başlangıç kodonu (`s[3:-3]`) ve ENC eksik-veri kuralıyla çalışan, taşınabilir karşılaştırmalı analiz betiği (nihai sürüm). |
| `results/tables/streptomyces_qc_sonuclari.csv` | Ham *S. coelicolor* CDS ve GFF verisi üzerinde `ortak_qc.py --profil streptomyces` kalite kontrol sonuç tablosu (nihai sürüm). |
| `results/tables/streptomyces_ribozomal_genler.csv` | *S. coelicolor* CAI referansında kullanılan 63 yapısal ribozomal genin listesi ve metrikleri (nihai sürüm). |
| `results/tables/bes_organizma_ribozomal_genler.csv` | Beş organizmanın CAI referansında kullanılan tüm yapısal ribozomal genlerin birleştirilmiş listesi (nihai sürüm). |
| `results/tables/bes_organizma_enc_cai_ozet.csv` | Beş organizmada gen bazlı GC, GC3, GC3s, ENC ve CAI tablosu (nihai sürüm). |
| `results/tables/bes_organizma_karsilastirma_ozet.csv` | Beş organizmanın özet istatistikleri (gen sayısı, ribozomal gen sayısı, ortalama GC3s, ENC ve CAI; nihai sürüm). |
| `results/tables/bes_organizma_cai_istatistik.csv` | Beş organizmada ribozomal ve diğer genlerin CAI ortalama/medyan farkları ile Mann–Whitney U test sonuçları (nihai sürüm). |
| `results/figures/bes_organizma_enc_gc3s_karsilastirma.png` | Beş organizma ENC–GC3s ve Wright eğrisi karşılaştırma grafiği (nihai sürüm). |
| `results/figures/bes_organizma_cai_dagilimi.png` | Beş organizma CAI dağılım ve kutu grafiği (nihai sürüm). |
| `Docs/streptomyces_ortak_qc_ve_surumler.md` | *S. coelicolor* indirme tarihi, yazılım/kütüphane sürümleri, `ortak_qc.py` özeti ve GC3s gerekçesi belgesi (nihai sürüm). |
