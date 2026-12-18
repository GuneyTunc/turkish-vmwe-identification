# Rapor doğrulama tablosu

Bu dosya `verify.py` ile üretilmiştir. Rapordaki her tablo hücresi ve aşağıda listelenen metin ifadeleri, belirtilen kaynak dosyadan yeniden okunarak karşılaştırılmıştır.

Toplam kontrol: 432; uyuşmayan: 0.

| Bölüm | İfade | Rapordaki değer | Kaynaktaki değer | Kaynak | Durum |
|---|---|---|---|---|---|
| 3.5.3 | S0 MWE P | 51,91 | 51,91 | results/test/s0/score.txt | doğru |
| 3.5.3 | S0 MWE R | 73,73 | 73,73 | results/test/s0/score.txt | doğru |
| 3.5.3 | S0 MWE F1 | 60,92 | 60,92 | results/test/s0/score.txt | doğru |
| 3.5.3 | S0 %95 aralık | 58,88-62,91 | 58.88-62.91 | results/test/analysis.md | doğru |
| 3.5.3 | S0 token F1 | 63,74 | 63,74 | results/test/s0/score.txt | doğru |
| 3.5.3 | S1-LR MWE P | 67,63 | 67,63 | results/test/s1/score.txt | doğru |
| 3.5.3 | S1-LR MWE R | 74,91 | 74,91 | results/test/s1/score.txt | doğru |
| 3.5.3 | S1-LR MWE F1 | 71,08 | 71,08 | results/test/s1/score.txt | doğru |
| 3.5.3 | S1-LR %95 aralık | 69,15-72,96 | 69.15-72.96 | results/test/analysis.md | doğru |
| 3.5.3 | S1-LR token F1 | 71,30 | 71,30 | results/test/s1/score.txt | doğru |
| 3.5.3 | S1-HGB MWE P | 70,88 | 70,88 | results/test/s1-hgb/score.txt | doğru |
| 3.5.3 | S1-HGB MWE R | 74,77 | 74,77 | results/test/s1-hgb/score.txt | doğru |
| 3.5.3 | S1-HGB MWE F1 | 72,78 | 72,78 | results/test/s1-hgb/score.txt | doğru |
| 3.5.3 | S1-HGB %95 aralık | 70,87-74,62 | 70.87-74.62 | results/test/analysis.md | doğru |
| 3.5.3 | S1-HGB token F1 | 72,83 | 72,83 | results/test/s1-hgb/score.txt | doğru |
| 3.5.3 | S2 MWE P | 70,98 | 70,98 | results/test/s2/score.txt | doğru |
| 3.5.3 | S2 MWE R | 77,35 | 77,35 | results/test/s2/score.txt | doğru |
| 3.5.3 | S2 MWE F1 | 74,03 | 74,03 | results/test/s2/score.txt | doğru |
| 3.5.3 | S2 %95 aralık | 72,25-75,78 | 72.25-75.78 | results/test/analysis.md | doğru |
| 3.5.3 | S2 token F1 | 74,22 | 74,22 | results/test/s2/score.txt | doğru |
| 3.5.3 | S1+S2 MWE P | 70,73 | 70,73 | results/test/s1s2/score.txt | doğru |
| 3.5.3 | S1+S2 MWE R | 83,81 | 83,81 | results/test/s1s2/score.txt | doğru |
| 3.5.3 | S1+S2 MWE F1 | 76,72 | 76,72 | results/test/s1s2/score.txt | doğru |
| 3.5.3 | S1+S2 %95 aralık | 75,06-78,38 | 75.06-78.38 | results/test/analysis.md | doğru |
| 3.5.3 | S1+S2 token F1 | 76,76 | 76,76 | results/test/s1s2/score.txt | doğru |
| 3.5.4 | Seen-in-train gold | 1.139 | 1139 | results/test/s0/score.txt | doğru |
| 3.5.4 | S0 Seen-in-train F1 | 66,71 | 66,71 | results/test/s0/score.txt | doğru |
| 3.5.4 | S1-LR Seen-in-train F1 | 77,91 | 77,91 | results/test/s1/score.txt | doğru |
| 3.5.4 | S1-HGB Seen-in-train F1 | 79,75 | 79,75 | results/test/s1-hgb/score.txt | doğru |
| 3.5.4 | S2 Seen-in-train F1 | 79,57 | 79,57 | results/test/s2/score.txt | doğru |
| 3.5.4 | S1+S2 Seen-in-train F1 | 81,71 | 81,71 | results/test/s1s2/score.txt | doğru |
| 3.5.4 | Identical-to-train gold | 431 | 431 | results/test/s0/score.txt | doğru |
| 3.5.4 | S0 Identical-to-train F1 | 83,74 | 83,74 | results/test/s0/score.txt | doğru |
| 3.5.4 | S1-LR Identical-to-train F1 | 84,85 | 84,85 | results/test/s1/score.txt | doğru |
| 3.5.4 | S1-HGB Identical-to-train F1 | 85,92 | 85,92 | results/test/s1-hgb/score.txt | doğru |
| 3.5.4 | S2 Identical-to-train F1 | 85,81 | 85,81 | results/test/s2/score.txt | doğru |
| 3.5.4 | S1+S2 Identical-to-train F1 | 86,39 | 86,39 | results/test/s1s2/score.txt | doğru |
| 3.5.4 | Variant-of-train gold | 708 | 708 | results/test/s0/score.txt | doğru |
| 3.5.4 | S0 Variant-of-train F1 | 59,16 | 59,16 | results/test/s0/score.txt | doğru |
| 3.5.4 | S1-LR Variant-of-train F1 | 73,95 | 73,95 | results/test/s1/score.txt | doğru |
| 3.5.4 | S1-HGB Variant-of-train F1 | 76,11 | 76,11 | results/test/s1-hgb/score.txt | doğru |
| 3.5.4 | S2 Variant-of-train F1 | 75,56 | 75,56 | results/test/s2/score.txt | doğru |
| 3.5.4 | S1+S2 Variant-of-train F1 | 78,89 | 78,89 | results/test/s1s2/score.txt | doğru |
| 3.5.4 | Unseen-in-train gold | 300 | 300 | results/test/s0/score.txt | doğru |
| 3.5.4 | S0 Unseen-in-train F1 | 3,15 | 3,15 | results/test/s0/score.txt | doğru |
| 3.5.4 | S1-LR Unseen-in-train F1 | 22,87 | 22,87 | results/test/s1/score.txt | doğru |
| 3.5.4 | S1-HGB Unseen-in-train F1 | 24,60 | 24,60 | results/test/s1-hgb/score.txt | doğru |
| 3.5.4 | S2 Unseen-in-train F1 | 52,22 | 52,22 | results/test/s2/score.txt | doğru |
| 3.5.4 | S1+S2 Unseen-in-train F1 | 52,77 | 52,77 | results/test/s1s2/score.txt | doğru |
| 3.5.4 | Continuous gold | 1.375 | 1375 | results/test/s0/score.txt | doğru |
| 3.5.4 | S0 Continuous F1 | 68,29 | 68,29 | results/test/s0/score.txt | doğru |
| 3.5.4 | S1-LR Continuous F1 | 72,53 | 72,53 | results/test/s1/score.txt | doğru |
| 3.5.4 | S1-HGB Continuous F1 | 74,28 | 74,28 | results/test/s1-hgb/score.txt | doğru |
| 3.5.4 | S2 Continuous F1 | 75,38 | 75,38 | results/test/s2/score.txt | doğru |
| 3.5.4 | S1+S2 Continuous F1 | 77,98 | 77,98 | results/test/s1s2/score.txt | doğru |
| 3.5.4 | Discontinuous gold | 64 | 64 | results/test/s0/score.txt | doğru |
| 3.5.4 | S0 Discontinuous F1 | 16,23 | 16,23 | results/test/s0/score.txt | doğru |
| 3.5.4 | S1-LR Discontinuous F1 | 15,58 | 15,58 | results/test/s1/score.txt | doğru |
| 3.5.4 | S1-HGB Discontinuous F1 | 26,09 | 26,09 | results/test/s1-hgb/score.txt | doğru |
| 3.5.4 | S2 Discontinuous F1 | 42,28 | 42,28 | results/test/s2/score.txt | doğru |
| 3.5.4 | S1+S2 Discontinuous F1 | 39,22 | 39,22 | results/test/s1s2/score.txt | doğru |
| 3.5.4 | VID gold | 751 | 751 | results/test/s0/score.txt | doğru |
| 3.5.4 | S0 VID F1 | 60,23 | 60,23 | results/test/s0/score.txt | doğru |
| 3.5.4 | S1-LR VID F1 | 66,37 | 66,37 | results/test/s1/score.txt | doğru |
| 3.5.4 | S1-HGB VID F1 | 68,33 | 68,33 | results/test/s1-hgb/score.txt | doğru |
| 3.5.4 | S2 VID F1 | 70,41 | 70,41 | results/test/s2/score.txt | doğru |
| 3.5.4 | S1+S2 VID F1 | 73,24 | 73,24 | results/test/s1s2/score.txt | doğru |
| 3.5.4 | LVC.full gold | 688 | 688 | results/test/s0/score.txt | doğru |
| 3.5.4 | S0 LVC.full F1 | 59,43 | 59,43 | results/test/s0/score.txt | doğru |
| 3.5.4 | S1-LR LVC.full F1 | 72,36 | 72,36 | results/test/s1/score.txt | doğru |
| 3.5.4 | S1-HGB LVC.full F1 | 73,97 | 73,97 | results/test/s1-hgb/score.txt | doğru |
| 3.5.4 | S2 LVC.full F1 | 75,14 | 75,14 | results/test/s2/score.txt | doğru |
| 3.5.4 | S1+S2 LVC.full F1 | 77,48 | 77,48 | results/test/s1s2/score.txt | doğru |
| 3.5.5 | S1-LR − S0 ortalama | 10,15 | 10.15 | results/test/analysis.md | doğru |
| 3.5.5 | S1-LR − S0 aralık | [+8,56, +11,77] | [+8.56, +11.77] | results/test/analysis.md | doğru |
| 3.5.5 | S1-LR − S0 anlamlılık | Evet | Evet | results/test/analysis.md | doğru |
| 3.5.5 | S1-HGB − S0 ortalama | 11,85 | 11.85 | results/test/analysis.md | doğru |
| 3.5.5 | S1-HGB − S0 aralık | [+10,17, +13,54] | [+10.17, +13.54] | results/test/analysis.md | doğru |
| 3.5.5 | S1-HGB − S0 anlamlılık | Evet | Evet | results/test/analysis.md | doğru |
| 3.5.5 | S1-HGB − S1-LR ortalama | 1,70 | 1.70 | results/test/analysis.md | doğru |
| 3.5.5 | S1-HGB − S1-LR aralık | [+0,68, +2,70] | [+0.68, +2.70] | results/test/analysis.md | doğru |
| 3.5.5 | S1-HGB − S1-LR anlamlılık | Evet | Evet | results/test/analysis.md | doğru |
| 3.5.5 | S2 − S1-HGB ortalama | 1,25 | 1.25 | results/test/analysis.md | doğru |
| 3.5.5 | S2 − S1-HGB aralık | [−0,53, +3,05] | [−0.53, +3.05] | results/test/analysis.md | doğru |
| 3.5.5 | S2 − S1-HGB anlamlılık | Hayır | Hayır | results/test/analysis.md | doğru |
| 3.5.5 | S1+S2 − S1-HGB ortalama | 3,95 | 3.95 | results/test/analysis.md | doğru |
| 3.5.5 | S1+S2 − S1-HGB aralık | [+2,67, +5,25] | [+2.67, +5.25] | results/test/analysis.md | doğru |
| 3.5.5 | S1+S2 − S1-HGB anlamlılık | Evet | Evet | results/test/analysis.md | doğru |
| 3.5.5 | S1+S2 − S2 ortalama | 2,70 | 2.70 | results/test/analysis.md | doğru |
| 3.5.5 | S1+S2 − S2 aralık | [+1,47, +3,92] | [+1.47, +3.92] | results/test/analysis.md | doğru |
| 3.5.5 | S1+S2 − S2 anlamlılık | Evet | Evet | results/test/analysis.md | doğru |
| 3.5.5 | S1+S2 − S0 ortalama | 15,80 | 15.80 | results/test/analysis.md | doğru |
| 3.5.5 | S1+S2 − S0 aralık | [+14,03, +17,64] | [+14.03, +17.64] | results/test/analysis.md | doğru |
| 3.5.5 | S1+S2 − S0 anlamlılık | Evet | Evet | results/test/analysis.md | doğru |
| 3.5.5 | S0 train+dev P | 29,41 | 29.41 | results/test/analysis.md | doğru |
| 3.5.5 | S0 train+dev R | 1,73 | 1.73 | results/test/analysis.md | doğru |
| 3.5.5 | S0 train+dev F1 | 3,27 | 3.27 | results/test/analysis.md | doğru |
| 3.5.5 | S0 train+dev Seen | 66,48 | 66.48 | results/test/analysis.md | doğru |
| 3.5.5 | S1-LR train+dev P | 56,76 | 56.76 | results/test/analysis.md | doğru |
| 3.5.5 | S1-LR train+dev R | 14,53 | 14.53 | results/test/analysis.md | doğru |
| 3.5.5 | S1-LR train+dev F1 | 23,14 | 23.14 | results/test/analysis.md | doğru |
| 3.5.5 | S1-LR train+dev Seen | 77,60 | 77.60 | results/test/analysis.md | doğru |
| 3.5.5 | S1-HGB train+dev P | 61,64 | 61.64 | results/test/analysis.md | doğru |
| 3.5.5 | S1-HGB train+dev R | 15,57 | 15.57 | results/test/analysis.md | doğru |
| 3.5.5 | S1-HGB train+dev F1 | 24,86 | 24.86 | results/test/analysis.md | doğru |
| 3.5.5 | S1-HGB train+dev Seen | 79,46 | 79.46 | results/test/analysis.md | doğru |
| 3.5.5 | S2 train+dev P | 50,17 | 50.17 | results/test/analysis.md | doğru |
| 3.5.5 | S2 train+dev R | 52,25 | 52.25 | results/test/analysis.md | doğru |
| 3.5.5 | S2 train+dev F1 | 51,19 | 51.19 | results/test/analysis.md | doğru |
| 3.5.5 | S2 train+dev Seen | 79,60 | 79.60 | results/test/analysis.md | doğru |
| 3.5.5 | S1+S2 train+dev P | 57,69 | 57.69 | results/test/analysis.md | doğru |
| 3.5.5 | S1+S2 train+dev R | 46,71 | 46.71 | results/test/analysis.md | doğru |
| 3.5.5 | S1+S2 train+dev F1 | 51,63 | 51.63 | results/test/analysis.md | doğru |
| 3.5.5 | S1+S2 train+dev Seen | 81,72 | 81.72 | results/test/analysis.md | doğru |
| 3.5.1 | S0 dev sütun 1 | 62,54 | 62.54 | results/s1/dev/summary.md | doğru |
| 3.5.1 | S0 dev sütun 2 | 68,71 | 68.71 | results/s1/dev/summary.md | doğru |
| 3.5.1 | S0 dev sütun 3 | 1,94 | 1.94 | results/s1/dev/summary.md | doğru |
| 3.5.1 | S0 dev sütun 4 | 16,57 | 16.57 | results/s1/dev/summary.md | doğru |
| 3.5.1 | S0 dev sütun 5 | 62,57 | 62.57 | results/s1/dev/summary.md | doğru |
| 3.5.1 | S0 dev sütun 6 | 61,10 | 61.10 | results/s1/dev/summary.md | doğru |
| 3.5.1 | S1-LR dev sütun 1 | 72,30 | 72.30 | results/hybrid/summary.md (Dev) | doğru |
| 3.5.1 | S1-LR dev sütun 2 | 79,86 | 79.86 | results/hybrid/summary.md (Dev) | doğru |
| 3.5.1 | S1-LR dev sütun 3 | 19,67 | 19.67 | results/hybrid/summary.md (Dev) | doğru |
| 3.5.1 | S1-LR dev sütun 4 | 14,81 | 14.81 | results/hybrid/summary.md (Dev) | doğru |
| 3.5.1 | S1-LR dev sütun 5 | 68,56 | 68.56 | results/hybrid/summary.md (Dev) | doğru |
| 3.5.1 | S1-LR dev sütun 6 | 72,80 | 72.80 | results/hybrid/summary.md (Dev) | doğru |
| 3.5.1 | S1-HGB dev sütun 1 | 74,29 | 74.29 | results/hybrid/summary.md (Dev) | doğru |
| 3.5.1 | S1-HGB dev sütun 2 | 81,59 | 81.59 | results/hybrid/summary.md (Dev) | doğru |
| 3.5.1 | S1-HGB dev sütun 3 | 24,59 | 24.59 | results/hybrid/summary.md (Dev) | doğru |
| 3.5.1 | S1-HGB dev sütun 4 | 38,89 | 38.89 | results/hybrid/summary.md (Dev) | doğru |
| 3.5.1 | S1-HGB dev sütun 5 | 68,81 | 68.81 | results/hybrid/summary.md (Dev) | doğru |
| 3.5.1 | S1-HGB dev sütun 6 | 75,44 | 75.44 | results/hybrid/summary.md (Dev) | doğru |
| 3.5.1 | S2 dev sütun 1 | 72,21 | 72.21 | results/hybrid/summary.md (Dev) | doğru |
| 3.5.1 | S2 dev sütun 2 | 79,37 | 79.37 | results/hybrid/summary.md (Dev) | doğru |
| 3.5.1 | S2 dev sütun 3 | 47,27 | 47.27 | results/hybrid/summary.md (Dev) | doğru |
| 3.5.1 | S2 dev sütun 4 | 47,06 | 47.06 | results/hybrid/summary.md (Dev) | doğru |
| 3.5.1 | S2 dev sütun 5 | 66,79 | 66.79 | results/hybrid/summary.md (Dev) | doğru |
| 3.5.1 | S2 dev sütun 6 | 74,41 | 74.41 | results/hybrid/summary.md (Dev) | doğru |
| 3.5.1 | S1+S2 dev sütun 1 | 75,54 | 75.54 | results/hybrid/exp/summary.md (full_hgb-a2) | doğru |
| 3.5.1 | S1+S2 dev sütun 2 | 82,21 | 82.21 | results/hybrid/exp/summary.md (full_hgb-a2) | doğru |
| 3.5.1 | S1+S2 dev sütun 3 | 46,32 | 46.32 | results/hybrid/exp/summary.md (full_hgb-a2) | doğru |
| 3.5.1 | S1+S2 dev sütun 4 | 43,90 | 43.90 | results/hybrid/exp/summary.md (full_hgb-a2) | doğru |
| 3.5.1 | S1+S2 dev sütun 5 | 71,24 | 71.24 | results/hybrid/exp/summary.md (full_hgb-a2) | doğru |
| 3.5.1 | S1+S2 dev sütun 6 | 76,60 | 76.60 | results/hybrid/exp/summary.md (full_hgb-a2) | doğru |
| 3.5.2 | S0 cv genel | 62,09 | 62.09 | results/cv/s0/summary.md | doğru |
| 3.5.2 | S0 cv görülmüş | 69,02 | 69.02 | results/cv/s0/summary.md | doğru |
| 3.5.2 | S0 cv görülmemiş | 2,80 | 2.80 | results/cv/s0/summary.md | doğru |
| 3.5.2 | S0 cv görülmemiş R | 1,46 | 1.46 | results/cv/s0/summary.md | doğru |
| 3.5.2 | S0 cv süreksiz | 13,53 | 13.53 | results/cv/s0/summary.md | doğru |
| 3.5.2 | S0 cv VID | 61,72 | 61.72 | results/cv/s0/summary.md | doğru |
| 3.5.2 | S0 cv LVC | 59,84 | 59.84 | results/cv/s0/summary.md | doğru |
| 3.5.2 | S1-LR cv sütun 1 | 71,03 | 71.03 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S1-LR cv sütun 2 | 79,49 | 79.49 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S1-LR cv sütun 3 | 20,84 | 20.84 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S1-LR cv sütun 4 | 13,24 | 13.24 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S1-LR cv sütun 5 | 22,39 | 22.39 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S1-LR cv sütun 6 | 67,04 | 67.04 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S1-LR cv sütun 7 | 71,16 | 71.16 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S1-HGB cv sütun 1 | 72,49 | 72.49 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S1-HGB cv sütun 2 | 80,51 | 80.51 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S1-HGB cv sütun 3 | 24,41 | 24.41 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S1-HGB cv sütun 4 | 15,22 | 15.22 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S1-HGB cv sütun 5 | 31,62 | 31.62 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S1-HGB cv sütun 6 | 68,11 | 68.11 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S1-HGB cv sütun 7 | 73,02 | 73.02 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S2 cv sütun 1 | 71,60 | 71.60 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S2 cv sütun 2 | 79,69 | 79.69 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S2 cv sütun 3 | 44,67 | 44.67 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S2 cv sütun 4 | 45,65 | 45.65 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S2 cv sütun 5 | 35,60 | 35.60 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S2 cv sütun 6 | 67,00 | 67.00 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S2 cv sütun 7 | 72,81 | 72.81 | results/hybrid/summary.md (5-fold) | doğru |
| 3.5.2 | S1+S2 cv sütun 1 | 74,54 | 74.54 | results/hybrid/exp/summary.md (full_hgb-a2) | doğru |
| 3.5.2 | S1+S2 cv sütun 2 | 82,01 | 82.01 | results/hybrid/exp/summary.md (full_hgb-a2) | doğru |
| 3.5.2 | S1+S2 cv sütun 3 | 41,23 | 41.23 | results/hybrid/exp/summary.md (full_hgb-a2) | doğru |
| 3.5.2 | S1+S2 cv sütun 4 | 33,36 | 33.36 | results/hybrid/exp/summary.md (full_hgb-a2) | doğru |
| 3.5.2 | S1+S2 cv sütun 5 | 41,51 | 41.51 | results/hybrid/exp/summary.md (full_hgb-a2) | doğru |
| 3.5.2 | S1+S2 cv sütun 6 | 70,50 | 70.50 | results/hybrid/exp/summary.md (full_hgb-a2) | doğru |
| 3.5.2 | S1+S2 cv sütun 7 | 75,37 | 75.37 | results/hybrid/exp/summary.md (full_hgb-a2) | doğru |
| 3.5.6 | S0 derlem | 62,54 | 62.54 | results/parsed_input/summary.md | doğru |
| 3.5.6 | S0 Stanza | 59,54 | 59.54 | results/parsed_input/summary.md | doğru |
| 3.5.6 | S0 fark | −3,00 | −3,00 | hesap | doğru |
| 3.5.6 | S1-LR derlem | 72,30 | 72.30 | results/parsed_input/summary.md | doğru |
| 3.5.6 | S1-LR Stanza | 70,81 | 70.81 | results/parsed_input/summary.md | doğru |
| 3.5.6 | S1-LR fark | −1,49 | −1,49 | hesap | doğru |
| 3.5.6 | S1-HGB derlem | 74,29 | 74.29 | results/parsed_input/summary.md | doğru |
| 3.5.6 | S1-HGB Stanza | 71,47 | 71.47 | results/parsed_input/summary.md | doğru |
| 3.5.6 | S1-HGB fark | −2,82 | −2,82 | hesap | doğru |
| 3.5.6 | S2 derlem | 72,21 | 72.21 | results/parsed_input/summary.md | doğru |
| 3.5.6 | S2 Stanza | 72,21 | 72.21 | results/parsed_input/summary.md | doğru |
| 3.5.6 | S2 fark | 0,00 | 0,00 | hesap | doğru |
| 3.5.6 | S1+S2 derlem | 75,54 | 75.54 | results/parsed_input/summary.md | doğru |
| 3.5.6 | S1+S2 Stanza | 75,05 | 75.05 | results/parsed_input/summary.md | doğru |
| 3.5.6 | S1+S2 fark | −0,49 | −0,49 | hesap | doğru |
| 3.5.6 | uyuşma lemma ([\d.]+)% | 90,3 | 90,3 | results/parsed_input/summary.md | doğru |
| 3.5.6 | uyuşma UPOS ([\d.]+)% | 88,5 | 88,5 | results/parsed_input/summary.md | doğru |
| 3.5.6 | uyuşma head ([\d.]+)% | 62,8 | 62,8 | results/parsed_input/summary.md | doğru |
| 3.5.7 | S0 mecaz bulundu | 20 | 20 | results/literal/summary.md | doğru |
| 3.5.7 | S0 gerçek işaretlendi | 20 | 20 | results/literal/summary.md | doğru |
| 3.5.7 | S0 yalnız mecaz | 1 | 1 | results/literal/summary.md | doğru |
| 3.5.7 | S0 yalnız gerçek | 1 | 1 | results/literal/summary.md | doğru |
| 3.5.7 | S0 p | 1 | 1 | results/literal/summary.md | doğru |
| 3.5.7 | S0 kesinlik | 50,0 | 50.0 | results/literal/summary.md | doğru |
| 3.5.7 | S1-LR mecaz bulundu | 27 | 27 | results/literal/summary.md | doğru |
| 3.5.7 | S1-LR gerçek işaretlendi | 27 | 27 | results/literal/summary.md | doğru |
| 3.5.7 | S1-LR yalnız mecaz | 2 | 2 | results/literal/summary.md | doğru |
| 3.5.7 | S1-LR yalnız gerçek | 2 | 2 | results/literal/summary.md | doğru |
| 3.5.7 | S1-LR p | 1 | 1 | results/literal/summary.md | doğru |
| 3.5.7 | S1-LR kesinlik | 50,0 | 50.0 | results/literal/summary.md | doğru |
| 3.5.7 | S1-HGB mecaz bulundu | 20 | 20 | results/literal/summary.md | doğru |
| 3.5.7 | S1-HGB gerçek işaretlendi | 20 | 20 | results/literal/summary.md | doğru |
| 3.5.7 | S1-HGB yalnız mecaz | 3 | 3 | results/literal/summary.md | doğru |
| 3.5.7 | S1-HGB yalnız gerçek | 3 | 3 | results/literal/summary.md | doğru |
| 3.5.7 | S1-HGB p | 1 | 1 | results/literal/summary.md | doğru |
| 3.5.7 | S1-HGB kesinlik | 50,0 | 50.0 | results/literal/summary.md | doğru |
| 3.5.7 | S2 mecaz bulundu | 33 | 33 | results/literal/summary.md | doğru |
| 3.5.7 | S2 gerçek işaretlendi | 12 | 12 | results/literal/summary.md | doğru |
| 3.5.7 | S2 yalnız mecaz | 22 | 22 | results/literal/summary.md | doğru |
| 3.5.7 | S2 yalnız gerçek | 1 | 1 | results/literal/summary.md | doğru |
| 3.5.7 | S2 p | 5,7e-6 | 5.7e-06 | results/literal/summary.md | doğru |
| 3.5.7 | S2 kesinlik | 73,3 | 73.3 | results/literal/summary.md | doğru |
| 3.5.7 | S1+S2 mecaz bulundu | 35 | 35 | results/literal/summary.md | doğru |
| 3.5.7 | S1+S2 gerçek işaretlendi | 13 | 13 | results/literal/summary.md | doğru |
| 3.5.7 | S1+S2 yalnız mecaz | 22 | 22 | results/literal/summary.md | doğru |
| 3.5.7 | S1+S2 yalnız gerçek | 0 | 0 | results/literal/summary.md | doğru |
| 3.5.7 | S1+S2 p | 4,8e-7 | 4.8e-07 | results/literal/summary.md | doğru |
| 3.5.7 | S1+S2 kesinlik | 72,9 | 72.9 | results/literal/summary.md | doğru |
| 3.7.1 | Eğitim sözlüğü, tek eşik sütun 1 | 73,71 | 73.71 | results/experiments/summary.md | doğru |
| 3.7.1 | Eğitim sözlüğü, tek eşik sütun 2 | 16,22 | 16.22 | results/experiments/summary.md | doğru |
| 3.7.1 | Eğitim sözlüğü, tek eşik sütun 3 | 20,69 | 20.69 | results/experiments/summary.md | doğru |
| 3.7.1 | Eğitim sözlüğü, tek eşik sütun 4 | 72,84 | 72.84 | results/experiments/summary.md | doğru |
| 3.7.1 | Eğitim sözlüğü, ayrı eşik sütun 1 | 74,28 | 74.28 | results/experiments/summary.md | doğru |
| 3.7.1 | Eğitim sözlüğü, ayrı eşik sütun 2 | 26,02 | 26.02 | results/experiments/summary.md | doğru |
| 3.7.1 | Eğitim sözlüğü, ayrı eşik sütun 3 | 20,69 | 20.69 | results/experiments/summary.md | doğru |
| 3.7.1 | Eğitim sözlüğü, ayrı eşik sütun 4 | 73,64 | 73.64 | results/experiments/summary.md | doğru |
| 3.7.1 | + Vikisözlük, tek eşik (seçilen) sütun 1 | 74,29 | 74.29 | results/experiments/summary.md | doğru |
| 3.7.1 | + Vikisözlük, tek eşik (seçilen) sütun 2 | 24,59 | 24.59 | results/experiments/summary.md | doğru |
| 3.7.1 | + Vikisözlük, tek eşik (seçilen) sütun 3 | 38,89 | 38.89 | results/experiments/summary.md | doğru |
| 3.7.1 | + Vikisözlük, tek eşik (seçilen) sütun 4 | 73,92 | 73.92 | results/experiments/summary.md | doğru |
| 3.7.1 | + Vikisözlük, ayrı eşik sütun 1 | 74,45 | 74.45 | results/experiments/summary.md | doğru |
| 3.7.1 | + Vikisözlük, ayrı eşik sütun 2 | 28,12 | 28.12 | results/experiments/summary.md | doğru |
| 3.7.1 | + Vikisözlük, ayrı eşik sütun 3 | 38,89 | 38.89 | results/experiments/summary.md | doğru |
| 3.7.1 | + Vikisözlük, ayrı eşik sütun 4 | 73,78 | 73.78 | results/experiments/summary.md | doğru |
| 3.7.1 | full (HGB) − feat (HGB) fark | 0,29 | 0.29 | results/hybrid/*bootstrap.md | doğru |
| 3.7.1 | full (HGB) − feat (HGB) aralık | [−0,14, 0,73] | [-0.14, 0.73] | results/hybrid/*bootstrap.md | doğru |
| 3.7.1 | full (LR) − feat (LR) fark | 0,43 | 0.43 | results/hybrid/*bootstrap.md | doğru |
| 3.7.1 | full (LR) − feat (LR) aralık | [0,10, 0,79] | [0.10, 0.79] | results/hybrid/*bootstrap.md | doğru |
| 3.7.1 | full (HGB) − full (LR) fark | 0,03 | 0.03 | results/hybrid/*bootstrap.md | doğru |
| 3.7.1 | full (HGB) − full (LR) aralık | [−0,50, 0,54] | [-0.50, 0.54] | results/hybrid/*bootstrap.md | doğru |
| 3.7.1 | A1: görülmüş/görülmemiş ayrı eşik fark | −0,13 | -0.13 | results/hybrid/*bootstrap.md | doğru |
| 3.7.1 | A1: görülmüş/görülmemiş ayrı eşik aralık | [−0,46, 0,19] | [-0.46, 0.19] | results/hybrid/*bootstrap.md | doğru |
| 3.7.1 | A2: görülmemişte S2 kategorisi fark | 1,13 | 1.13 | results/hybrid/*bootstrap.md | doğru |
| 3.7.1 | A2: görülmemişte S2 kategorisi aralık | [0,85, 1,42] | [0.85, 1.42] | results/hybrid/*bootstrap.md | doğru |
| 3.7.1 | A3: düşük güvenli S2 adayları (0,3) fark | 0,23 | 0.23 | results/hybrid/*bootstrap.md | doğru |
| 3.7.1 | A3: düşük güvenli S2 adayları (0,3) aralık | [−0,15, 0,61] | [-0.15, 0.61] | results/hybrid/*bootstrap.md | doğru |
| 3.7.1 | A3: düşük güvenli S2 adayları (0,1) fark | −0,01 | -0.01 | results/hybrid/*bootstrap.md | doğru |
| 3.7.1 | A3: düşük güvenli S2 adayları (0,1) aralık | [−0,39, 0,38] | [-0.39, 0.38] | results/hybrid/*bootstrap.md | doğru |
| 3.7.2 | HGB 1. (gap) | 0,1723 | 0,1723 | results/s1/dev/hgb/model_report.md | doğru |
| 3.7.2 | LR 1. (bg_log_count) | 0,0523 | 0,0523 | results/s1/dev/lr/model_report.md | doğru |
| 3.7.2 | HGB 2. (idiomaticity) | 0,1184 | 0,1184 | results/s1/dev/hgb/model_report.md | doğru |
| 3.7.2 | LR 2. (anchor_log_prior) | 0,0511 | 0,0511 | results/s1/dev/lr/model_report.md | doğru |
| 3.7.2 | HGB 3. (anchor_log_prior) | 0,0308 | 0,0308 | results/s1/dev/hgb/model_report.md | doğru |
| 3.7.2 | LR 3. (bg_log_llr) | 0,0447 | 0,0447 | results/s1/dev/lr/model_report.md | doğru |
| 3.7.2 | HGB 4. (rel) | 0,0195 | 0,0195 | results/s1/dev/hgb/model_report.md | doğru |
| 3.7.2 | LR 4. (discontinuous) | 0,0419 | 0,0419 | results/s1/dev/lr/model_report.md | doğru |
| 3.7.2 | HGB 5. (anchor_idiom) | 0,0155 | 0,0155 | results/s1/dev/hgb/model_report.md | doğru |
| 3.7.2 | LR 5. (src_lex) | 0,0360 | 0,0360 | results/s1/dev/lr/model_report.md | doğru |
| 3.7.3 | Görülmüş sütun 1 | 370 | 370 | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | Görülmüş sütun 2 | 3 | 3 | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | Görülmüş sütun 3 | 26 | 26 | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | Görülmüş sütun 4 | 7 | 7 | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | Görülmüş sütun 5 | 333 | 333 | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | Görülmemiş sütun 1 | 96 | 96 | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | Görülmemiş sütun 2 | 33 | 33 | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | Görülmemiş sütun 3 | 49 | 49 | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | Görülmemiş sütun 4 | 4 | 4 | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | Görülmemiş sütun 5 | 10 | 10 | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | Süreksiz sütun 1 | 25 | 25 | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | Süreksiz sütun 2 | 5 | 5 | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | Süreksiz sütun 3 | 13 | 13 | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | Süreksiz sütun 4 | 0 | 0 | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | Süreksiz sütun 5 | 7 | 7 | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | Tümü sütun 1 | 466 | 466 | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | Tümü sütun 2 | 36 | 36 | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | Tümü sütun 3 | 75 | 75 | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | Tümü sütun 4 | 11 | 11 | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | Tümü sütun 5 | 343 | 343 | results/s1/dev/error_analysis.md | doğru |
| 3.2.1 | train sütun 1 | 16.730 | 16730 | results/data_stats.md | doğru |
| 3.2.1 | train sütun 2 | 248.697 | 248697 | results/data_stats.md | doğru |
| 3.2.1 | train sütun 3 | 5.824 | 5824 | results/data_stats.md | doğru |
| 3.2.1 | train sütun 4 | 3.140 | 3140 | results/data_stats.md | doğru |
| 3.2.1 | train sütun 5 | 2.679 | 2679 | results/data_stats.md | doğru |
| 3.2.1 | dev sütun 1 | 1.396 | 1396 | results/data_stats.md | doğru |
| 3.2.1 | dev sütun 2 | 20.679 | 20679 | results/data_stats.md | doğru |
| 3.2.1 | dev sütun 3 | 466 | 466 | results/data_stats.md | doğru |
| 3.2.1 | dev sütun 4 | 250 | 250 | results/data_stats.md | doğru |
| 3.2.1 | dev sütun 5 | 216 | 216 | results/data_stats.md | doğru |
| 3.2.1 | test sütun 1 | 4.180 | 4180 | results/data_stats.md | doğru |
| 3.2.1 | test sütun 2 | 62.793 | 62793 | results/data_stats.md | doğru |
| 3.2.1 | test sütun 3 | 1.439 | 1439 | results/data_stats.md | doğru |
| 3.2.1 | test sütun 4 | 751 | 751 | results/data_stats.md | doğru |
| 3.2.1 | test sütun 5 | 688 | 688 | results/data_stats.md | doğru |
| 3.2.2 | kabul etmek sayım | 13.485 | 13485 | results/background/report.md | doğru |
| 3.2.2 | kabul etmek NPMI | 0,561 | 0.561 | results/background/report.md | doğru |
| 3.2.2 | kabul etmek LLR | 78.728,3 | 78728.3 | results/background/report.md | doğru |
| 3.2.2 | kabul etmek donukluk | 0,999 | 0.999 | results/background/report.md | doğru |
| 3.2.2 | kabul etmek baskın pay | 1,000 | 1.000 | results/background/report.md | doğru |
| 3.2.2 | karar vermek sayım | 3.642 | 3642 | results/background/report.md | doğru |
| 3.2.2 | karar vermek NPMI | 0,426 | 0.426 | results/background/report.md | doğru |
| 3.2.2 | karar vermek LLR | 16.534,9 | 16534.9 | results/background/report.md | doğru |
| 3.2.2 | karar vermek donukluk | 0,793 | 0.793 | results/background/report.md | doğru |
| 3.2.2 | karar vermek baskın pay | 0,864 | 0.864 | results/background/report.md | doğru |
| 3.2.2 | adım atmak sayım | 667 | 667 | results/background/report.md | doğru |
| 3.2.2 | adım atmak NPMI | 0,539 | 0.539 | results/background/report.md | doğru |
| 3.2.2 | adım atmak LLR | 5.371,9 | 5371.9 | results/background/report.md | doğru |
| 3.2.2 | adım atmak donukluk | 0,453 | 0.453 | results/background/report.md | doğru |
| 3.2.2 | adım atmak baskın pay | 0,487 | 0.487 | results/background/report.md | doğru |
| 3.2.2 | tavır almak sayım | 67 | 67 | results/background/report.md | doğru |
| 3.2.2 | tavır almak NPMI | 0,152 | 0.152 | results/background/report.md | doğru |
| 3.2.2 | tavır almak LLR | 121,8 | 121.8 | results/background/report.md | doğru |
| 3.2.2 | tavır almak donukluk | 0,724 | 0.724 | results/background/report.md | doğru |
| 3.2.2 | tavır almak baskın pay | 0,925 | 0.925 | results/background/report.md | doğru |
| 3.2.2 | gözden düşmek sayım | 73 | 73 | results/background/report.md | doğru |
| 3.2.2 | gözden düşmek NPMI | 0,159 | 0.159 | results/background/report.md | doğru |
| 3.2.2 | gözden düşmek LLR | 134,0 | 134.0 | results/background/report.md | doğru |
| 3.2.2 | gözden düşmek donukluk | 0,545 | 0.545 | results/background/report.md | doğru |
| 3.2.2 | gözden düşmek baskın pay | 0,740 | 0.740 | results/background/report.md | doğru |
| 3.2.2 | kitap okumak sayım | 251 | 251 | results/background/report.md | doğru |
| 3.2.2 | kitap okumak NPMI | 0,268 | 0.268 | results/background/report.md | doğru |
| 3.2.2 | kitap okumak LLR | 843,1 | 843.1 | results/background/report.md | doğru |
| 3.2.2 | kitap okumak donukluk | 0,213 | 0.213 | results/background/report.md | doğru |
| 3.2.2 | kitap okumak baskın pay | 0,287 | 0.287 | results/background/report.md | doğru |
| 3.2.2 | kitap almak sayım | 111 | 111 | results/background/report.md | doğru |
| 3.2.2 | kitap almak NPMI | −0,075 | -0.075 | results/background/report.md | doğru |
| 3.2.2 | kitap almak LLR | 93,5 | 93.5 | results/background/report.md | doğru |
| 3.2.2 | kitap almak donukluk | 0,144 | 0.144 | results/background/report.md | doğru |
| 3.2.2 | kitap almak baskın pay | 0,162 | 0.162 | results/background/report.md | doğru |
| 3.6 | S0 P | 51,91 | 51,91 | results/test/s0/score.txt | doğru |
| 3.6 | S0 R | 73,73 | 73,73 | results/test/s0/score.txt | doğru |
| 3.6 | S0 F1 | 60,92 | 60,92 | results/test/s0/score.txt | doğru |
| 3.6 | S0 görülmemiş (train+dev) | 3,27 | 3.27 | results/test/analysis.md | doğru |
| 3.6 | S1-LR P | 67,63 | 67,63 | results/test/s1/score.txt | doğru |
| 3.6 | S1-LR R | 74,91 | 74,91 | results/test/s1/score.txt | doğru |
| 3.6 | S1-LR F1 | 71,08 | 71,08 | results/test/s1/score.txt | doğru |
| 3.6 | S1-LR görülmemiş (train+dev) | 23,14 | 23.14 | results/test/analysis.md | doğru |
| 3.6 | S1-HGB P | 70,88 | 70,88 | results/test/s1-hgb/score.txt | doğru |
| 3.6 | S1-HGB R | 74,77 | 74,77 | results/test/s1-hgb/score.txt | doğru |
| 3.6 | S1-HGB F1 | 72,78 | 72,78 | results/test/s1-hgb/score.txt | doğru |
| 3.6 | S1-HGB görülmemiş (train+dev) | 24,86 | 24.86 | results/test/analysis.md | doğru |
| 3.6 | S2 P | 70,98 | 70,98 | results/test/s2/score.txt | doğru |
| 3.6 | S2 R | 77,35 | 77,35 | results/test/s2/score.txt | doğru |
| 3.6 | S2 F1 | 74,03 | 74,03 | results/test/s2/score.txt | doğru |
| 3.6 | S2 görülmemiş (train+dev) | 51,19 | 51.19 | results/test/analysis.md | doğru |
| 3.6 | S1+S2 P | 70,73 | 70,73 | results/test/s1s2/score.txt | doğru |
| 3.6 | S1+S2 R | 83,81 | 83,81 | results/test/s1s2/score.txt | doğru |
| 3.6 | S1+S2 F1 | 76,72 | 76,72 | results/test/s1s2/score.txt | doğru |
| 3.6 | S1+S2 görülmemiş (train+dev) | 51,63 | 51.63 | results/test/analysis.md | doğru |
| 3.6 | Seen2Seen 1.3 P | 60,24 | 60.24 | Savary vd. (2023), Tablo 1 (aclanthology.org/2023.mwe-1.6) | doğru |
| 3.6 | Seen2Seen 1.3 R | 70,74 | 70.74 | Savary vd. (2023), Tablo 1 (aclanthology.org/2023.mwe-1.6) | doğru |
| 3.6 | Seen2Seen 1.3 F1 | 65,07 | 65.07 | Savary vd. (2023), Tablo 1 (aclanthology.org/2023.mwe-1.6) | doğru |
| 3.6 | MTLB-STRUCT 1.3 P | 66,48 | 66.48 | Savary vd. (2023), Tablo 1 (aclanthology.org/2023.mwe-1.6) | doğru |
| 3.6 | MTLB-STRUCT 1.3 R | 75,54 | 75.54 | Savary vd. (2023), Tablo 1 (aclanthology.org/2023.mwe-1.6) | doğru |
| 3.6 | MTLB-STRUCT 1.3 F1 | 70,72 | 70.72 | Savary vd. (2023), Tablo 1 (aclanthology.org/2023.mwe-1.6) | doğru |
| 3.6 | MTLB-STRUCT 1.2 F1 (Savary T1) | 69,46 | 69.46 | Savary vd. (2023), Tablo 1 (aclanthology.org/2023.mwe-1.6) | doğru |
| 3.6 | MTLB-STRUCT 1.2 P (Savary T1) | 68,41 | 68.41 | Savary vd. (2023), Tablo 1 (aclanthology.org/2023.mwe-1.6) | doğru |
| 3.6 | MTLB-STRUCT 1.2 R (Savary T1) | 70,55 | 70.55 | Savary vd. (2023), Tablo 1 (aclanthology.org/2023.mwe-1.6) | doğru |
| 3.6 | MTLB-STRUCT 1.2 TR genel 69,46 / görülmemiş 43,66 | 69,46 / 43,66 | 69.46 / 43.66 | Taslimipoor vd. (2020), Tablo 2 (ar5iv.labs.arxiv.org/html/2011.02541) | doğru |
| 3.2.1 | train süreksiz oranı | %3,8’i (224/5.824) | %3,8’i (224/5.824) | results/data_stats.md | doğru |
| 3.2.1 | dev süreksiz oranı | %5,4’ü (25/466) | %5,4’ü (25/466) | results/data_stats.md | doğru |
| 3.2.1 | ağaç mesafesi ≤2 | %98,7 | %98,7 | results/data_stats.md | doğru |
| 3.2.1 | bileşen sayıları | 5’i tek, 5.442’si iki, 343’ü üç, 31’i dört, 3’ü beş | 5’i tek, 5.442’si iki, 343’ü üç, 31’i dört, 3’ü beş | results/data_stats.md | doğru |
| 3.2.2 | SQLite boyutu (10^6 bayt) | 221,7 MB | 221,7 MB | data/processed/background.sqlite | doğru |
| 2.1 | tek bileşenli gold (train/test) | (eğitimde 5, testte 1) | (eğitimde 5, testte 1) | results/data_stats.md, results/test/s1/score.txt | doğru |
| 3.3.1 | dev aday / olumlu | 5.170 adayın 430’u | 5.170 adayın 430’u | results/s1/dev/hgb/model_report.md | doğru |
| 3.5.6 | Stanza görülmemiş artışı | S1-HGB 24,59 → 28,39; S1-LR 19,67 → 28,03 | S1-HGB 24,59 → 28,39; S1-LR 19,67 → 28,03 | results/parsed_input/summary.md | doğru |
| 3.4.5 | S1 commit saati (598dcde) | 15:06:29 | 15:06:29 | git log 598dcde | doğru |
| 3.4.5 | s1-frozen etiketi saati | (15:35:31) | (15:35:31) | git log s1-frozen | doğru |
| 3.4.5 | ilk kilit saati | 15:06:34 | 15:06:34 | results/test/s0.lock mtime | doğru |
| 3.5.5 | S2 sırası test/5 kat/dev | S2 testte ikinci, 5 katlı ölçümde üçüncü, dev’de dördüncü | S2 testte ikinci, 5 katlı ölçümde üçüncü, dev’de dördüncü | Tablo test/cv/dev | doğru |
| 3.5.5 | S2 vs hibrit görülmemiş (5 kat) | 44,67 ve | 44,67 ve | Tablo cv | doğru |
| 3.2.2 | Vikipedi 20.012.201 | 20.012.201 | 20.012.201 | results/background/report.md | doğru |
| 3.2.2 | Vikipedi 1.306.904 | 1.306.904 | 1.306.904 | results/background/report.md | doğru |
| 3.2.2 | Vikipedi 35.575 | 35.575 | 35.575 | results/background/report.md | doğru |
| 3.2.2 | Vikipedi 3.823.870 | 3.823.870 | 3.823.870 | results/background/report.md | doğru |
| 3.2.2 | Vikipedi 958.057 | 958.057 | 958.057 | results/background/report.md | doğru |
| 3.2.2 | Vikipedi 168 cümle | 168 cümle | 168 cümle | results/background/report.md | doğru |
| 3.2.3 | Vikisözlük 3.076 | 3.076 | 3.076 | results/dictionary/report.md | doğru |
| 3.2.3 | Vikisözlük 2.532 | 2.532 | 2.532 | results/dictionary/report.md | doğru |
| 3.2.3 | Vikisözlük 2.482 | 2.482 | 2.482 | results/dictionary/report.md | doğru |
| 3.2.3 | Vikisözlük 166’sı | 166’sı | 166’sı | results/dictionary/report.md | doğru |
| 3.2.3 | Vikisözlük 96 görülmemiş | 96 görülmemiş | 96 görülmemiş | results/dictionary/report.md | doğru |
| 3.2.3 | Vikisözlük 4’ünü | 4’ünü | 4’ünü | results/dictionary/report.md | doğru |
| 3.2.4 | 198 / 145 / 22 çift | 198 deyimden | 198 deyimden | results/literal/summary.md | doğru |
| 3.3.1 | dev kapsama (sözlüksüz) | 428’i (%91,8) | 428’i (%91,8) | results/candidates/coverage.md | doğru |
| 3.3.1 | dev kapsama (sözlüklü) 466−36 | 430’u (%92,3) | 430’u (%92,3) | results/s1/dev/error_analysis.md (aday değil 36) | doğru |
| 3.3.2 | sayısal öznitelik sayısı | 32 sayısal ve 3 kategorik | 32 sayısal ve 3 kategorik | src/vmwe/features.py | doğru |
| 3.3.3 | hafif fiiller | et, ol, yap, ver, al, çek, at, kıl | et, ol, yap, ver, al, çek, at, kıl | configs/default.yaml | doğru |
| 3.3.3 | kategori kuralı 244/55 | 244’ü LVC.full, 55’i VID | 244’ü LVC.full, 55’i VID | src/vmwe/categorize.py | doğru |
| 3.3.3 | LR/HGB ayarları | HistGradientBoosting (HGB, en çok 300 yineleme, öğrenme oranı 0,05) | HistGradientBoosting (HGB, en çok 300 yineleme, öğrenme oranı 0,05) | src/vmwe/systems/s1_hybrid.py | doğru |
| 3.3.3 | eşik ızgarası | 0,05–0,95 aralığında 0,025 adımla | 0,05–0,95 aralığında 0,025 adımla | src/vmwe/systems/s1_hybrid.py | doğru |
| 3.3.3 | S1 eşiği 0,825 (LR ve HGB) | iki modelde de 0,825 | iki modelde de 0,825 | results/experiments/summary.md | doğru |
| 3.3.5 | S2 eğitim ayarları | toplu boyut 16, en çok 128 alt-sözcük | toplu boyut 16, en çok 128 alt-sözcük | src/vmwe/systems/s2_berturk.py | doğru |
| 3.3.5 | tohum 13 | tohum 13 | tohum 13 | configs/default.yaml | doğru |
| 3.3.5 | S2 en iyi epok ve dev F1 | 5. epokta (72,21) | 5. epokta (72,21) | results/s2/dev/best.json | doğru |
| 3.3.6 | manifestodaki dosya sayısı | 29 dosyanın | 29 dosyanın | results/frozen/hybrid_manifest.json | doğru |
| 3.3.6 | olasılık farkı | 8·10^{−6} | 8·10^{−6} | results/frozen/hybrid_manifest.json | doğru |
| 3.3.6 | dondurulmuş hibrit | 0,825 (dev’de seçildi) | 0,825 (dev’de seçildi) | results/frozen/hybrid_manifest.json | doğru |
| 3.4.2 | örnek hesap P | 1.078/1.594 | 1.078/1.594 | results/test/s1/score.txt | doğru |
| 3.4.3 | cv görülmemiş 1.367 | 1.367 | 1.367 | results/cv/s0/summary.md | doğru |
| 3.4.3 | dev görülmemiş 97 | yalnızca 97 VMWE | yalnızca 97 VMWE | results/s0/dev/score.txt | doğru |
| 3.5.1 | S1-LR − S0 dev | 9,76 | 9,76 | Tablo dev (hesap) | doğru |
| 3.5.1 | S1-LR − S0 dev görülmemiş | 17,73 | 17,73 | Tablo dev (hesap) | doğru |
| 3.5.2 | hibrit − S1-HGB (cv) | +2,05 [+1,42, +2,70] | +2,05 [+1,42, +2,70] | results/hybrid/bootstrap.md | doğru |
| 3.5.2 | hibrit − S2 (cv) | +2,94 | +2,94 | results/hybrid/bootstrap.md | doğru |
| 3.5.3 | kesinlik farkı S1-HGB − S0 | 18,97 | 18,97 | test score.txt (hesap) | doğru |
| 3.5.4 | S2 görülmemiş R | 53,00 | 53,00 | results/test/s2/score.txt | doğru |
| 3.5.4 | S1+S2 görülmemiş R | 47,67 | 47,67 | results/test/s1s2/score.txt | doğru |
| 3.5.4 | S1+S2 görülmemiş P | 59,09 | 59,09 | results/test/s1s2/score.txt | doğru |
| 3.5.4 | S2 görülmemiş P | 51,46 | 51,46 | results/test/s2/score.txt | doğru |
| 3.5.4 | S0 süreksiz R | (R = 62,50) | (R = 62,50) | results/test/s0/score.txt | doğru |
| 3.5.4 | S0 süreksiz P | (P = 9,32) | (P = 9,32) | results/test/s0/score.txt | doğru |
| 3.5.4 | S0 süreksiz öneri | 429 süreksiz öneriden | 429 süreksiz öneriden | results/test/s0/score.txt | doğru |
| 3.5.7 | S1+S2 görülmemiş çift p | p = 1,2·10^{−4} | p = 1,2·10^{−4} | results/literal/summary.md | doğru |
| 3.5.7 | S1+S2 mecaz bulma | %24,1’ini | %24,1’ini | results/literal/summary.md | doğru |
| 3.7.1 | LR sözlük etkisi | 72,31 → 72,30 | 72,31 → 72,30 | results/experiments/summary.md | doğru |
| 3.7.1 | A2 cv VID | VID F1 69,43 → 70,50 | VID F1 69,43 → 70,50 | results/hybrid/exp/summary.md | doğru |
| 3.7.1 | A2 cv LVC | 74,20 →  | 74,20 →  | results/hybrid/exp/summary.md | doğru |
| 3.7.1 | A2 dev | dev’de VID 68,73 → 71,24 ve LVC.full 76,27 → 76,60 | dev’de VID 68,73 → 71,24 ve LVC.full 76,27 → 76,60 | results/hybrid/exp/summary.md | doğru |
| 3.7.3 | kaçan ifadeler 19/8/6 | 19’u üç veya dört bileşenlidir, 8’inde | 19’u üç veya dört bileşenlidir, 8’inde | results/s1/dev/error_analysis.md | doğru |
| 3.7.3 | yanlış pozitif 133/128/9 | 133 yanlış pozitifin 128’i | 133 yanlış pozitifin 128’i | results/s1/dev/error_analysis.md | doğru |
| 3.8 | iki bileşenli pay (train) | %93,4 | %93,4 | results/data_stats.md (5442/5824) | doğru |
| 4.1 | AS2 görülmemiş R | %15,33 | %15,33 | results/test/s1-hgb/score.txt | doğru |

## Kaynakça doğrulaması

Her kaynak, yayının kendi sayfasından (ACL Anthology, DOI çözümlemesi ya da yayıncı sayfası) yazar, başlık, yayın yeri ve sayfa bilgileriyle karşılaştırılmıştır. Literatür sonuçları için tam metin okunmuştur.

| Kaynak | Doğrulandığı yer | Doğrulanan ayrıntılar | Düzeltme |
|---|---|---|---|
| Berk vd. (2018) | aclanthology.org/W18-4927 | LAW-MWE-CxG-2018, s. 248–253; BiLSTM-CRF, boşluklu etiketleme, Türkçe dışında 10 dil (ekip Türkçe etiketlemede yer aldığı için TR değerlendirilmemiş, s. 251), açık kategoride ikinci | Bağımsız denetim sonrası “Türkçeye özgü” nitelemesi kaldırıldı |
| Çavuşoğlu ve Çöltekin (2026) | aclanthology.org/2026.mwe-1.12 | MWE 2026, s. 103–109; 200 deyim | Yazar adı “Çöltekin” olarak düzeltildi; başlık makaledeki hâliyle yazıldı |
| Constant vd. (2017) | doi.org/10.1162/COLI_a_00302 | Computational Linguistics 43(4), 837–892 | Başlığın başındaki “Survey:” eklendi |
| Eryiğit vd. (2011) | aclanthology.org/W11-3806 | SPMRL 2011, s. 45–55 | İlk taslaktaki “MWE tanıyıcı” nitelemesi kullanılmadı; makale altın MWE bilgisinin ayrıştırmaya etkisini inceler |
| Eryiğit, Şentaş ve Monti (2023) | doi.org/10.1017/S1351324921000401 | Natural Language Engineering 29(4), 909–941; çevrim içi 2022 | Yıl 2023 (cilt yılı) olarak düzeltildi |
| Fazly vd. (2009) | doi.org/10.1162/coli.08-010-R1-07-048 | Computational Linguistics 35(1), 61–103 | — |
| Kumova Metin ve Karaoğlan (2010) | doi.org/10.1007/978-3-642-14770-8_27 | IceTAL 2010, LNAI 6233, 238–249; en iyi sonuçlar ki-kare ve karşılıklı bilgi | Bağımsız denetimde tam metne erişilemedi; t-testi/olabilirlik oranı özel iddiası metinden çıkarıldı, “karşılıklı bilgi ve hipotez testleri” bırakıldı |
| Oflazer vd. (2004) | aclanthology.org/W04-0409 | MWE 2004 çalıştayı, s. 64–71 | — |
| Ozturk vd. (2022) | aclanthology.org/2022.mwe-1.14 | 18th Workshop on MWE @LREC2022, s. 100–104 | Yayın yeri düzeltildi; yazar adı yayındaki yazımıyla (Ozturk) verildi |
| Pasquer vd. (2020a) | doi.org/10.18653/v1/2020.coling-main.296 | COLING 2020, s. 3333–3345; deneyler PARSEME 1.1, 11 dil | Bağımsız denetim sonrası 2020a (1.1) ve 2020b (1.2) ayrı satırlara ayrıldı |
| Pasquer vd. (2020b) | aclanthology.org/2020.mwe-1.16 | MWE-LEX 2020, s. 124–129 | — |
| Ramisch vd. (2018) | aclanthology.org/W18-4925 | LAW-MWE-CxG-2018, s. 222–240; Türkçe dahil 20 dil, 17 sistem | — |
| Ramisch vd. (2020) | aclanthology.org/2020.mwe-1.14 | MWE-LEX 2020, s. 107–118; görülmemiş tanımı train+dev; test başına yaklaşık 300 görülmemiş hedeflenmiş (Tablo 3: RO 299, TR 300); Türkçe morfosözdizim otomatik | “En az 300” → “yaklaşık 300 hedeflendi” (bağımsız denetim) |
| Savary vd. (2023) | aclanthology.org/2023.mwe-1.6, doi 10.18653/v1/2023.mwe-1.6 | MWE 2023, s. 24–35; Tablo 1 TR satırı: Seen2Seen 1.3 60,24/70,74/65,07, MTLB-STRUCT 1.3 66,48/75,54/70,72, 1.2 değerleri 63,46 ve 69,46 (MTLB-STRUCT 1.2 P/R 68,41/70,55, verify.py ile denetlendi); Türkçede LVC.cause etiketlenmemiş; 2.480 lemma, 1.250 UPOS düzeltmesi, 6.451 özellik | Test girdisi ve değerlendirme betiği sürümü yayında belirtilmemiş; raporda “belirtilmemiş” yazıldı |
| Schweter (2020) | doi.org/10.5281/zenodo.3770924 | Zenodo, sürüm 1.0.0, 27.04.2020 | — |
| Taslimipoor vd. (2020) | aclanthology.org/2020.mwe-1.19 | MWE-LEX 2020, s. 142–148; Tablo 2 TR: genel 69,46, görülmemiş 43,66; bert-base-multilingual-cased; açık kategori | — |

Veri kaynakları: PARSEME 1.3 (hdl.handle.net/11372/LRT-5124, CC BY-NC-SA 4.0), Türkçe Vikisözlük (CC BY-SA), Hugging Face `wikimedia/wikipedia` 20231101.tr, github.com/coltekin/turkish-idioms (CC BY 4.0). Lisanslar proje deposundaki kayıtlarla (`CLAUDE.md`, `results/`) karşılaştırılmıştır.

## Bağımsız denetim sonrası düzeltmeler (19.12.2026)

Bağımsız denetim raporundaki (`denetim_raporu.md`, 3 kritik, 36 önemli, 14 küçük bulgu) her bulgu kod, `results/`, git kayıtları ve ön rapor v2 ile yeniden kontrol edilmiştir. Kritik bulguların üçü de doğrulanmış ve düzeltilmiştir:

- **K-01 (5 katlı bağımsızlık):** `scripts/09_build_dictionary.py` Vikisözlük biçim–lemma eşlemesini tüm train'den kuruyor; 5 katlı eşik seçimi de değerlendirilen katı içeren modellerin tahminlerine dayanıyor (`scripts/14_unseen_cv.py`). Bölüm 3.4.3'e tam iç içe olmadığı ve sonuçların hafif iyimser olabileceği yazıldı; Bölüm 4.3'e sınırlılık olarak eklendi.
- **K-02 (S1 dondurma zamanı):** `git log` — 598dcde 15:06:29, `results/test/s0.lock` 15:06:34, 9e5683c 15:07:36, `s1-frozen`/f3af9dd 15:35:31. Bölüm 3.4.5 ve 4.2 buna göre yeniden yazıldı (saatler verify.py ile denetleniyor).
- **K-03 (sıralama):** S2 testte 2., 5 katta 3., dev'de 4.; görülmemiş ve süreksiz alt kümelerde S2 bazı düzenlerde önde. Bölüm 3.5.5 ve AS4 düzeltildi.

Önemli ve küçük bulgular uygulandı; k-01 kısmen (Özet’e MWE ve sistem kısaltmaları eklendi, ayrı kısaltma listesi eklenmedi). Değiştirilmeyenler: Ö-01, Ö-34, Ö-35, Ö-36 (ad, tarih, yayın/sunum, harcama, imza yer tutucuları; proje yürütücüsü dolduracak); k-07/k-08 için sayılar korunup farkların yuvarlanmış değerlerden hesaplandığı belirtildi; k-14 (Ozturk yazımı ACL dizinine uygun) değişiklik gerektirmedi. Denetimin test–train örtüşme sayıları (180 cümle) test dosyasını okumayı gerektirdiği için bu projede yeniden üretilmedi ve rapora eklenmedi.

Not: `results/test/summary.md:3` satırındaki “598dcde (tag s1-frozen)” ifadesi de aynı nedenle kesin değildir (etiket f3af9dd'yi gösterir); sonuç dosyası değiştirilmedi.
