# Görev: TÜBİTAK 2209-A Sonuç Raporunun bağımsız denetimi

Sen bu projede hiçbir rol almamış **bağımsız bir denetçisin**. Görevin, `TUBITAK_2209A_Sonuc_Raporu.pdf` adlı raporu proje dosyalarına ve yayımlanmış literatüre karşı satır satır doğrulamak ve hataları, doğrulanamayan iddiaları ve yanıltıcı ifadeleri raporlamaktır.

Raporun yazarlarına güvenme. Her iddiayı kendin kanıtla. "Muhtemelen doğru" diye bir sonuç yoktur: bir iddia ya kanıtla doğrulanır ya da "doğrulanamadı" olarak işaretlenir.

---

## 1. Sana verilen girdiler

| Girdi | Açıklama |
|---|---|
| `TUBITAK_2209A_Sonuc_Raporu.pdf` (ve `.docx`) | Denetlenecek rapor |
| Proje deposu | `src/vmwe/`, `scripts/`, `configs/default.yaml`, `tools/parseme/` (resmî `evaluate.py`), `tests/`, `CLAUDE.md`, git geçmişi ve etiketleri (`s1-frozen`, `hybrid-frozen`) |
| `results/` | Skor dosyaları (`score.txt`, `summary.md`, `analysis.md`, `bootstrap.md` vb.) ve tahmin dosyaları (`pred.cupt`). Tahmin dosyaları git'e girmez; sana ayrıca verilmiş olmalıdır |
| PARSEME 1.3 Türkçe | `data/raw/parseme13/TR/{train,dev,test}.cupt` ve sürümle gelen istatistik dosyaları. Verilmediyse LINDAT'tan (hdl.handle.net/11372/LRT-5124) kendin edin |
| `NLP_Project_On_Rapor_v2.pdf` | Başlangıç planı. "Plandan sapmalar" bölümü buna göre denetlenir |
| `NLP_Project_Final_Raporu.pdf` | Projenin iç takip belgesi. Kronolojiyi anlamak için kullanılabilir, **kanıt olarak kullanılmaz** |
| İsteğe bağlı | `data/processed/background.sqlite` (Vikipedi sayımları), `data/raw/turkish_idioms/`, `data/raw/lexicons/` |

Bir girdi eksikse ilgili iddiayı "doğrulanamadı (girdi yok)" olarak işaretle ve eksik girdiyi raporunda listele.

**Bağımsızlık kuralı:** Projedeki `rapor_dogrulama.md` dosyası ve yazarların doğrulama betikleri kanıt değildir. Kendi denetimini bitirmeden bunlara bakma. Bitirdikten sonra karşılaştırabilir ve farkları not edebilirsin.

## 2. İzin verilenler ve yasaklar

İzin verilenler:
- Dosyaları okumak.
- Resmî `tools/parseme/evaluate.py` ile **kaydedilmiş** tahmin dosyalarını yeniden puanlamak (dev, 5 katlı ölçüm ve test).
- `.cupt` dosyalarından istatistik çıkarmak.
- Projedeki bootstrap kodunu (`src/vmwe/bootstrap.py`, tohum 13) kaydedilmiş tahminler üzerinde yeniden çalıştırmak.
- Yayınları ve künye sayfalarını web'den okumak.
- Kendi betiklerini ayrı bir `audit/` klasöründe yazıp çalıştırmak.

Yasaklar:
- Model eğitmek, eşik ya da hiperparametre değiştirmek, sistem çıktısı üretmek.
- `scripts/07_final_test.py`'yi çalıştırmak. Test kilit dosyaları (`results/test/*.lock`) silinmez.
- Proje dosyalarını, raporu ya da `results/` içeriğini değiştirmek.

Test tahminlerini yeniden puanlamak serbesttir. Bu işlem kaydedilmiş çıktıları denetler, hiçbir karar ya da ayar değiştirmez.

---

## 3. Bölüm A: Sayısal sonuçların doğrulanması (zorunlu)

Rapordaki **her sayıyı** listele: Özet, metin, bütün tablolar (Tablo 1–21), tablo notları ve Sonuç bölümü. Kapsam:
- skorlar, yüzdeler, sayımlar,
- farklar, güven aralıkları, p-değerleri,
- eşikler, hiperparametreler,
- dosya sayıları, boyutlar, tarihler.

