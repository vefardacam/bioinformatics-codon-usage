
from pathlib import Path

# DNA dosyamız
dosya = Path(__file__).resolve().parent / "ecoli_CDS.fna"

# Dosyanın mevcut olup olmadığını kontrol et
if not dosya.exists():
    print("HATA: DNA dosyası bulunamadı!")
else:
    print("DNA dosyası başarıyla bulundu!")

    cds_sayisi = 0

    with open(dosya, "r", encoding="utf-8") as f:
        for satir in f:
            if satir.startswith(">"):
                cds_sayisi += 1

    print("Toplam CDS kaydı:", cds_sayisi)
