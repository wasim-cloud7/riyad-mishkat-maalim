# Mishkat as base: mapping against Riyad and Ma'alim  (v4, all standing rules)

Generated 2026-12-04 01:02 - scope: hadith entries only (continuation lines removed) - 6013 entries. Benchmark = Albani and/or Arna'ut (the most favourable of the two decides). L = sahih family + hasan family (lenient); D' = da'if + other verdicts; U = ungraded; **L + D' + U = whole book**.

**What is in this report (your messages of 30 Nov 2026):** (1) every table has a column ALL (the whole book) next to sahih (S), hasan (H), lenient (L), da'if + other (D'), ungraded (U) and DOU (everything that is not L), and every group has its own list files; (2) the **broadened IN**: a hadith whose wording is found in the other book under *another Companion* is counted separately ('other Companion') and added to the same-Companion IN as BROAD IN, and the two numbers always stand side by side (section 3); (3) how good the INs are: word-match bands (100% / 90-99% / 80-89% / 70-79% / under 70%), same or other Companion, and whether the Bukhari/Muslim source numbers agree (section 4); (4) every AND count has its OR counterpart (section 3b).

## 1. Grades (per scholar and combined; every row adds up to the total)

| voice | S sahih fam. | H hasan fam. | O other | D da'if | U ungraded | L = S+H | D' = D+O | total |
|---|---|---|---|---|---|---|---|---|
| Albani | 3621 | 389 | 5 | 779 | 1219 | 4010 | 784 | 6013 |
| Arna'ut | 3718 | 588 | 24 | 850 | 833 | 4306 | 874 | 6013 |
| Combined (either) | 4106 | 533 | 19 | 928 | 427 | 4639 | 947 | 6013 |


Strict sahih (excluding li-ghayrihi) in the combined view: 3886. Evidence rungs - Albani: {'A3': 4496, 'A4': 224, 'A0': 1219, 'A1': 9, 'A5': 36, 'A2': 29}; Arna'ut: {'N2': 2945, 'N3': 737, 'N1': 1498, 'N0': 833}. (Albani: A2 his Riyad file, A3 his Mishkat label, A4 his printed grade in Sahih al-Jami' by text match, A5 inclusion in his Silsila Sahiha, A1 Sahihayn-inferred. Arna'ut: N2 his footnote on the matching narration in the Sunan editions (Abu Dawud, Ibn Majah, Nasa'i, Tirmidhi), N3 his footnote on the matching narration in Musnad Ahmad, N1 Sahihayn-inferred. A0/N0 = no evidence.)

Families per scholar:

| family | Albani | Arna'ut | Combined |
|---|---|---|---|
| SAHIH | 2346 | 1850 | 2617 |
| DAIF | 758 | 847 | 914 |
| SAHIHAYN | 1254 | 0 | 1254 |
| UNGRADED | 1219 | 833 | 427 |
| SAHIHAYN_INFERRED | 9 | 1498 | 15 |
| HASAN | 338 | 364 | 393 |
| SAHIH_LIGHAYRIHI | 12 | 370 | 220 |
| HASAN_LIGHAYRIHI | 9 | 171 | 103 |
| JAYYID | 34 | 53 | 34 |
| OTHER | 4 | 24 | 19 |
| MAWDU | 21 | 3 | 14 |
| HASAN_SAHIH | 8 | 0 | 3 |
| MIXED | 1 | 0 | 0 |
| total | 6013 | 6013 | 6013 |


The two scholars, AND and OR (by both = the same class from Albani AND Arna'ut; by either = at least one of them):

| class | Albani | Arna'ut | both (AND) | either (OR) | only Albani | only Arna'ut |
|---|---|---|---|---|---|---|
| sahih (S) | 3621 | 3718 | 3233 | 4106 | 388 | 485 |
| hasan (H) | 389 | 588 | 164 | 813 | 225 | 424 |
| lenient L = S+H | 4010 | 4306 | 3677 | 4639 | 333 | 629 |
| da'if (D) | 779 | 850 | 380 | 1249 | 399 | 470 |
| other (O) | 5 | 24 | 0 | 29 | 5 | 24 |
| da'if + other (D') | 784 | 874 | 385 | 1273 | 399 | 489 |
| ungraded (U) | 1219 | 833 | 427 | 1625 | 792 | 406 |
| graded (S, H, O or D) | 4794 | 5180 | 4388 | 5586 | 406 | 792 |


### 1b. The extra voices and the wide benchmark (v4)

Besides Albani and Arna'ut the Drive library holds other graders. Each was matched to the hadith by text (strong or medium matches only). **Explicit grade**: Azami (printed grade per hadith), Muqbil (two books; his sentence 'this hadith is sahih / hasan'), Ma'alim's own printed grade lines. **Inclusion only**: Suhaib (his 'sahih' covers sahih and hasan, and he marks the few weak ones '(da'if)'), Mahir's selection, and Muqbil entries without a grade sentence - inclusion counts as *lenient* (L), never as strict sahih. These voices are NOT part of the Albani/Arna'ut benchmark above; they feed the wide benchmark below (the most favourable verdict of all voices).