Her sayıyı aşağıdaki dört düzeyden uygun olanlarla denetle.

### A1. Aktarım kontrolü
Sayı, dayandığı `results/` dosyasında aynen var mı? Dosyanın yolunu ve satırını yaz.

### A2. Yeniden hesaplama
Hesaplanabilen her sayıyı bağımsız olarak yeniden üret:

**Skorlar**
- Her sistem için `pred.cupt` ile gold dosyasından `evaluate.py` çalıştır. Kapsanacak gruplar:
  - Dev: S0, S1-LR, S1-HGB, S2, S1+S2.
  - Test: beş sistem.
  - 5 katlı ölçüm: `results/cv/*`.
  - Stanza girdisi: `results/parsed_input/*`.
- Şu değerleri karşılaştır: genel MWE ve token P/R/F1; sürekli/süreksiz, görülmüş/görülmemiş, aynı/varyant ve VID/LVC.full kırılımları.
- Görülmemiş ifadeler iki ayrı tanımla raporlanmıştır: yalnızca train'e göre, ve train+dev'e göre (PARSEME tanımı). Doğru eğitim dosyasını `--train` olarak verdiğini kontrol et. Rapor her yerde hangi tanımı kullandığını doğru belirtmiş mi?

**Veri istatistikleri**
- Bölüm başına cümle, sözcük, VMWE, VID, LVC.full ve MVC sayıları.
- Süreksiz ifade oranları.
- Bileşen sayısı dağılımı (2, 3 ve 4 bileşenli ifadeler).
- "Ağaçta en fazla iki kenar uzaklık" oranı (%98,7).
- Test sayıları için rapor, test dosyası yerine istatistik dosyasının kullanıldığını söylüyor. İkisinin tutarlı olduğunu kontrol et.

**Türetilmiş sayılar**
- Tablolardaki ve metindeki bütün farklar ("9,76 puan geçmektedir", "18,97 puan yüksektir" gibi).
- Oranlar ve yüzdeler.
- Formül örneği: P = 1.078/1.594, R = 1.078/1.439, F1.
- Kapsama oranları (428/466, 430/466).
- "Yaklaşık iki katı" gibi nitel karşılaştırmalar.

**Güven aralıkları ve testler**
- Bootstrap aralıklarını ve eşli farkları aynı tohum ve örnekleme sayısıyla yeniden üret. Aynı tohumla birebir eşleşmeli. Eşleşmiyorsa nedenini bul.
- Gerçek/mecaz tablosundaki iki yönlü kesin işaret testi p-değerlerini ve kesinlik yüzdelerini tablodaki sayımlardan yeniden hesapla.

**Model ve yapılandırma sayıları**
- 32 sayısal + 3 kategorik öznitelik.
- Eşik 0,825 ve eşik tarama aralığı.
- LR ve HGB hiperparametreleri.
- S2 eğitim ayarları.
- 16 BERTurk modeli.
- Manifestodaki 29 dosya. Dondurma manifestolarını `scripts/11_freeze_manifest.py --verify` ve `scripts/20_freeze_hybrid.py --verify` ile ya da SHA-256 değerlerini kendin hesaplayarak denetle.

**Arka plan derlemi**
- 20.012.201 sözcük, 1.306.904 cümle, 3.823.870 olay, 958.057 çift, 211,4 MB.
- Tablo 4'teki NPMI, LLR ve donukluk değerleri. `background.sqlite` verildiyse yeniden hesapla, verilmediyse A1 düzeyinde kal.

**Sözlük**
- Vikisözlük sayıları: 3.076, 2.532, 2.482, 166, 4/96.
- Gerçek/mecaz kümesi sayıları: 198, 145, 22, 123.

### A3. İç tutarlılık
Aynı sayı birden fazla yerde geçiyorsa her yerde aynı olmalı: Özet, tablolar, metin, Sonuç (4.1) ve sapma tablosu. Dev, test ve 5 katlı ölçüm sayıları birbirine karıştırılmamalı.

