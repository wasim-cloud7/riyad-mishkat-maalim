# Riyad as base: mapping against Mishkat and Ma'alim  (v4, all standing rules, WIDE benchmark)

**This is the WIDE-benchmark variant.** The grade classes below are the most favourable verdict of Albani, Arna'ut AND the extra voices (Azami, Muqbil's two books, Suhaib, Mahir, and Ma'alim's own printed grade). A collection that prints no grade per hadith (Suhaib, Mahir, an unlabelled Muqbil entry) counts only as *lenient* (hasan or better), never as strict sahih. The main run (Albani + Arna'ut only) is the reference; this variant shows how much the picture moves when every grader we hold is allowed to speak.

Generated 2026-12-04 01:02 - scope: all numbered entries - 1896 entries. Benchmark = Albani and/or Arna'ut (the most favourable of the two decides). L = sahih family + hasan family (lenient); D' = da'if + other verdicts; U = ungraded; **L + D' + U = whole book**.

**What is in this report (your messages of 30 Nov 2026):** (1) every table has a column ALL (the whole book) next to sahih (S), hasan (H), lenient (L), da'if + other (D'), ungraded (U) and DOU (everything that is not L), and every group has its own list files; (2) the **broadened IN**: a hadith whose wording is found in the other book under *another Companion* is counted separately ('other Companion') and added to the same-Companion IN as BROAD IN, and the two numbers always stand side by side (section 3); (3) how good the INs are: word-match bands (100% / 90-99% / 80-89% / 70-79% / under 70%), same or other Companion, and whether the Bukhari/Muslim source numbers agree (section 4); (4) every AND count has its OR counterpart (section 3b).

## 1. Grades (per scholar and combined; every row adds up to the total)

| voice | S sahih fam. | H hasan fam. | O other | D da'if | U ungraded | L = S+H | D' = D+O | total |
|---|---|---|---|---|---|---|---|---|
| Albani | 1670 | 70 | 5 | 65 | 86 | 1740 | 70 | 1896 |
| Arna'ut | 1693 | 96 | 4 | 57 | 46 | 1789 | 61 | 1896 |
| Combined (either) | 1749 | 87 | 1 | 49 | 10 | 1836 | 50 | 1896 |


Strict sahih (excluding li-ghayrihi) in the combined view: 1724. Evidence rungs - Albani: {'A3': 1276, 'A4': 151, 'A1': 288, 'A0': 86, 'A2': 86, 'A5': 9}; Arna'ut: {'N1': 794, 'N2': 802, 'N3': 254, 'N0': 46}. (Albani: A2 his Riyad file, A3 his Mishkat label, A4 his printed grade in Sahih al-Jami' by text match, A5 inclusion in his Silsila Sahiha, A1 Sahihayn-inferred. Arna'ut: N2 his footnote on the matching narration in the Sunan editions (Abu Dawud, Ibn Majah, Nasa'i, Tirmidhi), N3 his footnote on the matching narration in Musnad Ahmad, N1 Sahihayn-inferred. A0/N0 = no evidence.)

Families per scholar:

| family | Albani | Arna'ut | Combined |
|---|---|---|---|
| SAHIH | 844 | 845 | 899 |
| SAHIHAYN_INFERRED | 288 | 794 | 290 |
| SAHIHAYN | 535 | 0 | 535 |
| HASAN | 58 | 65 | 60 |
| DAIF | 65 | 57 | 57 |
| UNGRADED | 86 | 46 | 15 |
| SAHIH_LIGHAYRIHI | 3 | 54 | 23 |
| HASAN_LIGHAYRIHI | 3 | 25 | 11 |
| JAYYID | 7 | 6 | 2 |
| OTHER | 2 | 4 | 3 |
| HASAN_SAHIH | 2 | 0 | 1 |
| SHADH | 2 | 0 | 0 |
| MIXED | 1 | 0 | 0 |
| total | 1896 | 1896 | 1896 |


The two scholars, AND and OR (by both = the same class from Albani AND Arna'ut; by either = at least one of them):

| class | Albani | Arna'ut | both (AND) | either (OR) | only Albani | only Arna'ut |
|---|---|---|---|---|---|---|
| sahih (S) | 1670 | 1693 | 1616 | 1747 | 54 | 77 |
| hasan (H) | 70 | 96 | 38 | 128 | 32 | 58 |
| lenient L = S+H | 1740 | 1789 | 1708 | 1821 | 32 | 81 |
| da'if (D) | 65 | 57 | 42 | 80 | 23 | 15 |
| other (O) | 5 | 4 | 0 | 9 | 5 | 4 |
| da'if + other (D') | 70 | 61 | 45 | 86 | 25 | 16 |
| ungraded (U) | 86 | 46 | 15 | 117 | 71 | 31 |
| graded (S, H, O or D) | 1810 | 1850 | 1779 | 1881 | 31 | 71 |


### 1b. The extra voices and the wide benchmark (v4)

Besides Albani and Arna'ut the Drive library holds other graders. Each was matched to the hadith by text (strong or medium matches only). **Explicit grade**: Azami (printed grade per hadith), Muqbil (two books; his sentence 'this hadith is sahih / hasan'), Ma'alim's own printed grade lines. **Inclusion only**: Suhaib (his 'sahih' covers sahih and hasan, and he marks the few weak ones '(da'if)'), Mahir's selection, and Muqbil entries without a grade sentence - inclusion counts as *lenient* (L), never as strict sahih. These voices are NOT part of the Albani/Arna'ut benchmark above; they feed the wide benchmark below (the most favourable verdict of all voices).

