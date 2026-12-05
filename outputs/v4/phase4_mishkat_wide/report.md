# Mishkat as base: mapping against Riyad and Ma'alim  (v4, all standing rules, WIDE benchmark)

**This is the WIDE-benchmark variant.** The grade classes below are the most favourable verdict of Albani, Arna'ut AND the extra voices (Azami, Muqbil's two books, Suhaib, Mahir, and Ma'alim's own printed grade). A collection that prints no grade per hadith (Suhaib, Mahir, an unlabelled Muqbil entry) counts only as *lenient* (hasan or better), never as strict sahih. The main run (Albani + Arna'ut only) is the reference; this variant shows how much the picture moves when every grader we hold is allowed to speak.

Generated 2026-12-04 01:02 - scope: all numbered entries - 6283 entries. Benchmark = Albani and/or Arna'ut (the most favourable of the two decides). L = sahih family + hasan family (lenient); D' = da'if + other verdicts; U = ungraded; **L + D' + U = whole book**.

**What is in this report (your messages of 30 Nov 2026):** (1) every table has a column ALL (the whole book) next to sahih (S), hasan (H), lenient (L), da'if + other (D'), ungraded (U) and DOU (everything that is not L), and every group has its own list files; (2) the **broadened IN**: a hadith whose wording is found in the other book under *another Companion* is counted separately ('other Companion') and added to the same-Companion IN as BROAD IN, and the two numbers always stand side by side (section 3); (3) how good the INs are: word-match bands (100% / 90-99% / 80-89% / 70-79% / under 70%), same or other Companion, and whether the Bukhari/Muslim source numbers agree (section 4); (4) every AND count has its OR counterpart (section 3b).

## 1. Grades (per scholar and combined; every row adds up to the total)

| voice | S sahih fam. | H hasan fam. | O other | D da'if | U ungraded | L = S+H | D' = D+O | total |
|---|---|---|---|---|---|---|---|---|
| Albani | 3739 | 401 | 7 | 808 | 1328 | 4140 | 815 | 6283 |
| Arna'ut | 3800 | 592 | 24 | 857 | 1010 | 4392 | 881 | 6283 |
| Combined (either) | 4263 | 653 | 13 | 882 | 472 | 4916 | 895 | 6283 |


Strict sahih (excluding li-ghayrihi) in the combined view: 4008. Evidence rungs - Albani: {'A3': 4643, 'A4': 227, 'A0': 1328, 'A1': 18, 'A5': 37, 'A2': 30}; Arna'ut: {'N2': 2976, 'N1': 1554, 'N3': 743, 'N0': 1010}. (Albani: A2 his Riyad file, A3 his Mishkat label, A4 his printed grade in Sahih al-Jami' by text match, A5 inclusion in his Silsila Sahiha, A1 Sahihayn-inferred. Arna'ut: N2 his footnote on the matching narration in the Sunan editions (Abu Dawud, Ibn Majah, Nasa'i, Tirmidhi), N3 his footnote on the matching narration in Musnad Ahmad, N1 Sahihayn-inferred. A0/N0 = no evidence.)

Families per scholar:

| family | Albani | Arna'ut | Combined |
|---|---|---|---|
| SAHIH | 2438 | 1869 | 2713 |
| UNGRADED | 1328 | 1010 | 523 |
| DAIF | 787 | 854 | 945 |
| SAHIHAYN | 1271 | 0 | 1271 |
| SAHIHAYN_INFERRED | 18 | 1554 | 24 |
| HASAN | 348 | 367 | 402 |
| SAHIH_LIGHAYRIHI | 12 | 377 | 227 |
| HASAN_LIGHAYRIHI | 9 | 172 | 104 |
| JAYYID | 36 | 53 | 36 |
| OTHER | 5 | 24 | 20 |
| MAWDU | 21 | 3 | 14 |
| HASAN_SAHIH | 8 | 0 | 3 |
| SAHIH_MURSAL | 1 | 0 | 1 |
| MIXED | 1 | 0 | 0 |
| total | 6283 | 6283 | 6283 |


The two scholars, AND and OR (by both = the same class from Albani AND Arna'ut; by either = at least one of them):

| class | Albani | Arna'ut | both (AND) | either (OR) | only Albani | only Arna'ut |
|---|---|---|---|---|---|---|
| sahih (S) | 3739 | 3800 | 3304 | 4235 | 435 | 496 |
| hasan (H) | 401 | 592 | 165 | 828 | 236 | 427 |
| lenient L = S+H | 4140 | 4392 | 3752 | 4780 | 388 | 640 |
| da'if (D) | 808 | 857 | 381 | 1284 | 427 | 476 |
| other (O) | 7 | 24 | 0 | 31 | 7 | 24 |
| da'if + other (D') | 815 | 881 | 386 | 1310 | 429 | 495 |
| ungraded (U) | 1328 | 1010 | 523 | 1815 | 805 | 487 |
| graded (S, H, O or D) | 4955 | 5273 | 4468 | 5760 | 487 | 805 |


### 1b. The extra voices and the wide benchmark (v4)

