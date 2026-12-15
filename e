# Grup 5 — Genetik Kodun Lehçeleri: Bakteri, Maya, Sıtma Paraziti ve İnsanda Kodon Kullanım Yanlılığı
# Genetik Kodun Lehçeleri: Bakteri, Maya, Sıtma Paraziti ve İnsanda Kodon Kullanım Yanlılığı
**Ders:** MBG403 Biyoinformatik (2026–2027 Güz Dönemi)  
**Kurum:** Sivas Cumhuriyet Üniversitesi · Fen Fakültesi · Moleküler Biyoloji ve Genetik  
**Odak:** **Üye E** — *Plasmodium falciparum* 3D7 (uç AT genomu) ve 5 organizma arası GC–amino asit bileşimi analizi
![Ders](https://img.shields.io/badge/Ders-MBG403%20Biyoinformatik-0f6fb8)
![Grup](https://img.shields.io/badge/Grup-Grup%205%20%C2%B7%20%C3%9Cye%20E-c0392b)
![Python](https://img.shields.io/badge/Python-3.12-3776ab)
![Veri](https://img.shields.io/badge/Veri-NCBI%20RefSeq%20%26%20MANE%20v1.5-16a085)
**Sivas Cumhuriyet Üniversitesi · Fen Fakültesi · Moleküler Biyoloji ve Genetik Bölümü**  
**Dönem:** 2026–2027 Güz Dönemi  
**Üye E Uzmanlık Odağı:** *Plasmodium falciparum* 3D7 (uç AT genomu) ve GC içeriğinin amino asit seçimine etkisi
---
## 1. Proje Özeti
## Proje Özeti
Bu depo, genomik GC içeriği bakımından geniş bir evrimsel yelpazeyi kapsayan beş organizmada (*Plasmodium falciparum* 3D7, *Saccharomyces cerevisiae* S288C, *Homo sapiens* GRCh38 MANE Select, *Escherichia coli* K-12 MG1655 ve *Streptomyces coelicolor* A3(2)) protein kodlayan dizilerin (CDS) indirilmesi, ortak kalite kontrolü (QC), kodon kullanım yanlılığı (GC1/2/3, RSCU, Wright ENC, ribozomal CAI) ve **GC içeriğinin amino asit seçimine etkisi (GARP vs. FYMINK ve poli-Asparajin tekrarları)** analizlerinin tamamını tekrarlanabilir Python betikleri ve Jupyter/Colab defteriyle sunar.
Standart genetik kod dejeneredir: 18 amino asit birden fazla eş anlamlı kodonla kodlanırken yalnızca Metiyonin (`ATG`) ve Triptofan (`TGG`) tek kodonludur. Ancak canlılar eş anlamlı kodonları eşit olasılıkla kullanmaz; bu yanlılık **genomik mutasyon basıncını (GC/AT yanlılığı)**, **hücresel tRNA havuzunu** ve **gen ifade düzeyini** yansıtır.
## 2. Grup Üyeleri ve Rol Dağılımı
Bu proje, genom GC içeriği **%19,3'ten %72,1'e** uzanan beş model organizmanın protein kodlayan dizilerini (CDS) resmi NCBI RefSeq ve MANE Select kaynaklarından indirip ortak bir kalite kontrol (QC) boru hattıyla temizler; **GC1/GC2/GC3**, **RSCU**, **Wright (1990) ENC**, **Sharp & Li (1987) CAI** ve **20 amino asitlik proteom bileşimi (GARP vs. FYMINK)** analizlerini tamamen tekrarlanabilir Python koduyla gerçekleştirir.
---
## Veri Kaynakları ve Filtre Akış Özeti
