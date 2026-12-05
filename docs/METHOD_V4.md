# Method v4 (2026-12-05): how every number in the Phase 1 to 4 reports is produced

v4 = v3 plus **Stage 2** (your messages of 27 and 30 November: the Google Drive library read as extra evidence and extra graders) plus **Phase 1 re-run under the lenient group and the 16 categories**, plus an **erratum** (section 12) for a grading bug that affected v1 to v3. The matching of hadith between the books did not change, so every IN / other Companion / weaker / left-out count of v3 is the same in v4; what changed is **who is graded how** (more evidence, so fewer ungraded hadith) and everything built on the grades. `METHOD.md` (matching) and `METHOD_V3.md` (four states, categories, AND/OR, match quality) still describe the parts that did not change; this file lists what is new and restates the grading rules in full.

## 1. What changed from v3 to v4

| # | change | effect |
| ---: | --- | --- |
| 1 | Albani rungs A4 (Sahih al-Jami' al-Saghir, his printed grade, found by text match) and A5 (inclusion in his Silsila al-Ahadith al-Sahiha) added | Riyad: A4 grades 151 hadith, A5 9 |
| 2 | Arna'ut rung N3 (his footnote on the matching narration in Musnad Ahmad, al-Risalah edition) and the Tirmidhi al-Risalah footnotes (joined to N2) added | Riyad: N3 254; ungraded by Arna'ut fell from 165 to 46 |
| 3 | Extra voices read and matched by text: Azami, Muqbil (two books), Suhaib, Mahir al-Fahl's Muntakhab, plus Ma'alim's own printed grade; a **wide benchmark** (most favourable of all voices) is reported in separate runs | the main benchmark is still Albani and/or Arna'ut only |
| 4 | Entries that print no source at all take sources from the codes printed by Suhaib and by Sahih al-Jami' (only in that case) | cell P11: Mishkat 31 to 24, Ma'alim 10 to 5, Riyad 0 |
| 5 | **Erratum:** the label reader counted "sahih / hasan bi-shawahidihi" as da'if (the letters "واه" inside "شواهد") | v1 to v3 grade columns are wrong for a handful of entries (section 12) |
| 6 | On equal rank a plain sahih / hasan verdict now beats a li-ghayrihi one | the strict-sahih flag no longer depends on list order |
| 7 | Phase 1a / 1b / 1c recomputed under the lenient group L, D', U and the 16 categories with the P cells, for the whole book and every grade group | `outputs/v4/phase1/` |
| 8 | Checks: 461 or 462 reconciliation checks per run; independent recount of 314 comparisons for Phases 2 to 4 (`hm_verify.py`) and 30,427 for Phase 1 (`hm_verify_phase1.py`) | all pass |

## 2. Books and scope

Unchanged from v3: Riyad 1,896 (al-Fahl numbering), Mishkat 6,283 numbered entries (6,013 open with a narrator = "hadith" scope), Ma'alim 3,373 blocks (3,354 "hadith"). The primary scope is all numbered entries; the `*_hadith` runs repeat Phases 3 and 4 for the hadith scope.

## 3. Matching and the four states

Unchanged (see `METHOD.md`, `METHOD_V3.md` sections 2 and 7b): idf-weighted retrieval and a word-order check on the text, never on printed numbers; statuses IN_CONFIRMED, IN_PROBABLE, DIFF_COMPANION, UNCERTAIN, NOT_IN; reports show IN (same Companion), other Companion, weaker, left out, and BROAD IN = IN + other Companion.

The same matcher (`hm_match_collection.py`) was used for every new collection. Two modes: **full** (the whole entry including the isnad is compared with the record, as for the Sunan books and Ahmad) and **matn** (for collections that print only the Prophet's words: Sahih al-Jami', Silsila, and the compilations of Azami, Muqbil, Suhaib, Mahir; the isnad part of the base entry is cut at "قال رسول الله", and a record that is an excerpt of the base text, 10 words or more and 95% / 90% found in order, also counts). Only strong and medium matches are used for the extra voices; weak matches are used for Arna'ut's Sunan footnotes only when the matched book is in the entry's own sources (as in v3).

## 4. Grades: two voices, each on its own ladder, then combined

| voice | rung | evidence | how the rung is chosen |
| --- | --- | --- | --- |
| Albani | A2 | his label in the Albani Riyad file (94 hadith); for Mishkat and Ma'alim entries the label on the matched Riyad hadith | **first available rung in the order A2, A3, A4, A5, A1, A0** |
| Albani | A3 | his label printed on the Mishkat entry (or on the matched Mishkat entry) | |
| Albani | A4 | the grade printed under the hadith in Sahih al-Jami' al-Saghir (8,205 entries parsed), found by text match (strong or medium; a weak match counts only when one of the entry's sources is among the sources printed in Sahih al-Jami') | |
| Albani | A5 | the hadith is included in the Silsila Sahiha (3,664 entries parsed; strong or medium text matches only); inclusion counts as sahih unless the closing verdict of his commentary reads hasan (a rough reading of the commentary, 336 sahih and 225 hasan verdicts found, the rest unread) | |
| Albani | A1 | Bukhari and/or Muslim attribution (Sahihayn inferred) | |
| Albani | A0 | no evidence | |
| Arna'ut | N2 | his footnote in the Sunan editions on the text-matched narration (Abu Dawud 5,232, Ibn Majah 4,337, Nasa'i 5,757, Tirmidhi al-Risalah 4,300 numbered entries) | **most favourable of N2, N3, N1**; the rung is named by the winning source, tie order N2, N3, N1 |
| Arna'ut | N3 | his footnote on the matching narration in Musnad Ahmad, al-Risalah edition (27,617 of 27,647 hadith parsed) | |
| Arna'ut | N1 | Bukhari and/or Muslim attribution (Sahihayn inferred) | |
| Arna'ut | N0 | no evidence | |