Besides Albani and Arna'ut the Drive library holds other graders. Each was matched to the hadith by text (strong or medium matches only). **Explicit grade**: Azami (printed grade per hadith), Muqbil (two books; his sentence 'this hadith is sahih / hasan'), Ma'alim's own printed grade lines. **Inclusion only**: Suhaib (his 'sahih' covers sahih and hasan, and he marks the few weak ones '(da'if)'), Mahir's selection, and Muqbil entries without a grade sentence - inclusion counts as *lenient* (L), never as strict sahih. These voices are NOT part of the Albani/Arna'ut benchmark above; they feed the wide benchmark below (the most favourable verdict of all voices).

| voice | entries matched | kind | S | H | O | D | U | same class as benchmark | lifts a benchmark D/O/U into L | says da'if where benchmark has L |
|---|---|---|---|---|---|---|---|---|---|---|
| Azami | 2661 | explicit grade | 2137 | 524 | 0 | 0 | 0 | 2315 | 52 | 0 |
| Mahir_Muntakhab | 27 | inclusion | 0 | 27 | 0 | 0 | 0 | 27 | 0 | 0 |
| Muqbil_JamiSahih | 351 | explicit grade | 171 | 180 | 0 | 0 | 0 | 200 | 10 | 0 |
| Muqbil_SahihMusnad | 326 | explicit grade | 153 | 173 | 0 | 0 | 0 | 180 | 9 | 0 |
| Suhaib | 2017 | inclusion | 0 | 1995 | 0 | 22 | 0 | 1915 | 92 | 8 |


(For an inclusion voice the class H means 'included = lenient', and 'same class as benchmark' means the benchmark also has the hadith in L. 'Lifts' counts entries the benchmark leaves in D, O or U that this voice puts in S/H.)

| benchmark | S | H | O | D | U | L = S+H | D' = D+O | total |
|---|---|---|---|---|---|---|---|---|
| Combined Albani/Arna'ut | 4263 | 653 | 13 | 882 | 472 | 4916 | 895 | 6283 |
| WIDE (all voices, most favourable) | 4263 | 653 | 13 | 882 | 472 | 4916 | 895 | 6283 |


Movement from the benchmark to the wide benchmark: D->H 74, D->S 5, H->S 10, O->H 7, O->S 1, U->D 2, U->H 37, U->S 12. Entries with at least one extra voice (not counting Ma'alim's own): 3358; entries with no voice of any kind: 2925; entries the benchmark leaves ungraded but a voice speaks for: 51.

Albani's own sources disagree (e.g. his Mishkat label vs his Sahih al-Jami' grade) on 168 hadith of this book; class sets: H/S 113, D/S 30, D/H 11, H/O 2, D/H/S 8, O/S 4. The benchmark takes the first source of the ladder (A2 > A3 > A4 > A5 > A1); every conflict is listed in `lists/albani_source_conflicts.txt`.

## 2. Albani vs Arna'ut on the same hadith (pair types)

| Albani \ Arna'ut | S | H | O | D | U | total |
|---|---|---|---|---|---|---|
| S | 3304 | 169 | 4 | 65 | 197 | 3739 |
| H | 114 | 165 | 4 | 63 | 55 | 401 |
| O | 2 | 0 | 0 | 1 | 4 | 7 |
| D | 102 | 90 | 4 | 381 | 231 | 808 |
| U | 278 | 168 | 12 | 347 | 523 | 1328 |


Graded by both: 4468; only Albani: 487; only Arna'ut: 805; neither: 523 (sum 6283).

| disagreement type | count |
|---|---|
| sahih by Albani / da'if by Arna'ut (S/D) | 65 |
| sahih by Arna'ut / da'if by Albani (D/S) | 102 |
| hasan by Albani / da'if by Arna'ut (H/D) | 63 |
| hasan by Arna'ut / da'if by Albani (D/H) | 90 |
| sahih by Albani / hasan by Arna'ut (S/H) | 169 |
| sahih by Arna'ut / hasan by Albani (H/S) | 114 |
| any pair involving 'other verdict' (O) with both graded | 15 |
| agree (same class, both graded) | 3850 |
| disagree (different class, both graded) | 618 |


Arna'ut's own Sunan-isnad grade lower than the Sahihayn inference: 29 hadith. Each hadith's pair is printed in every list file and in the Master/Disagreements sheets of the workbook.

## 3. Presence in Riyad and Ma'alim by grade group

Every hadith of Mishkat gets one of four states against each target: **IN** = the same hadith is there (same Companion; confirmed or probable); **other Companion** = the wording matches but the Companion differs (a text-family match; not counted as IN in the strict view); **weaker** = only a weaker resemblance (unresolved); **left out** = nothing comparable. **BROAD IN = IN + other Companion.**

### 3a. The four states against each target (each block adds up to the group size)

**Against Riyad**

| state | ALL | S | H | L | D | O | DO | U | DOU |
|---|---|---|---|---|---|---|---|---|---|
| group size | 6283 | 4263 | 653 | 4916 | 882 | 13 | 895 | 472 | 1367 |
| IN (same Companion) | 1512 | 1332 | 99 | 1431 | 56 | 2 | 58 | 23 | 81 |
| text matches, other Companion | 199 | 150 | 11 | 161 | 26 | 1 | 27 | 11 | 38 |
| weaker resemblance only | 360 | 229 | 52 | 281 | 48 | 1 | 49 | 30 | 79 |
| left out (nothing comparable) | 4212 | 2552 | 491 | 3043 | 752 | 9 | 761 | 408 | 1169 |
| BROAD IN in Riyad (IN + other Companion) | 1711 | 1482 | 110 | 1592 | 82 | 3 | 85 | 34 | 119 |