| voice | entries matched | kind | S | H | O | D | U | same class as benchmark | lifts a benchmark D/O/U into L | says da'if where benchmark has L |
|---|---|---|---|---|---|---|---|---|---|---|
| Azami | 2633 | explicit grade | 2115 | 518 | 0 | 0 | 0 | 2293 | 50 | 0 |
| Mahir_Muntakhab | 27 | inclusion | 0 | 27 | 0 | 0 | 0 | 27 | 0 | 0 |
| Muqbil_JamiSahih | 348 | explicit grade | 168 | 180 | 0 | 0 | 0 | 198 | 9 | 0 |
| Muqbil_SahihMusnad | 323 | explicit grade | 150 | 173 | 0 | 0 | 0 | 178 | 8 | 0 |
| Suhaib | 2002 | inclusion | 0 | 1980 | 0 | 22 | 0 | 1902 | 90 | 8 |


(For an inclusion voice the class H means 'included = lenient', and 'same class as benchmark' means the benchmark also has the hadith in L. 'Lifts' counts entries the benchmark leaves in D, O or U that this voice puts in S/H.)

| benchmark | S | H | O | D | U | L = S+H | D' = D+O | total |
|---|---|---|---|---|---|---|---|---|
| Combined Albani/Arna'ut | 4106 | 533 | 19 | 928 | 427 | 4639 | 947 | 6013 |
| WIDE (all voices, most favourable) | 4133 | 637 | 11 | 852 | 380 | 4770 | 863 | 6013 |


Movement from the benchmark to the wide benchmark: D->H 73, D->S 5, H->S 10, O->H 7, O->S 1, U->D 2, U->H 34, U->S 11. Entries with at least one extra voice (not counting Ma'alim's own): 3321; entries with no voice of any kind: 2692; entries the benchmark leaves ungraded but a voice speaks for: 47.

Albani's own sources disagree (e.g. his Mishkat label vs his Sahih al-Jami' grade) on 167 hadith of this book; class sets: H/S 113, D/S 29, D/H 11, H/O 2, D/H/S 8, O/S 4. The benchmark takes the first source of the ladder (A2 > A3 > A4 > A5 > A1); every conflict is listed in `lists/albani_source_conflicts.txt`.

## 2. Albani vs Arna'ut on the same hadith (pair types)

| Albani \ Arna'ut | S | H | O | D | U | total |
|---|---|---|---|---|---|---|
| S | 3233 | 168 | 4 | 65 | 151 | 3621 |
| H | 112 | 164 | 4 | 63 | 46 | 389 |
| O | 2 | 0 | 0 | 1 | 2 | 5 |
| D | 98 | 90 | 4 | 380 | 207 | 779 |
| U | 273 | 166 | 12 | 341 | 427 | 1219 |


Graded by both: 4388; only Albani: 406; only Arna'ut: 792; neither: 427 (sum 6013).

| disagreement type | count |
|---|---|
| sahih by Albani / da'if by Arna'ut (S/D) | 65 |
| sahih by Arna'ut / da'if by Albani (D/S) | 98 |
| hasan by Albani / da'if by Arna'ut (H/D) | 63 |
| hasan by Arna'ut / da'if by Albani (D/H) | 90 |
| sahih by Albani / hasan by Arna'ut (S/H) | 168 |
| sahih by Arna'ut / hasan by Albani (H/S) | 112 |
| any pair involving 'other verdict' (O) with both graded | 15 |
| agree (same class, both graded) | 3777 |
| disagree (different class, both graded) | 611 |


Arna'ut's own Sunan-isnad grade lower than the Sahihayn inference: 29 hadith. Each hadith's pair is printed in every list file and in the Master/Disagreements sheets of the workbook.

## 3. Presence in Riyad and Ma'alim by grade group

Every hadith of Mishkat gets one of four states against each target: **IN** = the same hadith is there (same Companion; confirmed or probable); **other Companion** = the wording matches but the Companion differs (a text-family match; not counted as IN in the strict view); **weaker** = only a weaker resemblance (unresolved); **left out** = nothing comparable. **BROAD IN = IN + other Companion.**

### 3a. The four states against each target (each block adds up to the group size)

**Against Riyad**

| state | ALL | S | H | L | D | O | DO | U | DOU |
|---|---|---|---|---|---|---|---|---|---|
| group size | 6013 | 4106 | 533 | 4639 | 928 | 19 | 947 | 427 | 1374 |
| IN (same Companion) | 1479 | 1312 | 86 | 1398 | 61 | 4 | 65 | 16 | 81 |
| text matches, other Companion | 199 | 150 | 8 | 158 | 28 | 2 | 30 | 11 | 41 |
| weaker resemblance only | 338 | 218 | 41 | 259 | 53 | 2 | 55 | 24 | 79 |
| left out (nothing comparable) | 3997 | 2426 | 398 | 2824 | 786 | 11 | 797 | 376 | 1173 |
| BROAD IN in Riyad (IN + other Companion) | 1678 | 1462 | 94 | 1556 | 89 | 6 | 95 | 27 | 122 |


**Against Ma'alim**

