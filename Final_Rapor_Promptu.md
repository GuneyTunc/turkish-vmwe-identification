# Görev: TÜBİTAK 2209-A Sonuç Raporunun yazılması

Sen bu projenin deposunda (`C:\Users\Güney\Desktop\Projeler\NLP Project`) çalışan bir araştırma asistanısın. Görevin, Türkçe fiil merkezli çok kelimeli ifade (VMWE) tanıma projesi için **TÜBİTAK 2209-A Sonuç Raporu**'nu akademik Türkçeyle yazmak. Rapor, şablonun biçimine uyan bir Word belgesi ve onun PDF'i olarak teslim edilir.

Önce `CLAUDE.md` dosyasını baştan sona oku. Oradaki kurallar bu prompttan önce gelir:
- Yalnızca doğrulanmış kaynaklara atıf yapılır.
- Sayısal sonuç uydurulmaz.
- Raporlanan her skor bir `results/` dosyasına dayanır.

---

## 1. Girdiler ve doğruluk kaynakları

| Kaynak | Ne için kullanılır |
|---|---|
| `C:\Users\Güney\Downloads\2209-a_sonuc_raporu_formati.docx` | Rapor şablonu: biçim, kapak bilgileri, bölüm başlıkları ve imza bloğu |
| `NLP_Project_On_Rapor_v2.docx` / `.pdf` | Projenin başlangıç planı, çıkış noktası, ön literatür ve planlanan takvim (Tablo 7). "Plandan sapmalar" bölümü bu belgeye göre yazılır |
| `NLP_Project_Final_Raporu.docx` | Proje boyunca tutulan iç takip belgesi (Bölüm 1–10, Ek, Kaynakça). İçerik ve yapı için ana başvuru kaynağıdır, ama **içindeki sayılar da `results/` ile yeniden doğrulanır**. Bu dosya düzenlenmez |
| `results/` | **Sayıların tek doğruluk kaynağı.** Önemli dosyalar: `data_stats.md`, `candidates/coverage.md`, `background/report.md`, `dictionary/report.md`, `s0/dev/score.txt`, `s1/dev/summary.md`, `s1/dev/error_analysis.md`, `experiments/summary.md`, `cv/`, `s2/dev/`, `hybrid/summary.md`, `hybrid/bootstrap.md`, `hybrid/exp/`, `parsed_input/summary.md`, `literal/summary.md`, `test/summary.md`, `test/analysis.md`, `frozen/*.json` |
| `configs/default.yaml`, `src/vmwe/`, `scripts/` | Yöntemin gerçekte nasıl uygulandığı (aday ilişkileri, hafif fiil listesi, öznitelik listesi, eşikler, model hiperparametreleri) |
| `git log`, git etiketleri `s1-frozen` ve `hybrid-frozen` | Sürecin tarihçesi, dondurma ve test turlarının tarihleri |

Bir bilgi bu kaynakların hiçbirinde yoksa onu yazma. Belgede `[DOLDURULACAK: ...]` yer tutucusu bırak ve sonda kullanıcıya listele.

Şu alanlar için kesinlikle tahmin yürütme, yer tutucu bırak:
- Proje yürütücüsünün ve danışmanın adı
- Proje başlangıç ve bitiş tarihleri (git tarihlerini yalnızca öneri olarak sun)
- Harcama kalemleri
- Yayın ve sunum çıktıları

Kullanıcının e-posta adresi ve kişisel bilgileri rapora yazılmaz.

---

## 2. Biçim (şablona uyum)

Şablonu açıp biçimini incele. Bilinen özellikler:
- A4 sayfa, dört kenarda 2,5 cm kenar boşluğu.
- Gövde metni Arial 11 punto, başlıklar Arial 16 punto.
- İki yana yaslı paragraflar.
- Kapak sayfası: "2209/A — Üniversite Öğrencileri Araştırma Projeleri Destek Programı — Sonuç Raporu", proje başlığı (koyu), yürütücü ve danışman adı. Ardından bilgi tablosu: projenin konusu, yürütücü, danışman, başlangıç ve bitiş tarihleri.
- Belge sonunda yürütücü ve danışman için ad-soyad-imza bloğu ve tarih.

