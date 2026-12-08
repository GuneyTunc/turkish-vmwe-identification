# S1 error analysis on dev

Seen/unseen here means the normalised lemma multiset occurs in train; the official
evaluator's definition can differ slightly.

## Gold VMWEs missing from the candidates (same for both models)

| Reason | Count |
|---|---|
| 3 components | 17 |
| components not directly linked | 8 |
| no verbal component by UPOS | 6 |
| 4 components | 2 |
| up:nmod, component UPOS NOUN | 1 |
| down:nmod:poss, component UPOS VERB | 1 |
| down:obj, component UPOS VERB | 1 |

## HGB (threshold 0.825; MWE P 0.7269, R 0.7597, F 0.7429)

### Where gold VMWEs end up

| Group | Gold | not a candidate | below threshold | lost in overlap | found, wrong category | correct |
|---|---|---|---|---|---|---|
| all | 466 | 36 | 75 | 1 | 11 | 343 |
| seen | 370 | 3 | 26 | 1 | 7 | 333 |
| unseen | 96 | 33 | 49 | 0 | 4 | 10 |
| continuous | 441 | 31 | 62 | 1 | 11 | 336 |
| discontinuous | 25 | 5 | 13 | 0 | 0 | 7 |
| VID | 250 | 27 | 44 | 0 | 8 | 171 |
| LVC.full | 216 | 9 | 31 | 1 | 3 | 172 |

### Probability of gold candidates rejected by the threshold

| Group | [0.00, 0.10) | [0.10, 0.50) | [0.50, 0.82) |
|---|---|---|---|
| seen | 1 | 7 | 18 |
| unseen | 9 | 17 | 23 |
| continuous | 6 | 18 | 38 |
| discontinuous | 4 | 6 | 3 |

### False positives

| Kind | Count |
|---|---|
| all | 133 |
| overlapping a gold VMWE (boundary error) | 5 |
| no overlap with gold | 128 |
| unseen type | 9 |
| discontinuous | 4 |

| Type | False positives | True positives | Train idiomaticity |
|---|---|---|---|
| orta + çık | 4 | 7 | 0.75 |
| getir + hal | 3 | 2 | 0.55 |
| et + ithal | 2 | 0 | 0.50 |
| araştır + yap | 2 | 0 | 0.33 |
| et + zarar | 2 | 0 | 0.33 |
| mesaj + ver | 2 | 1 | 0.33 |
| el + geçir | 2 | 1 | 0.77 |
| et + ifade | 2 | 6 | 0.85 |
| gel + gündem | 2 | 0 | 0.57 |
| plan + çık + ön | 2 | 2 | 0.67 |
| al + yer | 2 | 8 | 0.77 |
| getir + yer | 2 | 1 | 0.68 |
| neden + ol | 2 | 2 | 0.32 |
| ver + yanıt | 2 | 2 | 0.67 |
| al + söz | 1 | 0 | - |

| Verb lemma | False positives |
|---|---|
| et | 29 |
| ol | 13 |
| ver | 13 |
| çık | 10 |
| yap | 9 |
| al | 8 |
| gel | 6 |
| getir | 5 |
| göster | 4 |
| tut | 3 |

### Category errors

| Gold | Predicted | Type | Count |
|---|---|---|---|
| VID | LVC.full | seen | 6 |
| LVC.full | VID | unseen | 2 |
| VID | LVC.full | unseen | 2 |
| LVC.full | VID | seen | 1 |

### Examples

**Missed unseen (highest probability)**

| Tokens | Lemmas | Gold | p |
|---|---|---|---|
| haklı kılmaktadır | haklı + kıl | LVC.full | 0.818 |
| göç veren | göç + ver | VID | 0.811 |
| ekmeğine yağ sürdüğü | ekmek + sür + yağ | VID | 0.804 |
| kahkaha atıyor | at + kahkaha | VID | 0.792 |
| nifak sokacağız | nifak + sok | VID | 0.773 |
| spekülasyon yapmasın | spekülasyon + yap | LVC.full | 0.748 |
| söz açıyor | aç + söz | VID | 0.740 |
| yanıtlar almıştı | al + yanıt | VID | 0.734 |
| faaliyete geçecek | faaliyet + geç | VID | 0.723 |
| paniğe kapılmaması | kap + panik | VID | 0.717 |
| yetkili kılınıyor | kıl + yetkili | LVC.full | 0.701 |
| kayda geçirildiğini | geç + kayda | VID | 0.673 |