| voice | entries matched | kind | S | H | O | D | U | same class as benchmark | lifts a benchmark D/O/U into L | says da'if where benchmark has L |
|---|---|---|---|---|---|---|---|---|---|---|
| Azami | 1290 | explicit grade | 1175 | 115 | 0 | 0 | 0 | 1215 | 7 | 0 |
| Mahir_Muntakhab | 59 | inclusion | 0 | 59 | 0 | 0 | 0 | 59 | 0 | 0 |
| Muqbil_JamiSahih | 92 | explicit grade | 43 | 49 | 0 | 0 | 0 | 49 | 1 | 0 |
| Muqbil_SahihMusnad | 80 | explicit grade | 38 | 42 | 0 | 0 | 0 | 44 | 2 | 0 |
| Suhaib | 876 | inclusion | 0 | 875 | 0 | 1 | 0 | 866 | 10 | 0 |


(For an inclusion voice the class H means 'included = lenient', and 'same class as benchmark' means the benchmark also has the hadith in L. 'Lifts' counts entries the benchmark leaves in D, O or U that this voice puts in S/H.)

| benchmark | S | H | O | D | U | L = S+H | D' = D+O | total |
|---|---|---|---|---|---|---|---|---|
| Combined Albani/Arna'ut | 1749 | 87 | 1 | 49 | 10 | 1836 | 50 | 1896 |
| WIDE (all voices, most favourable) | 1749 | 87 | 1 | 49 | 10 | 1836 | 50 | 1896 |


Movement from the benchmark to the wide benchmark: D->H 8, H->S 1, O->H 2, U->H 4, U->S 1. Entries with at least one extra voice (not counting Ma'alim's own): 1463; entries with no voice of any kind: 433; entries the benchmark leaves ungraded but a voice speaks for: 5.

Albani's own sources disagree (e.g. his Mishkat label vs his Sahih al-Jami' grade) on 38 hadith of this book; class sets: H/S 26, D/H 3, D/H/S 4, D/S 1, O/S 2, H/O 2. The benchmark takes the first source of the ladder (A2 > A3 > A4 > A5 > A1); every conflict is listed in `lists/albani_source_conflicts.txt`.

## 2. Albani vs Arna'ut on the same hadith (pair types)

| Albani \ Arna'ut | S | H | O | D | U | total |
|---|---|---|---|---|---|---|
| S | 1616 | 32 | 0 | 3 | 19 | 1670 |
| H | 22 | 38 | 2 | 4 | 4 | 70 |
| O | 2 | 2 | 0 | 1 | 0 | 5 |
| D | 4 | 9 | 2 | 42 | 8 | 65 |
| U | 49 | 15 | 0 | 7 | 15 | 86 |


Graded by both: 1779; only Albani: 31; only Arna'ut: 71; neither: 15 (sum 1896).

| disagreement type | count |
|---|---|
| sahih by Albani / da'if by Arna'ut (S/D) | 3 |
| sahih by Arna'ut / da'if by Albani (D/S) | 4 |
| hasan by Albani / da'if by Arna'ut (H/D) | 4 |
| hasan by Arna'ut / da'if by Albani (D/H) | 9 |
| sahih by Albani / hasan by Arna'ut (S/H) | 32 |
| sahih by Arna'ut / hasan by Albani (H/S) | 22 |
| any pair involving 'other verdict' (O) with both graded | 9 |
| agree (same class, both graded) | 1696 |
| disagree (different class, both graded) | 83 |


Arna'ut's own Sunan-isnad grade lower than the Sahihayn inference: 14 hadith. Each hadith's pair is printed in every list file and in the Master/Disagreements sheets of the workbook.

## 3. Presence in Mishkat and Ma'alim by grade group

Every hadith of Riyad gets one of four states against each target: **IN** = the same hadith is there (same Companion; confirmed or probable); **other Companion** = the wording matches but the Companion differs (a text-family match; not counted as IN in the strict view); **weaker** = only a weaker resemblance (unresolved); **left out** = nothing comparable. **BROAD IN = IN + other Companion.**

### 3a. The four states against each target (each block adds up to the group size)

**Against Mishkat**

| state | ALL | S | H | L | D | O | DO | U | DOU |
|---|---|---|---|---|---|---|---|---|---|
| group size | 1896 | 1749 | 87 | 1836 | 49 | 1 | 50 | 10 | 60 |
| IN (same Companion) | 1597 | 1467 | 81 | 1548 | 45 | 1 | 46 | 3 | 49 |
| text matches, other Companion | 103 | 95 | 2 | 97 | 2 | 0 | 2 | 4 | 6 |
| weaker resemblance only | 63 | 63 | 0 | 63 | 0 | 0 | 0 | 0 | 0 |
| left out (nothing comparable) | 133 | 124 | 4 | 128 | 2 | 0 | 2 | 3 | 5 |
| BROAD IN in Mishkat (IN + other Companion) | 1700 | 1562 | 83 | 1645 | 47 | 1 | 48 | 7 | 55 |


**Against Ma'alim**

| state | ALL | S | H | L | D | O | DO | U | DOU |
|---|---|---|---|---|---|---|---|---|---|
| group size | 1896 | 1749 | 87 | 1836 | 49 | 1 | 50 | 10 | 60 |
| IN (same Companion) | 1263 | 1224 | 32 | 1256 | 4 | 0 | 4 | 3 | 7 |
| text matches, other Companion | 93 | 87 | 6 | 93 | 0 | 0 | 0 | 0 | 0 |
| weaker resemblance only | 59 | 52 | 5 | 57 | 2 | 0 | 2 | 0 | 2 |
| left out (nothing comparable) | 481 | 386 | 44 | 430 | 43 | 1 | 44 | 7 | 51 |
| BROAD IN in Ma'alim (IN + other Companion) | 1356 | 1311 | 38 | 1349 | 4 | 0 | 4 | 3 | 7 |


