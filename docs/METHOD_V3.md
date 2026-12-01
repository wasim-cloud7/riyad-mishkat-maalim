# Method v3 (2026-12-01): how every number in the Phase 2, 3 and 4 reports is produced

v2 replaced the Phase 2 numbers of v1 (`docs/phase2_report.md`): Arna'ut's real gradings were read from the Sunan editions in your Drive, the lenient Sahih+Hasan group and the AND/OR regions were added, and the 16 source categories with their completion sums were added. v3 (your messages of 30 November) adds the whole book next to the sahih set everywhere, the broadened IN across Companions, the match-quality analysis (wording percentage, Companion, source numbering) and an OR next to every AND. `METHOD.md` still describes the text matching, which did not change.

## 1. Books and scope

| book | entries | note |
| --- | ---: | --- |
| Riyad as-Saliheen (al-Fahl numbering) | 1,896 | every entry is a hadith |
| Mishkat al-Masabih | 6,283 | 6,013 entries open with a narrator ("hadith" scope) and 270 are continuations or notes |
| Ma'alim al-Sunnah | 3,373 | 3,354 "hadith" entries and 19 continuations |

Primary scope = **all** numbered entries (the numbers you see first). The **hadith** scope (entries that open with a narrator) is reported separately for Mishkat and Ma'alim (`*_hadith` folders).

## 2. Matching (unchanged) and the four states (v3)

Hadith are matched by text (idf-weighted retrieval plus a word-order check), never by printed numbers. Each hadith of a base book gets, against each other book, one of five statuses: IN_CONFIRMED, IN_PROBABLE, DIFF_COMPANION (the wording matches but the Companion differs), UNCERTAIN (weaker resemblance) or NOT_IN. All six directions are computed once and reused by every phase.

Reports show **four states** per target: **IN** = IN_CONFIRMED or IN_PROBABLE (same Companion, or the Companion could not be read on one side); **other Companion** = DIFF_COMPANION; **weaker** = UNCERTAIN; **left out** = NOT_IN. The strict view (v2 numbers) treats "other Companion" and "weaker" together as unresolved; the **broadened IN = IN + other Companion**. Both views are reported side by side everywhere. The other-Companion matches are a matn-family layer: sampled pairs (same text told by different Companions: "no eye has seen", "whoever gives respite to an insolvent", "Allah curses the woman who attaches hair", ...) are genuine, but most are looser in wording than the same-Companion INs (see section 7b), so the broadened IN is a family count and not proof of one narration.

## 3. Grades

Two voices, each on its own evidence ladder, then combined.

