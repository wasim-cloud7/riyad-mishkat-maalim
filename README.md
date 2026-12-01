# Riyad as-Saliheen, Mishkat al-Masabih and Ma'alim al-Sunnah: hadith mapping project

Question behind the project: are **Mishkat al-Masabih** and **Ma'alim al-Sunnah** "built on top of" **Riyad as-Saliheen**,
i.e. do they contain all of it, or at least all of its sahih hadith, and how much does each book hold beyond Riyad?
Phases 3 and 4 repeat the test with Ma'alim and then Mishkat as the base book.

Everything here is derived output (scripts, reports, tables, lists). The raw books you uploaded are **not** in this repository.
**This repository is public.** If you prefer the lists to be private, make the repository private in its GitHub settings.

Last update: 2026-12-01 (**v3**: all standing rules up to your message of 2026-11-30).
Your standing rules, in full and verbatim, are in [docs/STANDING_RULES.md](docs/STANDING_RULES.md).
The decisions taken so far and the **11 questions that still need you** are in [docs/DECISIONS_AND_OPEN_QUESTIONS.md](docs/DECISIONS_AND_OPEN_QUESTIONS.md).

## Status

| phase | question | status |
| --- | --- | --- |
| 1a | Are the two Riyad editions (al-Fahl, al-Arna'ut/al-Risalah) identical? | Done. F = 1,896 hadith, R = 1,892 real hadith. Under the wording rule you set, 11 of the 1,892 shared hadith count as a real difference. Not yet repeated with the lenient group and the 16 categories (Stage 2) |
| 1b | Do Albani's sahih + da'if grades add up to the Riyad total? | Gate failed (his file annotates only 94 of 1,896). Resolved by your approval of an evidence ladder, which v3 extends with Arna'ut's footnotes from the Sunan editions |
| 2 | Riyad as the base, against Mishkat and Ma'alim | **Done in v3** |
| 3 | Ma'alim as the base, against Riyad and Mishkat | **Done in v3** |
| 4 | Mishkat as the base, against Riyad and Ma'alim | **Done in v3** |
| Stage 2 | Your Drive library: extra grading voices (Albani's collections, Azami, Anani, Samih, Muqbil, Hassani, Muqhim, Mahir al-Fahl), the text of Bukhari, Muslim and Ahmad, PDFs without a text layer by vision | Not started |
| 5, 6, 7 | Adab al-Mufrad, Lu'lu wal-Marjan, Bulugh al-Maram | Not started |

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

L + D' + U = the whole book, and the tables check it (453 reconciliation checks per run, plus 257 independent recounts in `scripts/hm_verify.py`).

For every hadith of the base book the state against each other book is one of four: **IN** (same hadith, same Companion), **other Companion** (the wording matches but the Companion differs), **weaker** (only a weaker resemblance, unresolved) or **left out** (nothing comparable). **BROAD IN = IN + other Companion.** The strict (same-Companion) numbers and the broadened numbers always stand side by side.

## Phase 2 in numbers: Riyad (1,896 hadith) against Mishkat and Ma'alim

Grades (combined Albani / Arna'ut): S 1,690, H 80, O 3, D 56, U 67; L = 1,770, D' = 59. Albani alone: S 1,613, H 51, O 5, D 67, U 160. Arna'ut alone: S 1,628, H 71, O 2, D 30, U 165. They disagree on the class of 42 of the 1,638 hadith both of them graded (report section 2).

| state of the Riyad hadith | in Mishkat, ALL | in Mishkat, S | in Ma'alim, ALL | in Ma'alim, S |
| --- | ---: | ---: | ---: | ---: |
| group size | 1,896 | 1,690 | 1,896 | 1,690 |
| IN (same Companion) | 1,597 | 1,421 | 1,263 | 1,195 |
| other Companion (text match) | 103 | 88 | 93 | 83 |
| weaker resemblance only | 63 | 60 | 59 | 50 |
| left out (nothing comparable) | 133 | 121 | 481 | 362 |
| **BROAD IN** | 1,700 | 1,509 | 1,356 | 1,278 |

Every AND with its OR (what you asked for on 2026-11-30; "left out of both" and "left in either"):

| region | sahih Riyad (1,690) | all Riyad (1,896) |
| --- | ---: | ---: |
| in both Mishkat AND Ma'alim | 1,073 | 1,132 |
| in Mishkat OR Ma'alim (either) | **1,543** | 1,728 |
| broad IN in both | 1,187 | 1,262 |
| broad IN in either | 1,600 | 1,794 |
| clearly left out of both (AND) | **63** | 74 |
| clearly left out of at least one (OR) | 420 | 540 |
| in neither (not confirmed in either book) | 147 | 168 |
| missing from at least one | 617 | 764 |

The "57 left out of both" of the first version of Phase 2 is superseded: with Arna'ut's real gradings and the parser fixes the same count is 63 for sahih (64 for the lenient group L, 74 for the whole book).

After taking Riyad's hadith out: 4,771 of Mishkat's 6,283 numbered entries and 2,305 of Ma'alim's 3,373 blocks remain (4,570 and 2,207 if the other-Companion matches are removed too).

Verdict: neither book contains all of Riyad or all of its sahih hadith. Mishkat comes close (84% of the sahih hadith with the same Companion, 89% broadened), Ma'alim does not (71%, 76% broadened).

## Phases 3 and 4 in numbers

**Phase 3, Ma'alim as the base (3,373 blocks)**: S 2,661, H 206, O 7, D 70, U 429; L = 2,867, D' = 77.

| state of the Ma'alim entry | in Riyad, ALL | in Riyad, S | in Mishkat, ALL | in Mishkat, S |
| --- | ---: | ---: | ---: | ---: |
| IN (same Companion) | 1,068 | 998 | 2,273 | 1,990 |
| other Companion | 97 | 73 | 182 | 121 |
| weaker | 130 | 104 | 182 | 124 |
| left out | 2,078 | 1,486 | 736 | 426 |
| BROAD IN | 1,165 | 1,071 | 2,455 | 2,111 |

AND / OR for ALL (S): in both Riyad and Mishkat 950 (891); in either 2,391 (2,097); left out of both 652 (355); left out of either 2,162 (1,557).

**Phase 4, Mishkat as the base (6,283 entries)**: S 3,912, H 481, O 18, D 885, U 987; L = 4,393, D' = 903.

| state of the Mishkat entry | in Riyad, ALL | in Riyad, S | in Ma'alim, ALL | in Ma'alim, S |
| --- | ---: | ---: | ---: | ---: |
| IN (same Companion) | 1,512 | 1,283 | 2,452 | 2,081 |
| other Companion | 199 | 129 | 311 | 199 |
| weaker | 360 | 206 | 371 | 225 |
| left out | 4,212 | 2,294 | 3,149 | 1,407 |
| BROAD IN | 1,711 | 1,412 | 2,763 | 2,280 |

AND / OR for ALL (S): in both Riyad and Ma'alim 989 (911); in either 2,975 (2,453); left out of both 2,552 (1,036); left out of either 4,809 (2,665).

## Where to find what you asked for on 2026-11-30

| your request | where |
| --- | --- |
| all of Riyad next to the sahih of Riyad, a full analysis | column **ALL** in every table of every report, the `all__*.txt` list files, the sheet `Master` of every workbook |
| match the hadith across Companions (the same matn under another Companion) to broaden the IN, with both counts shown | rows "other Companion" and "BROAD IN" in report sections 3a to 3c; the `othercompanion_*` and `broad_*` lists |
| how good the INs are: 100%, 90-99%, 80-89%, 70-79%, under 70% of the words matching; same numbering with same text; different numbering with same text; same text with another Companion; same text with the same Companion | report section 4 and the files `in_quality_<book>.csv` (every matched pair with both texts side by side) |
| an OR count wherever an AND count exists ("left in either Mishkat or Ma'alim" next to "left out of both") | report section 3b (every pair, strict and broad) and section 3c; the `*_either` and `*_both` lists |

## Folder map

| path | content |
| --- | --- |
| `docs/STANDING_RULES.md` | your standing rules, in full, with the verbatim text of your messages |
| `docs/METHOD_V3.md` | how hadith are matched, the four states, the grade classes, the Arna'ut Sunan gradings, the 16 categories, the checks |
| `docs/DECISIONS_AND_OPEN_QUESTIONS.md` | 22 decisions taken, 11 open questions, known limits |
| `docs/PROCESS_LOG.md` | what was done, in order, with every problem found and how it was fixed |
| `docs/METHOD.md`, `docs/phase2_report.md`, `docs/CROSSCHECK_LEFT_OUT.md` | the first version (v1); kept for the audit trail, **superseded by v3** |
| `docs/phase1a_editions_comparison_report.txt`, `docs/phase1b_albani_file_analysis.txt` | Phase 1a and 1b reports |
| `outputs/v3/phase2_riyad/`, `phase3_maalim/`, `phase4_mishkat/` | one folder per phase (see below) |
| `outputs/v3/phase3_maalim_hadith/`, `phase4_mishkat_hadith/` | the same for the "hadith" scope only (entries that open with a narrator), without lists |
| `outputs/phase1/`, `outputs/phase2/` | v1 files (numbering crosswalk, wording differences, the 94 Albani entries, first Phase 2 lists); superseded where they overlap with v3 |
| `scripts/` | the whole pipeline (see below) |
| `data/` | small numeric files (parse log, comparison summary, wording-rule numbers) |

Each phase folder in `outputs/v3/` holds:

| file | content |
| --- | --- |
| `report.md` | all tables (grades, pair types, presence and AND/OR, quality of the matches, 16 categories and completion cells, remaining entries, checks) |
| `workbook.xlsx` | every table as a sheet, plus `Master` (one row per base entry) and `Disagreements` (Albani against Arna'ut) |
| `numbers.json` | every number of the report, machine readable |
| `master.csv` | one row per base entry: text, chapter, both scholars' grades with the evidence rung, sources, 16-category flags, state / words matching / Companion / numbering against each target |
| `in_quality_<book>.csv` | every matched pair against that book with both texts, the two percentages, the Companion relation and the source numbers |
| `lists.tar.xz` | about 290 text files `<grade group>__<region>.txt` plus `INDEX.md` (open with 7-Zip, or `tar -xJf lists.tar.xz`). Each entry carries its text, its grade pair (Albani / Arna'ut), its sources, its 16-category flags and a match line |

## Scripts, in the order they ran

The scripts read and write under `/home/claude/work` and `/home/claude/outputs` (the v3 outputs were written to `/home/claude/outputs/v2/`, the working-folder name, and are `outputs/v3/` here). Change those paths to rerun elsewhere. The uploaded books and your Drive files are needed as input.

1. `html2txt.py`: HTML exports to page-delimited text.
2. `riyad_parse.py`, `mishkat_parse.py`, `maalim_parse.py`, `albani_parse.py`: parse each book into records.
3. `riyad_align.py`, `riyad_compare.py`, `phase1_outputs.py`, `phase1a_rule.py`: Phase 1a and 1b.
4. `hm_build.py`, `hm_names.py`, `hm_sources.py`: comparable corpora, narrator names, source-book sets (`hm_sources.py` was patched in v3: "Masabih" and "Ma'alim al-Sunan" are no longer counted as source books).
5. `hm_match.py` (six directions), `hm_classify.py`, `hm_tiers.py`, `hm_status.py`: text matching and the status of each hadith.
6. v3 grading: `hm_sunan.py` (parses the four Sunan editions with the editors' footnote grades, 19,272 hadith), `hm_sunan_match.py` (text-matches every Riyad, Mishkat and Ma'alim hadith to the Sunan narrations), `hm_masters.py` (master tables for the three books: sources, grade evidence for both scholars, classes S/H/O/D/U).
7. v3 analysis: `hm_quality.py` (words matching, Companion relation, source numbering for every matched pair), `hm_engine.py` (the counting engine: grade groups, four states, every AND/OR region, 16 categories, remaining entries, lists, 453 checks per run), `hm_report.py` (report.md and workbook.xlsx), `hm_run_phase.py` (runs one phase: `python3 -I hm_run_phase.py 2 riyad mishkat maalim`, `... 3 maalim riyad mishkat`, `... 4 mishkat riyad maalim`, add `hadith` for the hadith scope).
8. `hm_verify.py`: independent recount from `master.csv` and `in_quality_*.csv` (does not import the engine).
9. v1 only: `phase2_build.py`, `phase2_analyze.py`, `phase2_report.py`, `make_compact_tables.py`, `crosscheck_left_out.py`.
10. One-off checks and helpers: `probe_*.py`, `cmp_chapter_counts.py`, `profile_riyad.py`, `show_chapter.py`, `albani_overview.py`, `arnorm.py`, `dlmove.py` (moves files downloaded from your Drive into the project cache). `hm_status_v1_backup.py` is the status module before the 2026-11-22 correction, kept for the audit trail.

## Things to know before quoting a number

- **v1 numbers are superseded.** The first Phase 2 (1,615 sahih, 57 left out of both, and so on) used Albani's evidence and the Sahihayn attribution only. v3 adds Arna'ut's real gradings (footnotes of the Sunan editions, read by text matching) and parser fixes. Quote the v3 reports.
- Arna'ut's grading of Riyad rests on the Sunan editions and the Sahihayn inference, because the al-Risalah file has the text without footnotes: 165 Riyad hadith have no Arna'ut evidence, and Tirmidhi's edition in your Drive has no Arna'ut grades.
- No complete Albani grading of Riyad was found online. His grade comes from the evidence ladder (`docs/METHOD_V3.md`); 160 Riyad hadith have none.
- Matching is by text, not by printed number. "Weaker" is the only group that can still move into IN. Other-Companion matches are mostly looser in wording (in Phase 2, 81% of those in Mishkat and 94% of those in Ma'alim have under 70% of the words lining up), which is why they are a separate layer next to the strict IN.
- Source numbering exists only for Riyad against Ma'alim (Mishkat prints no Bukhari/Muslim numbers).
- 31 Mishkat and 10 Ma'alim entries print no source at all (cell P11 of the completion check); Stage 2 resolves them by reading Bukhari, Muslim and Ahmad from your Drive.
- The readings that need your confirmation (the 16 categories, the grade classes, the wording rule, source numbering, which view is the headline, the percentage basis) are open questions 1 to 11 in `docs/DECISIONS_AND_OPEN_QUESTIONS.md`. Every count that depends on them can be re-derived from `master.csv` without re-matching.
