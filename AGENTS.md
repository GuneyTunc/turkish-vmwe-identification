# Türkçe VMWE Tanıma Projesi (NLP dersi)

Türkçe cümlelerde fiil merkezli çok kelimeli yapıları (deyim = **VID**, hafif fiil yapısı = **LVC.full**) **cümle içi kullanım düzeyinde** tanıyan, açıklanabilir bir hibrit sistem. Ayrıntılı gerekçe ve yöntem: `NLP_Project_On_Rapor_v2.docx` / `.pdf` (güncel rapor). `NLP Project Ön Rapor.pdf` ve `Turkce_Bilesik_..._On_Raporu.docx` ilk taslaktır, düzenlenmez.

## Görev ve veri
- Görev: **tanıma (identification)**, keşif değil. Karar her cümledeki geçiş için verilir; tip düzeyi skorlar (PMI vb.) tek başına karar vermez.
- Birincil veri: **PARSEME 1.3 Türkçe** (`.cupt` = CoNLL-U 10 sütun + 11. sütun VMWE etiketleri). Kaynak: LINDAT `hdl.handle.net/11372/LRT-5124`.

  | Bölüm | Cümle | VMWE | VID | LVC.full |
  |---|---|---|---|---|
  | train | 16.730 | 5.824 | 3.140 | 2.679 |
  | dev | 1.396 | 466 | 250 | 216 |
  | test | 4.180 | 1.439 | 751 | 688 |

  Türkçede **LVC.cause yok**; MVC yalnızca 5 örnek (yok sayılabilir). Lisans: CC BY-NC-SA 4.0 (1.3 için doğrulandı). LEMMA/UPOS/FEATS 1.3'te elle düzeltilmiş; HEAD/DEPREL büyük ölçüde UDPipe çıktısı (yalnızca bir kısmı düzeltilmiş).
- Yardımcı: deyim sözlüğü (TDK yalnızca yerel kullanım, **depoya/dağıtıma konmaz**; Vikisözlük CC BY-SA), Türkçe Vikipedi örneklemi (arka plan sayımları), Eryiğit vd. 2022 deyim derlemi (gerçek/deyimsel ek testi).

## Mimari kararlar (değiştirmeden önce kullanıcıya sor)
1. Morfoloji: PARSEME'nin kendi LEMMA/UPOS/FEATS sütunları kullanılır. **Zemberek yok** (Java kurulu değil, gerek de yok). Etiketsiz metin **Stanza** (UD şeması) ile ayrıştırılır.
2. Aday üretimi: **bağımlılık ağacı**, iki yönlü: fiilin bağımlıları (`configs/default.yaml` → `candidates.deprels`) ve fiilin kendisinin isme bağlandığı durumlar (`head_deprels`: `compound`, `compound:lvc`, `acl`; PARSEME TR ağaçlarında isim çoğu zaman baştır, örn. "kabul et") ∪ sözlük eşleme (lemma kümesi + kanonik hal eki). Kayan pencere kullanılmaz. Dev kapsaması %91,8; 3+ bileşenli VMWE'ler yalnızca sözlükle yakalanır.
3. Öznitelikler: eğitimde görülme, deyimleşme oranı, sözlükte bulunma, NPMI/LLR/T-skoru (fiil-bağımlı sayımlarından), morfolojik donukluk; örnek düzeyinde kanonik biçime uyum, ismin niteleyicisi, açık özne, deprel, mesafe.
4. Karar: lojistik regresyon (+ HistGradientBoosting karşılaştırma). Kategori: hafif fiil listesi + eylemsi isim → LVC.full, aksi hâlde VID.
   - **Güncelleme (2026-12-14, kullanıcı onayıyla):** S1+S2 hibritinde görülmemiş adayların kategorisi S2'den (BERTurk VID/LVC olasılık payı) alınır; görülmüş tipler eğitimdeki çoğunluk kategorisini korur. Gerekçe: 5 katlı ölçümde kategorili F1 +1,13 [+0,85, +1,42] (`results/hybrid/exp/bootstrap.md`). S1 (dondurulmuş) hafif fiil kuralını kullanmaya devam eder.
5. Sistemler: **S0** Seen2Seen benzeri temel çizgi, **S1** hibrit sistem, **S2** BERTurk (isteğe bağlı, 5. hafta).

## Deney disiplini
- Ayar ve seçim yalnızca **dev** kümesinde. **test** yalnızca final değerlendirmede, her sistem için bir kez çalıştırılır.
- Puanlama resmi PARSEME `evaluate.py` ile yapılır. MWE ve token düzeyinde P/R/F1 ile sürekli/süreksiz, görülmüş/görülmemiş, varyant ve kategori kırılımları raporlanır.
- Referans (PARSEME 1.3 TR, genel MWE F1): Seen2Seen **65,07**, MTLB-STRUCT **70,72**.

