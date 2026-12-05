# Riyad as-Saliheen, Mishkat al-Masabih and Ma'alim al-Sunnah: hadith mapping project

Question behind the project: are **Mishkat al-Masabih** and **Ma'alim al-Sunnah** "built on top of" **Riyad as-Saliheen**,
i.e. do they contain all of it, or at least all of its sahih hadith, and how much does each book hold beyond Riyad?
Phases 3 and 4 repeat the test with Ma'alim and then Mishkat as the base book.

Everything here is derived output (scripts, reports, tables, lists). The raw books you uploaded are **not** in this repository.
**This repository is public.** If you prefer the lists to be private, make the repository private in its GitHub settings.

Last update: 2026-12-05 (**v4**: all standing rules up to your message of 2026-11-30, plus your Google Drive library as extra evidence and extra graders).
Your standing rules, in full and verbatim, are in [docs/STANDING_RULES.md](docs/STANDING_RULES.md).
The decisions taken so far and the **13 questions that still need you** are in [docs/DECISIONS_AND_OPEN_QUESTIONS.md](docs/DECISIONS_AND_OPEN_QUESTIONS.md).
How every number is produced: [docs/METHOD_V4.md](docs/METHOD_V4.md).

**Quote v4, not v1 to v3.** The label reader of v1 to v3 counted "sahih / hasan *bi-shawahidihi*" as da'if (the letters "واه" inside "شواهد"). It changed the grade of a handful of entries (Riyad F#471 and F#485, 7 Mishkat labels, 1 Ma'alim row); details in `docs/METHOD_V4.md`, section 12. The matching counts (IN, other Companion, weaker, left out) did not change.

## Status

