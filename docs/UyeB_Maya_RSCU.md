# Üye B · *Saccharomyces cerevisiae* S288C Kalite Kontrolü, RSCU ve Isı Haritaları

**Görev sorumlusu:** Feyza Ünal (Üye B)  
**Organizma:** *Saccharomyces cerevisiae* S288C  
**Kaynak / Assembly:** NCBI RefSeq `GCF_000146045.2` (R64)

---

## 1. Kalite Kontrol ve Mitokondriyal Ön Ayrım (6.002 vs 6.004 Açıklaması)

- **Ham CDS kaydı:** `6.027` (`GCF_000146045.2_R64_cds_from_genomic (1) (1).fna.gz`)
- **Ön ayrım (mitokondri):** `19` mitokondriyal CDS kaydı (`NC_001224.1`) farklı genetik kod tablosu (maya mitokondriyal kodu) nedeniyle kalite kontrol öncesinde ayrılmıştır.
- **Çekirdek QC girdisi:** `6.008` CDS (`yeast_qc_report.csv`)
- **Elenen kayıtlar:** `6` kayıt (`psodogen;ic_stop`)
- **Nihai temiz çekirdek CDS:** **`6.002`** (`yeast_cds_clean.fna`, `ortak_qc_yeast.py` ve `ortak_qc.py --profil maya` ile birebir doğrulandı).
- **Önceki 6.004 sayısının kaynağı:** Erken grup özetindeki `6.004` sayısı, 19 mitokondriyal kaydın ön ayrıma alınmadan standart genetik kodla taranması sonucu 1 başlangıç ve 16 iç stop uyarısıyla elenip kalan 2 mitokondriyal kaydın çekirdek veri setine dahil olmasından kaynaklanmıştır. Nihai tüm tablolarda (`results/tables/ortak_filtre_akisi.csv`, `03_organizma_ozet_istatistikler.csv`, `results/tables/bes_organizma_karsilastirma_ozet.csv`) mitokondri hariç **`6.002`** değeri esas alınmıştır.

---

## 2. Kodon Sayımları, RSCU ve Isı Haritaları (Nihai Çıktılar)

| Dosya | İçerik |
|---|---|
| `ortak_qc_yeast.py` | Maya çekirdek CDS kalite kontrol ve mitokondriyal ayrım betiği |
| `yeast_qc_report.csv` | 6.008 çekirdek CDS kaydının kalite kontrol raporu (6.002 `GECTI`, 6 `UYARI`) |
| `yeast_cds_clean.fna` | Kontrolden geçen 6.002 temiz çekirdek CDS dizisi |
| `yeast_codon_counts.csv` | Gen bazlı 64 kodon sayımı (geniş format) |
| `yeast_ortak_kodon_sayimi 9.csv` / `yeast_codon_counts_long.csv` | Ortak dört sütunlu uzun format kodon sayımı (`gen_id,organizma,kodon,sayi`) |
| `yeast_kodon_frekanslari33.csv` | 64 kodonun tür genelindeki toplam sayı, frekans ve yüzde dağılımı |
| `yeast_species_rscu11.csv` | *S. cerevisiae* için 61 anlamlı kodonun tür ve gen-ortalaması RSCU değerleri |
| `02_organizma_kodon_rscu.csv` / `bes_organizma_ortak_rscu000.csv` | 5 organizma × 61 anlamlı kodon için tüm genler RSCU, ribozomal genler RSCU ve ΔRSCU |
| `yeast_species_rscu_heatmap 1.png` | Maya tür geneli RSCU ısı haritası |
| `bes_organizma_rscu_heatmap0.png` | Beş organizma karşılaştırmalı RSCU ısı haritası |
| `ribozomal_vs_tum_genler_delta_rscu_heatmap60.png` | Beş organizmada ribozomal − tüm genler ΔRSCU ısı haritası |

---

## 3. Doğrulama Komutu

```powershell
python scripts/dogrula.py
```

`scripts/dogrula.py` ham sıkıştırılmış maya CDS ve GFF dosyalarını `ortak_qc.py --profil maya` üzerinden geçici dizinde yeniden çalıştırır ve `yeast_qc_report.csv` ile `yeast_codon_counts.csv` kimliklerinin birebir eşleştiğini doğrular.