## Ortam ve donanım
- Windows 11; proje içi `.venv` (Python 3.13); torch 2.6 + CUDA 12.4. Bağımlılıklar `requirements.txt`, paket `pip install -e .` ile kurulu.
- RTX 4060 Laptop **8 GB VRAM**, **16 GB RAM**, C: diskinde **~78 GB boş alan**.
  - Arka plan derlemi 20M kelime (Vikipedi TR, Stanza IMST modeli); tek süreç ~1.065 kelime/sn, yani ~5,2 saat. **Paralel süreç çalıştırmayın**: iki süreç birbirini yavaşlatıyor (toplam ~450 kelime/sn). Stanza modelleri `data/raw/stanza_resources/` (308 MB).
  - Ham döküm diske yazılmaz; yalnızca sayımlar tutulur (SQLite, <5 GB).
  - BERTurk eğitimi fp16, batch 16, max_len 128.

## Dizin yapısı
```
configs/default.yaml   # yollar, aday ilişkileri, hafif fiiller, arka plan ayarları
src/vmwe/              # cupt, normalize, tree, lexicon, candidates, association, predict, evaluate, systems/
scripts/               # 01..08 numaralı adım betikleri (sırayla çalıştırılır)
tests/                 # pytest; örnek .cupt fikstürü conftest.py içinde
tools/parseme/         # resmî PARSEME 1.2 araçları (evaluate.py, tsvlib.py)
data/raw/parseme13/TR/ # PARSEME 1.3 TR .cupt (git'e girmez)
data/processed/        # aday/öznitelik tabloları, sayım veritabanı (git'e girmez)
results/               # tahmin .cupt dosyaları ve skor raporları
```