**Against Ma'alim**

| state | ALL | S | H | L | D | O | DO | U | DOU |
|---|---|---|---|---|---|---|---|---|---|
| group size | 6283 | 4263 | 653 | 4916 | 882 | 13 | 895 | 472 | 1367 |
| IN (same Companion) | 2452 | 2176 | 163 | 2339 | 70 | 0 | 70 | 43 | 113 |
| text matches, other Companion | 311 | 228 | 27 | 255 | 35 | 1 | 36 | 20 | 56 |
| weaker resemblance only | 371 | 248 | 36 | 284 | 60 | 1 | 61 | 26 | 87 |
| left out (nothing comparable) | 3149 | 1611 | 427 | 2038 | 717 | 11 | 728 | 383 | 1111 |
| BROAD IN in Ma'alim (IN + other Companion) | 2763 | 2404 | 190 | 2594 | 105 | 1 | 106 | 63 | 169 |


### 3b. Every AND with its OR (strict = same-Companion IN; broad = with other-Companion text matches)

| pair | kind | ALL (6283) | S (4263) | H (653) | L (4916) | D (882) | O (13) | DO (895) | U (472) | DOU (1367) |
|---|---|---|---|---|---|---|---|---|---|---|
| included, same Companion (IN) | AND (both) | 989 | 935 | 37 | 972 | 7 | 0 | 7 | 10 | 17 |
|  | OR (either / at least one) | 2975 | 2573 | 225 | 2798 | 119 | 2 | 121 | 56 | 177 |
| included, broadened (same Companion or other-Companion text match) | AND (both) | 1189 | 1101 | 47 | 1148 | 25 | 1 | 26 | 15 | 41 |
|  | OR (either / at least one) | 3285 | 2785 | 253 | 3038 | 162 | 3 | 165 | 82 | 247 |
| text matches with another Companion (not IN) | AND (both) | 74 | 56 | 1 | 57 | 13 | 1 | 14 | 3 | 17 |
|  | OR (either / at least one) | 436 | 322 | 37 | 359 | 48 | 1 | 49 | 28 | 77 |
| left out (clear) | AND (both) | 2552 | 1206 | 345 | 1551 | 645 | 8 | 653 | 348 | 1001 |
|  | OR (either / at least one) | 4809 | 2957 | 573 | 3530 | 824 | 12 | 836 | 443 | 1279 |
| weaker resemblance only, strict (includes other-Companion matches) | AND (both) | 179 | 123 | 13 | 136 | 31 | 1 | 32 | 11 | 43 |
|  | OR (either / at least one) | 1062 | 732 | 113 | 845 | 138 | 3 | 141 | 76 | 217 |
| weaker resemblance only, after broadening | AND (both) | 83 | 52 | 9 | 61 | 15 | 0 | 15 | 7 | 22 |
|  | OR (either / at least one) | 648 | 425 | 79 | 504 | 93 | 2 | 95 | 49 | 144 |
| not confirmed (strict): in neither  /  at least one missing | AND (both) | 3308 | 1690 | 428 | 2118 | 763 | 11 | 774 | 416 | 1190 |
|  | OR (either / at least one) | 5294 | 3328 | 616 | 3944 | 875 | 13 | 888 | 462 | 1350 |
| not confirmed (broadened): in neither  /  at least one missing | AND (both) | 2998 | 1478 | 400 | 1878 | 720 | 10 | 730 | 390 | 1120 |
|  | OR (either / at least one) | 5094 | 3162 | 606 | 3768 | 857 | 12 | 869 | 457 | 1326 |


In the 'not confirmed' pairs the AND line is 'in neither' and the OR line is 'missing from at least one of the two' (= group size - in both).

### 3c. All regions (strict and broad), one by one