### A4. Biçim
- İki ondalık ve Türkçe ondalık virgül.
- Yuvarlama doğru olmalı (yeniden hesapladığın değeri iki ondalığa yuvarla ve karşılaştır).
- Yüzde ile oran karışıklığı olmamalı.

**Tolerans:** Sayımlar ve aynı tohumlu bootstrap birebir eşleşmeli. Yeniden puanlanan F1 değerleri en fazla ±0,01 sapabilir (yalnızca yuvarlama farkı). Bunun dışındaki her fark bir bulgudur.

---

## 4. Bölüm B: Kaynakların ve literatür iddialarının doğrulanması (zorunlu)

### B1. Künye doğrulaması
Kaynakçadaki **16 eserin her biri** için yayının kendi sayfasını aç: ACL Anthology, DOI çözümlemesi, Zenodo veya yayıncı sayfası. Şunları karşılaştır:
- yazarlar ve sıraları,
- ad yazımları (ör. Çöltekin, Ozturk, Kumova Metin),
- yıl,
- başlık,
- yayın yeri, cilt/sayı,
- sayfa aralığı,
- DOI/URL'nin çalışması ve doğru esere gitmesi.

Ayrıca kontrol et:
- Metindeki her atıf kaynakçada var mı, kaynakçadaki her eser metinde atıflanmış mı?
- "2020a/2020b" ayrımı doğru eserlere mi gidiyor?

### B2. Literatür iddiaları
Raporun bir yayına dayandırdığı **her iddiayı** ayrı ayrı yayının tam metninden doğrula ve tablo/bölüm/sayfa numarasıyla kanıt göster. Kapsam:
- Tablo 1'in "Yöntem" ve "Projeyle ilgili bulgu" sütunlarının her hücresi.
- Bölüm 2.2 metni.
- Bölüm 3.6'daki karşılaştırma tablosu (Tablo 16) ve uyarılar.

Özellikle şu iddiaları doğrula:

**Sayısal iddialar**
- Savary vd. (2023), Tablo 1, TR satırı:
  - Seen2Seen 1.3: P 60,24, R 70,74, F1 65,07.
  - MTLB-STRUCT 1.3 (çok görevli): P 66,48, R 75,54, F1 70,72.
- Taslimipoor vd. (2020), Tablo 2, TR: genel F1 69,46, görülmemiş F1 43,66.
- Türkçe derlemde yapılan elle düzeltmeler (Savary vd. 2023): 2.480 lemma, 1.250 sözcük türü, 6.451 morfolojik özellik.
- Ramisch vd. (2018): 20 dil, 17 sistem.

**Nitel iddialar**
- Türkçede LVC.cause etiketlenmemiştir.
- Ramisch vd. (2020): "görülmemiş" train+dev'e göre tanımlanır; her test kümesinde en az 300 görülmemiş ifade vardır; 1.2'de Türkçe morfosözdizim katmanı otomatiktir.
- Seen2Seen'in yöntemi (sekiz filtre, dile göre seçim) ve "1.2 kapalı kategoride genel F1'de birinci" olduğu.
- MTLB-STRUCT'ın çok dilli BERT kullandığı ve açık kategoride birinci olduğu.
- Berk vd. (2018): BiLSTM-CRF, boşluklu etiketleme, 10 dil, açık kategoride ikinci.
- Kumova Metin ve Karaoğlan (2010): en iyi sonuçların ki-kare ve karşılıklı bilgiyle alındığı, kök indirgemenin sonuçları etkilediği.
- Fazly vd. (2009) ve Eryiğit vd. (2011) için yazılan özetler.
- Çavuşoğlu ve Çöltekin (2026): kümenin büyüklüğü ve içeriği.

**Deney koşulları**
Tablo 16'da "belirtilmemiş" yazılan koşulların (test girdisi, değerlendirme betiği sürümü, MTLB-STRUCT 1.3'teki BERT türü) yayında gerçekten belirtilmediğini doğrula. Yayında bu bilgi varsa bu bir bulgudur.

