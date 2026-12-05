# Ma'alim as base: mapping against Riyad and Mishkat  (v4, all standing rules, WIDE benchmark)

**This is the WIDE-benchmark variant.** The grade classes below are the most favourable verdict of Albani, Arna'ut AND the extra voices (Azami, Muqbil's two books, Suhaib, Mahir, and Ma'alim's own printed grade). A collection that prints no grade per hadith (Suhaib, Mahir, an unlabelled Muqbil entry) counts only as *lenient* (hasan or better), never as strict sahih. The main run (Albani + Arna'ut only) is the reference; this variant shows how much the picture moves when every grader we hold is allowed to speak.

Generated 2026-12-04 01:02 - scope: all numbered entries - 3373 entries. Benchmark = Albani and/or Arna'ut (the most favourable of the two decides). L = sahih family + hasan family (lenient); D' = da'if + other verdicts; U = ungraded; **L + D' + U = whole book**.

**What is in this report (your messages of 30 Nov 2026):** (1) every table has a column ALL (the whole book) next to sahih (S), hasan (H), lenient (L), da'if + other (D'), ungraded (U) and DOU (everything that is not L), and every group has its own list files; (2) the **broadened IN**: a hadith whose wording is found in the other book under *another Companion* is counted separately ('other Companion') and added to the same-Companion IN as BROAD IN, and the two numbers always stand side by side (section 3); (3) how good the INs are: word-match bands (100% / 90-99% / 80-89% / 70-79% / under 70%), same or other Companion, and whether the Bukhari/Muslim source numbers agree (section 4); (4) every AND count has its OR counterpart (section 3b).

## 1. Grades (per scholar and combined; every row adds up to the total)

| voice | S sahih fam. | H hasan fam. | O other | D da'if | U ungraded | L = S+H | D' = D+O | total |
|---|---|---|---|---|---|---|---|---|
| Albani | 2533 | 125 | 1 | 39 | 675 | 2658 | 40 | 3373 |
| Arna'ut | 2757 | 291 | 10 | 98 | 217 | 3048 | 108 | 3373 |
| Combined (either) | 2985 | 240 | 2 | 23 | 123 | 3225 | 25 | 3373 |


Strict sahih (excluding li-ghayrihi) in the combined view: 2767. Evidence rungs - Albani: {'A3': 1735, 'A0': 675, 'A4': 297, 'A1': 603, 'A5': 45, 'A2': 18}; Arna'ut: {'N2': 1622, 'N3': 490, 'N0': 217, 'N1': 1044}. (Albani: A2 his Riyad file, A3 his Mishkat label, A4 his printed grade in Sahih al-Jami' by text match, A5 inclusion in his Silsila Sahiha, A1 Sahihayn-inferred. Arna'ut: N2 his footnote on the matching narration in the Sunan editions (Abu Dawud, Ibn Majah, Nasa'i, Tirmidhi), N3 his footnote on the matching narration in Musnad Ahmad, N1 Sahihayn-inferred. A0/N0 = no evidence.)

Families per scholar:

| family | Albani | Arna'ut | Combined |
|---|---|---|---|
| SAHIH | 1261 | 1494 | 1498 |
| SAHIHAYN_INFERRED | 603 | 1044 | 603 |
| SAHIHAYN | 666 | 0 | 666 |
| UNGRADED | 675 | 217 | 169 |
| HASAN | 112 | 178 | 167 |
| SAHIH_LIGHAYRIHI | 3 | 219 | 130 |
| DAIF | 39 | 98 | 69 |
| HASAN_LIGHAYRIHI | 3 | 79 | 42 |
| JAYYID | 9 | 34 | 21 |
| OTHER | 0 | 9 | 7 |
| SAHIH_MURSAL | 0 | 1 | 1 |
| MIXED | 1 | 0 | 0 |
| HASAN_SAHIH | 1 | 0 | 0 |
| total | 3373 | 3373 | 3373 |


The two scholars, AND and OR (by both = the same class from Albani AND Arna'ut; by either = at least one of them):

| class | Albani | Arna'ut | both (AND) | either (OR) | only Albani | only Arna'ut |
|---|---|---|---|---|---|---|
| sahih (S) | 2533 | 2757 | 2393 | 2897 | 140 | 364 |
| hasan (H) | 125 | 291 | 59 | 357 | 66 | 232 |
| lenient L = S+H | 2658 | 3048 | 2579 | 3127 | 79 | 469 |
| da'if (D) | 39 | 98 | 9 | 128 | 30 | 89 |
| other (O) | 1 | 10 | 0 | 11 | 1 | 10 |
| da'if + other (D') | 40 | 108 | 10 | 138 | 30 | 98 |
| ungraded (U) | 675 | 217 | 169 | 723 | 506 | 48 |
| graded (S, H, O or D) | 2698 | 3156 | 2650 | 3204 | 48 | 506 |


### 1b. The extra voices and the wide benchmark (v4)

Besides Albani and Arna'ut the Drive library holds other graders. Each was matched to the hadith by text (strong or medium matches only). **Explicit grade**: Azami (printed grade per hadith), Muqbil (two books; his sentence 'this hadith is sahih / hasan'), Ma'alim's own printed grade lines. **Inclusion only**: Suhaib (his 'sahih' covers sahih and hasan, and he marks the few weak ones '(da'if)'), Mahir's selection, and Muqbil entries without a grade sentence - inclusion counts as *lenient* (L), never as strict sahih. These voices are NOT part of the Albani/Arna'ut benchmark above; they feed the wide benchmark below (the most favourable verdict of all voices).

