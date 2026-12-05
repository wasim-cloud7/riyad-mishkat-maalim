# Process log

What was done, in order, and every problem found with how it was handled. Dates are the session dates (Asia/Karachi / America/New_York overlap).

## 2026-11-19 / 20: Phase 1

1. Unpacked `riyad_azkar_mishkat_shamail.zip` and listed every file: two Riyad as-Saliheen editions (al-Fahl; al-Risalah / Arna'ut), Albani's tahqeeq file for Riyad, Mishkat al-Masabih (three files), the Ma'alim text, plus Nawawi's Adhkar and Tirmidhi's Shama'il files (not used in this project).
2. Converted the HTML exports to page-delimited text, keeping page numbers and footnotes (`html2txt.py`).
3. Split F and R into chapters and hadith (F: 372 chapters, 1,896 hadith; R: 372 chapters, 1,893 blocks) (`riyad_parse.py`).
4. Aligned F and R by text, chapter by chapter, then once across chapters for leftovers (`riyad_align.py`); compared every aligned pair word by word and classified each difference (`riyad_compare.py`).
5. Parsed the Albani file into 99 entries (2 front-matter pages, 3 chapter-heading notes, 94 hadith pages), matched the 94 to F by text and measured how his numbering drifts (+1 to +9) (`albani_parse.py`). The gate "sahih + da'if add up to the Riyad total" failed: 22 sahih-type + 54 da'if = 76.
6. Wrote the Phase 1a and 1b reports (`phase1_outputs.py`) and the first Notion pages.

## 2026-11-21: Phase 2, first run

7. Parsed Mishkat (6,283 numbered entries: 6,013 open with a narrator, 270 are note or continuation lines) and Ma'alim (3,373 blocks: 3,354 open with a narrator).
8. Built comparable corpora, matched all six directions between the three books by text, derived the source-book sets, built the Phase 2 master table and analytics.
9. Opened the Notion decision page "how to define 'sahih according to Albani'" (recommended: the evidence ladder). The mapping does not depend on that answer, so it ran meanwhile.

## 2026-11-22: your standing rules arrived

10. Connectors added (Dropbox, GitHub, Notion, Ummah). Arna'ut's grading counts like Albani's; sahih if either says sahih. Per-scholar and combined counts, numbers must add up. Wording-difference rule for Phase 1a. Eight source-class counts. Evidence ladder approved. All rules apply to every phase. Exact wording is in `DECISIONS_AND_OPEN_QUESTIONS.md`.

## 2026-11-22 / 23: audit, correction, regeneration

11. A recall audit of the "left out" lists found two faults (see problems 11 and 12 below), fixed them, and recomputed all six directions. Sahih Riyad hadith clearly left out of Mishkat fell from 183 to 111, and out of Ma'alim from 392 to 335.
12. Applied the wording rule to the 1,892 shared Riyad hadith (`phase1a_rule.py`): 294 have at least one real wording difference in the body, 68 at least two, 19 at least three, 10 at least four; 11 meet the rule.
13. Regenerated every Phase 2 file and rewrote the report with the grading tables, source classes and overlaps (`phase2_build.py`, `phase2_analyze.py`, `phase2_report.py`). Checked: the grading tables add to 1,896 for each scholar and combined; the overlap matrix adds to 1,615; the source classes partition as stated.
14. Saved scripts, reports and lists to this repository; wrote the Notion pages and Dropbox copies.

## Problems found and how they were handled

| # | problem | effect | handling |
| ---: | --- | --- | --- |
| 1 | R's printed numbers are unreliable (13 typos, a +1 shift over F#456 to 854, two skipped numbers) | wrong pairing if matched by number | matched by text and sequence, never by printed number |
| 2 | F printed one chapter number wrongly (277 shown as 227) | chapter mismatch | chapters counted in order, not read from the print |
| 3 | F page markers and Qur'an references made 724 hadith look different | inflated differences | stripped before comparing; the real figure is 367 |
| 4 | Spelling conventions and attached connector letters inflated the differences | same | classified separately from real wording differences |
| 5 | Albani repeats some hadith | text matching could pick the wrong copy | containment score plus a position check; one manual placement (Albani #1700 placed at F#1691 and flagged) |
| 6 | Earlier-session faults: stale `classif.pkl` metrics; a regex boundary for "لمسلم"; cross-book Bukhari/Muslim evidence; Bukhari mu'allaq F#1013; a crosswalk filter | small count errors | each fixed when found, outputs regenerated |
| 7 | `phase1a_rule.py` assumed the wrong code for the body zone, so it returned empty results | no numbers | corrected the zone code |
| 8 | Section numbering clash in the Phase 1a report | two sections numbered 6 | the new section is numbered 7 |
| 9 | `phase2_report.py` had f-string quoting errors and a `%` formatting error | script crashed | fixed; two unsupported sentences in the draft were corrected |
| 10 | The Albani file is not a full grading | gate failed | evidence ladder, approved 2026-11-22 |
| 11 | Junk narrator names: Mishkat entries opening with "وعنه" (and from him) inherited names from note lines; Riyad entries opening with an ordinal ("الثامن: عنه") had no narrator | identical hadith treated as a different Companion, so wrongly "left out" | rewrote the name extractor (`hm_names.py`): ordinals skipped, carry-forward only from real named entries, Abu Dharr and Ali recognised |
| 12 | The same hadith in another narration (different wording, shorter or longer) scored low | wrongly "left out" | rescue rules R1 to R4 and one shared status for repeated Riyad hadith (`hm_status.py`) |
| 13 | Hand spot-checks suggested up to ~10% of the 111 clearly-left-out-of-Mishkat hadith might have a counterpart | uncertainty about the headline lists | systematic rare-word cross-check of the 111 and 335 (`docs/CROSSCHECK_LEFT_OUT.md`): no counterpart found; two same-topic neighbours noted (F#240, F#1634) |
| 14 | A report named `phase2_report.txt` instead of `.md` | wrong file name in a note | corrected in the repository, Dropbox and Notion |

## 2026-11-25 to 2026-11-29: v2 (your rules of 25 and 27 November)

15. Read your Google Drive library: found the Arna'ut-graded Sunan editions (Abu Dawud, Tirmidhi, Nasa'i, Ibn Majah) in "Siha Sitta" and parsed all four from the page-delimited text into per-hadith records with footnote grades (19,272 hadith: Abu Dawud 5,232 of 5,274; Ibn Majah 4,337 of 4,341; Nasa'i 5,757 of 5,758; Tirmidhi 3,946 of 3,956; Tirmidhi has no editor grades) (`hm_sunan.py`).
16. Matched every Riyad, Mishkat and Ma'alim entry to the Sunan hadith by text and took Arna'ut's footnote grade as his voice (rung N2), with Sahihayn inference as N1 (`hm_sunan_match.py`, `hm_masters.py`).
17. Built a generic counting engine for all standing rules (grade groups S, H, L, D', U; AND/OR regions; 16 source categories and completion cells; remaining entries; list files) and ran it for Phase 2 (Riyad base), Phase 3 (Ma'alim base) and Phase 4 (Mishkat base), each for "all" and, for Mishkat and Ma'alim, "hadith" scope (`hm_engine.py`, `hm_report.py`, `hm_run_phase.py`). 81 reconciliation checks per run, all passed.
18. Found 93 Mishkat entries with no recorded source and rewrote the Mishkat attribution parser (`hm_sources.py`): sentence-by-sentence reading, a longer verb list, plural coverage, continuation inheritance, ta'liq handling, a cross fallback. Cell P11 fell to Mishkat 31, Ma'alim 10, Riyad 0.
19. Independent recount of all 16 categories and the grade groups from each `master.csv` (`hm_verify.py`): passed for all five runs.
20. Renamed the list files to real book names (`sahih+hasan__in_mishkat.txt` and so on) and added `lists/INDEX.md`; saved your rules verbatim in `STANDING_RULES.md`.

### Problems found in this stretch and how they were handled

| # | problem | effect | handling |
| ---: | --- | --- | --- |
| 15 | Mishkat verb list lacked "أخرجه", "زاد", "وكذا", "للترمذي" as one word and had typos ("ماجهيييييي", "الدراقطني") | 93 entries with no source | verb list and name variants extended |
| 16 | First fix used a lookbehind that lost "برواية" attributions | about 40 "Sharh al-Sunnah / other" attributions lost | prefix letters allowed before "رواية" |
| 17 | The name "الخطيب" matched "الخطيب التبريزي" in page-header text | wrong "other books" source on entries 2222 and 4627 | name removed |
| 18 | Punctuation was stripped before sentence cutting, so a name after a verb bled into the next sentence | a negated "لا في كتاب الحميدي" counted as a source | sentences marked before normalisation |
| 19 | Cutting at « » split "رواه في «شرح السنة»" | lost attributions | only . : ; ؛ cut sentences |
| 20 | A negation guard on "لا / ولا" removed valid sources ("ولا ينام قلبي رواه الترمذي") | lost attributions | guard reduced to لم / ولم / ليس / وليس / لن and only for "found in" verbs |
| 21 | Head-name rule read "قال الإمام أحمد" and "مالك لا تطلب" as sources | false A / MAL | bare مسلم / أحمد / مالك are ignored as heads |
| 22 | "أبو عوانة" was read as an "other book" for Riyad 1431 | changed a Riyad stream | removed; Riyad streams verified unchanged |
| 23 | Early list files used Y / Z placeholders | hard to read | renamed with real book names plus INDEX.md |

## 2026-11-30 to 2026-12-01: v3 (your messages of 30 November)

21. Checked what the data supports for the new requests: the matching statuses already hold the other-Companion matches (DIFF_COMPANION), every matched pair has word-overlap metrics, and Bukhari/Muslim numbers exist for Riyad (al-Fahl's takhrij) and Ma'alim (reference codes) but not for Mishkat.
22. Wrote `hm_quality.py`: for every matched pair the word-match percentages (both texts / shorter text), the Companion relation and the source-number relation; saved in `quality_all.pkl`.
23. Extended the counting engine (`hm_engine.py`): four states per target (IN, other Companion, weaker, left out), broadened IN, the missing AND/OR counterparts (unresolved in both, missing from at least one, other-Companion in both / either), a 4x4 grid, AND/OR counts for the two scholars, quality tables per group, broad "remaining" entries, list files for the whole book and for the new regions, and `in_quality_<book>.csv` (every pair with both texts). Reports and workbooks rewritten (`hm_report.py`).
24. Re-ran Phases 2, 3 and 4 (all numbered entries) and the hadith-only versions of 3 and 4: 453 reconciliation checks each, no failure. Rewrote `hm_verify.py` to recount the 16 categories, grade groups, four states, all AND/OR regions, word-match bands and Companion relations independently from the CSV files: 257 comparisons, all pass.
25. Sampled 12 other-Companion pairs of Riyad against Mishkat by hand: nine were genuine text-family matches (the same words told by another Companion), one shared a supplication that sits inside a longer hadith, and two were same-Companion pairs where the Mishkat entry names the narrator's son ("Mutarrif from his father"). This led to the "via kin" Companion class.

### Problems found in this stretch

| # | problem | effect | handling |
| ---: | --- | --- | --- |
| 24 | Entries naming their Companion only through a son ("Mutarrif from his father") were read as "other Companion" | a same-Companion pair counted as other-Companion | new relation "via kin", counted with the other-Companion group but flagged (0 to 19 pairs per direction) |
| 25 | The label "100% (identical wording)" was printed for the "shorter text found" bands too | misleading | band labels now differ for the two measures |
| 26 | A rounded percentage in the CSV could straddle a band edge | independent recount could differ | the CSV also carries the unrounded fractions used for the bands |

## 2026-12-02 to 2026-12-05: v4 (Stage 2: your Drive library; your messages of 27 and 30 November)

26. Inventoried your Drive "Books" folder and downloaded what the connector allows (10 MB per file, text exports): the four Sunan (al-Risalah), Musnad Ahmad, Tirmidhi al-Risalah, Muwatta, Albani's Sahih al-Jami' and Silsila Sahiha, Azami, Muqbil (two books), Suhaib, Mahir al-Fahl's Muntakhab. The Bukhari and Muslim files turned out to be text-less shells and Sahih Kutub Tisa is over the download limit.
27. Parsed Musnad Ahmad (al-Risalah, 45 volumes, 27,617 of 27,647 hadith; 30 numbers missing) with the Sunan parser and footnote classifier (`hm_ahmad.py`) and matched Riyad, Mishkat and Ma'alim to it by text (`hm_ahmad_match.py`): Arna'ut rung N3.
28. Parsed the footnotes of Tirmidhi al-Risalah (4,300 numbered entries, `hm_tirmidhi2.py`) and joined them to the Sunan rung N2.
29. Parsed Sahih al-Jami' (8,205 entries) and the Silsila Sahiha (3,664 entries) (`hm_albani_coll.py`) and wrote the generic text matcher with a "matn" mode and an excerpt route (`hm_match_collection.py`): Albani rungs A4 and A5.
30. Parsed the grader collections (`hm_graders.py`): Azami 15,837, Muqbil 4,485 and 1,670, Suhaib 16,663, Mahir 48; matched them to the three books; read Suhaib's own definition of "sahih" before deciding how inclusion counts (decision 26).
31. Rebuilt the master tables (`hm_masters.py`): both ladders, the extra voices, the wide benchmark, the voice-derived sources, the classes.
32. Extended the counting engine, report, run and verify scripts for the voices and the wide benchmark; re-ran Phases 2, 3 and 4 (all numbered entries), the hadith scope of 3 and 4, and the three wide runs: 461 or 462 reconciliation checks each, no failure; `hm_verify.py` recounts 314 comparisons independently, all pass.
33. Wrote `hm_phase1.py`: Phase 1a, 1b and 1c rebuilt under L, D' and U, the 16 categories and the completion cells for every grade group; 42 checks, and `hm_verify_phase1.py` recounts 30,427 comparisons independently, all pass.
34. Compared v3 and v4: the matching counts are identical; the grade columns differ because of the extra evidence and the erratum (Riyad: S 1,690 to 1,747, ungraded 67 to 15; Ma'alim ungraded 429 to 169; Mishkat ungraded 987 to 523).
35. Persisted v4: scripts, outputs (list folders archived as `lists.tar.xz`), the docs, Notion and Dropbox; files sent to you in parts.

### Problems found in this stretch and how they were handled

| # | problem | effect | handling |
| ---: | --- | --- | --- |
| 27 | The label reader counted "sahih / hasan bi-shawahidihi" as da'if ("واه" inside "شواهد") | v1 to v3 grade columns wrong for Riyad F#471 and F#485 (D instead of S), 7 Mishkat labels and 1 Ma'alim row | whole-word match for "واه"; "li-shawahidihi, bi-shawahidihi, li-shahid, bi-ma qablahu" read as li-ghayrihi; erratum in `METHOD_V4.md` section 12; Phase 1b's own v1 report was not affected |
| 28 | When two voices had equal rank the combined family depended on list order | the strict-sahih flag was unstable (li-ghayrihi against plain sahih) | tie-break prefers the plain verdict (decision 27) |
| 29 | Suhaib's inclusion was first read as strict sahih | would have overstated strict sahih | his definition read: inclusion = lenient L; records marked "(ضعيف)" = da'if voice (decision 26) |
| 30 | Voice-derived sources were first added to every entry without its own source | changed 25 rows beyond the P11 entries | restricted to entries with no source at all (decision 28) |
| 31 | The "agrees with the benchmark" column was meaningless for inclusion-only voices | misleading column | redefined (the benchmark is also in L) |
| 32 | The Bukhari / Muslim audit against the codes of Suhaib and Sahih al-Jami' was noisy (their code lists are variant-specific) | would have produced false corrections | kept as a diagnostic column only (`bm_audit`) |
| 33 | Phase 1 table headings used raw bucket keys, and the column legend line too | hard to read | readable heading names, legend fixed |

### Environment limits met (for the audit trail)

- Google Drive downloads are limited to 10 MB per file; Bukhari and Muslim have no text layer; PDFs without text need vision.
- Notion cannot receive file uploads, so Notion holds pages and summaries and the files live in GitHub and Dropbox; Dropbox `create_file` is text only and does not overwrite, so each Dropbox document has a dated file name.
- The GitHub CLI token is invalid, but `git push` works; large pushes were split into three commits.
- Your usage limit was reached several times; work resumed from checkpoints (WIP scripts were committed before the outputs were regenerated).

## Still open

See `DECISIONS_AND_OPEN_QUESTIONS.md` (13 questions): the 16-category reading, grade-class placement, a footnoted Arna'ut Riyad edition, the two grading conflicts (F#947, F#1021), the wording rule, repository visibility, the wide benchmark as headline or not, entries with no recorded source, the meaning of "source numbering", the headline view, wording bands, how inclusion-only voices count, and the library items still missing (Bukhari and Muslim by vision, Sahih Kutub Tisa, Hassani, al-Shami, PDF-only collections).