### 3b. Every AND with its OR (strict = same-Companion IN; broad = with other-Companion text matches)

| pair | kind | ALL (1896) | S (1749) | H (87) | L (1836) | D (49) | O (1) | DO (50) | U (10) | DOU (60) |
|---|---|---|---|---|---|---|---|---|---|---|
| included, same Companion (IN) | AND (both) | 1132 | 1096 | 31 | 1127 | 4 | 0 | 4 | 1 | 5 |
|  | OR (either / at least one) | 1728 | 1595 | 82 | 1677 | 45 | 1 | 46 | 5 | 51 |
| included, broadened (same Companion or other-Companion text match) | AND (both) | 1262 | 1218 | 37 | 1255 | 4 | 0 | 4 | 3 | 7 |
|  | OR (either / at least one) | 1794 | 1655 | 84 | 1739 | 47 | 1 | 48 | 7 | 55 |
| text matches with another Companion (not IN) | AND (both) | 36 | 36 | 0 | 36 | 0 | 0 | 0 | 0 | 0 |
|  | OR (either / at least one) | 160 | 146 | 8 | 154 | 2 | 0 | 2 | 4 | 6 |
| left out (clear) | AND (both) | 74 | 66 | 3 | 69 | 2 | 0 | 2 | 3 | 5 |
|  | OR (either / at least one) | 540 | 444 | 45 | 489 | 43 | 1 | 44 | 7 | 51 |
| weaker resemblance only, strict (includes other-Companion matches) | AND (both) | 51 | 51 | 0 | 51 | 0 | 0 | 0 | 0 | 0 |
|  | OR (either / at least one) | 267 | 246 | 13 | 259 | 4 | 0 | 4 | 4 | 8 |
| weaker resemblance only, after broadening | AND (both) | 10 | 10 | 0 | 10 | 0 | 0 | 0 | 0 | 0 |
|  | OR (either / at least one) | 112 | 105 | 5 | 110 | 2 | 0 | 2 | 0 | 2 |
| not confirmed (strict): in neither  /  at least one missing | AND (both) | 168 | 154 | 5 | 159 | 4 | 0 | 4 | 5 | 9 |
|  | OR (either / at least one) | 764 | 653 | 56 | 709 | 45 | 1 | 46 | 9 | 55 |
| not confirmed (broadened): in neither  /  at least one missing | AND (both) | 102 | 94 | 3 | 97 | 2 | 0 | 2 | 3 | 5 |
|  | OR (either / at least one) | 634 | 531 | 50 | 581 | 45 | 1 | 46 | 7 | 53 |


In the 'not confirmed' pairs the AND line is 'in neither' and the OR line is 'missing from at least one of the two' (= group size - in both).

### 3c. All regions (strict and broad), one by one

| region | ALL (1896) | S (1749) | H (87) | L (1836) | D (49) | O (1) | DO (50) | U (10) | DOU (60) |
|---|---|---|---|---|---|---|---|---|---|
| included in Mishkat | 1597 | 1467 | 81 | 1548 | 45 | 1 | 46 | 3 | 49 |
| left out of Mishkat (clear) | 133 | 124 | 4 | 128 | 2 | 0 | 2 | 3 | 5 |
| unresolved vs Mishkat | 166 | 158 | 2 | 160 | 2 | 0 | 2 | 4 | 6 |
| text matches in Mishkat but with another Companion | 103 | 95 | 2 | 97 | 2 | 0 | 2 | 4 | 6 |
| BROAD IN: in Mishkat (same Companion) or text match with another Companion | 1700 | 1562 | 83 | 1645 | 47 | 1 | 48 | 7 | 55 |
| included in Ma'alim | 1263 | 1224 | 32 | 1256 | 4 | 0 | 4 | 3 | 7 |
| left out of Ma'alim (clear) | 481 | 386 | 44 | 430 | 43 | 1 | 44 | 7 | 51 |
| unresolved vs Ma'alim | 152 | 139 | 11 | 150 | 2 | 0 | 2 | 0 | 2 |
| text matches in Ma'alim but with another Companion | 93 | 87 | 6 | 93 | 0 | 0 | 0 | 0 | 0 |
| BROAD IN: in Ma'alim (same Companion) or text match with another Companion | 1356 | 1311 | 38 | 1349 | 4 | 0 | 4 | 3 | 7 |
| AND: included in both Mishkat and Ma'alim | 1132 | 1096 | 31 | 1127 | 4 | 0 | 4 | 1 | 5 |
| OR: included in Mishkat or Ma'alim (or both) | 1728 | 1595 | 82 | 1677 | 45 | 1 | 46 | 5 | 51 |
| BROAD AND: broad-IN in both Mishkat and Ma'alim | 1262 | 1218 | 37 | 1255 | 4 | 0 | 4 | 3 | 7 |
| BROAD OR: broad-IN in Mishkat or Ma'alim (or both) | 1794 | 1655 | 84 | 1739 | 47 | 1 | 48 | 7 | 55 |
| in Mishkat, not confirmed in Ma'alim | 465 | 371 | 50 | 421 | 41 | 1 | 42 | 2 | 44 |
| in Ma'alim, not confirmed in Mishkat | 131 | 128 | 1 | 129 | 0 | 0 | 0 | 2 | 2 |
| broad-IN in Mishkat, not in Ma'alim even broadly | 438 | 344 | 46 | 390 | 43 | 1 | 44 | 4 | 48 |
| broad-IN in Ma'alim, not in Mishkat even broadly | 94 | 93 | 1 | 94 | 0 | 0 | 0 | 0 | 0 |
| AND of left-out: clearly left out of both | 74 | 66 | 3 | 69 | 2 | 0 | 2 | 3 | 5 |
| OR of left-out: clearly left out of Mishkat or of Ma'alim | 540 | 444 | 45 | 489 | 43 | 1 | 44 | 7 | 51 |
| AND: not confirmed in Mishkat and not confirmed in Ma'alim (confirmed in neither) | 168 | 154 | 5 | 159 | 4 | 0 | 4 | 5 | 9 |
| OR: not confirmed in Mishkat or not confirmed in Ma'alim (at least one missing) | 764 | 653 | 56 | 709 | 45 | 1 | 46 | 9 | 55 |
| BROAD AND: in neither Mishkat nor Ma'alim even broadly | 102 | 94 | 3 | 97 | 2 | 0 | 2 | 3 | 5 |
| BROAD OR: not broad-IN in Mishkat or not broad-IN in Ma'alim | 634 | 531 | 50 | 581 | 45 | 1 | 46 | 7 | 53 |
| AND: unresolved against both Mishkat and Ma'alim | 51 | 51 | 0 | 51 | 0 | 0 | 0 | 0 | 0 |
| OR: unresolved against Mishkat or Ma'alim (or both) | 267 | 246 | 13 | 259 | 4 | 0 | 4 | 4 | 8 |
| BROAD AND: weaker resemblance only in both | 10 | 10 | 0 | 10 | 0 | 0 | 0 | 0 | 0 |
| BROAD OR: weaker resemblance only in Mishkat or Ma'alim | 112 | 105 | 5 | 110 | 2 | 0 | 2 | 0 | 2 |
| AND: other-Companion text match in both Mishkat and Ma'alim | 36 | 36 | 0 | 36 | 0 | 0 | 0 | 0 | 0 |
| OR: other-Companion text match in Mishkat or Ma'alim | 160 | 146 | 8 | 154 | 2 | 0 | 2 | 4 | 6 |