| voice | rung | evidence |
| --- | --- | --- |
| Albani | A2 | his label in the Albani Riyad file (94 hadith) or, for Mishkat entries, the label on the matched Riyad hadith |
| Albani | A3 | his label printed on the Mishkat entry (or on the matched Mishkat entry) |
| Albani | A1 | Bukhari and/or Muslim attribution (Sahihayn inferred) |
| Albani | A0 | no evidence |
| Arna'ut | N2 | his footnote in the Arna'ut Sunan editions (Abu Dawud, Ibn Majah, Nasa'i) on the text-matched narration; the most favourable of the matches decides; a weak match is accepted only if the matched book is in the entry's own sources |
| Arna'ut | N1 | Bukhari and/or Muslim attribution (Sahihayn inferred) |
| Arna'ut | N0 | no evidence |

- If a rung is missing the next one is used. **Combined = the most favourable of the two voices** (your rule: if either calls it sahih it is sahih). Ranking: sahih family 5, hasan family 4, other 3, da'if 2, mawdu' 1; ungraded does not count.
- **Classes.** S = sahih, sahih li-ghayrihi, Sahihayn, Sahihayn-inferred. H = hasan, hasan li-ghayrihi, jayyid, hasan-sahih. O (other verdicts) = shadh, mixed, sahih mursal, conditional grades, "muhtamal tahsin" and similar. D = da'if, mawdu'. U = ungraded. **L = S + H** (the lenient group), **D' = D + O**, and **L + D' + U = the whole book** (checked in every table).
- **Strict sahih** (S without li-ghayrihi) is reported next to S.
- The **pair** (Albani class / Arna'ut class) is printed with every hadith and counted in the pair matrix; named disagreement types are counted separately (S/D, D/S, H/D, D/H, S/H, H/S, anything with "other").
- `arnaut_internal_conflict` flags the hadith where his Sunan footnote is lower than the Sahihayn inference (kept sahih because the Sahihayn rung is sahih).
- Tirmidhi's own verdict (the Bashar edition has no editor grades) and Ma'alim's own printed grade are kept as separate "extra voices" and are not part of the benchmark.
- Mahir al-Fahl does not grade systematically; his remarks are not a voice.

## 4. Arna'ut's Sunan gradings

The four Sunan editions in your Drive were parsed from their page-delimited text: **19,272 hadith** (Abu Dawud 5,232 of 5,274; Ibn Majah 4,337 of 4,341; Nasa'i 5,757 of 5,758; Tirmidhi 3,946 of 3,956). Each hadith's footnotes were classified (sahih, sahih li-ghayrihi, hasan, hasan li-ghayrihi, jayyid, da'if, mawdu', mawquf, conditional, "rijal thiqat" and so on; late "li-ghayrihi" upgrades applied) and the first grade-bearing footnote is the hadith's grade; the best and worst footnote grades are stored. Each entry of Riyad, Mishkat and Ma'alim was matched to the Sunan hadith by text (strong / medium / weak / anchor strength).

## 5. Source books

Every entry gets a set of source groups: **B** Bukhari, **M** Muslim, **4S** the four Sunan (Abu Dawud, Tirmidhi, Nasa'i, Ibn Majah), **MA** Musnad Ahmad, **MW** the Muwatta of Malik, **OB** other books (Darimi, Hakim, Bayhaqi, Tabarani, Ibn Hibban, Ibn Khuzayma, Daraqutni, Sharh al-Sunnah and others).

- **Riyad**: Nawawi's attribution at the end of each hadith plus al-Fahl's takhrij footnotes (the six-book codes come only from these), plus the attributions printed on the matched Mishkat and Ma'alim entries for the non-six books.
- **Mishkat**: the attribution phrases of the entry ("رواه", "أخرجه", "متفق عليه", "وفي رواية لـ", "وزاد", "وكذا", "هكذا في", "لم أجد ... إلا في ..."), read sentence by sentence so a phrase never bleeds into the next sentence or into a quoted wording; plural phrases ("رواهما", "رواه البيهقي الأحاديث الأربعة") cover the previous entries; continuation entries that open with a book name or say "عن X" take that name; continuation entries with no source of their own take the previous entry's sources (flag `src_inherited`); Bukhari ta'liq quotations ("وعن البخاري تعليقا") get source B and are never treated as Sahihayn musnad narrations (flag `b_taliq`, 3 entries). If an entry still has no source its matched Riyad/Ma'alim entry supplies it (flag `src_from_matches_only`).
- **Ma'alim**: the printed reference codes (خ م د ت ن جه مي حم ك هق حب ط مه مخ) and flags (ق = Bukhari and Muslim).
- **Entries with no recorded source** (cell P11) are reported as such: Mishkat 31, Ma'alim 10, Riyad 0 (all entries).

## 6. The 16 categories (my reading, to be confirmed) and the completion cells

With the group set G of an entry:

| category | meaning |
| --- | --- |
| B.O, M.O, 4S.O, MA.O, MW.O, OB.O | G is exactly that one group |
| B, M, 4S, MA, MW, OB | the group is in G and G has at least one more group |
| BMAO | G = {B, M} (muttafaq 'alayh and nothing else) |
| BMA | B and M are in G and G has at least one more group |
| B.P.M.O | G is a subset of {B, M} (Bukhari and/or Muslim, nothing else) |
| B.P.M | B or M is in G and G has at least one more group |

Because the 16 overlap, **11 disjoint completion cells** are printed under them; they always add to the size of the set: P1 B.O, P2 M.O, P3 BMAO, P4 4S.O, P5 MA.O, P6 MW.O, P7 OB.O, P8 BMA, P9 exactly one of Bukhari/Muslim plus other group(s), P10 neither Bukhari nor Muslim and two or more other groups, P11 no source recorded. They are given for the whole book and for each grade group (S, H, L, D', U, D'+U).

## 7. Regions, AND and OR

For each grade group (ALL, S, H, L, D, O, D', U, DOU) and each pair of target books Y and Z the report gives, for the strict view and the broadened view: in, left out (clear), other Companion and weaker against Y and against Z; **every AND with its OR**: in both / in either, left out of both / of either, unresolved in both / in either, "not confirmed in either" (in neither) / "missing from at least one" (= group size - in both), other-Companion in both / in either; in Y only, in Z only; the 3x3 grid (IN/OUT/UNRES) and a 4x4 grid (IN / other Companion / weaker / left out). The identities |Y or Z| = |Y| + |Z| - |both|, in_both + Y_only + Z_only + neither = size, in + other Companion + weaker + left out = size and the broad versions are checked for every group.

### 7b. Quality of the matches (v3)

For every matched pair (`hm_quality.py`): **words matching** = 2 x matched words / (words of both narrations), difflib on the first 260 words of each narration (100% = identical wording); **shorter text found** = matched words / words of the shorter narration (100% = a pure excerpt, which catches abridged and extended narrations); **relation** = identical (100% both ways), excerpt (shorter 95%+ inside the longer), close (70%+ of all words line up), looser. Bands: 100%, 90-99%, 80-89%, 70-79%, under 70%. **Companion**: same, not readable on one side, other, or "via kin" (names differ but one entry names its Companion only through his son or grandson, "from his father / his grandfather", so it may be the same Companion; 0 to 19 pairs per direction). **Source numbers** = the Bukhari/Muslim numbers (and D, T, N, J, Ahmad, Hakim, Ibn Hibban numbers when both sides have the same code) printed by Riyad (al-Fahl's takhrij footnotes) and by Ma'alim (its reference codes); "agree" = at least one shared Bukhari/Muslim number (or shared number of another code when no Bukhari/Muslim number is on both sides), "differ" = numbers on both sides and none shared, "no comparable numbers" = one side prints none. Mishkat prints no source numbers, so numbering exists only for Riyad against Ma'alim. The status itself was decided on rare-word-weighted overlap, so a few IN pairs (for instance an anchor match on a different narration) show a modest percentage. Every matched pair, with both texts and all measures, is in `in_quality_<book>.csv`.

## 8. Remaining entries

The entries of each other book that have no counterpart (IN, probable included) in the base book, split by grade group; a strict variant (confirmed only) and, in v3, a **broad variant** that also removes the other-Companion matches.

## 9. Checks

- 453 reconciliation checks per run (grades add up, L + D' + U = total, regions and their identities, four states, AND/OR counterparts, quality bands and relations add up to the pair counts, completion cells, source totals, remaining entries); all pass in every run.
- `scripts/hm_verify.py` recounts the 16 categories, the grade groups, the four states, every AND/OR region (strict and broad), the word-match bands and the Companion relations from `master.csv` and `in_quality_*.csv` with separate code and compares them with `numbers.json`; 257 independent comparisons pass for all five runs.

## 10. Known limits

- Albani's grade for Riyad hadith outside his 94-hadith file rests on the Sahihayn rung or the matched Mishkat label (160 Riyad hadith have no Albani evidence); Arna'ut's grade rests on Sunan footnotes and Sahihayn inference. 67 Riyad hadith have no evidence from either voice.
- Tirmidhi: the Drive edition has no Arna'ut grades, so Arna'ut's voice is missing for hadith found only in Tirmidhi (and in Musnad Ahmad, whose files are not yet read).
- Mishkat attribution comes from the printed text; a few entries print none (P11). Reading Bukhari and Muslim themselves from your Drive would let membership in Bukhari/Muslim be checked by text for every entry.
- Placement of unusual verdicts (shadh, mursal, "layyin", jayyid, hasan-sahih, conditional) is a default (see decisions).
- Other-Companion matches are mostly looser than same-Companion INs (about 80% or more of them have under 70% of the words lining up), so the broadened IN is a text-family count; read the bands next to it.
- Source numbering can be compared only for Riyad against Ma'alim. "Differ" usually means the two books cite different narrations of the same hadith (or different numbering editions); each pair is listed with both numbers.
- The Companion test reads narrator names; entries that name only a Tabi'i ("from his father") are marked "via kin" and may be the same Companion.

## 11. Files of a run

`report.md` (all tables), `workbook.xlsx` (every table, the Master sheet and the Disagreements sheet), `numbers.json` (every number), `master.csv` (one row per base entry with grades, sources, states, percentages, Companion and numbering relations), `in_quality_<book>.csv` (every matched pair with both texts), `lists/` (about 290 text files named `<group>__<region>.txt` plus `INDEX.md`; groups: all, sahih, hasan, sahih+hasan, daif+other, ungraded, daif+other+ungraded; regions as in INDEX.md, including `othercompanion_*` and `broad_*`). The lists are archived as `lists.tar.xz` in the repository (open with 7-Zip, or `tar -xJf lists.tar.xz`); the same files were sent in the chat as `lists.zip`.