| voice | entries matched | kind | S | H | O | D | U | same class as benchmark | lifts a benchmark D/O/U into L | says da'if where benchmark has L |
|---|---|---|---|---|---|---|---|---|---|---|
| Azami | 2271 | explicit grade | 1938 | 333 | 0 | 0 | 0 | 2014 | 27 | 0 |
| Maalim_own | 527 | explicit grade | 413 | 109 | 3 | 2 | 0 | 390 | 43 | 0 |
| Mahir_Muntakhab | 25 | inclusion | 0 | 25 | 0 | 0 | 0 | 25 | 0 | 0 |
| Muqbil_JamiSahih | 268 | explicit grade | 154 | 114 | 0 | 0 | 0 | 166 | 4 | 0 |
| Muqbil_SahihMusnad | 246 | explicit grade | 140 | 106 | 0 | 0 | 0 | 154 | 2 | 0 |
| Suhaib | 1497 | inclusion | 0 | 1494 | 0 | 3 | 0 | 1432 | 63 | 1 |


(For an inclusion voice the class H means 'included = lenient', and 'same class as benchmark' means the benchmark also has the hadith in L. 'Lifts' counts entries the benchmark leaves in D, O or U that this voice puts in S/H.)

| benchmark | S | H | O | D | U | L = S+H | D' = D+O | total |
|---|---|---|---|---|---|---|---|---|
| Combined Albani/Arna'ut | 2985 | 240 | 2 | 23 | 123 | 3225 | 25 | 3373 |
| WIDE (all voices, most favourable) | 2985 | 240 | 2 | 23 | 123 | 3225 | 25 | 3373 |


Movement from the benchmark to the wide benchmark: D->H 27, D->S 21, H->S 45, O->H 2, O->S 4, U->D 2, U->H 26, U->S 18. Entries with at least one extra voice (not counting Ma'alim's own): 2666; entries with no voice of any kind: 577; entries the benchmark leaves ungraded but a voice speaks for: 46.

Albani's own sources disagree (e.g. his Mishkat label vs his Sahih al-Jami' grade) on 55 hadith of this book; class sets: H/S 47, D/S 4, D/H 1, O/S 1, D/H/S 2. The benchmark takes the first source of the ladder (A2 > A3 > A4 > A5 > A1); every conflict is listed in `lists/albani_source_conflicts.txt`.

## 2. Albani vs Arna'ut on the same hadith (pair types)

| Albani \ Arna'ut | S | H | O | D | U | total |
|---|---|---|---|---|---|---|
| S | 2393 | 90 | 1 | 20 | 29 | 2533 |
| H | 37 | 59 | 1 | 17 | 11 | 125 |
| O | 1 | 0 | 0 | 0 | 0 | 1 |
| D | 10 | 11 | 1 | 9 | 8 | 39 |
| U | 316 | 131 | 7 | 52 | 169 | 675 |


Graded by both: 2650; only Albani: 48; only Arna'ut: 506; neither: 169 (sum 3373).

| disagreement type | count |
|---|---|
| sahih by Albani / da'if by Arna'ut (S/D) | 20 |
| sahih by Arna'ut / da'if by Albani (D/S) | 10 |
| hasan by Albani / da'if by Arna'ut (H/D) | 17 |
| hasan by Arna'ut / da'if by Albani (D/H) | 11 |
| sahih by Albani / hasan by Arna'ut (S/H) | 90 |
| sahih by Arna'ut / hasan by Albani (H/S) | 37 |
| any pair involving 'other verdict' (O) with both graded | 4 |
| agree (same class, both graded) | 2461 |
| disagree (different class, both graded) | 189 |


Arna'ut's own Sunan-isnad grade lower than the Sahihayn inference: 25 hadith. Each hadith's pair is printed in every list file and in the Master/Disagreements sheets of the workbook.

## 3. Presence in Riyad and Mishkat by grade group

Every hadith of Ma'alim gets one of four states against each target: **IN** = the same hadith is there (same Companion; confirmed or probable); **other Companion** = the wording matches but the Companion differs (a text-family match; not counted as IN in the strict view); **weaker** = only a weaker resemblance (unresolved); **left out** = nothing comparable. **BROAD IN = IN + other Companion.**

### 3a. The four states against each target (each block adds up to the group size)

**Against Riyad**

| state | ALL | S | H | L | D | O | DO | U | DOU |
|---|---|---|---|---|---|---|---|---|---|
| group size | 3373 | 2985 | 240 | 3225 | 23 | 2 | 25 | 123 | 148 |
| IN (same Companion) | 1068 | 1034 | 31 | 1065 | 2 | 0 | 2 | 1 | 3 |
| text matches, other Companion | 97 | 86 | 5 | 91 | 1 | 0 | 1 | 5 | 6 |
| weaker resemblance only | 130 | 121 | 7 | 128 | 1 | 0 | 1 | 1 | 2 |
| left out (nothing comparable) | 2078 | 1744 | 197 | 1941 | 19 | 2 | 21 | 116 | 137 |
| BROAD IN in Riyad (IN + other Companion) | 1165 | 1120 | 36 | 1156 | 3 | 0 | 3 | 6 | 9 |