| state | ALL | S | H | L | D | O | DO | U | DOU |
|---|---|---|---|---|---|---|---|---|---|
| group size | 6013 | 4106 | 533 | 4639 | 928 | 19 | 947 | 427 | 1374 |
| IN (same Companion) | 2399 | 2130 | 140 | 2270 | 87 | 2 | 89 | 40 | 129 |
| text matches, other Companion | 311 | 225 | 27 | 252 | 36 | 1 | 37 | 22 | 59 |
| weaker resemblance only | 345 | 228 | 26 | 254 | 66 | 1 | 67 | 24 | 91 |
| left out (nothing comparable) | 2958 | 1523 | 340 | 1863 | 739 | 15 | 754 | 341 | 1095 |
| BROAD IN in Ma'alim (IN + other Companion) | 2710 | 2355 | 167 | 2522 | 123 | 3 | 126 | 62 | 188 |


### 3b. Every AND with its OR (strict = same-Companion IN; broad = with other-Companion text matches)

| pair | kind | ALL (6013) | S (4106) | H (533) | L (4639) | D (928) | O (19) | DO (947) | U (427) | DOU (1374) |
|---|---|---|---|---|---|---|---|---|---|---|
| included, same Companion (IN) | AND (both) | 972 | 923 | 37 | 960 | 7 | 0 | 7 | 5 | 12 |
|  | OR (either / at least one) | 2906 | 2519 | 189 | 2708 | 141 | 6 | 147 | 51 | 198 |
| included, broadened (same Companion or other-Companion text match) | AND (both) | 1172 | 1089 | 44 | 1133 | 27 | 2 | 29 | 10 | 39 |
|  | OR (either / at least one) | 3216 | 2728 | 217 | 2945 | 185 | 7 | 192 | 79 | 271 |
| text matches with another Companion (not IN) | AND (both) | 74 | 56 | 1 | 57 | 13 | 1 | 14 | 3 | 17 |
|  | OR (either / at least one) | 436 | 319 | 34 | 353 | 51 | 2 | 53 | 30 | 83 |
| left out (clear) | AND (both) | 2386 | 1129 | 276 | 1405 | 660 | 9 | 669 | 312 | 981 |
|  | OR (either / at least one) | 4569 | 2820 | 462 | 3282 | 865 | 17 | 882 | 405 | 1287 |
| weaker resemblance only, strict (includes other-Companion matches) | AND (both) | 169 | 116 | 11 | 127 | 32 | 1 | 33 | 9 | 42 |
|  | OR (either / at least one) | 1024 | 705 | 91 | 796 | 151 | 5 | 156 | 72 | 228 |
| weaker resemblance only, after broadening | AND (both) | 73 | 45 | 7 | 52 | 16 | 0 | 16 | 5 | 21 |
|  | OR (either / at least one) | 610 | 401 | 60 | 461 | 103 | 3 | 106 | 43 | 149 |
| not confirmed (strict): in neither  /  at least one missing | AND (both) | 3107 | 1587 | 344 | 1931 | 787 | 13 | 800 | 376 | 1176 |
|  | OR (either / at least one) | 5041 | 3183 | 496 | 3679 | 921 | 19 | 940 | 422 | 1362 |
| not confirmed (broadened): in neither  /  at least one missing | AND (both) | 2797 | 1378 | 316 | 1694 | 743 | 12 | 755 | 348 | 1103 |
|  | OR (either / at least one) | 4841 | 3017 | 489 | 3506 | 901 | 17 | 918 | 417 | 1335 |


In the 'not confirmed' pairs the AND line is 'in neither' and the OR line is 'missing from at least one of the two' (= group size - in both).

### 3c. All regions (strict and broad), one by one