## Komutlar
```bash
.venv/Scripts/python.exe -m pytest                    # testler
.venv/Scripts/python.exe scripts/01_data_stats.py     # veri istatistikleri (Tablo 4 kontrolü)
.venv/Scripts/python.exe scripts/02_run_s0.py         # S0, dev skoru -> results/s0/dev/score.txt
.venv/Scripts/python.exe scripts/03_build_candidates.py  # aday kapsama -> results/candidates/coverage.md
.venv/Scripts/python.exe -u scripts/04_build_background.py > data/processed/background.log 2>&1  # ~5 saat, kaldığı yerden devam eder
.venv/Scripts/python.exe scripts/04_build_background.py --report   # -> results/background/report.md
.venv/Scripts/python.exe scripts/09_build_dictionary.py  # Vikisözlük deyimleri -> data/raw/lexicons/ (05'ten ÖNCE)
.venv/Scripts/python.exe scripts/05_build_features.py   # öznitelik tabloları (~40 sn) -> data/processed/features_*.parquet
.venv/Scripts/python.exe scripts/06_train_s1.py         # S1 LR + HGB, eşik dev'de -> models/, results/s1/dev/summary.md
.venv/Scripts/python.exe scripts/07_final_test.py --system s0 --confirm-final  # YALNIZCA final (s0 | s1 | s1-hgb | s1s2)
.venv/Scripts/python.exe scripts/08_error_analysis.py   # dev hata analizi -> results/s1/dev/error_analysis.md
.venv/Scripts/python.exe scripts/10_experiments.py      # dev: sözlük × eşik deneyleri -> results/experiments/
```
- Dondurulan S1 yapılandırması (2026-12-08): eğitim sözlüğü + Vikisözlük "Türkçe deyimler" (`in_dict` özniteliği), model başına tek eşik. S0 yalnızca eğitim sözlüğünü kullanır. Görülmüş/görülmemiş için ayrı eşik denendi, benimsenmedi (`results/experiments/summary.md`).
- **Final test yapıldı (2026-12-08)**: s0, s1, s1-hgb birer kez çalıştırıldı (`results/test/summary.md`). Bundan sonra test sonucuna bakarak ayar/seçim yapılmaz.
- **İkinci test turu (2026-12-14)**: s2 ve s1s2 (dondurulmuş hibrit) birer kez çalıştırıldı; MWE F1 S2 74,03, S1+S2 76,72 (`results/test/summary.md`, `analysis.md`). Bu ikisi test önceden görüldükten sonra geliştirildi; raporda böyle belirtilir. Artık test kilitli beş sistemin hiçbiri yeniden çalıştırılamaz.
- **Dondurulmuş sistem** (git etiketi `s1-frozen`): `scripts/11_freeze_manifest.py --verify` ile denetlenir; modellerin yedeği `models/frozen/`, paket sürümleri `requirements-lock.txt`. `05`/`06` yeniden çalıştırılırsa modellerin üzerine yazılır; S2 ve yeni S1 denemeleri ayrı dosya/klasör adlarıyla yapılır.
- Dondurma sonrası ölçümler: `07_final_test.py --analyze-saved` (bootstrap; train+dev'e göre görülmemiş), `12_parsed_input.py` (dev, Stanza girdisi), `13_literal_idiomatic.py` (gerçek/mecaz; `data/raw/turkish_idioms/`, github.com/coltekin/turkish-idioms, CC BY 4.0).
- Final raporu (`NLP_Project_Final_Raporu.docx/.pdf`) proje boyunca takip belgesidir: yeni çalışmalar tarihli ayrı bölüm olarak eklenir (Bölüm 10, 2026-12-14: 5 katlı ölçüm, S2, hibrit, A1–A3, gerçek/mecaz, Stanza, ikinci test turu); Bölüm 1–9 değiştirilmez. Hocaya teslim edilecek rapor ayrı, TÜBİTAK formatında akademik bir belge olacak (biçimi henüz konuşulmadı).
- PARSEME 1.2'den beri "görülmemiş" train+dev'e göre tanımlıdır; yayınlarla karşılaştırırken `results/test/analysis.md` değerleri kullanılır.
- **Görülmemiş ölçüm düzeni** (`src/vmwe/cv.py`): train üzerinde 5 katlı, resmî değerlendirici; S0/S1 için `scripts/14_unseen_cv.py` (~10 dk), sonuçlar `results/cv/`. S2 ve yeni S1 denemelerinde kararlar bu düzen + dev ile verilir, test ile değil.
- **S2 (BERTurk)**: `scripts/15_s2_berturk.py --stage dev|cv`; Colab paketi `scripts/16_make_colab_bundle.py` -> `colab/` (zip git'e girmez, test içermez). Kod değişirse paket yeniden üretilir. `requirements-s2.txt`.
- S2 sonuçları (Colab, 5 epoch): 5 katlı ölçümde genel F1 71,60, görülmemiş F1 44,67 (S1-HGB 24,41); dev 72,21 (`results/cv/s2/`, `results/s2/dev/`).
- **S1+S2 hibriti** (`src/vmwe/systems/s1_s2.py`): S1 adaylarına BERTurk olasılık öznitelikleri (`feat`) ve ayrıca S2'nin bulup S1'in üretmediği aday kümeleri (`full`). Olasılıklar cümleyi eğitimde görmemiş modellerden gelir: `scripts/17_s2_probs.py` (Colab, `colab/S2_Hybrid_Probs.ipynb`; 16 model: fold<f>, pair<a><b>, full) -> `results/s2_probs/*.parquet` (git'e girmez). Ardından yerelde `scripts/18_hybrid.py` (~25 dk) -> `results/cv/s1h-*`, `results/hybrid/`, `models/s1h_*.joblib`. Smoke: her iki betikte `--limit N`.
- Hibrit karar deneyleri (`scripts/19_hybrid_experiments.py`, `results/hybrid/exp/`): A1 görülmüş/görülmemiş ayrı eşik ve A3 düşük güvenli S2 adayları (full30/full10) anlamlı kazanç vermedi, benimsenmedi; A2 (S2 kategorisi) benimsendi.
- **Dondurulmuş hibrit** (2026-12-14, git etiketi `hybrid-frozen`): full + HGB + tek eşik 0,825 + görülmemişte S2 kategorisi. `scripts/20_freeze_hybrid.py` -> `models/frozen/s1h_frozen.joblib`, `results/frozen/hybrid_manifest.json`; `--verify` ile denetlenir. Teste gitmeden önce Drive'daki `output/models/s2_berturk` indirilip `models/s2_berturk/`e konur ve `--add-s2-model` ile (dev olasılıklarını yeniden üretme kontrolü) kaydedilir. Test: `07_final_test.py --system s1s2 --confirm-final` (yerel GPU, `transformers` gerekir).
- Kategori kuralı (`categorize.py`): görülmüş tip → eğitimdeki çoğunluk kategorisi; görülmemişte hafif fiil + (eğitimde LVC ismi ya da eğitimde hiç görülmemiş isim) → LVC.full, aksi hâlde VID.
- `load_split(cfg, "test")` bilerek hata verir; test kümesini yalnızca `07_final_test.py` okur ve her sistem için `results/test/<sistem>.lock` yazar.
- Eğitim adayları 5 katlı sözlükle üretilir (`kfold_lexicons`); aksi hâlde her eğitim pozitifi "görülmüş" görünür ve sınıflandırıcı görülmemiş ifadeleri öğrenemez.

## Kurallar
- Raporlar Türkçe; kod, tanımlayıcılar ve yorumlar İngilizce.
- **Yalnızca doğrulanmış kaynaklara atıf yapılır; sayısal sonuç asla uydurulmaz.** İlk taslaktaki literatür tablosu bu yüzden yeniden yazıldı.
- Raporlanan her skor, bir çalıştırma çıktısına (`results/`) dayanmalıdır.