- **Combined = the most favourable of Albani's and Arna'ut's grade** (your rule: if either calls it sahih it is sahih). Ranking: sahih family 5, hasan family 4, other 3, da'if 2, mawdu' 1; ungraded does not count. On equal rank a plain verdict (sahih, hasan, jayyid, hasan-sahih) beats a li-ghayrihi one.
- **Classes.** S = sahih, sahih li-ghayrihi, Sahihayn, Sahihayn-inferred. H = hasan, hasan li-ghayrihi, jayyid, hasan-sahih. O (other verdicts) = shadh, mixed, sahih mursal, conditional grades, "muhtamal tahsin", "rijal thiqat" and similar. D = da'if, mawdu'. U = ungraded. **L = S + H** (lenient), **D' = D + O**, and **L + D' + U = whole book** (checked in every table).
- **Strict sahih** (S without li-ghayrihi) is reported next to S.
- The **pair** (Albani class / Arna'ut class) is printed with every hadith and counted in the pair matrix; named disagreement types (S/D, D/S, H/D, D/H, S/H, H/S, anything with "other") are counted separately.
- `arnaut_internal_conflict` flags a hadith where his footnote grade is lower than the Sahihayn inference (kept at the higher grade because the combined rule takes the most favourable evidence); Riyad has 14.
- **Albani's own sources can disagree** (for example his Mishkat label against his printed grade in Sahih al-Jami'). The ladder takes the first source in the order above; every conflicting entry is listed in `lists/albani_source_conflicts.txt` (Riyad: 38 hadith, class sets H/S 26, D/H 3, D/H/S 4, D/S 1, O/S 2, H/O 2).
- Tirmidhi's own verdict (Bashar edition) and Ma'alim's own printed grade are separate extra voices, not part of the benchmark.

## 5. The library used (your Drive "Books" folder)

| collection | records parsed | used for |
| --- | ---: | --- |
| Sunan Abi Dawud, Ibn Majah, Nasa'i, Tirmidhi: al-Risalah editions (Arna'ut and others) | 19,272 (Tirmidhi al-Risalah adds 4,300 numbered entries) | Arna'ut rung N2 |
| Musnad Ahmad, al-Risalah edition | 27,617 | Arna'ut rung N3 |
| Sahih al-Jami' al-Saghir (Albani) | 8,205 | Albani rung A4 |
| Silsila Sahiha (Albani, 7 volumes) | 3,664 | Albani rung A5 |
| al-Jami' al-Kamil (Azami) | 15,837 | extra voice (explicit grade per hadith) |
| al-Jami' al-Sahih (Muqbil) and al-Sahih al-Musnad (Muqbil) | 4,485 and 1,670 | extra voices (his sentence "this hadith is sahih / hasan"; entries without it count as inclusion only) |
| al-Jami' al-Sahih li-l-Sunan wa-l-Masanid (Suhaib) | 16,663 | extra voice (inclusion = lenient; entries he marks "(ضعيف)" = da'if) and source codes |
| al-Muntakhab min Sahih al-Sunna (Mahir al-Fahl) | 48 | extra voice (inclusion = lenient) |
| Muwatta (Yahya's narration, Abd al-Baqi's edition) | downloaded | not used yet (it carries no grades; it can only check Muwatta membership) |
| Bukhari, Muslim | the Drive files are text-less shells (no text layer) | not read yet |