**Against Mishkat**

| state | ALL | S | H | L | D | O | DO | U | DOU |
|---|---|---|---|---|---|---|---|---|---|
| group size | 3373 | 2985 | 240 | 3225 | 23 | 2 | 25 | 123 | 148 |
| IN (same Companion) | 2273 | 2103 | 140 | 2243 | 18 | 0 | 18 | 12 | 30 |
| text matches, other Companion | 182 | 150 | 18 | 168 | 1 | 0 | 1 | 13 | 14 |
| weaker resemblance only | 182 | 158 | 14 | 172 | 2 | 0 | 2 | 8 | 10 |
| left out (nothing comparable) | 736 | 574 | 68 | 642 | 2 | 2 | 4 | 90 | 94 |
| BROAD IN in Mishkat (IN + other Companion) | 2455 | 2253 | 158 | 2411 | 19 | 0 | 19 | 25 | 44 |


### 3b. Every AND with its OR (strict = same-Companion IN; broad = with other-Companion text matches)

| pair | kind | ALL (3373) | S (2985) | H (240) | L (3225) | D (23) | O (2) | DO (25) | U (123) | DOU (148) |
|---|---|---|---|---|---|---|---|---|---|---|
| included, same Companion (IN) | AND (both) | 950 | 918 | 30 | 948 | 2 | 0 | 2 | 0 | 2 |
|  | OR (either / at least one) | 2391 | 2219 | 141 | 2360 | 18 | 0 | 18 | 13 | 31 |
| included, broadened (same Companion or other-Companion text match) | AND (both) | 1068 | 1025 | 35 | 1060 | 3 | 0 | 3 | 5 | 8 |
|  | OR (either / at least one) | 2552 | 2348 | 159 | 2507 | 19 | 0 | 19 | 26 | 45 |
| text matches with another Companion (not IN) | AND (both) | 31 | 26 | 2 | 28 | 0 | 0 | 0 | 3 | 3 |
|  | OR (either / at least one) | 248 | 210 | 21 | 231 | 2 | 0 | 2 | 15 | 17 |
| left out (clear) | AND (both) | 652 | 494 | 65 | 559 | 2 | 2 | 4 | 89 | 93 |
|  | OR (either / at least one) | 2162 | 1824 | 200 | 2024 | 19 | 2 | 21 | 117 | 138 |
| weaker resemblance only, strict (includes other-Companion matches) | AND (both) | 61 | 53 | 4 | 57 | 0 | 0 | 0 | 4 | 4 |
|  | OR (either / at least one) | 530 | 462 | 40 | 502 | 5 | 0 | 5 | 23 | 28 |
| weaker resemblance only, after broadening | AND (both) | 23 | 20 | 2 | 22 | 0 | 0 | 0 | 1 | 1 |
|  | OR (either / at least one) | 289 | 259 | 19 | 278 | 3 | 0 | 3 | 8 | 11 |
| not confirmed (strict): in neither  /  at least one missing | AND (both) | 982 | 766 | 99 | 865 | 5 | 2 | 7 | 110 | 117 |
|  | OR (either / at least one) | 2423 | 2067 | 210 | 2277 | 21 | 2 | 23 | 123 | 146 |
| not confirmed (broadened): in neither  /  at least one missing | AND (both) | 821 | 637 | 81 | 718 | 4 | 2 | 6 | 97 | 103 |
|  | OR (either / at least one) | 2305 | 1960 | 205 | 2165 | 20 | 2 | 22 | 118 | 140 |


In the 'not confirmed' pairs the AND line is 'in neither' and the OR line is 'missing from at least one of the two' (= group size - in both).

### 3c. All regions (strict and broad), one by one

