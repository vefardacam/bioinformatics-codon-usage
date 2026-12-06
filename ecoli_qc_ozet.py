
from pathlib import Path
from Bio import SeqIO

dosya = Path(__file__).resolve().parent / "ecoli_CDS.fna"

baslangiclar = {"ATG", "GTG", "TTG"}
stoplar = {"TAA", "TAG", "TGA"}

toplam = 0
psodogenler = set()
diger_sorunlular = set()

for kayit in SeqIO.parse(str(dosya), "fasta"):
    toplam += 1
    dna = str(kayit.seq).upper()
    baslik = kayit.description.lower()
    gen_id = kayit.id

    # Psödogen kontrolü
    psodogen = (
        "pseudo=true" in baslik
        or "pseudogene=" in baslik
        or "[pseudo]" in baslik
    )

    if psodogen:
        psodogenler.add(gen_id)

    # Uzunluk kontrolü
    uzunluk_hatasi = len(dna) % 3 != 0

    # Başlangıç ve stop kontrolü
    baslangic_hatasi = dna[:3] not in baslangiclar
    stop_hatasi = dna[-3:] not in stoplar

    # İç stop kodonu kontrolü
    ic_stop_hatasi = False

    if len(dna) % 3 == 0:
        kodonlar = [
            dna[i:i+3]
            for i in range(0, len(dna), 3)
        ]

        ic_stop_hatasi = any(
            k in stoplar for k in kodonlar[:-1]
        )

    if (
        uzunluk_hatasi
        or baslangic_hatasi
        or stop_hatasi
        or ic_stop_hatasi
    ):
        diger_sorunlular.add(gen_id)

# Aynı kayıtları tekrar sayma
tum_sorunlular = psodogenler | diger_sorunlular

print("E. coli QC Ön Değerlendirme")
print("--------------------------")
print("Toplam CDS:", toplam)
print("Psödogen işaretli:", len(psodogenler))
print("Diğer QC uyarıları:", len(diger_sorunlular))
print("Her iki grupta bulunan:",
      len(psodogenler & diger_sorunlular))
print("Benzersiz uyarılı CDS:",
      len(tum_sorunlular))
print("Uyarı vermeyen CDS:",
      toplam - len(tum_sorunlular))
