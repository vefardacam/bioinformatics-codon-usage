# *Plasmodium falciparum* 3D7 Bireysel Kalite Kontrol Raporu

- **Hazırlayan:** Nur Şimşek (`nur_simsek`)
- **Ders / Grup:** MBG403 Biyoinformatik · Grup 5
- **Organizma:** *Plasmodium falciparum* 3D7
- **Kaynak / Assembly:** NCBI RefSeq · `GCF_000002765.6` (`GCF_000002765.6_GCA_000002765`)
- **Ham Veri İndirme Tarihi:** 2026-12-08
- **Kaynak Bağlantısı:** https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/002/765/GCF_000002765.6_GCA_000002765/GCF_000002765.6_GCA_000002765_cds_from_genomic.fna.gz
- **Rapor Oluşturma Tarihi:** 2026-12-19 16:50
- **Kullanılan Betik:** `scripts/plasmodium_kalite_kontrol.py`

---

## 1. Kalite Kontrol ve Filtre Akış Özeti

*Plasmodium falciparum* 3D7 genomuna ait **5,356** ham CDS kaydının **5,352** adedi (**%99.93**) tüm kalite kontrol kriterlerini karşılamıştır. Toplam **4** CDS kaydı, kodlama dizisi içerisinde erken durdurma (iç stop) kodonu bulunması nedeniyle analiz dışında bırakılmıştır. Psödogen, belirsiz baz (`N`), geçersiz uzunluk/okuma çerçevesi, geçersiz başlangıç ve geçersiz sonlandırma kodonu kriterleri kapsamında herhangi bir kayıt elenmemiştir.

| Kontrol Adımı | Elenen / Kalan Sayı | Oran (%) |
| --- | ---: | ---: |
| Başlangıç ham CDS kaydı | 5,356 | 100,00 |
| Psödogen (`pseudo=true`) | 0 | 0.00 |
| Belirsiz baz (`N` veya `A/T/G/C` dışı) | 0 | 0.00 |
| Uzunluk / okuma çerçevesi (3'ün katı değil veya <6 bp) | 0 | 0.00 |
| Geçersiz başlangıç kodonu (`ATG/GTG/TTG` dışı) | 0 | 0.00 |
| Geçersiz sonlandırma kodonu (`TAA/TAG/TGA` dışı) | 0 | 0.00 |
| İç stop kodonu bulunan kayıtlar | 4 | 0.07 |
| **Temiz analiz-hazır CDS kaydı** | **5,352** | **99.93** |

---

## 2. N İçeriği, Okuma Çerçevesi ve Başlangıç/Stop Dağılımı

- **Ham veri toplam `N` (belirsiz baz) sayısı:** 0 (tüm ham dizilerde belirsiz baz oranı **%0,00**)
- **Okuma çerçevesi tutarlılığı:** Temizlenen 5,352 dizinin tamamı 3'ün tam katı uzunluktadır.
- **Başlangıç kodonu dağılımı (temiz CDS):**
  - `ATG`: 5,352 (%100.00)
  - `GTG`: 0 (%0.00)
  - `TTG`: 0 (%0.00)
- **Stop kodonu dağılımı (temiz CDS):**
  - `TAA`: 3,710 (%69.32)
  - `TGA`: 1,112 (%20.78)
  - `TAG`: 530 (%9.90)

---

## 3. Temiz CDS Uzunluk ve GC İstatistikleri

| Metrik | Değer |
| --- | ---: |
| Minimum CDS uzunluğu | 90 bp |
| Medyan CDS uzunluğu | 1,393 bp |
| Ortalama CDS uzunluğu | 2,298.0 bp |
| Maksimum CDS uzunluğu | 30,864 bp |
| Ortalama CDS GC | %25.04 |
| Ortalama GC1 | %32.96 |
| Ortalama GC2 | %24.04 |
| Ortalama GC3 | %18.11 |

---

## 4. Elenen Kayıtların Listesi

| Gen Kimliği (`locus_tag`) | Uzunluk (bp) | Elenme Nedeni |
| --- | ---: | --- |
| `PF3D7_0815000` | 1,056 | İç stop kodonu mevcut |
| `PF3D7_0931200` | 690 | İç stop kodonu mevcut |
| `PF3D7_1403600` | 351 | İç stop kodonu mevcut |
| `PF3D7_1427200` | 405 | İç stop kodonu mevcut |

---

## 5. Üretilen Çıktılar ve Tekrarlanabilirlik

- **Temiz CDS FASTA:** `data/processed/plasmodium_temiz_cds.fna.gz` (3,766,394 bayt)
- **Gen bazlı 64 kodon sayımı:** `results/tables/gen_bazli_64_kodon_sayimi.csv` (911,670 bayt, 5,352 satır × 67 sütun)
- **Yeniden oluşturma komutu:**
  ```bash
  python scripts/plasmodium_kalite_kontrol.py
  ```