| region | ALL (3373) | S (2985) | H (240) | L (3225) | D (23) | O (2) | DO (25) | U (123) | DOU (148) |
|---|---|---|---|---|---|---|---|---|---|
| included in Riyad | 1068 | 1034 | 31 | 1065 | 2 | 0 | 2 | 1 | 3 |
| left out of Riyad (clear) | 2078 | 1744 | 197 | 1941 | 19 | 2 | 21 | 116 | 137 |
| unresolved vs Riyad | 227 | 207 | 12 | 219 | 2 | 0 | 2 | 6 | 8 |
| text matches in Riyad but with another Companion | 97 | 86 | 5 | 91 | 1 | 0 | 1 | 5 | 6 |
| BROAD IN: in Riyad (same Companion) or text match with another Companion | 1165 | 1120 | 36 | 1156 | 3 | 0 | 3 | 6 | 9 |
| included in Mishkat | 2273 | 2103 | 140 | 2243 | 18 | 0 | 18 | 12 | 30 |
| left out of Mishkat (clear) | 736 | 574 | 68 | 642 | 2 | 2 | 4 | 90 | 94 |
| unresolved vs Mishkat | 364 | 308 | 32 | 340 | 3 | 0 | 3 | 21 | 24 |
| text matches in Mishkat but with another Companion | 182 | 150 | 18 | 168 | 1 | 0 | 1 | 13 | 14 |
| BROAD IN: in Mishkat (same Companion) or text match with another Companion | 2455 | 2253 | 158 | 2411 | 19 | 0 | 19 | 25 | 44 |
| AND: included in both Riyad and Mishkat | 950 | 918 | 30 | 948 | 2 | 0 | 2 | 0 | 2 |
| OR: included in Riyad or Mishkat (or both) | 2391 | 2219 | 141 | 2360 | 18 | 0 | 18 | 13 | 31 |
| BROAD AND: broad-IN in both Riyad and Mishkat | 1068 | 1025 | 35 | 1060 | 3 | 0 | 3 | 5 | 8 |
| BROAD OR: broad-IN in Riyad or Mishkat (or both) | 2552 | 2348 | 159 | 2507 | 19 | 0 | 19 | 26 | 45 |
| in Riyad, not confirmed in Mishkat | 118 | 116 | 1 | 117 | 0 | 0 | 0 | 1 | 1 |
| in Mishkat, not confirmed in Riyad | 1323 | 1185 | 110 | 1295 | 16 | 0 | 16 | 12 | 28 |
| broad-IN in Riyad, not in Mishkat even broadly | 97 | 95 | 1 | 96 | 0 | 0 | 0 | 1 | 1 |
| broad-IN in Mishkat, not in Riyad even broadly | 1387 | 1228 | 123 | 1351 | 16 | 0 | 16 | 20 | 36 |
| AND of left-out: clearly left out of both | 652 | 494 | 65 | 559 | 2 | 2 | 4 | 89 | 93 |
| OR of left-out: clearly left out of Riyad or of Mishkat | 2162 | 1824 | 200 | 2024 | 19 | 2 | 21 | 117 | 138 |
| AND: not confirmed in Riyad and not confirmed in Mishkat (confirmed in neither) | 982 | 766 | 99 | 865 | 5 | 2 | 7 | 110 | 117 |
| OR: not confirmed in Riyad or not confirmed in Mishkat (at least one missing) | 2423 | 2067 | 210 | 2277 | 21 | 2 | 23 | 123 | 146 |
| BROAD AND: in neither Riyad nor Mishkat even broadly | 821 | 637 | 81 | 718 | 4 | 2 | 6 | 97 | 103 |
| BROAD OR: not broad-IN in Riyad or not broad-IN in Mishkat | 2305 | 1960 | 205 | 2165 | 20 | 2 | 22 | 118 | 140 |
| AND: unresolved against both Riyad and Mishkat | 61 | 53 | 4 | 57 | 0 | 0 | 0 | 4 | 4 |
| OR: unresolved against Riyad or Mishkat (or both) | 530 | 462 | 40 | 502 | 5 | 0 | 5 | 23 | 28 |
| BROAD AND: weaker resemblance only in both | 23 | 20 | 2 | 22 | 0 | 0 | 0 | 1 | 1 |
| BROAD OR: weaker resemblance only in Riyad or Mishkat | 289 | 259 | 19 | 278 | 3 | 0 | 3 | 8 | 11 |
| AND: other-Companion text match in both Riyad and Mishkat | 31 | 26 | 2 | 28 | 0 | 0 | 0 | 3 | 3 |
| OR: other-Companion text match in Riyad or Mishkat | 248 | 210 | 21 | 231 | 2 | 0 | 2 | 15 | 17 |


The identities |Y or Z| = |Y| + |Z| - |both|, in_both + Y_only + Z_only + neither = group size, in + other Companion + weaker + left out = group size (and their broad versions) hold for every group (see Checks).

| the combined counts you described | count |
|---|---|
| L in Riyad + L in Mishkat (OR) | 2360 |
| L in Riyad AND in Mishkat | 948 |
| DOU in Riyad + DOU in Mishkat (OR) | 31 |
| DOU in Riyad AND in Mishkat | 2 |
| L left out of Riyad + L left out of Mishkat (OR) | 2024 |
| L left out of both (AND) | 559 |
| DOU left out of Riyad or Mishkat (OR) | 138 |
| DOU left out of both (AND) | 93 |
| L in Riyad + L in Mishkat (OR), broadened | 2507 |
| L in Riyad AND in Mishkat, broadened | 1060 |
| DOU in Riyad + DOU in Mishkat (OR), broadened | 45 |
| DOU in Riyad AND in Mishkat, broadened | 8 |
| L in neither, even broadly (AND) | 718 |
| L missing from at least one, even broadly (OR) | 2165 |
| whole book in either (OR), same Companion / broadened | 2391 / 2552 |
| whole book in both (AND), same Companion / broadened | 950 / 1068 |


3x3 grid (strict IN / OUT / UNRES), rows = Riyad, columns = Mishkat, for the whole book and for the lenient group L:

ALL: whole book

| Riyad \ Mishkat | IN | OUT | UNRES |
|---|---|---|---|
| IN | 950 | 61 | 57 |
| OUT | 1180 | 652 | 246 |
| UNRES | 143 | 23 | 61 |


L: lenient = sahih + hasan (L)

| Riyad \ Mishkat | IN | OUT | UNRES |
|---|---|---|---|
| IN | 948 | 61 | 56 |
| OUT | 1155 | 559 | 227 |
| UNRES | 140 | 22 | 57 |


4x4 grid (IN same Companion / other Companion / weaker / left out) for the whole book and for L:

ALL: whole book

| Riyad \ Mishkat | IN | other Companion | weaker | left out |
|---|---|---|---|---|
| IN (same Companion) | 950 | 30 | 27 | 61 |
| text matches, other Companion | 57 | 31 | 3 | 6 |
| weaker resemblance only | 86 | 4 | 23 | 17 |
| left out (nothing comparable) | 1180 | 117 | 129 | 652 |


