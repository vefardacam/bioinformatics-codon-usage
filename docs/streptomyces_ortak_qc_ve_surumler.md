# Üye D (Semanur) – Streptomyces coelicolor Ortak QC, Sürüm ve Uyumluluk Kaydı

- **Kontrol ve yeniden indirme tarihi:** 2026-12-22 12:14 UTC+3
- **NCBI CDS kaynağı:** https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/203/835/GCF_000203835.1_ASM20383v1/GCF_000203835.1_ASM20383v1_cds_from_genomic.fna.gz
- **NCBI GFF kaynağı:** https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/203/835/GCF_000203835.1_ASM20383v1/GCF_000203835.1_ASM20383v1_genomic.gff.gz
- **Kullanılan profil:** `ortak_qc.py --profil streptomyces` (başlangıç kodonları: `ATG`, `GTG`, `TTG`; bitiş kodonları: `TAA`, `TAG`, `TGA`)

## Yazılım ve Kütüphane Sürümleri
- Python: `3.13.18`
- İşletim sistemi: `Linux-6.6.159+-x86_64-with-glibc2.39`
- biopython: `1.89`
- numpy: `2.4.6`
- pandas: `2.2.3`
- matplotlib: `3.10.0`
- scipy: `1.16.3`

## `ortak_qc.py` Sonuç Özeti
- Toplam CDS: **8188**
- Uyarılı (elenen) CDS (`UYARI`): **229**
- Kontrolleri geçen CDS (`GECTI`): **7959**
- Uyarı neden dağılımı: `{'psodogen': 192, 'baslangic': 111, 'stop': 90, 'uzunluk': 75, 'ic_stop': 13}`
- Depodaki `streptomyces_CDS_temiz.fna` kayıt sayısı: **7959** (sadece repoda: 0, sadece ortak_qc çıktısında: 0)

## Başlangıç Kodonu ve ENC Tutarlılık Düzeltmesi
- Güncellenen `scripts/bes_organizma_enc_cai_analiz.py` betiğinde *S. coelicolor* artık eski CSV'den okunmamakta; `streptomyces_CDS_temiz.fna` dosyasından okunarak diğer dört organizmayla aynı `analyze_organism()` ve `calc_enc()` fonksiyonlarına girmektedir.
- **Başlangıç kodonu kuralı:** Beş organizmada da başlangıç kodonu `ENC`, `GC3s`, `CAI` ve ribozomal referans kodon sayımından hariç tutulmaktadır (`codons_body = s[3:-3]`).
- **ENC eksik-veri kuralı:** `n < 2` veya `f_hat <= 0` olan kodon aileleri ortalamadan çıkarılmakta; 3-katlı dejeneratif aile (`Ile`) eksikse `0.5 * (fb[2] + fb[4])` ile doldurulmakta; hâlâ eksik kalan sınıf varsa `1 / k` yedek değeri kullanılıp sonuç `[20, 61]` aralığına sınırlandırılmaktadır.
- Eski CSV (`streptomyces_enc_cai_ozet.csv`): gen=7959, ribo=63, GC3s=92.29%, ENC=31.72, CAI=0.6277
- Yeni uyumlu hesap (`streptomyces_CDS_temiz.fna`): gen=7959, ribo=63, GC3s=92.29%, ENC=31.58, CAI=0.6254

## GC3 Yerine GC3s Kullanımının Gerekçesi
Wright (1990) eğrisi teorik olarak yalnızca eşanlamlı (sinonim) kodon kullanımına sahip amino asitlerdeki üçüncü baz GC oranına (GC3s) göre tanımlanmıştır. Standart GC3 hesabına Met (`ATG`) ve Trp (`TGG`) gibi eşanlamlı kodonu bulunmayan amino asitler ile başlangıç/bitiş kodonları da dahil olabildiğinden, ENC–GC3s karşılaştırmasında yöntemsel tutarlılık için eşanlamlı kodonlarla hesaplanan GC3s kullanılmıştır.

## Feyza İçin Paylaşılacak Ribozomal Gen Listeleri
- `results/tables/streptomyces_ribozomal_genler.csv`
- `results/tables/bes_organizma_ribozomal_genler.csv`