### B3. Proje kaynakları ve lisanslar
Şunları birincil kaynaktan doğrula:
- PARSEME 1.3 Türkçe lisansının CC BY-NC-SA 4.0 olduğu (derlemdeki README).
- Türkçe Vikisözlük'ün CC BY-SA olduğu.
- `github.com/coltekin/turkish-idioms` deposunun CC BY 4.0 olduğu.
- Hugging Face `wikimedia/wikipedia` veri kümesinde `20231101.tr` yapılandırmasının bulunduğu.
- BERTurk model kimliğinin `dbmdz/bert-base-turkish-cased` olduğu ve kodda bu modelin kullanıldığı.
- Raporun TDK sözlüğü hakkındaki ifadesinin projedeki kullanımla tutarlı olduğu.

---

## 5. Bölüm C: Ek denetimler

### C1. Yöntem anlatımı ile kod
Raporun yöntem bölümündeki her teknik ifadeyi kaynak kodla karşılaştır:
- aday üretiminde kullanılan bağımlılık ilişkileri ve iki yönlü üretim (`configs/default.yaml`, `src/vmwe/candidates.py`),
- sözlük arama derinliği,
- hafif fiil listesi,
- öznitelik grupları ve Tablo 6'daki içerik,
- sınıf ağırlıkları, standartlaştırma, tek-sıcak kodlama,
- çakışma çözümü,
- kategori kuralı (`categorize.py`) ve "299 olumlu örneğin 244'ü LVC.full, 55'i VID" sayısı,
- 5 katlı sözlükle sızıntı önlemi (`kfold_lexicons`),
- katlar dışı olasılıklar ve "16 model" yapısı (`scripts/17_s2_probs.py`),
- S2'nin etiket şeması ve alt-sözcük hizalaması,
- hibritin "feat/full" ayrımı ve A2 kuralı (`src/vmwe/systems/s1_s2.py`).

Kod ile rapor çelişiyorsa bu bir bulgudur.

### C2. Test disiplini ve sızıntı
Raporun "veri sızıntısı yoktur" iddiasını bağımsız olarak sına:
- Test dosyasını hangi betikler okuyor? `load_split(..., "test")` engeli gerçekten çalışıyor mu?
- Kilit dosyaları var mı? Tarihleri test turu tarihleriyle tutarlı mı?
- Colab paketi ve S2/hibrit betikleri test verisine erişiyor mu?
- Eşik, epok ve model seçimleri gerçekten yalnızca dev ve 5 katlı ölçümde mi yapılmış?
- Git geçmişinde test sonuçlarının ilk görüldüğü commit ile S2 ve hibrit geliştirme commit'lerinin sırası raporla tutarlı mı?
- Vikipedi arka plan derleminde test cümlelerinin bulunup bulunmadığı kontrol edilmemiştir. Rapor bunu sapma olarak açıkça kabul ediyor mu? Bunun sonuçlara olası etkisi nasıl yorumlanmalı?
- Raporun "uyarlamalı aşırı uyum" (adaptive overfitting) uyarısı yeterli mi?