L: lenient = sahih + hasan (L)

| Riyad \ Mishkat | IN | other Companion | weaker | left out |
|---|---|---|---|---|
| IN (same Companion) | 948 | 29 | 27 | 61 |
| text matches, other Companion | 55 | 28 | 3 | 5 |
| weaker resemblance only | 85 | 4 | 22 | 17 |
| left out (nothing comparable) | 1155 | 107 | 120 | 559 |


## 4. How good are the matches: wording, Companion, source numbers

'Words matching' = the share of ALL words of the two narrations (first 260 words each) that line up in order: 100% = identical wording. 'Shorter text found' = the share of the shorter narration found in order inside the longer one (100% = a pure excerpt; this catches abridged or extended narrations). 'Relation': identical (100% both ways); excerpt (shorter 95%+ inside the longer, not identical); close (70%+ of all words line up); looser (matched mainly on rare words or on part of the text). The status itself was decided on rare-word-weighted overlap, so a few IN pairs show a modest percentage. Source numbers = the Bukhari/Muslim (and other) hadith numbers printed by Riyad (al-Fahl's takhrij) and by Ma'alim; Mishkat prints none, so the numbering comparison exists only for the pair Riyad / Ma'alim.

### IN in Riyad (same Companion)

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 1068 | 1034 | 31 | 1065 | 2 | 1 | 3 |
|   of which confirmed | 1026 | 997 | 27 | 1024 | 1 | 1 | 2 |
|   of which probable | 42 | 37 | 4 | 41 | 1 | 0 | 1 |
| words matching 100% (identical wording) | 16 (1%) | 15 (1%) | 1 (3%) | 16 (2%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 90-99% | 249 (23%) | 236 (23%) | 11 (35%) | 247 (23%) | 1 (50%) | 1 (100%) | 2 (67%) |
| words matching 80-89% | 232 (22%) | 227 (22%) | 5 (16%) | 232 (22%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 70-79% | 141 (13%) | 139 (13%) | 2 (6%) | 141 (13%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching under 70% | 430 (40%) | 417 (40%) | 12 (39%) | 429 (40%) | 1 (50%) | 0 (0%) | 1 (33%) |
| shorter text found 100% (shorter text entirely inside) | 43 (4%) | 39 (4%) | 2 (6%) | 41 (4%) | 1 (50%) | 1 (100%) | 2 (67%) |
| shorter text found 90-99% | 400 (37%) | 387 (37%) | 13 (42%) | 400 (38%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found 80-89% | 235 (22%) | 227 (22%) | 8 (26%) | 235 (22%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found 70-79% | 140 (13%) | 137 (13%) | 3 (10%) | 140 (13%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found under 70% | 250 (23%) | 244 (24%) | 5 (16%) | 249 (23%) | 1 (50%) | 0 (0%) | 1 (33%) |
| relation: identical wording (100%) | 16 (1%) | 15 (1%) | 1 (3%) | 16 (2%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: one text is an excerpt of the other (the shorter is 95%+ inside the longer) | 200 (19%) | 193 (19%) | 5 (16%) | 198 (19%) | 1 (50%) | 1 (100%) | 2 (67%) |
| relation: close wording (70%+ of all words line up in order) | 440 (41%) | 426 (41%) | 14 (45%) | 440 (41%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: looser (matched mainly on rare words or on part of the text) | 412 (39%) | 400 (39%) | 11 (35%) | 411 (39%) | 1 (50%) | 0 (0%) | 1 (33%) |
| Companion: same Companion | 1062 (99%) | 1028 (99%) | 31 (100%) | 1059 (99%) | 2 (100%) | 1 (100%) | 3 (100%) |
| Companion: Companion not readable on one side | 6 (1%) | 6 (1%) | 0 (0%) | 6 (1%) | 0 (0%) | 0 (0%) | 0 (0%) |
| source numbers agree | 965 (90%) | 936 (91%) | 26 (84%) | 962 (90%) | 2 (100%) | 1 (100%) | 3 (100%) |
| source numbers differ | 50 (5%) | 50 (5%) | 0 (0%) | 50 (5%) | 0 (0%) | 0 (0%) | 0 (0%) |
| no comparable numbers | 53 (5%) | 48 (5%) | 5 (16%) | 53 (5%) | 0 (0%) | 0 (0%) | 0 (0%) |
| average words matching | 70% | 70% | 76% | 70% | 62% | 97% | 73% |


### Text matches in Riyad but with another Companion

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 97 | 86 | 5 | 91 | 1 | 5 | 6 |
| words matching 100% (identical wording) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 90-99% | 1 (1%) | 1 (1%) | 0 (0%) | 1 (1%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 80-89% | 3 (3%) | 3 (3%) | 0 (0%) | 3 (3%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 70-79% | 1 (1%) | 1 (1%) | 0 (0%) | 1 (1%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching under 70% | 92 (95%) | 81 (94%) | 5 (100%) | 86 (95%) | 1 (100%) | 5 (100%) | 6 (100%) |
| shorter text found 100% (shorter text entirely inside) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found 90-99% | 2 (2%) | 2 (2%) | 0 (0%) | 2 (2%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found 80-89% | 4 (4%) | 4 (5%) | 0 (0%) | 4 (4%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found 70-79% | 11 (11%) | 11 (13%) | 0 (0%) | 11 (12%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found under 70% | 80 (82%) | 69 (80%) | 5 (100%) | 74 (81%) | 1 (100%) | 5 (100%) | 6 (100%) |
| relation: identical wording (100%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: one text is an excerpt of the other (the shorter is 95%+ inside the longer) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: close wording (70%+ of all words line up in order) | 5 (5%) | 5 (6%) | 0 (0%) | 5 (5%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: looser (matched mainly on rare words or on part of the text) | 92 (95%) | 81 (94%) | 5 (100%) | 86 (95%) | 1 (100%) | 5 (100%) | 6 (100%) |
| Companion: other Companion | 95 (98%) | 85 (99%) | 4 (80%) | 89 (98%) | 1 (100%) | 5 (100%) | 6 (100%) |
| Companion: names differ, but one entry names its Companion only through his son/grandson ('from his father/grandfather'): possibly the same Companion | 2 (2%) | 1 (1%) | 1 (20%) | 2 (2%) | 0 (0%) | 0 (0%) | 0 (0%) |
| source numbers agree | 11 (11%) | 11 (13%) | 0 (0%) | 11 (12%) | 0 (0%) | 0 (0%) | 0 (0%) |
| source numbers differ | 41 (42%) | 41 (48%) | 0 (0%) | 41 (45%) | 0 (0%) | 0 (0%) | 0 (0%) |
| no comparable numbers | 45 (46%) | 34 (40%) | 5 (100%) | 39 (43%) | 1 (100%) | 5 (100%) | 6 (100%) |
| average words matching | 42% | 42% | 35% | 42% | 45% | 37% | 38% |


### Weaker resemblance only in Riyad (for comparison)

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 130 | 121 | 7 | 128 | 1 | 1 | 2 |
| words matching 100% (identical wording) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 90-99% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 80-89% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 70-79% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching under 70% | 130 (100%) | 121 (100%) | 7 (100%) | 128 (100%) | 1 (100%) | 1 (100%) | 2 (100%) |


**Source numbering against wording, same-Companion IN (Ma'alim / Riyad)**: rows = numbers agree / differ / not comparable; columns = words-matching band.

ALL: whole book

| source numbers | 100% (identical wording) | 90-99% | 80-89% | 70-79% | under 70% | total |
|---|---|---|---|---|---|---|
| source numbers agree | 16 | 242 | 224 | 132 | 351 | 965 |
| source numbers differ | 0 | 4 | 1 | 5 | 40 | 50 |
| no comparable numbers | 0 | 3 | 7 | 4 | 39 | 53 |


L: lenient = sahih + hasan (L)

| source numbers | 100% (identical wording) | 90-99% | 80-89% | 70-79% | under 70% | total |
|---|---|---|---|---|---|---|
| source numbers agree | 16 | 240 | 224 | 132 | 350 | 962 |
| source numbers differ | 0 | 4 | 1 | 5 | 40 | 50 |
| no comparable numbers | 0 | 3 | 7 | 4 | 39 | 53 |


'Source numbers differ' with matching text usually means the two books cite different narrations (or editions' numbering) of the same hadith; every such pair is in `in_quality_riyad.csv` with both numbers.

### IN in Mishkat (same Companion)

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 2273 | 2103 | 140 | 2243 | 18 | 12 | 30 |
|   of which confirmed | 1980 | 1837 | 120 | 1957 | 17 | 6 | 23 |
|   of which probable | 293 | 266 | 20 | 286 | 1 | 6 | 7 |
| words matching 100% (identical wording) | 33 (1%) | 30 (1%) | 3 (2%) | 33 (1%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 90-99% | 504 (22%) | 474 (23%) | 26 (19%) | 500 (22%) | 4 (22%) | 0 (0%) | 4 (13%) |
| words matching 80-89% | 557 (25%) | 510 (24%) | 39 (28%) | 549 (24%) | 7 (39%) | 1 (8%) | 8 (27%) |
| words matching 70-79% | 307 (14%) | 284 (14%) | 20 (14%) | 304 (14%) | 1 (6%) | 2 (17%) | 3 (10%) |
| words matching under 70% | 872 (38%) | 805 (38%) | 52 (37%) | 857 (38%) | 6 (33%) | 9 (75%) | 15 (50%) |
| shorter text found 100% (shorter text entirely inside) | 67 (3%) | 63 (3%) | 4 (3%) | 67 (3%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found 90-99% | 823 (36%) | 773 (37%) | 45 (32%) | 818 (36%) | 5 (28%) | 0 (0%) | 5 (17%) |
| shorter text found 80-89% | 550 (24%) | 504 (24%) | 36 (26%) | 540 (24%) | 8 (44%) | 2 (17%) | 10 (33%) |
| shorter text found 70-79% | 306 (13%) | 279 (13%) | 23 (16%) | 302 (13%) | 3 (17%) | 1 (8%) | 4 (13%) |
| shorter text found under 70% | 527 (23%) | 484 (23%) | 32 (23%) | 516 (23%) | 2 (11%) | 9 (75%) | 11 (37%) |
| relation: identical wording (100%) | 33 (1%) | 30 (1%) | 3 (2%) | 33 (1%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: one text is an excerpt of the other (the shorter is 95%+ inside the longer) | 343 (15%) | 329 (16%) | 12 (9%) | 341 (15%) | 2 (11%) | 0 (0%) | 2 (7%) |
| relation: close wording (70%+ of all words line up in order) | 1047 (46%) | 961 (46%) | 73 (52%) | 1034 (46%) | 10 (56%) | 3 (25%) | 13 (43%) |
| relation: looser (matched mainly on rare words or on part of the text) | 850 (37%) | 783 (37%) | 52 (37%) | 835 (37%) | 6 (33%) | 9 (75%) | 15 (50%) |
| Companion: same Companion | 2191 (96%) | 2031 (97%) | 133 (95%) | 2164 (96%) | 18 (100%) | 9 (75%) | 27 (90%) |
| Companion: Companion not readable on one side | 82 (4%) | 72 (3%) | 7 (5%) | 79 (4%) | 0 (0%) | 3 (25%) | 3 (10%) |
| average words matching | 71% | 71% | 71% | 71% | 79% | 46% | 66% |


### Text matches in Mishkat but with another Companion

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 182 | 150 | 18 | 168 | 1 | 13 | 14 |
| words matching 100% (identical wording) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 90-99% | 1 (1%) | 1 (1%) | 0 (0%) | 1 (1%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 80-89% | 10 (5%) | 8 (5%) | 2 (11%) | 10 (6%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 70-79% | 19 (10%) | 16 (11%) | 1 (6%) | 17 (10%) | 0 (0%) | 2 (15%) | 2 (14%) |
| words matching under 70% | 152 (84%) | 125 (83%) | 15 (83%) | 140 (83%) | 1 (100%) | 11 (85%) | 12 (86%) |
| shorter text found 100% (shorter text entirely inside) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found 90-99% | 9 (5%) | 7 (5%) | 2 (11%) | 9 (5%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found 80-89% | 15 (8%) | 12 (8%) | 1 (6%) | 13 (8%) | 0 (0%) | 2 (15%) | 2 (14%) |
| shorter text found 70-79% | 29 (16%) | 26 (17%) | 1 (6%) | 27 (16%) | 1 (100%) | 1 (8%) | 2 (14%) |
| shorter text found under 70% | 129 (71%) | 105 (70%) | 14 (78%) | 119 (71%) | 0 (0%) | 10 (77%) | 10 (71%) |
| relation: identical wording (100%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: one text is an excerpt of the other (the shorter is 95%+ inside the longer) | 1 (1%) | 1 (1%) | 0 (0%) | 1 (1%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: close wording (70%+ of all words line up in order) | 29 (16%) | 24 (16%) | 3 (17%) | 27 (16%) | 0 (0%) | 2 (15%) | 2 (14%) |
| relation: looser (matched mainly on rare words or on part of the text) | 152 (84%) | 125 (83%) | 15 (83%) | 140 (83%) | 1 (100%) | 11 (85%) | 12 (86%) |
| Companion: other Companion | 171 (94%) | 142 (95%) | 16 (89%) | 158 (94%) | 0 (0%) | 13 (100%) | 13 (93%) |
| Companion: names differ, but one entry names its Companion only through his son/grandson ('from his father/grandfather'): possibly the same Companion | 11 (6%) | 8 (5%) | 2 (11%) | 10 (6%) | 1 (100%) | 0 (0%) | 1 (7%) |
| average words matching | 48% | 48% | 50% | 49% | 67% | 39% | 41% |


### Weaker resemblance only in Mishkat (for comparison)

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 182 | 158 | 14 | 172 | 2 | 8 | 10 |
| words matching 100% (identical wording) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 90-99% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 80-89% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 70-79% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching under 70% | 182 (100%) | 158 (100%) | 14 (100%) | 172 (100%) | 2 (100%) | 8 (100%) | 10 (100%) |


Source numbering does not apply to Ma'alim / Mishkat (Mishkat prints no source numbers).

`in_quality_riyad.csv` and `in_quality_mishkat.csv` list every matched pair of this phase with the two texts side by side, the percentages, the Companion relation and the numbers.

## 5. The 16 source categories and the completion check

Definitions (reading to be confirmed): **B.O** = in Bukhari and in none of the other five groups; **B** = in Bukhari and also in at least one other group; **M.O** = in Muslim and in none of the other groups; **M** = in Muslim and also in at least one other group; **BMA** = in Bukhari AND Muslim and also in at least one more group; **BMAO** = in Bukhari AND Muslim and nothing else (muttafaq 'alayh only); **B.P.M.O** = in Bukhari and/or Muslim and nothing else; **B.P.M** = in Bukhari and/or Muslim plus at least one other group; **4S.O** = in the four Sunan (D/T/N/J) and nothing else; **4S** = in the four Sunan and also in another group; **MW.O** = in Muwatta and nothing else; **MW** = in Muwatta and also in another group; **MA.O** = in Musnad Ahmad and nothing else; **MA** = in Musnad Ahmad and also in another group; **OB.O** = in other books only; **OB** = in other books and also in another group.

| category | ALL (3373) | S (2985) | H (240) | L (3225) | DO (25) | U (123) | DOU (148) |
|---|---|---|---|---|---|---|---|
| B.O | 365 | 365 | 0 | 365 | 0 | 0 | 0 |
| B | 1102 | 1102 | 0 | 1102 | 0 | 0 | 0 |
| M.O | 571 | 571 | 0 | 571 | 0 | 0 | 0 |
| M | 1113 | 1113 | 0 | 1113 | 0 | 0 | 0 |
| BMA | 5 | 5 | 0 | 5 | 0 | 0 | 0 |
| BMAO | 1090 | 1090 | 0 | 1090 | 0 | 0 | 0 |
| B.P.M.O | 2026 | 2026 | 0 | 2026 | 0 | 0 | 0 |
| B.P.M | 30 | 30 | 0 | 30 | 0 | 0 | 0 |
| 4S.O | 728 | 562 | 142 | 704 | 18 | 6 | 24 |
| 4S | 292 | 245 | 43 | 288 | 3 | 1 | 4 |
| MW.O | 7 | 0 | 2 | 2 | 0 | 5 | 5 |
| MW | 21 | 18 | 1 | 19 | 1 | 1 | 2 |
| MA.O | 117 | 94 | 20 | 114 | 1 | 2 | 3 |
| MA | 129 | 101 | 23 | 124 | 2 | 3 | 5 |
| OB.O | 164 | 33 | 28 | 61 | 3 | 100 | 103 |
| OB | 220 | 179 | 36 | 215 | 0 | 5 | 5 |


Disjoint completion cells (always add up to the set size):

| cell | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| P1 B.O  Bukhari only | 365 | 365 | 0 | 365 | 0 | 0 | 0 |
| P2 M.O  Muslim only | 571 | 571 | 0 | 571 | 0 | 0 | 0 |
| P3 BMAO  Bukhari+Muslim only | 1090 | 1090 | 0 | 1090 | 0 | 0 | 0 |
| P4 4S.O  four Sunan only | 728 | 562 | 142 | 704 | 18 | 6 | 24 |
| P5 MA.O  Ahmad only | 117 | 94 | 20 | 114 | 1 | 2 | 3 |
| P6 MW.O  Muwatta only | 7 | 0 | 2 | 2 | 0 | 5 | 5 |
| P7 OB.O  other books only | 164 | 33 | 28 | 61 | 3 | 100 | 103 |
| P8 BMA  Bukhari+Muslim plus other group(s) | 5 | 5 | 0 | 5 | 0 | 0 | 0 |
| P9 exactly one of Bukhari/Muslim plus other group(s) | 25 | 25 | 0 | 25 | 0 | 0 | 0 |
| P10 no Bukhari/Muslim, two or more other groups | 296 | 240 | 48 | 288 | 3 | 5 | 8 |
| P11 no source recorded | 5 | 0 | 0 | 0 | 0 | 5 | 5 |
| sum | 3373 | 2985 | 240 | 3225 | 25 | 123 | 148 |


The six standing counts (Bukhari/Muslim, six books, Ahmad, Muwatta), with their AND/OR pairs (in Bukhari AND Muslim / in Bukhari or Muslim):

| count | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| in Bukhari or Muslim | 2056 | 2056 | 0 | 2056 | 0 | 0 | 0 |
| in Bukhari AND Muslim | 1095 | 1095 | 0 | 1095 | 0 | 0 | 0 |
| in Bukhari, not Muslim | 372 | 372 | 0 | 372 | 0 | 0 | 0 |
| in Muslim, not Bukhari | 589 | 589 | 0 | 589 | 0 | 0 | 0 |
| outside Bukhari and Muslim | 1317 | 929 | 240 | 1169 | 25 | 123 | 148 |
| in the six books (siha sitta) | 3060 | 2847 | 185 | 3032 | 21 | 7 | 28 |
| outside the six books | 313 | 138 | 55 | 193 | 4 | 116 | 120 |
| in Musnad Ahmad, outside the six books | 135 | 104 | 25 | 129 | 1 | 5 | 6 |
| outside six books and outside Ahmad | 178 | 34 | 30 | 64 | 3 | 111 | 114 |
| in Muwatta only (outside six and Ahmad) | 9 | 1 | 2 | 3 | 0 | 6 | 6 |
| outside six, Ahmad and Muwatta | 169 | 33 | 28 | 61 | 3 | 105 | 108 |


The same 16 categories and completion cells for every region (in Y, in both, other Companion, broad, ...) are in the workbook sheet Cat16_by_set.

## 6. Remaining entries of Riyad and Mishkat after removing the ones found in Ma'alim

| book | entries | hadith entries | removed (same Companion) | removed (broad, + other Companion) | remaining (same Companion) | remaining (broad) | remaining (strict: confirmed only) | remaining hadith entries (same Companion) |
|---|---|---|---|---|---|---|---|---|
| Riyad | 1896 | 1896 | 1263 | 1358 | 633 | 538 | 670 | 633 |
| Mishkat | 6283 | 6013 | 2452 | 2767 | 3831 | 3516 | 4176 | 3614 |


Remaining in Riyad by grade group (same-Companion removal): ALL 633, S 525, H 55, L 580, D 45, O 1, DO 46, U 7, DOU 53.

Remaining in Riyad by grade group (broad removal): ALL 538, S 436, H 49, L 485, D 45, O 1, DO 46, U 7, DOU 53.

Remaining in Mishkat by grade group (same-Companion removal): ALL 3831, S 2087, H 490, L 2577, D 812, O 13, DO 825, U 429, DOU 1254.

Remaining in Mishkat by grade group (broad removal): ALL 3516, S 1856, H 463, L 2319, D 777, O 12, DO 789, U 408, DOU 1197.

## 7. Integrity checks

462 reconciliation checks run; failed: none.