The identities |Y or Z| = |Y| + |Z| - |both|, in_both + Y_only + Z_only + neither = group size, in + other Companion + weaker + left out = group size (and their broad versions) hold for every group (see Checks).

| the combined counts you described | count |
|---|---|
| L in Mishkat + L in Ma'alim (OR) | 1677 |
| L in Mishkat AND in Ma'alim | 1127 |
| DOU in Mishkat + DOU in Ma'alim (OR) | 51 |
| DOU in Mishkat AND in Ma'alim | 5 |
| L left out of Mishkat + L left out of Ma'alim (OR) | 489 |
| L left out of both (AND) | 69 |
| DOU left out of Mishkat or Ma'alim (OR) | 51 |
| DOU left out of both (AND) | 5 |
| L in Mishkat + L in Ma'alim (OR), broadened | 1739 |
| L in Mishkat AND in Ma'alim, broadened | 1255 |
| DOU in Mishkat + DOU in Ma'alim (OR), broadened | 55 |
| DOU in Mishkat AND in Ma'alim, broadened | 7 |
| L in neither, even broadly (AND) | 97 |
| L missing from at least one, even broadly (OR) | 581 |
| whole book in either (OR), same Companion / broadened | 1728 / 1794 |
| whole book in both (AND), same Companion / broadened | 1132 / 1262 |


3x3 grid (strict IN / OUT / UNRES), rows = Mishkat, columns = Ma'alim, for the whole book and for the lenient group L:

ALL: whole book

| Mishkat \ Ma'alim | IN | OUT | UNRES |
|---|---|---|---|
| IN | 1132 | 369 | 96 |
| OUT | 54 | 74 | 5 |
| UNRES | 77 | 38 | 51 |


L: lenient = sahih + hasan (L)

| Mishkat \ Ma'alim | IN | OUT | UNRES |
|---|---|---|---|
| IN | 1127 | 327 | 94 |
| OUT | 54 | 69 | 5 |
| UNRES | 75 | 34 | 51 |


4x4 grid (IN same Companion / other Companion / weaker / left out) for the whole book and for L:

ALL: whole book

| Mishkat \ Ma'alim | IN | other Companion | weaker | left out |
|---|---|---|---|---|
| IN (same Companion) | 1132 | 53 | 43 | 369 |
| text matches, other Companion | 41 | 36 | 4 | 22 |
| weaker resemblance only | 36 | 1 | 10 | 16 |
| left out (nothing comparable) | 54 | 3 | 2 | 74 |


L: lenient = sahih + hasan (L)

| Mishkat \ Ma'alim | IN | other Companion | weaker | left out |
|---|---|---|---|---|
| IN (same Companion) | 1127 | 53 | 41 | 327 |
| text matches, other Companion | 39 | 36 | 4 | 18 |
| weaker resemblance only | 36 | 1 | 10 | 16 |
| left out (nothing comparable) | 54 | 3 | 2 | 69 |


## 4. How good are the matches: wording, Companion, source numbers

