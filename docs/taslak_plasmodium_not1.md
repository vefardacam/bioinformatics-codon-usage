# Grup 5 (Üye E) — *Plasmodium falciparum* 3D7 ve GC İçeriğinin Amino Asit Seçimine Etkisi
# Grup 5 — Genetik Kodun Lehçeleri: *Plasmodium falciparum* 3D7 ve Amino Asit Bileşimi (Üye E)
- **Ders:** MBG403 Biyoinformatik (2026–2027 Güz Dönemi)
- **Kurum:** Sivas Cumhuriyet Üniversitesi, Fen Fakültesi, Moleküler Biyoloji ve Genetik
- **Ana Proje:** Genetik Kodun Lehçeleri: Bakteri, Maya, Sıtma Paraziti ve İnsanda Kodon Kullanım Yanlılığı
- **Üye E Sorumluluğu:**  — *Plasmodium falciparum* 3D7 veri hattı + 5 organizma arası amino asit bileşimi analizi
- **Üye E Sorumlusu:** 
## Proje Özeti
## Üye E – *Plasmodium* ve Amino Asit Bileşimi
Genetik kodun dejenereliği nedeniyle 18 amino asit birden fazla eş anlamlı kodonla kodlanır. Ancak mutasyon basıncı uç noktalara ulaştığında — örneğin genom GC içeriği **%19,3** olan sıtma paraziti *Plasmodium falciparum* 3D7 ile genom GC içeriği **%72,1** olan *Streptomyces coelicolor* A3(2) arasında — nükleotit yanlılığı yalnızca üçüncü (wobble) kodon pozisyonunu (`GC3`) değil, birinci ve ikinci pozisyonlar (`GC1`, `GC2`) üzerinden **proteinlerin amino asit bileşimini** de doğrudan şekillendirir.
### Veri Kaynağı
Bu depo, Grup 5 kapsamında beş organizmanın resmi NCBI RefSeq ve MANE Select protein kodlayan dizileri (CDS) üzerinde yürütülen ortak kalite kontrol (QC), kodon kullanım yanlılığı (`GC1/2/3`, `RSCU`, `ENC`, `CAI`) ve özellikle **Üye E** odağındaki **GC–amino asit seçimi (GARP vs. FYMINK)** ile ***P. falciparum* poli-Asparajin (poly-Asn)** analizlerini tekrarlanabilir Python betikleri ve Jupyter/Colab defteriyle sunar.
- **Organizma:** *Plasmodium falciparum* 3D7
- **Veri tabanı:** NCBI RefSeq
- **Assembly:** `GCF_000002765.6` (`GCF_000002765.6_GCA_000002765`)
- **Veri türü:** CDS FASTA (`cds_from_genomic.fna.gz`)
- **İndirme tarihi:** 2026-12-08 (18:10:29 UTC)
- **Kaynak bağlantısı:** [NCBI RefSeq CDS FASTA](https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/002/765/GCF_000002765.6_GCA_000002765/GCF_000002765.6_GCA_000002765_cds_from_genomic.fna.gz)
## Veri Kaynakları ve Ortak QC Özeti
### Görev Kapsamı
Ham veriler `scripts/01_download_data.py` ile **08.12.2026** tarihinde resmi NCBI FTP sunucularından indirilmiş, `data/raw/` klasöründe değiştirilmeden saklanmış ve SHA-256 doğrulama özetleri [`data/raw/download_manifest.json`](data/raw/download_manifest.json) dosyasına kaydedilmiştir.
- *Plasmodium* veri setinin incelenmesi
- Kalite kontrol sonuçlarının belgelenmesi
- Amino asit bileşiminin karşılaştırılması
- GARP ve FYMINK gruplarının incelenmesi
- GC içeriği ile amino asit bileşimi arasındaki ilişkinin değerlendirilmesi