### C3. İstatistiksel ifadelerin doğruluğu
- "Anlamlı" denen her farkın güven aralığı sıfırı dışlıyor mu?
- Sıfırı içeren bir fark "iyidir" ya da "üstündür" diye sunulmuş mu?
- Küçük örneklemli sonuçlar uygun uyarıyla verilmiş mi? (64 süreksiz ifade, 145 gerçek/mecaz çifti, dev'deki 97 görülmemiş ifade)
- Bootstrap'in neyi kapsamadığı (tohum değişkenliği) doğru ifade edilmiş mi?

### C4. Literatür karşılaştırmasının yorumu
- Rapor kesin üstünlük iddiasında bulunuyor mu?
- Tablo 16'daki koşullar doğru ve eksiksiz mi?
- Yedi uyarı maddesi doğru mu?
- 1.2 verisine ait satır 1.3 sonuçlarıyla doğrudan kıyaslanıyor mu?

### C5. Seçici raporlama
`results/` altında raporda yer almayan ama raporun bir iddiasını zayıflatan ya da çürüten bir sonuç var mı? Örnekler:
- olumsuz sonuçlanmış ama anılmamış bir deney,
- raporlanan sayıdan daha kötü bir alternatif ölçüm,
- 5 katlı ölçümde sıralamanın testten farklı olduğu bir durum.

Benimsenmeyen deneyler (A1, A3, ayrı eşik) dürüstçe raporlanmış mı?

### C6. Plandan sapmalar
- Ön rapor v2'deki planı (takvim, kabul ölçütleri, yöntem, veri kaynakları) raporun Tablo 2 ve Tablo 21'iyle karşılaştır.
- Raporda yer almayan bir sapma var mı?
- Gerekçeler ve dayanak atıfları doğru mu?
- Tablo 2'deki tarihler git geçmişiyle tutarlı mı?

### C7. Belge bütünlüğü ve biçim
- Tablo numaraları ile metindeki tablo ve bölüm atıfları doğru hedefi gösteriyor mu? (ör. "Bölüm 3.4.5", "Tablo 14")
- Kısaltmalar ilk kullanımda açılmış mı?
- Terimler (görülmemiş, süreksiz, sistem adları) tutarlı mı?
- Akademik dil kullanılmış mı? Belirsiz ya da abartılı ifade var mı?
- `[DOLDURULACAK]` alanlarını listele.
- 2209-A şablonunun zorunlu başlıkları eksiksiz mi?
- Kişisel veri sızıntısı (e-posta vb.) var mı?

---

## 6. Çalışma sırası

1. Raporu oku. Bütün sayısal değerleri ve bütün kaynak/literatür iddialarını numaralandırılmış bir envantere çıkar (örneğin `audit/envanter.csv`). Envanter tamamlanmadan denetime başlama.
2. Bölüm A'yı yap. Yeniden hesaplamaları betikle yap ve betikleri `audit/` klasöründe sakla.
3. Bölüm B'yi yap. Her künye ve iddia için kullandığın URL'yi ve yayındaki yeri kaydet.
4. Bölüm C'yi yap.
5. Ancak bundan sonra `rapor_dogrulama.md` ile karşılaştır ve yazarların doğrulamasında atlanan ya da hatalı işaretlenen noktaları not et.
6. Denetim raporunu yaz.

## 7. Çıktı: `denetim_raporu.md`

**1. Yönetici özeti (en fazla 10 satır)**
- Genel hüküm: "Yayımlanabilir", "Düzeltmelerle yayımlanabilir" ya da "Ciddi sorunlu".
- Kritik bulgu sayısı.

**2. Kapsam istatistikleri**
- Envanterdeki toplam sayı ve iddia adedi.
- Doğrulanan, hatalı, doğrulanamayan ve yanıltıcı adetleri.
- A2 düzeyinde yeniden hesaplanabilen sayıların oranı.

**3. Bulgular tablosu**

Sütunlar:

| ID | Konum (sayfa, bölüm, tablo/hücre) | Rapordaki ifade | Kanıt (dosya:satır / URL + tablo/sayfa) | Bulunan değer | Durum | Önem | Önerilen düzeltme |
|---|---|---|---|---|---|---|---|

Durum değerleri:
- **Doğru**
- **Hatalı**
- **Doğrulanamadı** (nedeniyle)
- **Yanıltıcı:** sayı doğru ama yorum ya da bağlam yanlış.
- **Eksik:** gerekli bir uyarı ya da bilgi yok.

Önem değerleri:
- **Kritik:** Bir sonuç, karşılaştırma ya da sızıntı iddiasını değiştirir; uydurulmuş ya da var olmayan kaynak veya sayı.
- **Önemli:** Yanlış sayı ya da künye, sonucu değiştirmez ama düzeltilmesi gerekir.
- **Küçük:** Yuvarlama, biçim, yazım, atıf hedefi.

Tablo önce önem sırasına, sonra rapordaki sıraya göre sıralanır.

**4. Bölüm bazında notlar**
A, B ve C bölümlerinin her biri için kısa değerlendirme.

**5. Yeniden üretim ekleri**
Çalıştırdığın komutlar, betik yolları ve ortam bilgisi (Python ve kütüphane sürümleri).

**6. Yazarların doğrulamasıyla karşılaştırma**
Adım 5'in sonuçları.

Bulgularında kesin ol: her bulgu tek bir iddiaya karşılık gelmeli ve bir kanıta dayanmalı. Hata bulamadığın bir alan için "sorun bulunmadı" yaz ve neyi denetlediğini belirt.
