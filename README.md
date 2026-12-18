# Türkçe fiil merkezli çok kelimeli ifadelerin cümle içinde tanınması

Türkçe cümlelerde deyimleri (VID) ve hafif fiil yapılarını (LVC.full) her geçiş için ayrı ayrı tanıyan, açıklanabilir bir hibrit sistem. Doğal Dil İşleme dersi dönem projesi. Ayrıntılı anlatım `TUBITAK_2209A_Sonuc_Raporu.pdf` dosyasındadır.

Sistemler:

- **S0:** Seen2Seen benzeri temel çizgi.
- **S1-LR / S1-HGB:** bağımlılık ağacından aday üretimi, eğitim sözlüğü, Vikipedi birliktelik istatistikleri ve Vikisözlük'ten öznitelikler, lojistik regresyon / HistGradientBoosting.
- **S2:** BERTurk ile dizi etiketleme.
- **S1+S2:** S1 sınıflandırıcısına BERTurk olasılıkları ve S2 adayları eklenmiş hibrit.

PARSEME 1.3 Türkçe test kümesi, resmî `evaluate.py`, genel MWE düzeyi:

| Sistem | P | R | F1 |
|---|---|---|---|
| S0 | 51,91 | 73,73 | 60,92 |
| S1-LR | 67,63 | 74,91 | 71,08 |
| S1-HGB | 70,88 | 74,77 | 72,78 |
| S2 | 70,98 | 77,35 | 74,03 |
| S1+S2 | 70,73 | 83,81 | 76,72 |

S2 ve S1+S2, ilk test turunun sonuçları bilinirken geliştirildi. Sınırlılıklar raporun 3.4 ve 3.6 bölümlerindedir.

## Kurulum

Gereksinimler: Python 3.13, CUDA'lı bir GPU (Stanza ayrıştırması ve S2 için önerilir).

```bash
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt     # torch (CUDA 12.4), stanza, scikit-learn, pandas...
.venv/Scripts/python.exe -m pip install -r requirements-s2.txt  # yalnızca S2 ve S1+S2 için (transformers)
.venv/Scripts/python.exe -m pip install -e .
```

Linux/macOS'ta `.venv/Scripts/python.exe` yerine `.venv/bin/python` kullanın. Test edilen paket sürümleri `requirements-lock.txt` dosyasındadır.

## Veri (depoda yoktur)

Lisans nedeniyle derlem, tahmin dosyaları ve eğitilmiş modeller depoya konmamıştır.

| Veri | Kaynak | Konum |
|---|---|---|
| PARSEME 1.3 Türkçe (`train/dev/test.cupt`, `*-stats.md`), CC BY-NC-SA 4.0 | LINDAT/CLARIN, http://hdl.handle.net/11372/LRT-5124 | `data/raw/parseme13/TR/` |
| Stanza Türkçe modelleri | `04_build_background.py` ilk çalıştırmada indirir | `data/raw/stanza_resources/` |
| Türkçe Vikipedi (`wikimedia/wikipedia`, `20231101.tr`) | Hugging Face, `04` akışla okur, ham metin saklanmaz | `data/processed/background.sqlite` |
| Vikisözlük "Türkçe deyimler" kategorisi, CC BY-SA | `09_build_dictionary.py` indirir | `data/raw/lexicons/` |
| Türkçe deyim kıyas kümesi, CC BY 4.0 | https://github.com/coltekin/turkish-idioms | `data/raw/turkish_idioms/` |
| PARSEME değerlendirme betiği | PARSEME 1.2 araçları | `tools/parseme/` (depoda) |

Yollar `configs/default.yaml` dosyasında tanımlıdır.

## Çalıştırma

Betikler numara sırasıyla çalıştırılır. Ayar ve seçimler yalnızca geliştirme kümesinde ve eğitim kümesi üzerindeki 5 katlı ölçümde yapılır.

```bash
PY=.venv/Scripts/python.exe
$PY -m pytest                              # birim testleri
$PY scripts/01_data_stats.py               # veri istatistikleri -> results/data_stats.md
$PY scripts/02_run_s0.py                   # S0, dev -> results/s0/dev/
$PY scripts/03_build_candidates.py         # aday kapsaması -> results/candidates/
$PY -u scripts/04_build_background.py      # Vikipedi sayımları (~5 saat, kaldığı yerden devam eder)
$PY scripts/09_build_dictionary.py         # Vikisözlük deyimleri (05'ten önce)
$PY scripts/05_build_features.py           # öznitelik tabloları
$PY scripts/06_train_s1.py                 # S1-LR ve S1-HGB, eşik dev'de -> models/, results/s1/dev/
$PY scripts/08_error_analysis.py           # dev hata analizi
$PY scripts/10_experiments.py              # sözlük ve eşik deneyleri
$PY scripts/14_unseen_cv.py                # 5 katlı görülmemiş ölçüm (S0, S1) -> results/cv/
$PY scripts/12_parsed_input.py             # Stanza girdisiyle dev
$PY scripts/13_literal_idiomatic.py        # gerçek/mecaz testi
```

S2 ve hibrit:

```bash
$PY scripts/15_s2_berturk.py --stage dev   # ya da --stage cv; Colab için: 16_make_colab_bundle.py
$PY scripts/17_s2_probs.py                 # katlar dışı BERTurk olasılıkları (Colab, 16 model)
$PY scripts/18_hybrid.py                   # S1+S2, 5 katlı ölçüm ve dev
$PY scripts/19_hybrid_experiments.py       # karar deneyleri A1–A3
$PY scripts/20_freeze_hybrid.py --verify   # dondurulmuş hibrit manifestosu
```


## Test disiplini

- `load_split(cfg, "test")` bilerek hata verir. Test kümesini yalnızca `scripts/07_final_test.py --system <s0|s1|s1-hgb|s2|s1s2> --confirm-final` okur.
- Bu betik her sistem için `results/test/<sistem>.lock` yazar ve ikinci çalıştırmayı reddeder. Beş sistemin testi yapılmıştır; kilitler depodadır.
- Dondurulan yapılandırmalar `s1-frozen` ve `hybrid-frozen` git etiketleriyle işaretlidir. Model özetleri `scripts/11_freeze_manifest.py --verify` ve `scripts/20_freeze_hybrid.py --verify` ile denetlenir.
- `05` ve `06` yeniden çalıştırılırsa `models/` içindeki modellerin üzerine yazılır.

## Dizin yapısı

```
configs/default.yaml   yollar, aday ilişkileri, hafif fiiller, arka plan ayarları
src/vmwe/              cupt okuma/yazma, normalizasyon, ağaç, sözlük, aday, öznitelik, sistemler
scripts/               01–20 numaralı adım betikleri
tests/                 pytest
tools/parseme/         resmî PARSEME değerlendirme araçları
colab/                 S2 için Colab defterleri
results/               skor raporları (tahmin .cupt dosyaları depoda yok)
```
