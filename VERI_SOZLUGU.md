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
