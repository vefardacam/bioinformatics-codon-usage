# Grup 5 veri sözlüğü

## 1. Üye A — E. coli K-12 MG1655

Bu bölüm 19 Aralık kontrolündeki dosyaları tanımlar. Dosya adları depo köküne göredir. CSV dosyalarında ayraç virgüldür. Bir tabloyu okurken ilk satırdaki sütun adlarını kullanın.

### Kaynaklar ve kalite kontrolü

[NCBI RefSeq GCF_000005845.2](https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000005845.2/) derlemesi ASM584v2, kromozom erişimi NC_000913.3. İndirme tarihi henüz doğrulanmadı.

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

### Ortak filtre taslağı

[Ortak taslakta](results/tables/ortak_filtre_taslak.csv) `organizma` tür etiketidir. `girdi`, `elenen` ve `kalan` kayıt sayılarını, `kaynak` sayıları sağlayan dosyayı, `durum` doğrulama notunu gösterir. Boş hücre veri beklendiğini belirtir. Mayada 19 mitokondri kaydı ayrıldıktan sonraki 6.008 kayıt esas alınır. İnsan satırı MANE seçimi sonrası bildirilen 19.293 girdiyi gösterir ve kaynak dosyalarla doğrulanmayı bekler.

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