**Missed seen (highest probability)**

| Tokens | Lemmas | Gold | p |
|---|---|---|---|
| yorumlar yapılıyor | yap + yorum | LVC.full | 0.819 |
| takip edildiğini | et + tak | LVC.full | 0.809 |
| uyarısını yapıyor | uyarı + yap | LVC.full | 0.795 |
| kurbanı oldu | kurban + ol | VID | 0.794 |
| haberleri olmadıklarını | haber + ol | LVC.full | 0.794 |
| başarılı olmak | başarılı + ol | LVC.full | 0.789 |
| önünde gelir | gel + ön | VID | 0.780 |
| açıklamasını yaptı | açıklama + yap | LVC.full | 0.767 |
| fark olmaz | fark + ol | LVC.full | 0.724 |
| toplantısı yaptı | toplantı + yap | LVC.full | 0.707 |
| başarılı olabilmesi | başarılı + ol | LVC.full | 0.691 |
| sözkonusu olmadığını | ol + sözkonu | LVC.full | 0.683 |

**Missed discontinuous**

| Tokens | Lemmas | Gold | p |
|---|---|---|---|
| takip edildiğini | et + tak | LVC.full | 0.809 |
| cezalarını çekiyor | ceza + çek | VID | 0.668 |
| işlediği suçların | işle + suç | VID | 0.656 |
| girişimde bulunarak | bulun + giriş | LVC.full | 0.444 |
| sitem bulunuldu | bulun + site | LVC.full | 0.306 |
| arasını açtı | ara + aç | VID | 0.293 |
| yaptığı açıklamada | açıklama + yap | LVC.full | 0.271 |
| düzenlemeleri yapabilir | düzenle + yap | LVC.full | 0.244 |
| elden gelir | el + gel | VID | 0.224 |
| karar çıkmıyor | karar + çık | VID | 0.062 |
| dikkat gösteriliyor | dikkat + göster | VID | 0.029 |
| gürültü koptu | gürültü + kop | VID | 0.027 |

## LR (threshold 0.825; MWE P 0.6950, R 0.7532, F 0.7230)

### Where gold VMWEs end up

| Group | Gold | not a candidate | below threshold | lost in overlap | found, wrong category | correct |
|---|---|---|---|---|---|---|
| all | 466 | 36 | 79 | 0 | 8 | 343 |
| seen | 370 | 3 | 27 | 0 | 7 | 333 |
| unseen | 96 | 33 | 52 | 0 | 1 | 10 |
| continuous | 441 | 31 | 61 | 0 | 8 | 341 |
| discontinuous | 25 | 5 | 18 | 0 | 0 | 2 |
| VID | 250 | 27 | 47 | 0 | 7 | 169 |
| LVC.full | 216 | 9 | 32 | 0 | 1 | 174 |

### Probability of gold candidates rejected by the threshold

| Group | [0.00, 0.10) | [0.10, 0.50) | [0.50, 0.82) |
|---|---|---|---|
| seen | 1 | 7 | 19 |
| unseen | 5 | 27 | 20 |
| continuous | 3 | 24 | 34 |
| discontinuous | 3 | 10 | 5 |

### False positives

| Kind | Count |
|---|---|
| all | 154 |
| overlapping a gold VMWE (boundary error) | 5 |
| no overlap with gold | 149 |
| unseen type | 12 |
| discontinuous | 0 |