| region | ALL (6283) | S (4263) | H (653) | L (4916) | D (882) | O (13) | DO (895) | U (472) | DOU (1367) |
|---|---|---|---|---|---|---|---|---|---|
| included in Riyad | 1512 | 1332 | 99 | 1431 | 56 | 2 | 58 | 23 | 81 |
| left out of Riyad (clear) | 4212 | 2552 | 491 | 3043 | 752 | 9 | 761 | 408 | 1169 |
| unresolved vs Riyad | 559 | 379 | 63 | 442 | 74 | 2 | 76 | 41 | 117 |
| text matches in Riyad but with another Companion | 199 | 150 | 11 | 161 | 26 | 1 | 27 | 11 | 38 |
| BROAD IN: in Riyad (same Companion) or text match with another Companion | 1711 | 1482 | 110 | 1592 | 82 | 3 | 85 | 34 | 119 |
| included in Ma'alim | 2452 | 2176 | 163 | 2339 | 70 | 0 | 70 | 43 | 113 |
| left out of Ma'alim (clear) | 3149 | 1611 | 427 | 2038 | 717 | 11 | 728 | 383 | 1111 |
| unresolved vs Ma'alim | 682 | 476 | 63 | 539 | 95 | 2 | 97 | 46 | 143 |
| text matches in Ma'alim but with another Companion | 311 | 228 | 27 | 255 | 35 | 1 | 36 | 20 | 56 |
| BROAD IN: in Ma'alim (same Companion) or text match with another Companion | 2763 | 2404 | 190 | 2594 | 105 | 1 | 106 | 63 | 169 |
| AND: included in both Riyad and Ma'alim | 989 | 935 | 37 | 972 | 7 | 0 | 7 | 10 | 17 |
| OR: included in Riyad or Ma'alim (or both) | 2975 | 2573 | 225 | 2798 | 119 | 2 | 121 | 56 | 177 |
| BROAD AND: broad-IN in both Riyad and Ma'alim | 1189 | 1101 | 47 | 1148 | 25 | 1 | 26 | 15 | 41 |
| BROAD OR: broad-IN in Riyad or Ma'alim (or both) | 3285 | 2785 | 253 | 3038 | 162 | 3 | 165 | 82 | 247 |
| in Riyad, not confirmed in Ma'alim | 523 | 397 | 62 | 459 | 49 | 2 | 51 | 13 | 64 |
| in Ma'alim, not confirmed in Riyad | 1463 | 1241 | 126 | 1367 | 63 | 0 | 63 | 33 | 96 |
| broad-IN in Riyad, not in Ma'alim even broadly | 522 | 381 | 63 | 444 | 57 | 2 | 59 | 19 | 78 |
| broad-IN in Ma'alim, not in Riyad even broadly | 1574 | 1303 | 143 | 1446 | 80 | 0 | 80 | 48 | 128 |
| AND of left-out: clearly left out of both | 2552 | 1206 | 345 | 1551 | 645 | 8 | 653 | 348 | 1001 |
| OR of left-out: clearly left out of Riyad or of Ma'alim | 4809 | 2957 | 573 | 3530 | 824 | 12 | 836 | 443 | 1279 |
| AND: not confirmed in Riyad and not confirmed in Ma'alim (confirmed in neither) | 3308 | 1690 | 428 | 2118 | 763 | 11 | 774 | 416 | 1190 |
| OR: not confirmed in Riyad or not confirmed in Ma'alim (at least one missing) | 5294 | 3328 | 616 | 3944 | 875 | 13 | 888 | 462 | 1350 |
| BROAD AND: in neither Riyad nor Ma'alim even broadly | 2998 | 1478 | 400 | 1878 | 720 | 10 | 730 | 390 | 1120 |
| BROAD OR: not broad-IN in Riyad or not broad-IN in Ma'alim | 5094 | 3162 | 606 | 3768 | 857 | 12 | 869 | 457 | 1326 |
| AND: unresolved against both Riyad and Ma'alim | 179 | 123 | 13 | 136 | 31 | 1 | 32 | 11 | 43 |
| OR: unresolved against Riyad or Ma'alim (or both) | 1062 | 732 | 113 | 845 | 138 | 3 | 141 | 76 | 217 |
| BROAD AND: weaker resemblance only in both | 83 | 52 | 9 | 61 | 15 | 0 | 15 | 7 | 22 |
| BROAD OR: weaker resemblance only in Riyad or Ma'alim | 648 | 425 | 79 | 504 | 93 | 2 | 95 | 49 | 144 |
| AND: other-Companion text match in both Riyad and Ma'alim | 74 | 56 | 1 | 57 | 13 | 1 | 14 | 3 | 17 |
| OR: other-Companion text match in Riyad or Ma'alim | 436 | 322 | 37 | 359 | 48 | 1 | 49 | 28 | 77 |


The identities |Y or Z| = |Y| + |Z| - |both|, in_both + Y_only + Z_only + neither = group size, in + other Companion + weaker + left out = group size (and their broad versions) hold for every group (see Checks).

| the combined counts you described | count |
|---|---|
| L in Riyad + L in Ma'alim (OR) | 2798 |
| L in Riyad AND in Ma'alim | 972 |
| DOU in Riyad + DOU in Ma'alim (OR) | 177 |
| DOU in Riyad AND in Ma'alim | 17 |
| L left out of Riyad + L left out of Ma'alim (OR) | 3530 |
| L left out of both (AND) | 1551 |
| DOU left out of Riyad or Ma'alim (OR) | 1279 |
| DOU left out of both (AND) | 1001 |
| L in Riyad + L in Ma'alim (OR), broadened | 3038 |
| L in Riyad AND in Ma'alim, broadened | 1148 |
| DOU in Riyad + DOU in Ma'alim (OR), broadened | 247 |
| DOU in Riyad AND in Ma'alim, broadened | 41 |
| L in neither, even broadly (AND) | 1878 |
| L missing from at least one, even broadly (OR) | 3768 |
| whole book in either (OR), same Companion / broadened | 2975 / 3285 |
| whole book in both (AND), same Companion / broadened | 989 / 1189 |


3x3 grid (strict IN / OUT / UNRES), rows = Riyad, columns = Ma'alim, for the whole book and for the lenient group L:

ALL: whole book

| Riyad \ Ma'alim | IN | OUT | UNRES |
|---|---|---|---|
| IN | 989 | 410 | 113 |
| OUT | 1270 | 2552 | 390 |
| UNRES | 193 | 187 | 179 |


L: lenient = sahih + hasan (L)

| Riyad \ Ma'alim | IN | OUT | UNRES |
|---|---|---|---|
| IN | 972 | 356 | 103 |
| OUT | 1192 | 1551 | 300 |
| UNRES | 175 | 131 | 136 |