| region | ALL (6013) | S (4106) | H (533) | L (4639) | D (928) | O (19) | DO (947) | U (427) | DOU (1374) |
|---|---|---|---|---|---|---|---|---|---|
| included in Riyad | 1479 | 1312 | 86 | 1398 | 61 | 4 | 65 | 16 | 81 |
| left out of Riyad (clear) | 3997 | 2426 | 398 | 2824 | 786 | 11 | 797 | 376 | 1173 |
| unresolved vs Riyad | 537 | 368 | 49 | 417 | 81 | 4 | 85 | 35 | 120 |
| text matches in Riyad but with another Companion | 199 | 150 | 8 | 158 | 28 | 2 | 30 | 11 | 41 |
| BROAD IN: in Riyad (same Companion) or text match with another Companion | 1678 | 1462 | 94 | 1556 | 89 | 6 | 95 | 27 | 122 |
| included in Ma'alim | 2399 | 2130 | 140 | 2270 | 87 | 2 | 89 | 40 | 129 |
| left out of Ma'alim (clear) | 2958 | 1523 | 340 | 1863 | 739 | 15 | 754 | 341 | 1095 |
| unresolved vs Ma'alim | 656 | 453 | 53 | 506 | 102 | 2 | 104 | 46 | 150 |
| text matches in Ma'alim but with another Companion | 311 | 225 | 27 | 252 | 36 | 1 | 37 | 22 | 59 |
| BROAD IN: in Ma'alim (same Companion) or text match with another Companion | 2710 | 2355 | 167 | 2522 | 123 | 3 | 126 | 62 | 188 |
| AND: included in both Riyad and Ma'alim | 972 | 923 | 37 | 960 | 7 | 0 | 7 | 5 | 12 |
| OR: included in Riyad or Ma'alim (or both) | 2906 | 2519 | 189 | 2708 | 141 | 6 | 147 | 51 | 198 |
| BROAD AND: broad-IN in both Riyad and Ma'alim | 1172 | 1089 | 44 | 1133 | 27 | 2 | 29 | 10 | 39 |
| BROAD OR: broad-IN in Riyad or Ma'alim (or both) | 3216 | 2728 | 217 | 2945 | 185 | 7 | 192 | 79 | 271 |
| in Riyad, not confirmed in Ma'alim | 507 | 389 | 49 | 438 | 54 | 4 | 58 | 11 | 69 |
| in Ma'alim, not confirmed in Riyad | 1427 | 1207 | 103 | 1310 | 80 | 2 | 82 | 35 | 117 |
| broad-IN in Riyad, not in Ma'alim even broadly | 506 | 373 | 50 | 423 | 62 | 4 | 66 | 17 | 83 |
| broad-IN in Ma'alim, not in Riyad even broadly | 1538 | 1266 | 123 | 1389 | 96 | 1 | 97 | 52 | 149 |
| AND of left-out: clearly left out of both | 2386 | 1129 | 276 | 1405 | 660 | 9 | 669 | 312 | 981 |
| OR of left-out: clearly left out of Riyad or of Ma'alim | 4569 | 2820 | 462 | 3282 | 865 | 17 | 882 | 405 | 1287 |
| AND: not confirmed in Riyad and not confirmed in Ma'alim (confirmed in neither) | 3107 | 1587 | 344 | 1931 | 787 | 13 | 800 | 376 | 1176 |
| OR: not confirmed in Riyad or not confirmed in Ma'alim (at least one missing) | 5041 | 3183 | 496 | 3679 | 921 | 19 | 940 | 422 | 1362 |
| BROAD AND: in neither Riyad nor Ma'alim even broadly | 2797 | 1378 | 316 | 1694 | 743 | 12 | 755 | 348 | 1103 |
| BROAD OR: not broad-IN in Riyad or not broad-IN in Ma'alim | 4841 | 3017 | 489 | 3506 | 901 | 17 | 918 | 417 | 1335 |
| AND: unresolved against both Riyad and Ma'alim | 169 | 116 | 11 | 127 | 32 | 1 | 33 | 9 | 42 |
| OR: unresolved against Riyad or Ma'alim (or both) | 1024 | 705 | 91 | 796 | 151 | 5 | 156 | 72 | 228 |
| BROAD AND: weaker resemblance only in both | 73 | 45 | 7 | 52 | 16 | 0 | 16 | 5 | 21 |
| BROAD OR: weaker resemblance only in Riyad or Ma'alim | 610 | 401 | 60 | 461 | 103 | 3 | 106 | 43 | 149 |
| AND: other-Companion text match in both Riyad and Ma'alim | 74 | 56 | 1 | 57 | 13 | 1 | 14 | 3 | 17 |
| OR: other-Companion text match in Riyad or Ma'alim | 436 | 319 | 34 | 353 | 51 | 2 | 53 | 30 | 83 |


The identities |Y or Z| = |Y| + |Z| - |both|, in_both + Y_only + Z_only + neither = group size, in + other Companion + weaker + left out = group size (and their broad versions) hold for every group (see Checks).

| the combined counts you described | count |
|---|---|
| L in Riyad + L in Ma'alim (OR) | 2708 |
| L in Riyad AND in Ma'alim | 960 |
| DOU in Riyad + DOU in Ma'alim (OR) | 198 |
| DOU in Riyad AND in Ma'alim | 12 |
| L left out of Riyad + L left out of Ma'alim (OR) | 3282 |
| L left out of both (AND) | 1405 |
| DOU left out of Riyad or Ma'alim (OR) | 1287 |
| DOU left out of both (AND) | 981 |
| L in Riyad + L in Ma'alim (OR), broadened | 2945 |
| L in Riyad AND in Ma'alim, broadened | 1133 |
| DOU in Riyad + DOU in Ma'alim (OR), broadened | 271 |
| DOU in Riyad AND in Ma'alim, broadened | 39 |
| L in neither, even broadly (AND) | 1694 |
| L missing from at least one, even broadly (OR) | 3506 |
| whole book in either (OR), same Companion / broadened | 2906 / 3216 |
| whole book in both (AND), same Companion / broadened | 972 / 1172 |


3x3 grid (strict IN / OUT / UNRES), rows = Riyad, columns = Ma'alim, for the whole book and for the lenient group L:

ALL: whole book

| Riyad \ Ma'alim | IN | OUT | UNRES |
|---|---|---|---|
| IN | 972 | 395 | 112 |
| OUT | 1236 | 2386 | 375 |
| UNRES | 191 | 177 | 169 |


L: lenient = sahih + hasan (L)

| Riyad \ Ma'alim | IN | OUT | UNRES |
|---|---|---|---|
| IN | 960 | 337 | 101 |
| OUT | 1141 | 1405 | 278 |
| UNRES | 169 | 121 | 127 |


4x4 grid (IN same Companion / other Companion / weaker / left out) for the whole book and for L:

ALL: whole book