## 6. Extra voices and the wide benchmark

- **Explicit-grade voices:** Azami, Muqbil, Ma'alim's own grade line. Their family is the one they print.
- **Inclusion-only voices:** Suhaib, Mahir, and Muqbil entries without a grade sentence. Suhaib's own definition says his "sahih" covers sahih, hasan, sahih li-ghayrihi and hasan li-ghayrihi, so inclusion is recorded as the pseudo-family `INCLUDED_L` (rank 4, class H = lenient) and **never counts as strict sahih**. 181 Suhaib records marked "(ضعيف)" give a da'if voice instead.
- For each voice the report gives: entries matched, S / H / O / D / U, how many agree with the benchmark, how many it lifts out of D, O or U, how many it calls da'if where the benchmark has L.
- **Wide benchmark** = the most favourable of the benchmark and all voices. It is reported in separate runs (`phase2_riyad_wide`, `phase3_maalim_wide`, `phase4_mishkat_wide`) with every table of a normal run. Lenient group L: Riyad 1,821 to 1,836, Ma'alim 3,127 to 3,225, Mishkat 4,780 to 4,916.
- The extra voices are **not** part of the main benchmark (your 2026-11-22 rule: Albani and Arna'ut). Say if the wide benchmark should replace it.

## 7. Source books

Unchanged from v3 (section 5 of `METHOD_V3.md`: B, M, 4S, MA, MW, OB; Riyad from Nawawi's attribution and al-Fahl's takhrij; Mishkat from the attribution phrases; Ma'alim from its reference codes), with one addition: an entry that has **no source at all** (neither its own nor from the matched books) takes the source codes printed for the matched record in Suhaib (key: خ B, م M, ق B+M, ت T, س N, د D, جة J, حم A, ط MAL, مي DAR, ك HAK, خز KHZ, هق BAY, حب HIB, طب / طس / طص TAB, قط DQ; خم = Bukhari mu'allaq gives none; others = OTH) or in Sahih al-Jami' (bracket codes). Entries that already had a source are not touched. The same codes were also compared with the Bukhari / Muslim membership as an audit (`bm_audit` column of `master.csv`: consistent / voice_adds_BM / voice_lacks_BM); it is **diagnostic only** because the code lists printed by those books are variant-specific and noisy.

Entries with no recorded source (cell P11): Riyad 0, Mishkat 24, Ma'alim 5.

## 8. The 16 categories, the completion cells, regions, AND / OR

Unchanged (`METHOD_V3.md` sections 6 and 7). Phase 1 now uses them too (section 9).

## 9. Phase 1 (v4)

`hm_phase1.py` reads the Riyad rows of `masters_v4.pkl` (grades, sources, categories; Riyad numbers are al-Fahl numbers), the edition comparison (`compare.json`, `phase1a_real_differences_by_hadith.csv`) and Albani's 94-hadith file (`phase1b_albani_entries.csv`).

- **1a** compares the two editions (al-Fahl, al-Risalah / Arna'ut) for the whole book and for each grade group (S, H, L, D, O, D', U, D' + U): paired, only in al-Fahl, no wording difference, wording differences, at least 1, 2, 3 and 4 real differences in the body, and "REAL by rule". The rule is your wording rule read as: a real difference needs at least 3 real wording differences when the texts match under 90%, and at least 4 when they match 90% or more (decision 3). Each of these counts is also given in the 16 categories and the completion cells P1 to P11 (`all`, `at least 1`, `at least 3` and `REAL by rule` tables), and the 11 REAL hadith are listed with their grades and sources.
- **1c** gives Albani, Arna'ut and combined for the Riyad hadith, with AND and OR per class.
- **1b** reconciles Albani's file to the Riyad total: his 94 labels (class S 21, H 8, O 3, D 54, no label 8; L 29, D' 57), the rungs A2 86, A3 1,276, A4 151, A5 9, A1 288, A0 86 (sum 1,896), the full-ladder grades for the whole book (S 1,670, H 70, O 5, D 65, U 86 = 1,896), the 94 file hadith against Arna'ut's grade (same class 54; opposite sides of the lenient line 16), and the 16 categories of those 94.

## 10. Checks

- 461 or 462 reconciliation checks per run (grades add up, L + D' + U = total, regions and their identities, four states, AND / OR counterparts, quality bands and relations, completion cells, source totals, remaining entries); Phase 1 has 42. All pass.
- `scripts/hm_verify.py` recounts the 16 categories, grade groups, four states, every AND / OR region (strict and broad), word-match bands and Companion relations from `master.csv` and `in_quality_*.csv` with separate code and compares them with `numbers.json`: 314 comparisons, all pass. `scripts/hm_verify_phase1.py` recounts every Phase 1 table from `phase1a_by_hadith.csv` (30,427 comparisons, all pass).

## 11. Known limits

- **Bukhari and Muslim membership** rests on the printed attributions (Nawawi, al-Fahl, Mishkat, Ma'alim). The Bukhari and Muslim files in your Drive are text-less shells; reading them from PDF by vision (as you allowed) would let membership be checked by text for every entry.
- **Albani's grade** outside his 94-hadith file rests on his Mishkat label, Sahih al-Jami', the Silsila (read roughly) and the Sahihayn inference; 86 Riyad hadith, 1,328 Mishkat entries and 675 Ma'alim entries have no Albani evidence. **Arna'ut's grade** for Riyad rests on the Sunan and Ahmad footnotes and the Sahihayn inference (46 Riyad hadith have none), because the al-Risalah Riyad file has no footnotes. In the combined view 15 Riyad hadith, 169 Ma'alim entries and 523 Mishkat entries remain ungraded.
- Library items not read yet: Hassani, Sahih Kutub Tisa (the Drive download limit is 10 MB per file), Ma'alim al-Sunan by al-Shami, the PDF-only collections of Muqhim, Anani, Albani's Mawsu'a and Samih, and the Bukhari and Muslim PDFs. Each one can only add voices; none can change the matching.
- Placement of unusual verdicts (shadh, mursal, "layyin", jayyid, hasan-sahih, conditional) is a default (decision 12).
- Other-Companion matches are mostly looser than same-Companion INs (see the quality tables); source numbering exists only for Riyad against Ma'alim.
- Matching is by text; the "weaker" group is the only one that can still move into IN.

## 12. Erratum: what v1 to v3 got wrong

`fam_label` (the function that turns a printed label such as "صحيح بشواهده" into a grade family) looked for the da'if marker "واه" ("very weak") as a plain substring, so it also fired inside "شواهد" ("supporting evidence") and read "sahih / hasan **bi-shawahidihi**" (sahih or hasan because of its supporting narrations) as da'if. v4 matches "واه" as a whole word and reads "لشواهد / بشواهد / لشاهد / بما قبله / لغيره" as li-ghayrihi. Effects:

| book | entries whose class changed (D to S or H) |
| --- | --- |
| Riyad | F#471 and F#485 (D to S) |
| Mishkat | 7 labels |
| Ma'alim | 1 row |

All grade columns (and every count that depends on them: sahih and D' groups, 16-category profiles per grade group, list files per grade group) of v1 to v3 are **superseded by v4**; the matching counts (IN, other Companion, weaker, left out, AND / OR regions of the whole book) are unchanged. Phase 1b's own v1 report was not affected (it shows "SAHIH (bi-shawahidihi) 2" correctly). Separately, v3 had no extra grading evidence beyond Albani's file, Mishkat labels and the Sunan footnotes, so its ungraded and da'if counts were higher than v4's; v4 is the version to quote.

## 13. Files of a run

`report.md` (all tables), `workbook.xlsx` (every table, the Master sheet and the Disagreements sheet), `numbers.json` (every number), `master.csv` (one row per base entry with grades, evidence rungs, extra voices, sources, categories, states, percentages, Companion and numbering relations, `voice_matches`), `in_quality_<book>.csv` (every matched pair with both texts), `lists/` (about 290 text files named `<group>__<region>.txt` plus `INDEX.md`, and `albani_source_conflicts.txt`, `extra_voices_disagree_with_benchmark.txt`; archived as `lists.tar.xz` in the repository, open with 7-Zip or `tar -xJf lists.tar.xz`; `lists_INDEX.md` next to it lists every file). Phase 1 files: `report.md`, `workbook.xlsx`, `phase1a_by_hadith.csv` (one row per Riyad hadith), `phase1b_albani_file_94.csv`, `numbers.json`, `lists/real_differences_at_least_3.txt`.