Şablonun ana başlıklarını aynen ve bu sırayla kullan; alt başlıkları sen eklersin:
1. **Giriş**
2. **Proje konusu hakkında kısa bilgi**
3. **Rapor dönemlerinde yapılan çalışmalar**
4. **Sonuç**
5. **Çıktılar (Yayınlar, sunumlar vb.)**
6. **Proje ile ilgili harcama kalemleri hakkında ayrıntılı bilgi**

Bunlara ek olarak:
- Kapaktan sonra kısa bir **Özet** koy (Türkçe, 150–250 kelime).
- Sonuna **Kaynakça** ekle.
- Tablo ve şekiller numaralandırılır ve metinde atıf yapılır.

Rapor gövdesi (kapak ve kaynakça hariç) hedef olarak 15–25 sayfa olmalı.

Belgeyi `docx` becerisiyle üret. Mümkünse şablonun kendisini temel al ki stil ve kapak birebir korunsun. Çıktılar:
- `TUBITAK_2209A_Sonuc_Raporu.docx`
- `TUBITAK_2209A_Sonuc_Raporu.pdf`

PDF'i ürettikten sonra sayfa görüntülerine bak ve şunları düzelt: taşan tablolar, boş sayfalar, bölünmüş tablo başlıkları, bozuk Türkçe karakterler.

---

## 3. İçerik gereksinimleri (zorunlu)

Süreç baştan sona, kronolojik ve gerekçeli biçimde anlatılmalı. Aşağıdaki her madde raporda yer almalı; önerilen yerleri parantez içinde verilmiştir.

### 3.1 Problemin tanımı ve çıkış noktası (Giriş + Proje konusu)
- VMWE kavramı; VID (deyim) ve LVC.full (hafif fiil yapısı) kategorileri ve Türkçe örnekleri.
- Türkçenin eklemeli yapısının, serbest kelime sırasının ve süreksiz kullanımların görevi neden zorlaştırdığı.
- Görevin **keşif değil tanıma** olduğu: karar, cümle içindeki her geçiş için verilir. Gerçek ve mecaz kullanım ayrımı neden önemli ("gözden düşmek" örneği).
- Çıkış noktası: ön rapordaki motivasyon, araştırma soruları ve hedefler.

### 3.2 Literatür çalışması (Proje konusu altında ayrı alt bölüm)
- PARSEME ortak görevleri: 1.1, 1.2 ve 1.3 sürümleri.
- Temel çizgi niteliğindeki yöntemler: Seen2Seen (Pasquer vd., 2020).
- Sinir ağı tabanlı yöntemler: MTLB-STRUCT, Deep-BGT.
- Türkçeye özgü çalışmalar: Oflazer vd. 2004; Eryiğit vd. 2011 ve 2022; Kumova Metin ve Karaoğlan 2010; Öztürk vd. 2022.
- Birliktelik ölçütleri ve morfolojik donukluk.
- BERTurk.
- Her çalışmanın ne yaptığı ve bu projeyle ilişkisi; literatürdeki boşluğun projenin konumuna nasıl bağlandığı.
- Başlangıç kaynak listesi `NLP_Project_Final_Raporu.docx` Kaynakça'sındadır. Yeni kaynak yalnızca Bölüm 4'teki doğrulamadan geçerse eklenir.

### 3.3 Veri setleri (Rapor dönemlerinde yapılan çalışmalar)
- **PARSEME 1.3 Türkçe:**
  - Kaynağı, lisansı ve metin türü.
  - `.cupt` biçimi.
  - Bölüm istatistikleri (cümle, VMWE, VID, LVC.full; `results/data_stats.md`).
  - Hangi sütunların elle düzeltildiği, hangilerinin otomatik olduğu.
  - **Neden seçildiği:** standart ve elle etiketlenmiş olması, literatürle aynı test kümesi, kategori ayrımı.
- **Türkçe Vikipedi arka plan derlemi:**
  - Boyut, Stanza ile ayrıştırma, yalnızca sayımların saklanması.
  - Neden gerektiği: tip düzeyinde birliktelik ve donukluk istatistikleri.