| Type | False positives | True positives | Train idiomaticity |
|---|---|---|---|
| orta + çık | 4 | 7 | 0.75 |
| li + ol + önem | 4 | 1 | 0.09 |
| bağlı + ol | 4 | 0 | 0.15 |
| mesaj + ver | 3 | 1 | 0.33 |
| getir + hal | 3 | 2 | 0.55 |
| et + ithal | 2 | 0 | 0.50 |
| etkili + ol | 2 | 0 | 0.22 |
| et + zarar | 2 | 0 | 0.33 |
| yap + çalış | 2 | 0 | 0.12 |
| iş + yap | 2 | 0 | 0.18 |
| el + geçir | 2 | 1 | 0.77 |
| et + ifade | 2 | 6 | 0.85 |
| gel + gündem | 2 | 0 | 0.57 |
| plan + çık + ön | 2 | 2 | 0.67 |
| al + yer | 2 | 8 | 0.77 |

| Verb lemma | False positives |
|---|---|
| ol | 29 |
| et | 27 |
| yap | 17 |
| ver | 13 |
| çık | 12 |
| al | 9 |
| gel | 7 |
| getir | 5 |
| göster | 4 |
| aç | 3 |

### Category errors

| Gold | Predicted | Type | Count |
|---|---|---|---|
| VID | LVC.full | seen | 6 |
| VID | LVC.full | unseen | 1 |
| LVC.full | VID | seen | 1 |

### Examples

**Missed unseen (highest probability)**

| Tokens | Lemmas | Gold | p |
|---|---|---|---|
| helal edilmiştir | et + helal | LVC.full | 0.813 |
| gırgıra alıyorlar | al + gırgıra | VID | 0.806 |
| söz açıyor | aç + söz | VID | 0.784 |
| dil çıkaran | dil + çık | VID | 0.749 |
| paniğe kapılmaması | kap + panik | VID | 0.725 |
| tefrik edildiği | et + tefrik | LVC.full | 0.717 |
| hesap edilecek | et + hesap | LVC.full | 0.708 |
| var eden | et + var | LVC.full | 0.694 |
| haklı kılmaktadır | haklı + kıl | LVC.full | 0.694 |
| göç veren | göç + ver | VID | 0.689 |
| İnzivaya çekilmiş | inziva + çek | VID | 0.677 |
| dikte eden | dik + et | LVC.full | 0.672 |

**Missed seen (highest probability)**

| Tokens | Lemmas | Gold | p |
|---|---|---|---|
| sorunu olan | ol + sorun | LVC.full | 0.808 |
| başarılı olabilmesi | başarılı + ol | LVC.full | 0.801 |
| kurbanı oldu | kurban + ol | VID | 0.789 |
| konu edilen | et + konu | LVC.full | 0.789 |
| çalışmaları yapıyor | yapı + çalış | LVC.full | 0.779 |
| altında kalmamak | alt + kal | VID | 0.778 |
| yoluna girmesi | gir + yol | VID | 0.772 |
| ara vereceğini | ara + ver | LVC.full | 0.737 |
| yapılacak toplantıya | toplantı + yap | LVC.full | 0.732 |
| takip edildiğini | et + tak | LVC.full | 0.715 |
| saldırıda bulunmaktan | bulun + saldırı | LVC.full | 0.713 |
| haberleri olmadıklarını | haber + ol | LVC.full | 0.707 |

**Missed discontinuous**

| Tokens | Lemmas | Gold | p |
|---|---|---|---|
| takip edildiğini | et + tak | LVC.full | 0.715 |
| aldığı karar | al + karar | VID | 0.687 |
| aldığı kararlar | al + karar | VID | 0.668 |
| görüşünü alarak | al + görüş | VID | 0.591 |
| verdiği yanıtı | ver + yanıt | LVC.full | 0.528 |
| tepkiyi göstermek | göster + tepki | VID | 0.470 |
| yaptığı açıklamada | açıklama + yap | LVC.full | 0.423 |
| elden gelir | el + gel | VID | 0.347 |
| arasını açtı | ara + aç | VID | 0.303 |
| karar çıkmıyor | karar + çık | VID | 0.241 |
| işlediği suçların | işle + suç | VID | 0.211 |
| girişimde bulunarak | bulun + giriş | LVC.full | 0.190 |
