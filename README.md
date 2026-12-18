# Üye C • İnsan CDS ve GC analizleri

## 1. VS Code ile doğrulama

1. ZIP'i ayıklayın. İçinde kontrol.py bulunan Uye_C klasörünü, Arda_Guncel içindeki Arda_Kontrol ile aynı seviyeye kopyalayın. Uye_C içinde bir Uye_C klasörü daha olmamalı.
2. VS Code → File → Open Folder ile Arda_Guncel'i açın. Terminal → New Terminal seçin.
3. Aşağıdaki komutları PowerShell'de ayrı ayrı çalıştırın.

```powershell
Test-Path .\Uye_C\kontrol.py
python .\Uye_C\kontrol.py
```

İlk komut True vermeli. İkincisi Python 3 ile çalışır. Ek paket gerekmez. Bir hata çıkarsa son satırı okuyun. Başarılı çalıştırmada 19.231 tekil gen, 1.230.784 sayım satırı ve 11.190.111 kodon beklenir. Arşivdeki .gz dosyalarını açmadan bırakın.

## 2. Dosyalar ve hesaplama

| Yol | Kullanım |
|---|---|
| veri/human_mane_clean_cds.fa.gz | Temiz FASTA, her başlıkta ENSG ve ENST temel kimliği |
| veri/human_kodon_sayimlari.csv.gz | gen_id, organizma, kodon, sayi. Sıfırlar ve son stop dahil. pandas.read_csv sıkıştırmayı tanır. |
| veri/human_gc_metrikleri.csv | Kaynaktaki tum_organizmalar_gc_metrikleri.csv yalnız insan içerdiği için adı değiştirildi. Gen başına CDS_GC, GC1, GC2 ve GC3 yüzdeleri. |
| veri/gc_ozet_istatistikler.csv | Ortalama, örneklem standart sapması, ortanca |
| veri/human_genom_gc.csv | A, T, G, C ve N sayıları. GC yüzdesinin paydası yalnız A+C+G+T. |
| veri/human_filtre_akis_tablosu.csv | Özgün filtre sayıları |
| sonuclar/insan_filtre_akisi.csv | Ham girdiden başlayarak ilk elenme nedenlerine göre aşamalı tablo |
| sonuclar/mane_karsilastirma.csv.gz | Sürümlü MANE transkriptleri, karşılık gelen RefSeq kimlikleri ve dizi karşılaştırması |
| sonuclar/*.png | İnsan grafiklerini gösterir. Hata çubukları ±1 standart sapmadır. |

## 3. Bulgular ve sınırlar

[Ensembl GRCh38](https://www.ensembl.org/Homo_sapiens/Info/Index) için bildirilen 382.428 ham kaydın 19.293'ü MANE Select temel kimlik filtresini geçti. Bu aşamada 363.135 kayıt ayrıldı. Uzunluk (1), başlangıç (37) ve iç stop (24) nedeniyle 62 kayıt daha elendi. Geriye 19.231 tekil gen kaldı. Seçimden önceki ve sonraki elenmeler farklı aşamalardır.

[NCBI MANE](https://www.ncbi.nlm.nih.gov/refseq/MANE/) v1.5 özet listesinde 19.363 farklı Select eşleşmesi var. Kaynak kod ENST sürüm ekini kaldırdığı için 19.293 sayısı sürüm doğrulaması anlamına gelmez. Ayrı kontrolde 19.231 temiz kaydın tamamı, aynı MANE sürümündeki karşılık gelen RefSeq CDS dizisiyle birebir eşleşti. Dosyada olmayan ham satırların hangi nedenle eksik olduğu çıkarılamaz. Yeni kod temel kimlikle seçim yapar, sürüm farkını ayrıca raporlar ve tekrarlanan gen veya gen-transkript uyuşmazlığı saptarsa durur. Psödogen taraması başlıktaki açık etiketlerle sınırlıdır.

Gen başına eşit ağırlıklı ortalamalar CDS GC %53,08, GC1 %56,26, GC2 %42,73 ve GC3 %60,26. Son stop bu hesaplardan çıkarıldı. GC3 standart sapması 16,60 yüzde puanı, ortancası %60,92. GC3 dağılımı tek başına izokor etkisini kanıtlamaz. Genom GC değeri bildirilen baz sayılarından %40,8690 olarak hesaplandı. Ham genom ve ham CDS bu pakette bulunmadığı için ilk seçim ve genom sayımı baştan doğrulanmadı. Ensembl sürüm numarası, gerçek indirme bağlantıları ve tarihleri kaynak kayıtlarından tamamlanmalıdır.

## 4. İsteğe bağlı yeniden hesaplama

Depo kökünde çalıştırın. İlk iki analiz için iki büyük dosyaya gerek yoktur. Özgün GC tablosu korunur. Grafikler yeniden çizilir.

```powershell
python -m pip install biopython pandas matplotlib numpy
python .\Uye_C\kod\insan_gc.py
python .\Uye_C\kod\grafikler.py
```

insan_gc.py çıktıları yerel klasörüne yazar. grafikler.py veri klasöründeki teslim tablosunu okur. Beş tür karşılaştırması için ek_gc klasörüne aynı yöntemle hazırlanmış diğer türlerin gen bazlı CSV tablolarını koyun. Başlıklar Organizma,Gen_ID,CDS_GC,GC1,GC2,GC3 olmalı. Etiketler E. coli, S. cerevisiae, S. coelicolor, P. falciparum ve H. sapiens. Özet ortalamalar veya farklı stop kuralı kullanan tablolar doğrudan eklenmemeli. Yalnız insanla çalıştırma doğrulandı.

Ham dosyalardan yeniden çalışmak isterseniz Uye_C içinde yerel klasörü oluşturun. Aşağıdaki her komut sadece kendi girdisini gerektirir. yerel klasörünü GitHub'a yüklemeyin.

| yerel içine konacak dosya | Depo kökünden çalıştırılacak komut |
|---|---|
| Homo_sapiens.GRCh38.cds.all.fa | `python Uye_C/kod/insan_qc.py` |
| Önceki komutun ürettiği human_mane_clean_cds.fa | `python Uye_C/kod/insan_gc.py --hamdan` |
| Homo_sapiens.GRCh38.dna.primary_assembly.fa.gz | `python Uye_C/kod/genom_gc.py` |
| MANE.GRCh38.v1.5.refseq_rna.gbff.gz | `python Uye_C/kod/mane_dogrula.py` |

Son komut paket içindeki temiz FASTA'yı karşılaştırır. yerel/ref.csv oluşur. Ham veriden yeni sürüm üretildiğinde eski dosyaları değiştirmeden önce farkları kontrol edin.

## 5. Grup tablosuna aktarma

18 Aralık'ta incelenen main sürümü 163a2ed. Arda_Kontrol/hazirla.py insan satırını her çalıştırmada boş yazıyor. Sadece çıktı CSV'sini elle değiştirmek geçici olur. Ortak ölçütlerin onayından sonra hazirla.py içindeki insan satırının yerine aşağıdaki parça aynı girintiyle eklenebilir. Bu değişiklik pakette ana betiğe uygulanmadı.

```python
    p = root / "Uye_C" / "sonuclar" / "insan_filtre_akisi.csv"
    if p.exists():
        t = oku(p)
        ekle("H. sapiens", int(t[1]["kalan"]), int(t[-1]["kalan"]),
             p.relative_to(root).as_posix(), "Girdi MANE seçiminden sonraki CDS sayısı")
    else:
        ekle("H. sapiens", "", "", "", "Güncel çalışma bekleniyor")
```

Önerilen QC satırı 19.293 giriş, 62 elenen, 19.231 kalan. 03_organizma_ozet_istatistikler.csv içinde 19.235 kayıt var. Bu dört kayıtlık farkın kaynağı gen listeleri karşılaştırılmadan belirlenemez. Türetilmiş ölçümleri elle değiştirmeyin. İnsan betiği ayrı bir uyarlamadır. Ortak QC betiğinin tüm türlerde kullanılması ayrıca teyit edilmelidir.

## 6. GitHub ve günlük

Bu klasörü yüklemeden önce depoda yazma yetkisi olan hesabı kullanın. Yalnız Uye_C dizinini seçin. Yeni dalda eklenen dosyaların listesini kontrol edin. Büyük kaynak dosyaları dışarıda bırakın.

Yapay zekâ günlüğüne aktarılabilecek kayıt — 18 Aralık 2026. Amaç, mevcut insan sonuçlarını denetlemek ve depoya uygun boyutta paylaşmak. ChatGPT/Codex desteğiyle sayımlar ve GC tabloları temiz dizilerle karşılaştırıldı. MANE v1.5 RefSeq karşılaştırması yapıldı. Betikler düzenlendi ve grafikler yeniden çizildi. Ham genomun yeniden sayımı ile ilk seçim aşaması açık kaldı. Üye kendi çalıştırma sonucunu ve gözlemlerini ayrıca eklemelidir.
## Üye C – Ham Veri Kaynakları ve İndirme Bağlantıları

### Referans Bilgileri

* Organizma: Homo sapiens
* Referans genom: GRCh38
* Veri tabanı: Ensembl
* Doğrulanan Ensembl sürümü: Release 116
* MANE Select sürümü: v1.5
* Dosya formatı: FASTA

### 1. Protein Kodlayan Diziler (CDS)

İnsan genomuna ait protein kodlayan diziler Ensembl veri tabanından temin edilmiştir.

Dosya adı: Homo_sapiens.GRCh38.cds.all.fa.gz

[Ham CDS dosyasını indir](https://ftp.ensembl.org/pub/release-116/fasta/homo_sapiens/cds/Homo_sapiens.GRCh38.cds.all.fa.gz)

İndirilen dosya sıkıştırılmış biçimdedir. Analiz öncesinde sıkıştırma kaldırılarak Homo_sapiens.GRCh38.cds.all.fa elde edilmelidir.

### 2. İnsan Referans Genom Dizisi

Genom genelindeki GC yüzdesinin hesaplanmasında GRCh38 birincil genom derlemesi kullanılmıştır.

Dosya adı: Homo_sapiens.GRCh38.dna.primary_assembly.fa.gz

[Ham genom dosyasını indir](https://ftp.ensembl.org/pub/release-116/fasta/homo_sapiens/dna/Homo_sapiens.GRCh38.dna.primary_assembly.fa.gz)

Bu dosya sıkıştırılmış biçimiyle genom_gc.py betiği tarafından okunabilmektedir.

### 3. MANE Select Referans Verisi

Gen başına tek bir referans transkript seçimi için MANE Select v1.5 kullanılmıştır.

Dosya adı: MANE.GRCh38.v1.5.summary.txt.gz

[NCBI MANE v1.5 dosyasını indir](https://ftp.ncbi.nlm.nih.gov/refseq/MANE/MANE_human/release_1.5/MANE.GRCh38.v1.5.summary.txt.gz)

### 4. Veri Saklama ve Tekrarlanabilirlik

Ham CDS ve genom dosyaları yüksek dosya boyutları nedeniyle GitHub deposuna doğrudan eklenmemiştir.

Analizlerin tekrarlanabilmesi amacıyla resmî veri kaynakları ve sürümlü indirme bağlantıları yukarıda paylaşılmıştır.

Ham dosyalar Uye_C/yerel/ klasöründe saklanmalıdır.

Temizlenmiş CDS verileri, kodon sayım tabloları, GC analiz sonuçları, grafikler ve Python betikleri Uye_C klasöründe sunulmaktadır.

### 5. Veri Kontrol Sonuçları

| Parametre | Sonuç |
|---|---:|
| Ham CDS sayısı | 382428 |
| MANE Select eşleşmesi | 19293 |
| Kalite kontrolünde elenen | 62 |
| Temiz gen sayısı | 19231 |
| Kodon sayım tablosu satır sayısı | 1230784 |
| Genom GC | %40,869 |
| CDS GC | %53,08 |
| GC1 | %56,26 |
| GC2 | %42,73 |
| GC3 | %60,26 |