'Words matching' = the share of ALL words of the two narrations (first 260 words each) that line up in order: 100% = identical wording. 'Shorter text found' = the share of the shorter narration found in order inside the longer one (100% = a pure excerpt; this catches abridged or extended narrations). 'Relation': identical (100% both ways); excerpt (shorter 95%+ inside the longer, not identical); close (70%+ of all words line up); looser (matched mainly on rare words or on part of the text). The status itself was decided on rare-word-weighted overlap, so a few IN pairs show a modest percentage. Source numbers = the Bukhari/Muslim (and other) hadith numbers printed by Riyad (al-Fahl's takhrij) and by Ma'alim; Mishkat prints none, so the numbering comparison exists only for the pair Riyad / Ma'alim.

### IN in Mishkat (same Companion)

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 1597 | 1467 | 81 | 1548 | 46 | 3 | 49 |
|   of which confirmed | 1446 | 1322 | 79 | 1401 | 43 | 2 | 45 |
|   of which probable | 151 | 145 | 2 | 147 | 3 | 1 | 4 |
| words matching 100% (identical wording) | 77 (5%) | 64 (4%) | 7 (9%) | 71 (5%) | 6 (13%) | 0 (0%) | 6 (12%) |
| words matching 90-99% | 357 (22%) | 326 (22%) | 21 (26%) | 347 (22%) | 10 (22%) | 0 (0%) | 10 (20%) |
| words matching 80-89% | 394 (25%) | 357 (24%) | 24 (30%) | 381 (25%) | 13 (28%) | 0 (0%) | 13 (27%) |
| words matching 70-79% | 233 (15%) | 215 (15%) | 13 (16%) | 228 (15%) | 5 (11%) | 0 (0%) | 5 (10%) |
| words matching under 70% | 536 (34%) | 505 (34%) | 16 (20%) | 521 (34%) | 12 (26%) | 3 (100%) | 15 (31%) |
| shorter text found 100% (shorter text entirely inside) | 171 (11%) | 150 (10%) | 14 (17%) | 164 (11%) | 7 (15%) | 0 (0%) | 7 (14%) |
| shorter text found 90-99% | 538 (34%) | 496 (34%) | 28 (35%) | 524 (34%) | 14 (30%) | 0 (0%) | 14 (29%) |
| shorter text found 80-89% | 414 (26%) | 382 (26%) | 20 (25%) | 402 (26%) | 12 (26%) | 0 (0%) | 12 (24%) |
| shorter text found 70-79% | 208 (13%) | 189 (13%) | 14 (17%) | 203 (13%) | 5 (11%) | 0 (0%) | 5 (10%) |
| shorter text found under 70% | 266 (17%) | 250 (17%) | 5 (6%) | 255 (16%) | 8 (17%) | 3 (100%) | 11 (22%) |
| relation: identical wording (100%) | 77 (5%) | 64 (4%) | 7 (9%) | 71 (5%) | 6 (13%) | 0 (0%) | 6 (12%) |
| relation: one text is an excerpt of the other (the shorter is 95%+ inside the longer) | 318 (20%) | 289 (20%) | 18 (22%) | 307 (20%) | 11 (24%) | 0 (0%) | 11 (22%) |
| relation: close wording (70%+ of all words line up in order) | 700 (44%) | 642 (44%) | 41 (51%) | 683 (44%) | 17 (37%) | 0 (0%) | 17 (35%) |
| relation: looser (matched mainly on rare words or on part of the text) | 502 (31%) | 472 (32%) | 15 (19%) | 487 (31%) | 12 (26%) | 3 (100%) | 15 (31%) |
| Companion: same Companion | 1572 (98%) | 1444 (98%) | 80 (99%) | 1524 (98%) | 46 (100%) | 2 (67%) | 48 (98%) |
| Companion: Companion not readable on one side | 25 (2%) | 23 (2%) | 1 (1%) | 24 (2%) | 0 (0%) | 1 (33%) | 1 (2%) |
| average words matching | 74% | 74% | 81% | 74% | 78% | 44% | 76% |


### Text matches in Mishkat but with another Companion

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 103 | 95 | 2 | 97 | 2 | 4 | 6 |
| words matching 100% (identical wording) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 90-99% | 4 (4%) | 3 (3%) | 0 (0%) | 3 (3%) | 0 (0%) | 1 (25%) | 1 (17%) |
| words matching 80-89% | 9 (9%) | 8 (8%) | 0 (0%) | 8 (8%) | 0 (0%) | 1 (25%) | 1 (17%) |
| words matching 70-79% | 7 (7%) | 5 (5%) | 0 (0%) | 5 (5%) | 1 (50%) | 1 (25%) | 2 (33%) |
| words matching under 70% | 83 (81%) | 79 (83%) | 2 (100%) | 81 (84%) | 1 (50%) | 1 (25%) | 2 (33%) |
| shorter text found 100% (shorter text entirely inside) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found 90-99% | 4 (4%) | 3 (3%) | 0 (0%) | 3 (3%) | 0 (0%) | 1 (25%) | 1 (17%) |
| shorter text found 80-89% | 16 (16%) | 14 (15%) | 0 (0%) | 14 (14%) | 1 (50%) | 1 (25%) | 2 (33%) |
| shorter text found 70-79% | 15 (15%) | 14 (15%) | 0 (0%) | 14 (14%) | 0 (0%) | 1 (25%) | 1 (17%) |
| shorter text found under 70% | 68 (66%) | 64 (67%) | 2 (100%) | 66 (68%) | 1 (50%) | 1 (25%) | 2 (33%) |
| relation: identical wording (100%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: one text is an excerpt of the other (the shorter is 95%+ inside the longer) | 1 (1%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 1 (25%) | 1 (17%) |
| relation: close wording (70%+ of all words line up in order) | 19 (18%) | 16 (17%) | 0 (0%) | 16 (16%) | 1 (50%) | 2 (50%) | 3 (50%) |
| relation: looser (matched mainly on rare words or on part of the text) | 83 (81%) | 79 (83%) | 2 (100%) | 81 (84%) | 1 (50%) | 1 (25%) | 2 (33%) |
| Companion: other Companion | 100 (97%) | 92 (97%) | 2 (100%) | 94 (97%) | 2 (100%) | 4 (100%) | 6 (100%) |
| Companion: names differ, but one entry names its Companion only through his son/grandson ('from his father/grandfather'): possibly the same Companion | 3 (3%) | 3 (3%) | 0 (0%) | 3 (3%) | 0 (0%) | 0 (0%) | 0 (0%) |
| average words matching | 50% | 49% | 41% | 49% | 48% | 74% | 65% |


### Weaker resemblance only in Mishkat (for comparison)

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 63 | 63 | 0 | 63 | 0 | 0 | 0 |
| words matching 100% (identical wording) | 0 (0%) | 0 (0%) | 0 | 0 (0%) | 0 | 0 | 0 |
| words matching 90-99% | 0 (0%) | 0 (0%) | 0 | 0 (0%) | 0 | 0 | 0 |
| words matching 80-89% | 0 (0%) | 0 (0%) | 0 | 0 (0%) | 0 | 0 | 0 |
| words matching 70-79% | 0 (0%) | 0 (0%) | 0 | 0 (0%) | 0 | 0 | 0 |
| words matching under 70% | 63 (100%) | 63 (100%) | 0 | 63 (100%) | 0 | 0 | 0 |


Source numbering does not apply to Riyad / Mishkat (Mishkat prints no source numbers).

### IN in Ma'alim (same Companion)

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 1263 | 1224 | 32 | 1256 | 4 | 3 | 7 |
|   of which confirmed | 1226 | 1188 | 32 | 1220 | 3 | 3 | 6 |
|   of which probable | 37 | 36 | 0 | 36 | 1 | 0 | 1 |
| words matching 100% (identical wording) | 17 (1%) | 16 (1%) | 1 (3%) | 17 (1%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching 90-99% | 289 (23%) | 274 (22%) | 13 (41%) | 287 (23%) | 1 (25%) | 1 (33%) | 2 (29%) |
| words matching 80-89% | 265 (21%) | 259 (21%) | 5 (16%) | 264 (21%) | 0 (0%) | 1 (33%) | 1 (14%) |
| words matching 70-79% | 160 (13%) | 157 (13%) | 3 (9%) | 160 (13%) | 0 (0%) | 0 (0%) | 0 (0%) |
| words matching under 70% | 532 (42%) | 518 (42%) | 10 (31%) | 528 (42%) | 3 (75%) | 1 (33%) | 4 (57%) |
| shorter text found 100% (shorter text entirely inside) | 47 (4%) | 43 (4%) | 2 (6%) | 45 (4%) | 1 (25%) | 1 (33%) | 2 (29%) |
| shorter text found 90-99% | 466 (37%) | 451 (37%) | 15 (47%) | 466 (37%) | 0 (0%) | 0 (0%) | 0 (0%) |
| shorter text found 80-89% | 271 (21%) | 262 (21%) | 7 (22%) | 269 (21%) | 0 (0%) | 2 (67%) | 2 (29%) |
| shorter text found 70-79% | 164 (13%) | 160 (13%) | 3 (9%) | 163 (13%) | 1 (25%) | 0 (0%) | 1 (14%) |
| shorter text found under 70% | 315 (25%) | 308 (25%) | 5 (16%) | 313 (25%) | 2 (50%) | 0 (0%) | 2 (29%) |
| relation: identical wording (100%) | 17 (1%) | 16 (1%) | 1 (3%) | 17 (1%) | 0 (0%) | 0 (0%) | 0 (0%) |
| relation: one text is an excerpt of the other (the shorter is 95%+ inside the longer) | 233 (18%) | 223 (18%) | 8 (25%) | 231 (18%) | 1 (25%) | 1 (33%) | 2 (29%) |
| relation: close wording (70%+ of all words line up in order) | 502 (40%) | 487 (40%) | 14 (44%) | 501 (40%) | 0 (0%) | 1 (33%) | 1 (14%) |
| relation: looser (matched mainly on rare words or on part of the text) | 511 (40%) | 498 (41%) | 9 (28%) | 507 (40%) | 3 (75%) | 1 (33%) | 4 (57%) |
| Companion: same Companion | 1256 (99%) | 1217 (99%) | 32 (100%) | 1249 (99%) | 4 (100%) | 3 (100%) | 7 (100%) |
| Companion: Companion not readable on one side | 7 (1%) | 7 (1%) | 0 (0%) | 7 (1%) | 0 (0%) | 0 (0%) | 0 (0%) |
| source numbers agree | 1008 (80%) | 973 (79%) | 30 (94%) | 1003 (80%) | 2 (50%) | 3 (100%) | 5 (71%) |
| source numbers differ | 83 (7%) | 83 (7%) | 0 (0%) | 83 (7%) | 0 (0%) | 0 (0%) | 0 (0%) |
| no comparable numbers | 172 (14%) | 168 (14%) | 2 (6%) | 170 (14%) | 2 (50%) | 0 (0%) | 2 (29%) |
| average words matching | 69% | 69% | 77% | 69% | 46% | 82% | 62% |


### Text matches in Ma'alim but with another Companion

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 93 | 87 | 6 | 93 | 0 | 0 | 0 |
| words matching 100% (identical wording) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 | 0 | 0 |
| words matching 90-99% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 | 0 | 0 |
| words matching 80-89% | 4 (4%) | 4 (5%) | 0 (0%) | 4 (4%) | 0 | 0 | 0 |
| words matching 70-79% | 2 (2%) | 2 (2%) | 0 (0%) | 2 (2%) | 0 | 0 | 0 |
| words matching under 70% | 87 (94%) | 81 (93%) | 6 (100%) | 87 (94%) | 0 | 0 | 0 |
| shorter text found 100% (shorter text entirely inside) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 | 0 | 0 |
| shorter text found 90-99% | 1 (1%) | 1 (1%) | 0 (0%) | 1 (1%) | 0 | 0 | 0 |
| shorter text found 80-89% | 4 (4%) | 4 (5%) | 0 (0%) | 4 (4%) | 0 | 0 | 0 |
| shorter text found 70-79% | 6 (6%) | 6 (7%) | 0 (0%) | 6 (6%) | 0 | 0 | 0 |
| shorter text found under 70% | 82 (88%) | 76 (87%) | 6 (100%) | 82 (88%) | 0 | 0 | 0 |
| relation: identical wording (100%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 | 0 | 0 |
| relation: one text is an excerpt of the other (the shorter is 95%+ inside the longer) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 | 0 | 0 |
| relation: close wording (70%+ of all words line up in order) | 6 (6%) | 6 (7%) | 0 (0%) | 6 (6%) | 0 | 0 | 0 |
| relation: looser (matched mainly on rare words or on part of the text) | 87 (94%) | 81 (93%) | 6 (100%) | 87 (94%) | 0 | 0 | 0 |
| Companion: other Companion | 93 (100%) | 87 (100%) | 6 (100%) | 93 (100%) | 0 | 0 | 0 |
| Companion: names differ, but one entry names its Companion only through his son/grandson ('from his father/grandfather'): possibly the same Companion | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 | 0 | 0 |
| source numbers agree | 12 (13%) | 12 (14%) | 0 (0%) | 12 (13%) | 0 | 0 | 0 |
| source numbers differ | 50 (54%) | 49 (56%) | 1 (17%) | 50 (54%) | 0 | 0 | 0 |
| no comparable numbers | 31 (33%) | 26 (30%) | 5 (83%) | 31 (33%) | 0 | 0 | 0 |
| average words matching | 43% | 43% | 40% | 43% | - | - | - |


### Weaker resemblance only in Ma'alim (for comparison)

| measure | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| pairs | 59 | 52 | 5 | 57 | 2 | 0 | 2 |
| words matching 100% (identical wording) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 | 0 (0%) |
| words matching 90-99% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 | 0 (0%) |
| words matching 80-89% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 | 0 (0%) |
| words matching 70-79% | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 | 0 (0%) |
| words matching under 70% | 59 (100%) | 52 (100%) | 5 (100%) | 57 (100%) | 2 (100%) | 0 | 2 (100%) |


**Source numbering against wording, same-Companion IN (Riyad / Ma'alim)**: rows = numbers agree / differ / not comparable; columns = words-matching band.

ALL: whole book

| source numbers | 100% (identical wording) | 90-99% | 80-89% | 70-79% | under 70% | total |
|---|---|---|---|---|---|---|
| source numbers agree | 16 | 247 | 225 | 137 | 383 | 1008 |
| source numbers differ | 0 | 6 | 3 | 5 | 69 | 83 |
| no comparable numbers | 1 | 36 | 37 | 18 | 80 | 172 |


L: lenient = sahih + hasan (L)

| source numbers | 100% (identical wording) | 90-99% | 80-89% | 70-79% | under 70% | total |
|---|---|---|---|---|---|---|
| source numbers agree | 16 | 245 | 224 | 137 | 381 | 1003 |
| source numbers differ | 0 | 6 | 3 | 5 | 69 | 83 |
| no comparable numbers | 1 | 36 | 37 | 18 | 78 | 170 |


'Source numbers differ' with matching text usually means the two books cite different narrations (or editions' numbering) of the same hadith; every such pair is in `in_quality_maalim.csv` with both numbers.

`in_quality_mishkat.csv` and `in_quality_maalim.csv` list every matched pair of this phase with the two texts side by side, the percentages, the Companion relation and the numbers.

## 5. The 16 source categories and the completion check

Definitions (reading to be confirmed): **B.O** = in Bukhari and in none of the other five groups; **B** = in Bukhari and also in at least one other group; **M.O** = in Muslim and in none of the other groups; **M** = in Muslim and also in at least one other group; **BMA** = in Bukhari AND Muslim and also in at least one more group; **BMAO** = in Bukhari AND Muslim and nothing else (muttafaq 'alayh only); **B.P.M.O** = in Bukhari and/or Muslim and nothing else; **B.P.M** = in Bukhari and/or Muslim plus at least one other group; **4S.O** = in the four Sunan (D/T/N/J) and nothing else; **4S** = in the four Sunan and also in another group; **MW.O** = in Muwatta and nothing else; **MW** = in Muwatta and also in another group; **MA.O** = in Musnad Ahmad and nothing else; **MA** = in Musnad Ahmad and also in another group; **OB.O** = in other books only; **OB** = in other books and also in another group.

| category | ALL (1896) | S (1749) | H (87) | L (1836) | DO (50) | U (10) | DOU (60) |
|---|---|---|---|---|---|---|---|
| B.O | 207 | 207 | 0 | 207 | 0 | 0 | 0 |
| B | 782 | 781 | 0 | 781 | 1 | 0 | 1 |
| M.O | 477 | 477 | 0 | 477 | 0 | 0 | 0 |
| M | 811 | 810 | 0 | 810 | 1 | 0 | 1 |
| BMA | 8 | 8 | 0 | 8 | 0 | 0 | 0 |
| BMAO | 771 | 771 | 0 | 771 | 0 | 0 | 0 |
| B.P.M.O | 1455 | 1455 | 0 | 1455 | 0 | 0 | 0 |
| B.P.M | 43 | 41 | 0 | 41 | 2 | 0 | 2 |
| 4S.O | 266 | 163 | 58 | 221 | 36 | 9 | 45 |
| 4S | 151 | 113 | 27 | 140 | 11 | 0 | 11 |
| MW.O | 1 | 1 | 0 | 1 | 0 | 0 | 0 |
| MW | 7 | 5 | 2 | 7 | 0 | 0 | 0 |
| MA.O | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| MA | 71 | 53 | 11 | 64 | 7 | 0 | 7 |
| OB.O | 4 | 0 | 1 | 1 | 2 | 1 | 3 |
| OB | 92 | 67 | 20 | 87 | 5 | 0 | 5 |


Disjoint completion cells (always add up to the set size):

| cell | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| P1 B.O  Bukhari only | 207 | 207 | 0 | 207 | 0 | 0 | 0 |
| P2 M.O  Muslim only | 477 | 477 | 0 | 477 | 0 | 0 | 0 |
| P3 BMAO  Bukhari+Muslim only | 771 | 771 | 0 | 771 | 0 | 0 | 0 |
| P4 4S.O  four Sunan only | 266 | 163 | 58 | 221 | 36 | 9 | 45 |
| P5 MA.O  Ahmad only | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P6 MW.O  Muwatta only | 1 | 1 | 0 | 1 | 0 | 0 | 0 |
| P7 OB.O  other books only | 4 | 0 | 1 | 1 | 2 | 1 | 3 |
| P8 BMA  Bukhari+Muslim plus other group(s) | 8 | 8 | 0 | 8 | 0 | 0 | 0 |
| P9 exactly one of Bukhari/Muslim plus other group(s) | 35 | 33 | 0 | 33 | 2 | 0 | 2 |
| P10 no Bukhari/Muslim, two or more other groups | 127 | 89 | 28 | 117 | 10 | 0 | 10 |
| P11 no source recorded | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| sum | 1896 | 1749 | 87 | 1836 | 50 | 10 | 60 |


The six standing counts (Bukhari/Muslim, six books, Ahmad, Muwatta), with their AND/OR pairs (in Bukhari AND Muslim / in Bukhari or Muslim):

| count | ALL | S | H | L | DO | U | DOU |
|---|---|---|---|---|---|---|---|
| in Bukhari or Muslim | 1498 | 1496 | 0 | 1496 | 2 | 0 | 2 |
| in Bukhari AND Muslim | 779 | 779 | 0 | 779 | 0 | 0 | 0 |
| in Bukhari, not Muslim | 210 | 209 | 0 | 209 | 1 | 0 | 1 |
| in Muslim, not Bukhari | 509 | 508 | 0 | 508 | 1 | 0 | 1 |
| outside Bukhari and Muslim | 398 | 253 | 87 | 340 | 48 | 10 | 58 |
| in the six books (siha sitta) | 1889 | 1748 | 85 | 1833 | 47 | 9 | 56 |
| outside the six books | 7 | 1 | 2 | 3 | 3 | 1 | 4 |
| in Musnad Ahmad, outside the six books | 1 | 0 | 0 | 0 | 1 | 0 | 1 |
| outside six books and outside Ahmad | 6 | 1 | 2 | 3 | 2 | 1 | 3 |
| in Muwatta only (outside six and Ahmad) | 2 | 1 | 1 | 2 | 0 | 0 | 0 |
| outside six, Ahmad and Muwatta | 4 | 0 | 1 | 1 | 2 | 1 | 3 |


The same 16 categories and completion cells for every region (in Y, in both, other Companion, broad, ...) are in the workbook sheet Cat16_by_set.

## 6. Remaining entries of Mishkat and Ma'alim after removing the ones found in Riyad

| book | entries | hadith entries | removed (same Companion) | removed (broad, + other Companion) | remaining (same Companion) | remaining (broad) | remaining (strict: confirmed only) | remaining hadith entries (same Companion) |
|---|---|---|---|---|---|---|---|---|
| Mishkat | 6283 | 6013 | 1512 | 1713 | 4771 | 4570 | 4990 | 4534 |
| Ma'alim | 3373 | 3354 | 1068 | 1166 | 2305 | 2207 | 2347 | 2292 |


Remaining in Mishkat by grade group (same-Companion removal): ALL 4771, S 2931, H 554, L 3485, D 826, O 11, DO 837, U 449, DOU 1286.

Remaining in Mishkat by grade group (broad removal): ALL 4570, S 2780, H 543, L 3323, D 800, O 10, DO 810, U 437, DOU 1247.

Remaining in Ma'alim by grade group (same-Companion removal): ALL 2305, S 1951, H 209, L 2160, D 21, O 2, DO 23, U 122, DOU 145.

Remaining in Ma'alim by grade group (broad removal): ALL 2207, S 1864, H 204, L 2068, D 20, O 2, DO 22, U 117, DOU 139.

## 7. Integrity checks

461 reconciliation checks run; failed: none.