| Riyad \ Ma'alim | IN | other Companion | weaker | left out |
|---|---|---|---|---|
| IN (same Companion) | 972 | 62 | 50 | 395 |
| text matches, other Companion | 64 | 74 | 4 | 57 |
| weaker resemblance only | 127 | 18 | 73 | 120 |
| left out (nothing comparable) | 1236 | 157 | 218 | 2386 |


L: lenient = sahih + hasan (L)

| Riyad \ Ma'alim | IN | other Companion | weaker | left out |
|---|---|---|---|---|
| IN (same Companion) | 960 | 58 | 43 | 337 |
| text matches, other Companion | 58 | 57 | 2 | 41 |
| weaker resemblance only | 111 | 16 | 52 | 80 |
| left out (nothing comparable) | 1141 | 121 | 157 | 1405 |


## 4. How good are the matches: wording, Companion, source numbers

'Words matching' = the share of ALL words of the two narrations (first 260 words each) that line up in order: 100% = identical wording. 'Shorter text found' = the share of the shorter narration found in order inside the longer one (100% = a pure excerpt; this catches abridged or extended narrations). 'Relation': identical (100% both ways); excerpt (shorter 95%+ inside the longer, not identical); close (70%+ of all words line up); looser (matched mainly on rare words or on part of the text). The status itself was decided on rare-word-weighted overlap, so a few IN pairs show a modest percentage. Source numbers = the Bukhari/Muslim (and other) hadith numbers printed by Riyad (al-Fahl's takhrij) and by Ma'alim; Mishkat prints none, so the numbering comparison exists only for the pair Riyad / Ma'alim.

### IN in Riyad (same Companion)

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 1479 | 1312 | 86 | 1398 | 65 | 16 | 81 |
|   of which confirmed | 1278 | 1144 | 75 | 1219 | 52 | 7 | 59 |
|   of which probable | 201 | 168 | 11 | 179 | 13 | 9 | 22 |
| words matching 100% (identical wording) | 74 (5%) | 61 (5%) | 5 (6%) | 66 (5%) | 8 (12%) | 0 (0%) | 8 (10%) |
| words matching 90-99% | 316 (21%) | 284 (22%) | 19 (22%) | 303 (22%) | 12 (18%) | 1 (6%) | 13 (16%) |
| words matching 80-89% | 346 (23%) | 307 (23%) | 21 (24%) | 328 (23%) | 14 (22%) | 4 (25%) | 18 (22%) |
| words matching 70-79% | 214 (14%) | 192 (15%) | 15 (17%) | 207 (15%) | 6 (9%) | 1 (6%) | 7 (9%) |
| words matching under 70% | 529 (36%) | 468 (36%) | 26 (30%) | 494 (35%) | 25 (38%) | 10 (62%) | 35 (43%) |
| shorter text found 100% (shorter text entirely inside) | 163 (11%) | 141 (11%) | 12 (14%) | 153 (11%) | 10 (15%) | 0 (0%) | 10 (12%) |
| shorter text found 90-99% | 474 (32%) | 431 (33%) | 26 (30%) | 457 (33%) | 15 (23%) | 2 (12%) | 17 (21%) |
| shorter text found 80-89% | 355 (24%) | 317 (24%) | 20 (23%) | 337 (24%) | 14 (22%) | 4 (25%) | 18 (22%) |
| shorter text found 70-79% | 207 (14%) | 182 (14%) | 14 (16%) | 196 (14%) | 9 (14%) | 2 (12%) | 11 (14%) |
| shorter text found under 70% | 280 (19%) | 241 (18%) | 14 (16%) | 255 (18%) | 17 (26%) | 8 (50%) | 25 (31%) |
| relation: identical wording (100%) | 74 (5%) | 61 (5%) | 5 (6%) | 66 (5%) | 8 (12%) | 0 (0%) | 8 (10%) |
| relation: one text is an excerpt of the other (the shorter is 95%+ inside the longer) | 288 (19%) | 258 (20%) | 18 (21%) | 276 (20%) | 12 (18%) | 0 (0%) | 12 (15%) |
| relation: close wording (70%+ of all words line up in order) | 620 (42%) | 556 (42%) | 38 (44%) | 594 (42%) | 20 (31%) | 6 (38%) | 26 (32%) |
| relation: looser (matched mainly on rare words or on part of the text) | 497 (34%) | 437 (33%) | 25 (29%) | 462 (33%) | 25 (38%) | 10 (62%) | 35 (43%) |
| Companion: same Companion | 1475 (100%) | 1308 (100%) | 86 (100%) | 1394 (100%) | 65 (100%) | 16 (100%) | 81 (100%) |
| Companion: Companion not readable on one side | 4 (0%) | 4 (0%) | 0 (0%) | 4 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| average words matching | 73% | 73% | 77% | 74% | 73% | 62% | 71% |


### Text matches in Riyad but with another Companion

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 199 | 150 | 8 | 158 | 30 | 11 | 41 |
| words matching 100% (identical wording) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 90-99% | 5 (3%) | 4 (3%) | 0 (0%) | 4 (3%) | 0 (0%) | 1 (9%) | 1 (2%) |
| words matching 80-89% | 8 (4%) | 7 (5%) | 0 (0%) | 7 (4%) | 0 (0%) | 1 (9%) | 1 (2%) |
| words matching 70-79% | 7 (4%) | 5 (3%) | 1 (12%) | 6 (4%) | 1 (3%) | 0 (0%) | 1 (2%) |
| words matching under 70% | 179 (90%) | 134 (89%) | 7 (88%) | 141 (89%) | 29 (97%) | 9 (82%) | 38 (93%) |
| shorter text found 100% (shorter text entirely inside) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found 90-99% | 6 (3%) | 5 (3%) | 0 (0%) | 5 (3%) | 0 (0%) | 1 (9%) | 1 (2%) |
| shorter text found 80-89% | 13 (7%) | 11 (7%) | 0 (0%) | 11 (7%) | 1 (3%) | 1 (9%) | 2 (5%) |
| shorter text found 70-79% | 29 (15%) | 19 (13%) | 2 (25%) | 21 (13%) | 6 (20%) | 2 (18%) | 8 (20%) |
| shorter text found under 70% | 151 (76%) | 115 (77%) | 6 (75%) | 121 (77%) | 23 (77%) | 7 (64%) | 30 (73%) |
| relation: identical wording (100%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: one text is an excerpt of the other (the shorter is 95%+ inside the longer) | 2 (1%) | 2 (1%) | 0 (0%) | 2 (1%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: close wording (70%+ of all words line up in order) | 18 (9%) | 14 (9%) | 1 (12%) | 15 (9%) | 1 (3%) | 2 (18%) | 3 (7%) |
| relation: looser (matched mainly on rare words or on part of the text) | 179 (90%) | 134 (89%) | 7 (88%) | 141 (89%) | 29 (97%) | 9 (82%) | 38 (93%) |
| Companion: other Companion | 190 (95%) | 141 (94%) | 8 (100%) | 149 (94%) | 30 (100%) | 11 (100%) | 41 (100%) |
| Companion: names differ, but one entry names its Companion only through his son/grandson ('from his father/grandfather'): possibly the same Companion | 9 (5%) | 9 (6%) | 0 (0%) | 9 (6%) | 0 (0%) | 0 (0%) | 0 (0%) |
| average words matching | 45% | 46% | 43% | 46% | 41% | 48% | 42% |


### Weaker resemblance only in Riyad (for comparison)

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 338 | 218 | 41 | 259 | 55 | 24 | 79 |
| words matching 100% (identical wording) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 90-99% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 80-89% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 70-79% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching under 70% | 338 (100%) | 218 (100%) | 41 (100%) | 259 (100%) | 55 (100%) | 24 (100%) | 79 (100%) |


Source numbering does not apply to Mishkat / Riyad (Mishkat prints no source numbers).

### IN in Ma'alim (same Companion)

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 2399 | 2130 | 140 | 2270 | 89 | 40 | 129 |
|   of which confirmed | 2073 | 1849 | 126 | 1975 | 69 | 29 | 98 |
|   of which probable | 326 | 281 | 14 | 295 | 20 | 11 | 31 |
| words matching 100% (identical wording) | 33 (1%) | 29 (1%) | 4 (3%) | 33 (1%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 90-99% | 503 (21%) | 467 (22%) | 30 (21%) | 497 (22%) | 6 (7%) | 0 (0%) | 6 (5%) |
| words matching 80-89% | 554 (23%) | 499 (23%) | 36 (26%) | 535 (24%) | 17 (19%) | 2 (5%) | 19 (15%) |
| words matching 70-79% | 308 (13%) | 281 (13%) | 19 (14%) | 300 (13%) | 5 (6%) | 3 (8%) | 8 (6%) |
| words matching under 70% | 1001 (42%) | 854 (40%) | 51 (36%) | 905 (40%) | 61 (69%) | 35 (88%) | 96 (74%) |
| shorter text found 100% (shorter text entirely inside) | 67 (3%) | 61 (3%) | 6 (4%) | 67 (3%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found 90-99% | 821 (34%) | 758 (36%) | 51 (36%) | 809 (36%) | 12 (13%) | 0 (0%) | 12 (9%) |
| shorter text found 80-89% | 560 (23%) | 497 (23%) | 35 (25%) | 532 (23%) | 24 (27%) | 4 (10%) | 28 (22%) |
| shorter text found 70-79% | 360 (15%) | 303 (14%) | 21 (15%) | 324 (14%) | 23 (26%) | 13 (32%) | 36 (28%) |
| shorter text found under 70% | 591 (25%) | 511 (24%) | 27 (19%) | 538 (24%) | 30 (34%) | 23 (58%) | 53 (41%) |
| relation: identical wording (100%) | 33 (1%) | 29 (1%) | 4 (3%) | 33 (1%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: one text is an excerpt of the other (the shorter is 95%+ inside the longer) | 343 (14%) | 322 (15%) | 17 (12%) | 339 (15%) | 4 (4%) | 0 (0%) | 4 (3%) |
| relation: close wording (70%+ of all words line up in order) | 1044 (44%) | 947 (44%) | 68 (49%) | 1015 (45%) | 24 (27%) | 5 (12%) | 29 (22%) |
| relation: looser (matched mainly on rare words or on part of the text) | 979 (41%) | 832 (39%) | 51 (36%) | 883 (39%) | 61 (69%) | 35 (88%) | 96 (74%) |
| Companion: same Companion | 2386 (99%) | 2117 (99%) | 140 (100%) | 2257 (99%) | 89 (100%) | 40 (100%) | 129 (100%) |
| Companion: Companion not readable on one side | 13 (1%) | 13 (1%) | 0 (0%) | 13 (1%) | 0 (0%) | 0 (0%) | 0 (0%) |
| average words matching | 69% | 70% | 72% | 70% | 54% | 47% | 52% |


### Text matches in Ma'alim but with another Companion

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 311 | 225 | 27 | 252 | 37 | 22 | 59 |
| words matching 100% (identical wording) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 90-99% | 1 (0%) | 1 (0%) | 0 (0%) | 1 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 80-89% | 11 (4%) | 9 (4%) | 1 (4%) | 10 (4%) | 0 (0%) | 1 (5%) | 1 (2%) |
| words matching 70-79% | 21 (7%) | 18 (8%) | 2 (7%) | 20 (8%) | 0 (0%) | 1 (5%) | 1 (2%) |
| words matching under 70% | 278 (89%) | 197 (88%) | 24 (89%) | 221 (88%) | 37 (100%) | 20 (91%) | 57 (97%) |
| shorter text found 100% (shorter text entirely inside) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found 90-99% | 9 (3%) | 8 (4%) | 1 (4%) | 9 (4%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found 80-89% | 18 (6%) | 13 (6%) | 2 (7%) | 15 (6%) | 0 (0%) | 3 (14%) | 3 (5%) |
| shorter text found 70-79% | 41 (13%) | 31 (14%) | 1 (4%) | 32 (13%) | 7 (19%) | 2 (9%) | 9 (15%) |
| shorter text found under 70% | 243 (78%) | 173 (77%) | 23 (85%) | 196 (78%) | 30 (81%) | 17 (77%) | 47 (80%) |
| relation: identical wording (100%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: one text is an excerpt of the other (the shorter is 95%+ inside the longer) | 1 (0%) | 1 (0%) | 0 (0%) | 1 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: close wording (70%+ of all words line up in order) | 32 (10%) | 27 (12%) | 3 (11%) | 30 (12%) | 0 (0%) | 2 (9%) | 2 (3%) |
| relation: looser (matched mainly on rare words or on part of the text) | 278 (89%) | 197 (88%) | 24 (89%) | 221 (88%) | 37 (100%) | 20 (91%) | 57 (97%) |
| Companion: other Companion | 292 (94%) | 213 (95%) | 24 (89%) | 237 (94%) | 36 (97%) | 19 (86%) | 55 (93%) |
| Companion: names differ, but one entry names its Companion only through his son/grandson ('from his father/grandfather'): possibly the same Companion | 19 (6%) | 12 (5%) | 3 (11%) | 15 (6%) | 1 (3%) | 3 (14%) | 4 (7%) |
| average words matching | 44% | 46% | 41% | 45% | 39% | 40% | 39% |


### Weaker resemblance only in Ma'alim (for comparison)

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 345 | 228 | 26 | 254 | 67 | 24 | 91 |
| words matching 100% (identical wording) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 90-99% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 80-89% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 70-79% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching under 70% | 345 (100%) | 228 (100%) | 26 (100%) | 254 (100%) | 67 (100%) | 24 (100%) | 91 (100%) |


Source numbering does not apply to Mishkat / Ma'alim (Mishkat prints no source numbers).

`in_quality_riyad.csv` and `in_quality_maalim.csv` list every matched pair of this phase with the two texts side by side, the percentages, the Companion relation and the numbers.

## 5. The 16 source categories and the completion check

Definitions (reading to be confirmed): **B.O** = in Bukhari and in none of the other five groups; **B** = in Bukhari and also in at least one other group; **M.O** = in Muslim and in none of the other groups; **M** = in Muslim and also in at least one other group; **BMA** = in Bukhari AND Muslim and also in at least one more group; **BMAO** = in Bukhari AND Muslim and nothing else (muttafaq 'alayh only); **B.P.M.O** = in Bukhari and/or Muslim and nothing else; **B.P.M** = in Bukhari and/or Muslim plus at least one other group; **4S.O** = in the four Sunan (D/T/N/J) and nothing else; **4S** = in the four Sunan and also in another group; **MW.O** = in Muwatta and nothing else; **MW** = in Muwatta and also in another group; **MA.O** = in Musnad Ahmad and nothing else; **MA** = in Musnad Ahmad and also in another group; **OB.O** = in other books only; **OB** = in other books and also in another group.

| category | ALL (6013) | S (4106) | H (533) | L (4639) | DO (947) | U (427) | DOU (1374) |
|---|---|---|---|---|---|---|---|
| B.O | 454 | 451 | 0 | 451 | 0 | 3 | 3 |
| B | 1303 | 1303 | 0 | 1303 | 0 | 0 | 0 |
| M.O | 864 | 864 | 0 | 864 | 0 | 0 | 0 |
| M | 1335 | 1335 | 0 | 1335 | 0 | 0 | 0 |
| BMA | 10 | 10 | 0 | 10 | 0 | 0 | 0 |
| BMAO | 1283 | 1283 | 0 | 1283 | 0 | 0 | 0 |
| B.P.M.O | 2601 | 2598 | 0 | 2598 | 0 | 3 | 3 |
| B.P.M | 62 | 62 | 0 | 62 | 0 | 0 | 0 |
| 4S.O | 1920 | 870 | 344 | 1214 | 600 | 106 | 706 |
| 4S | 699 | 422 | 126 | 548 | 125 | 26 | 151 |
| MW.O | 68 | 22 | 2 | 24 | 11 | 33 | 44 |
| MW | 68 | 55 | 6 | 61 | 3 | 4 | 7 |
| MA.O | 153 | 67 | 26 | 93 | 52 | 8 | 60 |
| MA | 390 | 219 | 78 | 297 | 74 | 19 | 93 |
| OB.O | 465 | 72 | 25 | 97 | 136 | 232 | 368 |
| OB | 462 | 269 | 75 | 344 | 88 | 30 | 118 |


Disjoint completion cells (always add up to the set size):

| cell | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| P1 B.O  Bukhari only | 454 | 451 | 0 | 451 | 0 | 3 | 3 |
| P2 M.O  Muslim only | 864 | 864 | 0 | 864 | 0 | 0 | 0 |
| P3 BMAO  Bukhari+Muslim only | 1283 | 1283 | 0 | 1283 | 0 | 0 | 0 |
| P4 4S.O  four Sunan only | 1920 | 870 | 344 | 1214 | 600 | 106 | 706 |
| P5 MA.O  Ahmad only | 153 | 67 | 26 | 93 | 52 | 8 | 60 |
| P6 MW.O  Muwatta only | 68 | 22 | 2 | 24 | 11 | 33 | 44 |
| P7 OB.O  other books only | 465 | 72 | 25 | 97 | 136 | 232 | 368 |
| P8 BMA  Bukhari+Muslim plus other group(s) | 10 | 10 | 0 | 10 | 0 | 0 | 0 |
| P9 exactly one of Bukhari/Muslim plus other group(s) | 52 | 52 | 0 | 52 | 0 | 0 | 0 |
| P10 no Bukhari/Muslim, two or more other groups | 722 | 409 | 134 | 543 | 141 | 38 | 179 |
| P11 no source recorded | 22 | 6 | 2 | 8 | 7 | 7 | 14 |
| sum | 6013 | 4106 | 533 | 4639 | 947 | 427 | 1374 |


The six standing counts (Bukhari/Muslim, six books, Ahmad, Muwatta), with their AND/OR pairs (in Bukhari AND Muslim / in Bukhari or Muslim):

| count | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| in Bukhari or Muslim | 2663 | 2660 | 0 | 2660 | 0 | 3 | 3 |
| in Bukhari AND Muslim | 1293 | 1293 | 0 | 1293 | 0 | 0 | 0 |
| in Bukhari, not Muslim | 464 | 461 | 0 | 461 | 0 | 3 | 3 |
| in Muslim, not Bukhari | 906 | 906 | 0 | 906 | 0 | 0 | 0 |
| outside Bukhari and Muslim | 3350 | 1446 | 533 | 1979 | 947 | 424 | 1371 |
| in the six books (siha sitta) | 5244 | 3914 | 470 | 4384 | 725 | 135 | 860 |
| outside the six books | 769 | 192 | 63 | 255 | 222 | 292 | 514 |
| in Musnad Ahmad, outside the six books | 207 | 89 | 34 | 123 | 67 | 17 | 84 |
| outside six books and outside Ahmad | 562 | 103 | 29 | 132 | 155 | 275 | 430 |
| in Muwatta only (outside six and Ahmad) | 75 | 25 | 2 | 27 | 12 | 36 | 48 |
| outside six, Ahmad and Muwatta | 487 | 78 | 27 | 105 | 143 | 239 | 382 |


The same 16 categories and completion cells for every region (in Y, in both, other Companion, broad, ...) are in the workbook sheet Cat16_by_set.

## 6. Remaining entries of Riyad and Ma'alim after removing the ones found in Mishkat

| book | entries | hadith entries | removed (same Companion) | removed (broad, + other Companion) | remaining (same Companion) | remaining (broad) | remaining (strict: confirmed only) | remaining hadith entries (same Companion) |
|---|---|---|---|---|---|---|---|---|
| Riyad | 1896 | 1896 | 1597 | 1702 | 299 | 194 | 450 | 299 |
| Ma'alim | 3373 | 3354 | 2273 | 2465 | 1100 | 908 | 1393 | 1090 |


Remaining in Riyad by grade group (same-Companion removal): ALL 299, S 282, H 4, L 286, D 4, O 0, DO 4, U 9, DOU 13.

Remaining in Riyad by grade group (broad removal): ALL 194, S 185, H 3, L 188, D 2, O 0, DO 2, U 4, DOU 6.

Remaining in Ma'alim by grade group (same-Companion removal): ALL 1100, S 824, H 96, L 920, D 26, O 5, DO 31, U 149, DOU 180.

Remaining in Ma'alim by grade group (broad removal): ALL 908, S 675, H 78, L 753, D 21, O 5, DO 26, U 129, DOU 155.

## 7. Integrity checks

461 reconciliation checks run; failed: none.