4x4 grid (IN same Companion / other Companion / weaker / left out) for the whole book and for L:

ALL: whole book

| Riyad \ Ma'alim | IN | other Companion | weaker | left out |
|---|---|---|---|---|
| IN (same Companion) | 989 | 62 | 51 | 410 |
| text matches, other Companion | 64 | 74 | 4 | 57 |
| weaker resemblance only | 129 | 18 | 83 | 130 |
| left out (nothing comparable) | 1270 | 157 | 233 | 2552 |


L: lenient = sahih + hasan (L)

| Riyad \ Ma'alim | IN | other Companion | weaker | left out |
|---|---|---|---|---|
| IN (same Companion) | 972 | 59 | 44 | 356 |
| text matches, other Companion | 60 | 57 | 2 | 42 |
| weaker resemblance only | 115 | 16 | 61 | 89 |
| left out (nothing comparable) | 1192 | 123 | 177 | 1551 |


## 4. How good are the matches: wording, Companion, source numbers

'Words matching' = the share of ALL words of the two narrations (first 260 words each) that line up in order: 100% = identical wording. 'Shorter text found' = the share of the shorter narration found in order inside the longer one (100% = a pure excerpt; this catches abridged or extended narrations). 'Relation': identical (100% both ways); excerpt (shorter 95%+ inside the longer, not identical); close (70%+ of all words line up); looser (matched mainly on rare words or on part of the text). The status itself was decided on rare-word-weighted overlap, so a few IN pairs show a modest percentage. Source numbers = the Bukhari/Muslim (and other) hadith numbers printed by Riyad (al-Fahl's takhrij) and by Ma'alim; Mishkat prints none, so the numbering comparison exists only for the pair Riyad / Ma'alim.

### IN in Riyad (same Companion)

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 1512 | 1332 | 99 | 1431 | 58 | 23 | 81 |
|   of which confirmed | 1293 | 1156 | 83 | 1239 | 45 | 9 | 54 |
|   of which probable | 219 | 176 | 16 | 192 | 13 | 14 | 27 |
| words matching 100% (identical wording) | 74 (5%) | 61 (5%) | 7 (7%) | 68 (5%) | 6 (10%) | 0 (0%) | 6 (7%) |
| words matching 90-99% | 317 (21%) | 286 (21%) | 21 (21%) | 307 (21%) | 9 (16%) | 1 (4%) | 10 (12%) |
| words matching 80-89% | 347 (23%) | 309 (23%) | 24 (24%) | 333 (23%) | 12 (21%) | 2 (9%) | 14 (17%) |
| words matching 70-79% | 217 (14%) | 194 (15%) | 16 (16%) | 210 (15%) | 6 (10%) | 1 (4%) | 7 (9%) |
| words matching under 70% | 557 (37%) | 482 (36%) | 31 (31%) | 513 (36%) | 25 (43%) | 19 (83%) | 44 (54%) |
| shorter text found 100% (shorter text entirely inside) | 163 (11%) | 141 (11%) | 15 (15%) | 156 (11%) | 7 (12%) | 0 (0%) | 7 (9%) |
| shorter text found 90-99% | 476 (31%) | 434 (33%) | 27 (27%) | 461 (32%) | 13 (22%) | 2 (9%) | 15 (19%) |
| shorter text found 80-89% | 359 (24%) | 321 (24%) | 23 (23%) | 344 (24%) | 12 (21%) | 3 (13%) | 15 (19%) |
| shorter text found 70-79% | 211 (14%) | 185 (14%) | 15 (15%) | 200 (14%) | 9 (16%) | 2 (9%) | 11 (14%) |
| shorter text found under 70% | 303 (20%) | 251 (19%) | 19 (19%) | 270 (19%) | 17 (29%) | 16 (70%) | 33 (41%) |
| relation: identical wording (100%) | 74 (5%) | 61 (5%) | 7 (7%) | 68 (5%) | 6 (10%) | 0 (0%) | 6 (7%) |
| relation: one text is an excerpt of the other (the shorter is 95%+ inside the longer) | 289 (19%) | 259 (19%) | 20 (20%) | 279 (19%) | 10 (17%) | 0 (0%) | 10 (12%) |
| relation: close wording (70%+ of all words line up in order) | 624 (41%) | 561 (42%) | 42 (42%) | 603 (42%) | 17 (29%) | 4 (17%) | 21 (26%) |
| relation: looser (matched mainly on rare words or on part of the text) | 525 (35%) | 451 (34%) | 30 (30%) | 481 (34%) | 25 (43%) | 19 (83%) | 44 (54%) |
| Companion: same Companion | 1475 (98%) | 1311 (98%) | 95 (96%) | 1406 (98%) | 55 (95%) | 14 (61%) | 69 (85%) |
| Companion: Companion not readable on one side | 37 (2%) | 21 (2%) | 4 (4%) | 25 (2%) | 3 (5%) | 9 (39%) | 12 (15%) |
| average words matching | 73% | 73% | 76% | 73% | 69% | 47% | 63% |


### Text matches in Riyad but with another Companion

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 199 | 150 | 11 | 161 | 27 | 11 | 38 |
| words matching 100% (identical wording) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 90-99% | 5 (3%) | 4 (3%) | 0 (0%) | 4 (2%) | 0 (0%) | 1 (9%) | 1 (3%) |
| words matching 80-89% | 8 (4%) | 7 (5%) | 0 (0%) | 7 (4%) | 0 (0%) | 1 (9%) | 1 (3%) |
| words matching 70-79% | 7 (4%) | 5 (3%) | 1 (9%) | 6 (4%) | 1 (4%) | 0 (0%) | 1 (3%) |
| words matching under 70% | 179 (90%) | 134 (89%) | 10 (91%) | 144 (89%) | 26 (96%) | 9 (82%) | 35 (92%) |
| shorter text found 100% (shorter text entirely inside) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found 90-99% | 6 (3%) | 5 (3%) | 0 (0%) | 5 (3%) | 0 (0%) | 1 (9%) | 1 (3%) |
| shorter text found 80-89% | 13 (7%) | 11 (7%) | 0 (0%) | 11 (7%) | 1 (4%) | 1 (9%) | 2 (5%) |
| shorter text found 70-79% | 29 (15%) | 19 (13%) | 2 (18%) | 21 (13%) | 6 (22%) | 2 (18%) | 8 (21%) |
| shorter text found under 70% | 151 (76%) | 115 (77%) | 9 (82%) | 124 (77%) | 20 (74%) | 7 (64%) | 27 (71%) |
| relation: identical wording (100%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: one text is an excerpt of the other (the shorter is 95%+ inside the longer) | 2 (1%) | 2 (1%) | 0 (0%) | 2 (1%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: close wording (70%+ of all words line up in order) | 18 (9%) | 14 (9%) | 1 (9%) | 15 (9%) | 1 (4%) | 2 (18%) | 3 (8%) |
| relation: looser (matched mainly on rare words or on part of the text) | 179 (90%) | 134 (89%) | 10 (91%) | 144 (89%) | 26 (96%) | 9 (82%) | 35 (92%) |
| Companion: other Companion | 190 (95%) | 141 (94%) | 11 (100%) | 152 (94%) | 27 (100%) | 11 (100%) | 38 (100%) |
| Companion: names differ, but one entry names its Companion only through his son/grandson ('from his father/grandfather'): possibly the same Companion | 9 (5%) | 9 (6%) | 0 (0%) | 9 (6%) | 0 (0%) | 0 (0%) | 0 (0%) |
| average words matching | 45% | 46% | 42% | 46% | 41% | 48% | 43% |


### Weaker resemblance only in Riyad (for comparison)

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 360 | 229 | 52 | 281 | 49 | 30 | 79 |
| words matching 100% (identical wording) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 90-99% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 80-89% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 70-79% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching under 70% | 360 (100%) | 229 (100%) | 52 (100%) | 281 (100%) | 49 (100%) | 30 (100%) | 79 (100%) |


Source numbering does not apply to Mishkat / Riyad (Mishkat prints no source numbers).

### IN in Ma'alim (same Companion)

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 2452 | 2176 | 163 | 2339 | 70 | 43 | 113 |
|   of which confirmed | 2107 | 1880 | 144 | 2024 | 52 | 31 | 83 |
|   of which probable | 345 | 296 | 19 | 315 | 18 | 12 | 30 |
| words matching 100% (identical wording) | 33 (1%) | 30 (1%) | 3 (2%) | 33 (1%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 90-99% | 503 (21%) | 468 (22%) | 31 (19%) | 499 (21%) | 4 (6%) | 0 (0%) | 4 (4%) |
| words matching 80-89% | 558 (23%) | 505 (23%) | 41 (25%) | 546 (23%) | 10 (14%) | 2 (5%) | 12 (11%) |
| words matching 70-79% | 309 (13%) | 282 (13%) | 21 (13%) | 303 (13%) | 3 (4%) | 3 (7%) | 6 (5%) |
| words matching under 70% | 1049 (43%) | 891 (41%) | 67 (41%) | 958 (41%) | 53 (76%) | 38 (88%) | 91 (81%) |
| shorter text found 100% (shorter text entirely inside) | 67 (3%) | 62 (3%) | 5 (3%) | 67 (3%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found 90-99% | 824 (34%) | 763 (35%) | 56 (34%) | 819 (35%) | 5 (7%) | 0 (0%) | 5 (4%) |
| shorter text found 80-89% | 564 (23%) | 502 (23%) | 40 (25%) | 542 (23%) | 18 (26%) | 4 (9%) | 22 (19%) |
| shorter text found 70-79% | 372 (15%) | 311 (14%) | 27 (17%) | 338 (14%) | 20 (29%) | 14 (33%) | 34 (30%) |
| shorter text found under 70% | 625 (25%) | 538 (25%) | 35 (21%) | 573 (24%) | 27 (39%) | 25 (58%) | 52 (46%) |
| relation: identical wording (100%) | 33 (1%) | 30 (1%) | 3 (2%) | 33 (1%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: one text is an excerpt of the other (the shorter is 95%+ inside the longer) | 343 (14%) | 322 (15%) | 19 (12%) | 341 (15%) | 2 (3%) | 0 (0%) | 2 (2%) |
| relation: close wording (70%+ of all words line up in order) | 1049 (43%) | 955 (44%) | 74 (45%) | 1029 (44%) | 15 (21%) | 5 (12%) | 20 (18%) |
| relation: looser (matched mainly on rare words or on part of the text) | 1027 (42%) | 869 (40%) | 67 (41%) | 936 (40%) | 53 (76%) | 38 (88%) | 91 (81%) |
| Companion: same Companion | 2386 (97%) | 2124 (98%) | 162 (99%) | 2286 (98%) | 67 (96%) | 33 (77%) | 100 (88%) |
| Companion: Companion not readable on one side | 66 (3%) | 52 (2%) | 1 (1%) | 53 (2%) | 3 (4%) | 10 (23%) | 13 (12%) |
| average words matching | 68% | 69% | 70% | 69% | 50% | 45% | 48% |


### Text matches in Ma'alim but with another Companion

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 311 | 228 | 27 | 255 | 36 | 20 | 56 |
| words matching 100% (identical wording) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 90-99% | 1 (0%) | 1 (0%) | 0 (0%) | 1 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 80-89% | 11 (4%) | 9 (4%) | 1 (4%) | 10 (4%) | 0 (0%) | 1 (5%) | 1 (2%) |
| words matching 70-79% | 21 (7%) | 19 (8%) | 2 (7%) | 21 (8%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching under 70% | 278 (89%) | 199 (87%) | 24 (89%) | 223 (87%) | 36 (100%) | 19 (95%) | 55 (98%) |
| shorter text found 100% (shorter text entirely inside) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found 90-99% | 9 (3%) | 8 (4%) | 1 (4%) | 9 (4%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found 80-89% | 18 (6%) | 14 (6%) | 2 (7%) | 16 (6%) | 0 (0%) | 2 (10%) | 2 (4%) |
| shorter text found 70-79% | 41 (13%) | 31 (14%) | 1 (4%) | 32 (13%) | 7 (19%) | 2 (10%) | 9 (16%) |
| shorter text found under 70% | 243 (78%) | 175 (77%) | 23 (85%) | 198 (78%) | 29 (81%) | 16 (80%) | 45 (80%) |
| relation: identical wording (100%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: one text is an excerpt of the other (the shorter is 95%+ inside the longer) | 1 (0%) | 1 (0%) | 0 (0%) | 1 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: close wording (70%+ of all words line up in order) | 32 (10%) | 28 (12%) | 3 (11%) | 31 (12%) | 0 (0%) | 1 (5%) | 1 (2%) |
| relation: looser (matched mainly on rare words or on part of the text) | 278 (89%) | 199 (87%) | 24 (89%) | 223 (87%) | 36 (100%) | 19 (95%) | 55 (98%) |
| Companion: other Companion | 292 (94%) | 216 (95%) | 24 (89%) | 240 (94%) | 35 (97%) | 17 (85%) | 52 (93%) |
| Companion: names differ, but one entry names its Companion only through his son/grandson ('from his father/grandfather'): possibly the same Companion | 19 (6%) | 12 (5%) | 3 (11%) | 15 (6%) | 1 (3%) | 3 (15%) | 4 (7%) |
| average words matching | 44% | 46% | 42% | 45% | 39% | 38% | 38% |


### Weaker resemblance only in Ma'alim (for comparison)

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 371 | 248 | 36 | 284 | 61 | 26 | 87 |
| words matching 100% (identical wording) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 90-99% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 80-89% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 70-79% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching under 70% | 371 (100%) | 248 (100%) | 36 (100%) | 284 (100%) | 61 (100%) | 26 (100%) | 87 (100%) |


Source numbering does not apply to Mishkat / Ma'alim (Mishkat prints no source numbers).

`in_quality_riyad.csv` and `in_quality_maalim.csv` list every matched pair of this phase with the two texts side by side, the percentages, the Companion relation and the numbers.

## 5. The 16 source categories and the completion check

Definitions (reading to be confirmed): **B.O** = in Bukhari and in none of the other five groups; **B** = in Bukhari and also in at least one other group; **M.O** = in Muslim and in none of the other groups; **M** = in Muslim and also in at least one other group; **BMA** = in Bukhari AND Muslim and also in at least one more group; **BMAO** = in Bukhari AND Muslim and nothing else (muttafaq 'alayh only); **B.P.M.O** = in Bukhari and/or Muslim and nothing else; **B.P.M** = in Bukhari and/or Muslim plus at least one other group; **4S.O** = in the four Sunan (D/T/N/J) and nothing else; **4S** = in the four Sunan and also in another group; **MW.O** = in Muwatta and nothing else; **MW** = in Muwatta and also in another group; **MA.O** = in Musnad Ahmad and nothing else; **MA** = in Musnad Ahmad and also in another group; **OB.O** = in other books only; **OB** = in other books and also in another group.

| category | ALL (6283) | S (4263) | H (653) | L (4916) | DO (895) | U (472) | DOU (1367) |
|---|---|---|---|---|---|---|---|
| B.O | 466 | 463 | 0 | 463 | 0 | 3 | 3 |
| B | 1324 | 1324 | 0 | 1324 | 0 | 0 | 0 |
| M.O | 895 | 895 | 0 | 895 | 0 | 0 | 0 |
| M | 1358 | 1358 | 0 | 1358 | 0 | 0 | 0 |
| BMA | 11 | 11 | 0 | 11 | 0 | 0 | 0 |
| BMAO | 1303 | 1303 | 0 | 1303 | 0 | 0 | 0 |
| B.P.M.O | 2664 | 2661 | 0 | 2661 | 0 | 3 | 3 |
| B.P.M | 65 | 65 | 0 | 65 | 0 | 0 | 0 |
| 4S.O | 2010 | 918 | 410 | 1328 | 556 | 126 | 682 |
| 4S | 730 | 443 | 141 | 584 | 111 | 35 | 146 |
| MW.O | 75 | 24 | 9 | 33 | 17 | 25 | 42 |
| MW | 73 | 58 | 7 | 65 | 3 | 5 | 8 |
| MA.O | 164 | 74 | 34 | 108 | 47 | 9 | 56 |
| MA | 408 | 230 | 88 | 318 | 69 | 21 | 90 |
| OB.O | 523 | 81 | 44 | 125 | 140 | 258 | 398 |
| OB | 485 | 285 | 90 | 375 | 79 | 31 | 110 |


Disjoint completion cells (always add up to the set size):

| cell | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| P1 B.O  Bukhari only | 466 | 463 | 0 | 463 | 0 | 3 | 3 |
| P2 M.O  Muslim only | 895 | 895 | 0 | 895 | 0 | 0 | 0 |
| P3 BMAO  Bukhari+Muslim only | 1303 | 1303 | 0 | 1303 | 0 | 0 | 0 |
| P4 4S.O  four Sunan only | 2010 | 918 | 410 | 1328 | 556 | 126 | 682 |
| P5 MA.O  Ahmad only | 164 | 74 | 34 | 108 | 47 | 9 | 56 |
| P6 MW.O  Muwatta only | 75 | 24 | 9 | 33 | 17 | 25 | 42 |
| P7 OB.O  other books only | 523 | 81 | 44 | 125 | 140 | 258 | 398 |
| P8 BMA  Bukhari+Muslim plus other group(s) | 11 | 11 | 0 | 11 | 0 | 0 | 0 |
| P9 exactly one of Bukhari/Muslim plus other group(s) | 54 | 54 | 0 | 54 | 0 | 0 | 0 |
| P10 no Bukhari/Muslim, two or more other groups | 758 | 431 | 154 | 585 | 128 | 45 | 173 |
| P11 no source recorded | 24 | 9 | 2 | 11 | 7 | 6 | 13 |
| sum | 6283 | 4263 | 653 | 4916 | 895 | 472 | 1367 |


The six standing counts (Bukhari/Muslim, six books, Ahmad, Muwatta), with their AND/OR pairs (in Bukhari AND Muslim / in Bukhari or Muslim):

| count | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| in Bukhari or Muslim | 2729 | 2726 | 0 | 2726 | 0 | 3 | 3 |
| in Bukhari AND Muslim | 1314 | 1314 | 0 | 1314 | 0 | 0 | 0 |
| in Bukhari, not Muslim | 476 | 473 | 0 | 473 | 0 | 3 | 3 |
| in Muslim, not Bukhari | 939 | 939 | 0 | 939 | 0 | 0 | 0 |
| outside Bukhari and Muslim | 3554 | 1537 | 653 | 2190 | 895 | 469 | 1364 |
| in the six books (siha sitta) | 5430 | 4048 | 551 | 4599 | 667 | 164 | 831 |
| outside the six books | 853 | 215 | 102 | 317 | 228 | 308 | 536 |
| in Musnad Ahmad, outside the six books | 223 | 98 | 46 | 144 | 63 | 16 | 79 |
| outside six books and outside Ahmad | 630 | 117 | 56 | 173 | 165 | 292 | 457 |
| in Muwatta only (outside six and Ahmad) | 83 | 27 | 10 | 37 | 18 | 28 | 46 |
| outside six, Ahmad and Muwatta | 547 | 90 | 46 | 136 | 147 | 264 | 411 |


The same 16 categories and completion cells for every region (in Y, in both, other Companion, broad, ...) are in the workbook sheet Cat16_by_set.

## 6. Remaining entries of Riyad and Ma'alim after removing the ones found in Mishkat

| book | entries | hadith entries | removed (same Companion) | removed (broad, + other Companion) | remaining (same Companion) | remaining (broad) | remaining (strict: confirmed only) | remaining hadith entries (same Companion) |
|---|---|---|---|---|---|---|---|---|
| Riyad | 1896 | 1896 | 1597 | 1702 | 299 | 194 | 450 | 299 |
| Ma'alim | 3373 | 3354 | 2273 | 2465 | 1100 | 908 | 1393 | 1090 |


Remaining in Riyad by grade group (same-Companion removal): ALL 299, S 282, H 6, L 288, D 4, O 0, DO 4, U 7, DOU 11.

Remaining in Riyad by grade group (broad removal): ALL 194, S 185, H 4, L 189, D 2, O 0, DO 2, U 3, DOU 5.

Remaining in Ma'alim by grade group (same-Companion removal): ALL 1100, S 882, H 100, L 982, D 5, O 2, DO 7, U 111, DOU 118.

Remaining in Ma'alim by grade group (broad removal): ALL 908, S 724, H 81, L 805, D 4, O 2, DO 6, U 97, DOU 103.

## 7. Integrity checks

461 reconciliation checks run; failed: none.