- **Vikisözlük deyim listesi:** neden seçildiği; TDK sözlüğünün neden kullanılmadığı (lisans).
- **Gerçek/mecaz değerlendirme kümesi (Çavuşoğlu ve Coltekin, 2026):** neden planlanan Eryiğit vd. 2022 derlemi yerine bu kullanıldı.

### 3.4 Yöntem ve seçim gerekçeleri
- **S0:** Seen2Seen benzeri temel çizgi.
- **S1:** Hibrit sistem.
  - Bağımlılık ağacı üzerinden iki yönlü aday üretimi ve sözlük eşlemesi. Kayan pencerenin neden kullanılmadığı.
  - Öznitelik grupları: eğitim sözlüğü, arka plan istatistikleri, örnek düzeyi.
  - LR ve HGB sınıflandırıcıları; açıklanabilirlik gerekçesi.
  - Kategori kuralı.
  - 5 katlı sözlükle sızıntı önlemi.
- **S2:** BERTurk ile dizi etiketleme.
- **S1+S2 hibriti:** Katlar dışı (out-of-fold) BERTurk olasılıkları; görülmemiş adaylarda kategorinin S2'den alınması.

Her tasarım kararının gerekçesi verilmeli. Kodla rapor arasında çelişki varsa koda göre yaz.