| phase | question | status |
| --- | --- | --- |
| 1a | Are the two Riyad editions (al-Fahl, al-Arna'ut/al-Risalah) identical? | **Done in v4**, with the lenient group, the 16 categories and the completion cells. F = 1,896 hadith, R = 1,892 real hadith; 1,525 of the 1,892 shared hadith have no wording difference at all; under your wording rule 11 count as a real difference (all in the sahih group) |
| 1b | Do Albani's sahih + da'if grades add up to the Riyad total? | **Done in v4.** His file annotates only 94 of 1,896 hadith; with the evidence ladder every Riyad hadith gets a grade (S 1,670, H 70, O 5, D 65, none 86 = 1,896) |
| 2 | Riyad as the base, against Mishkat and Ma'alim | **Done in v4** (normal and wide benchmark) |
| 3 | Ma'alim as the base, against Riyad and Mishkat | **Done in v4** (normal and wide benchmark, plus the hadith scope) |
| 4 | Mishkat as the base, against Riyad and Ma'alim | **Done in v4** (normal and wide benchmark, plus the hadith scope) |
| Stage 2 | Your Drive library: extra grading voices and the text of the source books | **Mostly done.** Read and used: the four Sunan (al-Risalah), Musnad Ahmad (al-Risalah), Albani's Sahih al-Jami' and Silsila Sahiha, Azami, Muqbil (two books), Suhaib, Mahir al-Fahl. **Not yet:** Bukhari and Muslim (the Drive files have no text layer), Hassani, Sahih Kutub Tisa (over the 10 MB download limit), Ma'alim by al-Shami, the PDF-only collections (Muqhim, Anani, Albani's Mawsu'a, Samih) |
| 5, 6, 7 | Adab al-Mufrad, Lu'lu wal-Marjan, Bulugh al-Maram | Not started (they use the v4 method as it stands) |

## How the groups are named in every table

| name | meaning |
| --- | --- |
| ALL | the whole book (every numbered entry) |
| S | sahih family (sahih, sahih li-ghayrihi, Sahihayn, Sahihayn inferred), combined grade = the most favourable of Albani and Arna'ut |
| H | hasan family (hasan, hasan li-ghayrihi, jayyid, hasan-sahih) |
| L | lenient group = S + H |
| D, O | da'if / mawdu' (D); other verdicts such as shadh, mixed, conditional grades (O); D' = D + O |
| U | no grade found |
| DOU | everything that is not L (D + O + U) |
| wide | the same groups, but a hadith takes the most favourable grade of Albani, Arna'ut **and** the extra voices (Azami, Muqbil, Suhaib, Mahir, Ma'alim's own grade); separate runs `*_wide` |

L + D' + U = the whole book, and the tables check it (461 or 462 reconciliation checks per run, plus 314 independent recounts in `scripts/hm_verify.py`; Phase 1: 42 checks and 30,427 recounts).

For every hadith of the base book the state against each other book is one of four: **IN** (same hadith, same Companion), **other Companion** (the wording matches but the Companion differs), **weaker** (only a weaker resemblance, unresolved) or **left out** (nothing comparable). **BROAD IN = IN + other Companion.** The strict (same-Companion) numbers and the broadened numbers always stand side by side.

## Phase 1 in numbers: the two Riyad editions and Albani's file

Under the wording rule you set ("at least one real wording difference is not always a real difference; at least 3 real wording differences count as a real difference; at least 4 count if 90% of the wording matches"):

| group (by combined grade) | hadith | shared by both editions | no wording difference | with wording differences | at least 1 real | at least 2 | at least 3 | at least 4 | **REAL by rule** |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| whole book | 1,896 | 1,892 | 1,525 | 367 | 294 | 68 | 19 | 10 | **11** |
| sahih S | 1,747 | 1,744 | 1,406 | 338 | 272 | 67 | 19 | 10 | 11 |
| hasan H | 74 | 73 | 62 | 11 | 8 | 0 | 0 | 0 | 0 |
| lenient L = S + H | 1,821 | 1,817 | 1,468 | 349 | 280 | 67 | 19 | 10 | 11 |
| da'if + other D' | 60 | 60 | 45 | 15 | 12 | 1 | 0 | 0 | 0 |
| ungraded U | 15 | 15 | 12 | 3 | 2 | 0 | 0 | 0 | 0 |

The 11 REAL hadith (al-Fahl numbers): 21, 416, 501, 542, 709, 970, 1294, 1445, 1617, 1866, 1867. The 19 with at least 3 real differences are in `outputs/v4/phase1/lists/real_differences_at_least_3.txt`. Every row is also given in the 16 categories and the completion cells P1 to P11 (report section 1a-2), and the grade pair of each hadith (Albani class / Arna'ut class) is in `phase1a_by_hadith.csv`.

Albani's own file (94 annotated hadith): class S 21, H 8, O 3, D 54, no label 8. Against Arna'ut's grade of the same 94 hadith, 16 lie on opposite sides of the lenient line. Which rung grades the Riyad hadith in the ladder: A2 (his Riyad file) 86, A3 (his Mishkat label) 1,276, A4 (Sahih al-Jami') 151, A5 (Silsila) 9, A1 (Sahihayn inferred) 288, no evidence 86.

## Phase 2 in numbers: Riyad (1,896 hadith) against Mishkat and Ma'alim

Grades (the combined voice is the most favourable of Albani and Arna'ut; strict sahih without li-ghayrihi is 1,724; they disagree on the class of 83 of the 1,779 hadith both graded):

| voice | S | H | O | D | U | L = S+H | D' = D+O |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Albani | 1,670 | 70 | 5 | 65 | 86 | 1,740 | 70 |
| Arna'ut | 1,693 | 96 | 4 | 57 | 46 | 1,789 | 61 |
| Combined (either) | 1,747 | 74 | 3 | 57 | 15 | 1,821 | 60 |

| state of the Riyad entry | in Mishkat, ALL | S | L | in Ma'alim, ALL | S | L |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| group size | 1,896 | 1,747 | 1,821 | 1,896 | 1,747 | 1,821 |
| IN (same Companion) | 1,597 | 1,465 | 1,535 | 1,263 | 1,223 | 1,256 |
| other Companion (text match) | 103 | 95 | 96 | 93 | 87 | 91 |
| weaker resemblance only | 63 | 63 | 63 | 59 | 52 | 55 |
| left out (nothing comparable) | 133 | 124 | 127 | 481 | 385 | 419 |
| **BROAD IN** | 1,700 | 1,560 | 1,631 | 1,356 | 1,310 | 1,347 |

Every AND with its OR ("left out of both" next to "left out of at least one"):

| region (Riyad entries) | ALL (1,896) | S (1,747) | L (1,821) |
| --- | ---: | ---: | ---: |
| in both Mishkat AND Ma'alim | 1,132 | 1,095 | 1,127 |
| in Mishkat OR Ma'alim (either) | 1,728 | 1,593 | 1,664 |
| broad IN in both | 1,262 | 1,217 | 1,253 |
| broad IN in either | 1,794 | 1,653 | 1,725 |
| clearly left out of both (AND) | 74 | 66 | 68 |
| clearly left out of at least one (OR) | 540 | 443 | 478 |
| in neither (not confirmed in either book) | 168 | 154 | 157 |
| missing from at least one | 764 | 652 | 694 |

After taking Riyad's hadith out: 4,771 of Mishkat's 6,283 numbered entries and 2,305 of Ma'alim's 3,373 blocks remain (4,570 and 2,207 if the other-Companion matches are removed too).

Verdict: neither book contains all of Riyad or all of its sahih hadith. Mishkat comes close (83.9% of the sahih hadith with the same Companion, 89.3% broadened; for the lenient group 84.3% and 89.6%), Ma'alim does not (70.0% and 75.0%; lenient 69.0% and 74.0%). With the wide benchmark the sahih group grows from 1,747 to 1,749 and L from 1,821 to 1,836; the picture does not change.

## Phases 3 and 4 in numbers

**Phase 3, Ma'alim as the base (3,373 blocks):**

| voice | S | H | O | D | U | L = S+H | D' = D+O |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Albani | 2,533 | 125 | 1 | 39 | 675 | 2,658 | 40 |
| Arna'ut | 2,757 | 291 | 10 | 98 | 217 | 3,048 | 108 |
| Combined (either) | 2,897 | 230 | 8 | 69 | 169 | 3,127 | 77 |

| state of the Ma'alim entry | in Riyad, ALL | S | L | in Mishkat, ALL | S | L |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| group size | 3,373 | 2,897 | 3,127 | 3,373 | 2,897 | 3,127 |
| IN (same Companion) | 1,068 | 1,027 | 1,063 | 2,273 | 2,073 | 2,207 |
| other Companion (text match) | 97 | 83 | 87 | 182 | 142 | 159 |
| weaker resemblance only | 130 | 118 | 123 | 182 | 149 | 163 |
| left out (nothing comparable) | 2,078 | 1,669 | 1,854 | 736 | 533 | 598 |
| **BROAD IN** | 1,165 | 1,110 | 1,150 | 2,455 | 2,215 | 2,366 |

| region (Ma'alim entries) | ALL (3,373) | S (2,897) | L (3,127) |
| --- | ---: | ---: | ---: |
| in both Riyad AND Mishkat | 950 | 913 | 946 |
| in Riyad OR Mishkat (either) | 2,391 | 2,187 | 2,324 |
| broad IN in both | 1,068 | 1,017 | 1,054 |
| broad IN in either | 2,552 | 2,308 | 2,462 |
| clearly left out of both (AND) | 652 | 456 | 516 |
| clearly left out of at least one (OR) | 2,162 | 1,746 | 1,936 |
| in neither (not confirmed in either book) | 982 | 710 | 803 |
| missing from at least one | 2,423 | 1,984 | 2,181 |

After taking Ma'alim's blocks out: 633 of Riyad's 1,896 hadith and 3,831 of Mishkat's 6,283 entries remain (538 and 3,516 if the other-Companion matches are removed too).

**Phase 4, Mishkat as the base (6,283 entries):**

| voice | S | H | O | D | U | L = S+H | D' = D+O |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Albani | 3,739 | 401 | 7 | 808 | 1,328 | 4,140 | 815 |
| Arna'ut | 3,800 | 592 | 24 | 857 | 1,010 | 4,392 | 881 |
| Combined (either) | 4,235 | 545 | 21 | 959 | 523 | 4,780 | 980 |

| state of the Mishkat entry | in Riyad, ALL | S | L | in Ma'alim, ALL | S | L |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| group size | 6,283 | 4,235 | 4,780 | 6,283 | 4,235 | 4,780 |
| IN (same Companion) | 1,512 | 1,329 | 1,418 | 2,452 | 2,169 | 2,310 |
| other Companion (text match) | 199 | 150 | 158 | 311 | 225 | 252 |
| weaker resemblance only | 360 | 229 | 272 | 371 | 248 | 275 |
| left out (nothing comparable) | 4,212 | 2,527 | 2,932 | 3,149 | 1,593 | 1,943 |
| **BROAD IN** | 1,711 | 1,479 | 1,576 | 2,763 | 2,394 | 2,562 |

| region (Mishkat entries) | ALL (6,283) | S (4,235) | L (4,780) |
| --- | ---: | ---: | ---: |
| in both Riyad AND Ma'alim | 989 | 933 | 971 |
| in Riyad OR Ma'alim (either) | 2,975 | 2,565 | 2,757 |
| broad IN in both | 1,189 | 1,099 | 1,144 |
| broad IN in either | 3,285 | 2,774 | 2,994 |
| clearly left out of both (AND) | 2,552 | 1,189 | 1,471 |
| clearly left out of at least one (OR) | 4,809 | 2,931 | 3,404 |
| in neither (not confirmed in either book) | 3,308 | 1,670 | 2,023 |
| missing from at least one | 5,294 | 3,302 | 3,809 |

After taking Mishkat's entries out: 299 of Riyad's 1,896 hadith and 1,100 of Ma'alim's 3,373 blocks remain (194 and 908 if the other-Companion matches are removed too). Of those 194, 188 are in the lenient group (185 sahih).

## Where to find what you asked for

| your request | where |
| --- | --- |
| 2026-11-25: lenient group, 16 categories with exact completion counts, each hadith's Albani / Arna'ut pair with the matn, every disagreement type counted | report sections 1 and 2 (grades, pair types, every disagreement type) and 5 (16 categories, completion cells) of every run; `master.csv` columns `pair`, `cat16_flags`, `cell`; the `lists/` files carry the pair and the 16-category flags per hadith; Phase 1 has the same tables for the editions |
| 2026-11-27: the Drive library as extra grading sources for every book | `docs/METHOD_V4.md` sections 4 to 6; report section 1b (voices: how many each one matches, agrees with, lifts or contradicts) and the `*_wide` runs; `lists/extra_voices_disagree_with_benchmark.txt` |
| 2026-11-30: all of Riyad next to the sahih of Riyad, a full analysis | column **ALL** in every table, the `all__*.txt` list files, the sheet `Master` of every workbook |
| 2026-11-30: match the hadith across Companions to broaden the IN, with both counts shown | rows "other Companion" and "BROAD IN" in the report; the `othercompanion_*` and `broad_*` lists |
| 2026-11-30: how good the INs are (100%, 90-99%, 80-89%, 70-79%, under 70% of the words; numbering agrees / differs with the text; Companion differs / same) | report section 4 and the files `in_quality_<book>.csv` (every matched pair with both texts side by side) |
| 2026-11-30: an OR count wherever an AND count exists | report section 3b (every pair, strict and broad) and section 3c; the `*_either` and `*_both` lists |

## Folder map

| path | content |
| --- | --- |
| `docs/STANDING_RULES.md` | your standing rules, in full, with the verbatim text of your messages |
| `docs/METHOD_V4.md` | **how every v4 number is produced**: ladders, voices, wide benchmark, sources, Phase 1, checks, limits, the erratum |
| `docs/METHOD_V3.md` | matching, the four states, the 16 categories, AND/OR, match quality (still valid for those parts) |
| `docs/DECISIONS_AND_OPEN_QUESTIONS.md` | 31 decisions taken, 13 open questions, known limits |
| `docs/PROCESS_LOG.md` | what was done, in order, with every problem found and how it was fixed |
| `docs/METHOD.md`, `docs/phase2_report.md`, `docs/CROSSCHECK_LEFT_OUT.md` | the first version (v1); kept for the audit trail, **superseded** |
| `docs/phase1a_editions_comparison_report.txt`, `docs/phase1b_albani_file_analysis.txt` | Phase 1a and 1b reports of v1 (v4 has its own in `outputs/v4/phase1/`) |
| `outputs/v4/phase1/` | Phase 1 (v4): `report.md`, `workbook.xlsx`, `phase1a_by_hadith.csv`, `phase1b_albani_file_94.csv`, `numbers.json`, `lists/` |
| `outputs/v4/phase2_riyad/`, `phase3_maalim/`, `phase4_mishkat/` | one folder per phase (see below) |
| `outputs/v4/*_hadith/` | Phases 3 and 4 for the "hadith" scope only (entries that open with a narrator) |
| `outputs/v4/*_wide/` | the three phases again with the wide benchmark (most favourable of Albani, Arna'ut and the extra voices) |
| `outputs/v3/`, `outputs/phase1/`, `outputs/phase2/` | v3 and v1 files, kept for the audit trail; **their grade columns are superseded by v4** |
| `scripts/` | the whole pipeline (see below) |
| `data/` | small numeric files (parse log, comparison summary, wording-rule numbers) |

Each phase folder in `outputs/v4/` holds:

| file | content |
| --- | --- |
| `report.md` | all tables (grades, voices, pair types, presence and AND/OR, quality of the matches, 16 categories and completion cells, remaining entries, checks) |
| `workbook.xlsx` | every table as a sheet, plus `Master` (one row per base entry) and `Disagreements` (Albani against Arna'ut) |
| `numbers.json` | every number of the report, machine readable |
| `master.csv` | one row per base entry: text, chapter, both scholars' grades with the evidence rung, extra voices, sources, 16-category flags, state / words matching / Companion / numbering against each target |
| `in_quality_<book>.csv` | every matched pair against that book with both texts, the two percentages, the Companion relation and the source numbers |
| `lists.tar.xz` and `lists_INDEX.md` | about 290 text files `<grade group>__<region>.txt` plus `INDEX.md` (open with 7-Zip, or `tar -xJf lists.tar.xz`); `lists_INDEX.md` lists every file. Each entry carries its text, its grade pair (Albani / Arna'ut), its sources, its 16-category flags and a match line. The `*_hadith` and `*_wide` folders hold the list index only |

## Scripts, in the order they ran

The scripts read and write under `/home/claude/work` and `/home/claude/outputs` (the v4 outputs were written to `/home/claude/outputs/v4/`). Change those paths to rerun elsewhere. The uploaded books and your Drive files are needed as input.

1. `html2txt.py`: HTML exports to page-delimited text. `dlmove.py`, `dlmove2.py`: move files downloaded from your Drive into the project cache.
2. `riyad_parse.py`, `mishkat_parse.py`, `maalim_parse.py`, `albani_parse.py`: parse each book into records.
3. `riyad_align.py`, `riyad_compare.py`, `phase1_outputs.py`, `phase1a_rule.py`: Phase 1a and 1b of v1.
4. `hm_build.py`, `hm_names.py`, `hm_sources.py`: comparable corpora, narrator names, source-book sets.
5. `hm_match.py` (six directions), `hm_classify.py`, `hm_tiers.py`, `hm_status.py`: text matching and the status of each hadith.
6. Grading evidence: `hm_sunan.py` (the four Sunan editions with the editors' footnote grades), `hm_sunan_match.py` (text-matches every Riyad, Mishkat and Ma'alim hadith to the Sunan narrations), **v4:** `hm_ahmad.py` and `hm_ahmad_match.py` (Musnad Ahmad, Arna'ut footnotes), `hm_tirmidhi2.py` (Tirmidhi al-Risalah footnotes), `hm_albani_coll.py` (Sahih al-Jami' and Silsila Sahiha), `hm_graders.py` (Azami, Muqbil, Suhaib, Mahir), `hm_match_collection.py` (generic text matcher with the "matn" mode used for all of these).
7. `hm_masters.py`: master tables for the three books (sources, grade evidence for both scholars, extra voices, classes S/H/O/D/U, wide benchmark).
8. Analysis: `hm_quality.py` (words matching, Companion relation, source numbering for every matched pair), `hm_engine.py` (the counting engine: grade groups, four states, every AND/OR region, 16 categories, remaining entries, lists, checks), `hm_report.py` (report.md and workbook.xlsx), `hm_run_phase.py` (runs one phase: `python3 -I hm_run_phase.py 2 riyad mishkat maalim`, `... 3 maalim riyad mishkat`, `... 4 mishkat riyad maalim`; add `hadith` for the hadith scope or `all wide_class` for the wide benchmark), `hm_phase1.py` (Phase 1 of v4).
9. Verification (independent of the engine): `hm_verify.py` (Phases 2 to 4) and `hm_verify_phase1.py` (Phase 1).
10. v1 only: `phase2_build.py` (also supplies the label reader `fam_label`, fixed in v4), `phase2_analyze.py`, `phase2_report.py`, `make_compact_tables.py`, `crosscheck_left_out.py`.
11. One-off checks and helpers: `probe_*.py`, `cmp_chapter_counts.py`, `profile_riyad.py`, `show_chapter.py`, `albani_overview.py`, `arnorm.py`. `hm_status_v1_backup.py` is the status module before the 2026-11-22 correction, kept for the audit trail.

## Things to know before quoting a number

- **v1 to v3 grade numbers are superseded** (the bug above, plus less evidence). Quote the v4 reports.
- Arna'ut's grading of Riyad rests on the Sunan and Ahmad footnotes and the Sahihayn inference, because the al-Risalah Riyad file has the text without footnotes: 46 Riyad hadith have no Arna'ut evidence (165 in v3).
- No complete Albani grading of Riyad exists online. His grade comes from the evidence ladder (`docs/METHOD_V4.md`, section 4); 86 Riyad hadith have none. In the combined view 15 Riyad hadith, 169 Ma'alim entries and 523 Mishkat entries remain ungraded.
- Albani's own sources disagree on 38 Riyad hadith (for example his Mishkat label against his Sahih al-Jami' grade); the ladder takes the first source in its order and the conflicts are listed in `lists/albani_source_conflicts.txt`.
- Matching is by text, not by printed number. "Weaker" is the only group that can still move into IN. Other-Companion matches are mostly looser in wording (in Phase 2, 81% of those in Mishkat and 94% of those in Ma'alim have under 70% of the words lining up), which is why they are a separate layer next to the strict IN.
- Source numbering exists only for Riyad against Ma'alim (Mishkat prints no Bukhari/Muslim numbers).
- Bukhari and Muslim membership still rests on the printed attributions, because your Drive files of those two books have no text layer. 24 Mishkat and 5 Ma'alim entries print no source at all (cell P11); Riyad has none.
- The readings that need your confirmation (the 16 categories, the grade classes, how the inclusion-only voices count, the wording rule, source numbering, which view is the headline, the percentage basis) are open questions in `docs/DECISIONS_AND_OPEN_QUESTIONS.md`. Every count that depends on them can be re-derived from `master.csv` without re-matching.
