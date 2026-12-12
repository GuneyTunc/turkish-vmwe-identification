"""Step 16: pack what S2 needs on Colab into colab/vmwe_colab.zip and write the notebooks.

The zip holds the code, config, official evaluator and the train/dev splits (CC BY-NC-SA: keep it
private, it is not committed). The test split is deliberately left out.
"""

from __future__ import annotations

import json
import zipfile
from pathlib import Path

from vmwe import PROJECT_ROOT

TREES = ("src/vmwe", "scripts", "configs", "tools/parseme")
DATA = ("data/raw/parseme13/TR/train.cupt", "data/raw/parseme13/TR/dev.cupt")

CELLS = [
    ("markdown", """# S2: BERTurk ile Türkçe VMWE tanıma
1. `vmwe_colab.zip` dosyasını Google Drive'ında **MyDrive/vmwe/** klasörüne koy.
2. Menüden *Çalışma zamanı → Çalışma zamanı türünü değiştir → T4 GPU* seç.
3. Hücreleri sırayla çalıştır. Bağlantı koparsa baştan çalıştır: biten katlar atlanır.

Test kümesi pakette yoktur; bu not defteri yalnızca train ve dev kullanır."""),
    ("code", "!nvidia-smi --query-gpu=name,memory.total --format=csv"),
    ("code", """from google.colab import drive
drive.mount('/content/drive')"""),
    ("code", """import os, shutil, zipfile
DRIVE = '/content/drive/MyDrive/vmwe'
WORK = '/content/vmwe'
shutil.rmtree(WORK, ignore_errors=True)
zipfile.ZipFile(f'{DRIVE}/vmwe_colab.zip').extractall(WORK)
# Outputs live on Drive so that a disconnect loses nothing.
for link, target in (('results/s2', 'output/s2'), ('results/cv/s2', 'output/cv_s2'), ('models', 'output/models')):
    os.makedirs(f'{DRIVE}/{target}', exist_ok=True)
    os.makedirs(os.path.dirname(f'{WORK}/{link}'), exist_ok=True)
    os.symlink(f'{DRIVE}/{target}', f'{WORK}/{link}')
os.chdir(WORK)
os.environ['PYTHONPATH'] = f'{WORK}/src'"""),
    ("code", '!pip install -q "transformers>=4.46,<5" pyyaml'),
    ("markdown", "## 1. Aşama: train üzerinde eğit, her epoch'ta dev'i ölç, en iyi epoch'u seç"),
    ("code", "!python scripts/15_s2_berturk.py --stage dev --epochs 5"),
    ("markdown", "## 2. Aşama: görülmemiş ifadeler için 5 katlı ölçüm (seçilen epoch sayısıyla)"),
    ("code", "!python scripts/15_s2_berturk.py --stage cv"),
    ("code", """!cat results/s2/dev/best.json
!cat results/cv/s2/summary.md"""),
    ("markdown", "## 3. Sonuçları indir\nİndirilen zip'i proje klasörüne açman yeterli (model Drive'da kalır)."),
    ("code", """from google.colab import files
with zipfile.ZipFile('/content/s2_results.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for top in ('results/s2', 'results/cv/s2'):
        for root, _, names in os.walk(f'{WORK}/{top}', followlinks=True):
            for name in names:
                path = os.path.join(root, name)
                z.write(path, os.path.relpath(path, WORK))
files.download('/content/s2_results.zip')"""),
]


PROB_CELLS = [
    ("markdown", """# S1+S2 hibriti için BERTurk olasılıkları
Bu not defteri 16 BERTurk modeli eğitir (5 kat + 10 kat çifti + dev için tam model) ve her
cümlenin etiket olasılıklarını, o cümleyi eğitimde görmemiş bir modelden kaydeder.
Hibrit sınıflandırıcı sonra yerelde `scripts/18_hybrid.py` ile kurulur.

1. Güncel `vmwe_colab.zip` dosyasını **MyDrive/vmwe/** klasörüne koy (eskisinin üzerine yaz).
2. *Çalışma zamanı → Çalışma zamanı türünü değiştir → T4 GPU* seç.
3. Hücreleri sırayla çalıştır. Bağlantı koparsa baştan çalıştır: biten işler atlanır.

Tam model için ilk not defterinin Drive'a kaydettiği `output/models/s2_berturk` yeniden kullanılır.
Test kümesi pakette yoktur."""),
    CELLS[1], CELLS[2],
    ("code", """import os, shutil, zipfile
DRIVE = '/content/drive/MyDrive/vmwe'
WORK = '/content/vmwe'
shutil.rmtree(WORK, ignore_errors=True)
zipfile.ZipFile(f'{DRIVE}/vmwe_colab.zip').extractall(WORK)
# Outputs live on Drive so that a disconnect loses nothing.
for link, target in (('results/s2', 'output/s2'), ('results/s2_probs', 'output/s2_probs'), ('models', 'output/models')):
    os.makedirs(f'{DRIVE}/{target}', exist_ok=True)
    os.makedirs(os.path.dirname(f'{WORK}/{link}'), exist_ok=True)
    os.symlink(f'{DRIVE}/{target}', f'{WORK}/{link}')
os.chdir(WORK)
os.environ['PYTHONPATH'] = f'{WORK}/src'"""),
    CELLS[4],
    ("markdown", "## Olasılıkları üret (16 iş, T4'te yaklaşık 1,5 saat)"),
    ("code", "!python scripts/17_s2_probs.py"),
    ("markdown", "## Sonuçları indir\nİndirilen zip'i proje klasörüne açman yeterli."),
    ("code", """from google.colab import files
with zipfile.ZipFile('/content/s2_probs.zip', 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, names in os.walk(f'{WORK}/results/s2_probs', followlinks=True):
        for name in names:
            if name.endswith(('.parquet', '.txt')):
                path = os.path.join(root, name)
                z.write(path, os.path.relpath(path, WORK))
files.download('/content/s2_probs.zip')"""),
]
NOTEBOOKS = {"S2_BERTurk.ipynb": CELLS, "S2_Hybrid_Probs.ipynb": PROB_CELLS}

def notebook(source: list[tuple[str, str]]) -> dict:
    cells = []
    for kind, text in source:
        cell = {"cell_type": kind, "metadata": {}, "source": text.splitlines(keepends=True)}
        if kind == "code":
            cell.update(execution_count=None, outputs=[])
        cells.append(cell)
    return {"cells": cells, "nbformat": 4, "nbformat_minor": 5,
            "metadata": {"accelerator": "GPU", "colab": {"gpuType": "T4"},
                         "kernelspec": {"name": "python3", "display_name": "Python 3"}}}


def main() -> None:
    out = PROJECT_ROOT / "colab"
    out.mkdir(exist_ok=True)
    files = [p for tree in TREES for p in sorted((PROJECT_ROOT / tree).rglob("*"))
             if p.is_file() and "__pycache__" not in p.parts]
    files += [PROJECT_ROOT / d for d in DATA]
    with zipfile.ZipFile(out / "vmwe_colab.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for path in files:
            z.write(path, path.relative_to(PROJECT_ROOT).as_posix())
    for name, cells in NOTEBOOKS.items():
        nb = notebook(cells)
        for i, cell in enumerate(nb["cells"]):
            cell["id"] = f"c{i}"
        (out / name).write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    size = Path(out / "vmwe_colab.zip").stat().st_size / 1e6
    print(f"{len(files)} files -> colab/vmwe_colab.zip ({size:.1f} MB), notebooks {', '.join(NOTEBOOKS)}")


if __name__ == "__main__":
    main()