### 3.5 Karar ve deney düzeni
- Train / dev / test ayrımı ve neyin nerede seçildiği.
- Eşik seçimi.
- Görülmemiş ifadeler için 5 katlı ölçüm düzeni ve neden gerektiği (dev'de görülmemiş örnek sayısının azlığı).
- Resmî `evaluate.py`. MWE ve token düzeyinde P/R/F1 ile kırılımlar; metriklerin tanımı ve formülü.
- Bootstrap güven aralıkları.
- Sistemlerin dondurulması (`s1-frozen`, `hybrid-frozen`) ve test kilidi.
- **Test disiplini ve sızıntı bildirimi:**
  - Test verisi hiçbir sistemin eğitiminde, eşik seçiminde ya da model seçiminde kullanılmamıştır.
  - Her sistem testte bir kez çalıştırılmıştır.
  - S2 ve S1+S2 ilk test turundan sonra geliştirilmiştir. Bu bir veri sızıntısı değildir, ancak araştırma yönünün test bilgisinden dolaylı etkilenmiş olabileceği (adaptive overfitting) açıkça yazılmalıdır.

### 3.6 Sonuçlar
- Dev ve test sonuçları: genel skor ve görülmüş/görülmemiş, sürekli/süreksiz, VID/LVC.full kırılımları.
- Anlamlılık: `results/test/analysis.md` içindeki bootstrap aralıkları ve eşli farklar.
- PARSEME tanımına göre (train+dev) görülmemiş sonuçlar.
- Otomatik ayrıştırılmış (Stanza) girdiyle dev sonuçları.
- Gerçek/mecaz ayrımı sonuçları.
- Öznitelik önemi ve hata analizi.
- Karar öncesi deneyler: sözlük, ayrı eşik, A1–A3. Benimsenmeyenler de gerekçesiyle yazılır.

### 3.7 Literatürle karşılaştırma tablosu (zorunlu, deney koşullarıyla birlikte)

Tablonun sütunları:

| Sistem | Kaynak | Veri sürümü / bölüm | Girdi (morfoloji ve sözdizimi) | Dış kaynak / önceden eğitilmiş model | Değerlendirme betiği | Genel MWE F1 | Görülmemiş F1 (tanımıyla) |
|---|---|---|---|---|---|---|---|

- Yayımlanan değerler **yalnızca kaynağın kendisinden** doğrulanarak yazılır. Projede kullanılanlar şunlardır; ikisi de kaynakla yeniden doğrulanmalı:
  - Seen2Seen 65,07 ve MTLB-STRUCT 70,72 (Savary vd., 2023, Tablo 1).
  - MTLB-STRUCT Türkçe görülmemiş F1 43,66 (1.2 verisi).
- Kaynakta belirtilmeyen koşullar "belirtilmemiş" diye yazılır, tahmin edilmez.
- Tablonun altında bu kıyasın kesin bir üstünlük kanıtı olmadığı açıkça yazılmalı. Gerekçeler:
  1. **Girdi koşulları farklı olabilir.** Bu projede elle düzeltilmiş derlem sütunları kullanıldı. Etkinin büyüklüğü `results/parsed_input/summary.md` ile gösterilir.
  2. **Değerlendirme betiğinin sürümü** birebir doğrulanamadı.
  3. **Eşli istatistik testi yapılamadı.** Yayımlanan sistemler yeniden çalıştırılmadı, tahminleri elimizde yok. Yalnızca bu projenin güven aralıkları verilebilir.
  4. **Kullanılan dış kaynaklar farklı.**
  5. **BERTurk tek tohumla çalıştırıldı.**
  6. **S2 ve S1+S2 ilk test turundan sonra geliştirildi.**
- Kullanılacak ifade: "aynı test kümesi ve ölçütle yayımlanan sonuçların üzerinde skor elde edilmiştir". "Literatürü geçtik" gibi kesin üstünlük ifadeleri kullanılmaz.
- Yayımlanan sistemlerin yeniden çalıştırılması gelecek çalışma olarak önerilebilir. Bu projede yapılmamıştır.

### 3.8 Plandan sapmalar ve gerekçeleri (Rapor dönemlerinde yapılan çalışmalar sonunda ayrı alt bölüm)
Ön rapordaki plan ve takvimle gerçekleşeni tablo hâlinde karşılaştır. Sütunlar: Planlanan, Gerçekleşen, Gerekçe, Dayanak (dosya ya da bölüm).

Asgari olarak şu sapmalar yer almalı. Hepsini `NLP_Project_Final_Raporu.docx` Bölüm 8 ve 10.10 ile ön rapordan doğrula:
- Üç bileşenli aday üretimi yapılmadı.
- Sözlük eşlemede hal eki denetimi öznitelik olarak verildi.
- TDK sözlüğü yerine Vikisözlük kullanıldı.
- Gerçek/mecaz testi farklı bir veri kümesiyle yapıldı.
- 5 katlı görülmemiş ölçüm düzeni eklendi.
- S2 kuruldu (planda isteğe bağlıydı).
- S1+S2 hibriti eklendi (planda yoktu).
- Kategori kuralı değişikliği yapıldı (kullanıcı onaylı).
- İkinci test turu yapıldı.

Haftalık takvimin gerçekleşme durumu ayrıca kısa bir tabloyla verilir.

### 3.9 Sonuç
- Araştırma sorularına cevaplar.
- Katkılar.
- Sınırlılıklar: görülmemiş ve süreksiz yapılar, girdi kalitesi, karşılaştırmanın sınırları.
- Gelecek çalışmalar.

---

## 4. Doğrulama protokolü (her bölümden sonra zorunlu)

Raporu **bölüm bölüm** yaz. Her bölümü bitirdiğinde, bir sonrakine geçmeden önce şunları yap:

1. **Sayı kontrolü.**
   - Bölümdeki her sayıyı (skor, yüzde, örnek sayısı, eşik, boyut, tarih) kaynak dosyasını yeniden açarak karşılaştır.
   - Sonuçları `rapor_dogrulama.md` dosyasına tablo olarak kaydet. Sütunlar: Bölüm, İfade, Değer, Kaynak dosya ve satır/tablo, Durum (doğru / düzeltildi / kaldırıldı).
   - Yuvarlama tutarlı olmalı: iki ondalık ve Türkçe ondalık virgül.
   - Dev ve test sayıları birbirine karıştırılmamalı.
   - "Görülmemiş" tanımı (yalnızca train mi, train+dev mi) her seferinde belirtilmeli.
2. **İfade kontrolü.**
   - Her nitel iddianın ("X, Y'den daha iyidir", "anlamlıdır") bir sayıya ya da teste dayandığını kontrol et.
   - Güven aralığı sıfırı içeriyorsa "anlamlı" deme.
3. **Kod kontrolü.** Yöntem anlatımlarını ilgili kaynak kodla karşılaştır: hafif fiil listesi, deprel listesi, öznitelik adları, hiperparametreler, eşikler.

Rapor bittiğinde tüm belge üzerinde ikinci bir tam tur yap:
- Bölümler arası sayı tutarlılığı (özet, sonuç ve tablolar aynı değerleri vermeli).
- Tablo ve şekil numaraları ile metindeki atıflar.
- Kısaltmaların ilk kullanımda açılması.

## 5. Kaynakça ve literatür doğrulaması (zorunlu)

- **Varlık kontrolü.** Kaynakçadaki her eser için çevrimiçi kaynakla künyeyi doğrula: ACL Anthology, DOI, arXiv, Zenodo veya yayıncı sayfası. Kontrol edilecekler: yazarlar, yıl, başlık, yayın yeri, sayfa. Doğrulamada kullanılan bağlantıyı `rapor_dogrulama.md` dosyasına yaz.
- **Sonuç kontrolü.** Raporda bir yayına ait sayı ya da bulgu aktarılıyorsa, o değeri yayının kendisinden (ilgili tablo veya bölüm numarasıyla) doğrula. İkincil kaynaktan aktarma yapma.
- **Doğrulanamayan eserler.** Doğrulanamayan bir eser ya da sayı rapordan çıkarılır ve kullanıcıya bildirilir. Doğrulanamayan hiçbir şey "muhtemelen doğru" diye bırakılmaz.
- **Atıf tutarlılığı.** Metindeki her atıf kaynakçada, kaynakçadaki her eser metinde bulunmalı. Atıf biçimi tek tip olmalı (APA benzeri; metin içinde "Yazar vd., yıl").
- **Uydurma yasağı.** Var olmayan bir çalışma, sayfa numarası, DOI ya da sonuç uydurulmaz.

## 6. Dil ve üslup

- Akademik Türkçe ve nesnel anlatım kullanılır. Edilgen ya da kişisiz yapı tercih edilir ("... yapılmıştır", "... görülmektedir"). Günlük dil, abartı ve pazarlama dili ("çığır açan", "mükemmel") kullanılmaz.
- Terimlerin Türkçe karşılıkları ilk kullanımda verilir: kesinlik (precision), duyarlılık (recall), F1, görülmemiş (unseen), süreksiz (discontinuous). Sonra tutarlı kullanılır. Kod ve dosya adları yalnızca gerektiğinde, `kod` biçiminde yazılır.
- Sistem adları rapor boyunca aynı kalır: S0, S1-LR, S1-HGB, S2, S1+S2.

## 7. Yasaklar

- Test kümesi okunmaz, hiçbir betik `--confirm-final` ile çalıştırılmaz. Mevcut sonuçlar yeterlidir.
- `05`/`06` gibi modelleri yeniden üreten betikler çalıştırılmaz.
- `NLP_Project_Final_Raporu.*`, ön raporlar ve şablon dosyası değiştirilmez.
- Dosya indirmeden önce kullanıcıdan onay alınır. Web sayfalarını okuyarak künye doğrulamak serbesttir.
- Commit yapılmaz, kullanıcı istemedikçe.

## 8. Çalışma sırası ve teslim

1. Kaynakları oku ve rapor iskeletini çıkar (başlıklar ve her alt bölümde kullanılacak kaynak dosyalar). İskeleti kullanıcıya kısaca göster, sonra yazmaya geç.
2. Bölümleri sırayla yaz. Her bölümden sonra Bölüm 4'teki doğrulamayı yap.
3. Kaynakçayı Bölüm 5'e göre doğrula.
4. DOCX ve PDF'i üret, görsel kontrolü yap.
5. Kullanıcıya şunları bildir:
   - Dosya yolları ve sayfa sayısı.
   - Doldurulması gereken `[DOLDURULACAK]` alanları.
   - Doğrulama sırasında düzeltilen ya da çıkarılan ifadeler ve kaynaklar.
   - `rapor_dogrulama.md` dosyasının yolu.
