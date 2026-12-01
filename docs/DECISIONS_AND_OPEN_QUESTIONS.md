# Decisions and open questions (updated 2026-12-01, v3)

Your standing rules, in full, are in `STANDING_RULES.md`. This file lists the decisions that were taken to apply them, who took each one, and what still needs you.

## Decisions taken

| # | decision | by | date |
| ---: | --- | --- | --- |
| 1 | Benchmark = sahih per Albani and/or Arna'ut (either is enough); Arna'ut's grading counts like Albani's | you | 2026-11-22 |
| 2 | Evidence ladder for Albani's grade: Sahihayn attribution, his label in the Riyad file, his label on the matching Mishkat entry, else "ungraded" | you (approved) | 2026-11-22 |
| 3 | Wording rule read as: a real difference needs at least 3 real wording differences when the texts match less than 90%, and at least 4 when they match 90% or more (the full grid is in the Phase 1a report so any other reading can be read off) | assistant (please confirm) | 2026-11-23 |
| 4 | F (al-Fahl, 1 to 1896, no gaps) is the master numbering | assistant | 2026-11-21 |
| 5 | Hadith are matched by text, not by printed number | assistant | 2026-11-21 |
| 6 | This repository holds derived files only, not the uploaded books; the Albani footnote column is cut to 200 characters | assistant | 2026-11-23 |
| 7 | Lenient group L = sahih family + hasan family (li-ghayrihi and similar included); D' = da'if + other verdicts; L + D' + U = whole book, checked in every table | you (rule), assistant (implementation) | 2026-11-25 |
| 8 | AND / OR regions for every grade group and every pair of target books (in both, in either, left out of both, left out of either, in one not the other, unresolved, 3x3 grids) | you (rule), assistant (list of regions) | 2026-11-25 |
| 9 | The 16 source categories read as: X.O = in group X and in no other group; X = in X and in at least one other group; BMAO = in Bukhari and Muslim and nothing else; BMA = in Bukhari and Muslim and at least one more; B.P.M.O = in Bukhari and/or Muslim and nothing else; B.P.M = in Bukhari and/or Muslim plus another group. Six groups: B, M, 4S (Abu Dawud, Tirmidhi, Nasa'i, Ibn Majah), MA (Ahmad), MW (Muwatta), OB (everything else) | assistant (please confirm) | 2026-11-29 |
| 10 | Completion cells P1 to P11 added so that the categories add up to the set (the 16 overlap each other); P11 = no source recorded | assistant | 2026-11-29 |
| 11 | Arna'ut's grade for a Riyad, Mishkat or Ma'alim entry is the first grade-bearing footnote of the matching Sunan narration (strong or medium text match; a weak match only if that book is in the entry's own sources); where several Sunan narrations match, the most favourable decides; the best and worst footnote are stored | assistant | 2026-11-28 |
| 12 | Grade classes: sahih, sahih li-ghayrihi, Sahihayn and Sahihayn-inferred = S (strict sahih excludes li-ghayrihi); hasan, hasan li-ghayrihi, jayyid, hasan-sahih = H; shadh, mixed, sahih mursal, conditional grades ("if the narrator is the one", "muhtamal tahsin") and similar = O; da'if and mawdu' = D; no grade found = U | assistant (please confirm) | 2026-11-28 |
| 13 | Ma'alim's own printed grade and Tirmidhi's own verdict are kept as separate extra voices; they are not part of the benchmark | assistant | 2026-11-28 |
| 14 | "Masabih" (al-Baghawi's own book) and "Ma'alim al-Sunan" (al-Khattabi) are not counted as source books of an entry | assistant | 2026-11-29 |
| 15 | Bukhari ta'liq quotations in Mishkat count as source B but not as Sahihayn evidence for grading (3 entries) | assistant | 2026-11-29 |
| 16 | Scope "all numbered entries" is the primary scope (6,283 Mishkat, 3,373 Ma'alim); the "hadith" scope (entries that open with a narrator) is reported next to it in `*_hadith` folders | assistant | 2026-11-28 |
| 17 | Broadened IN = IN (same Companion, confirmed or probable) + "other Companion" (status DIFF_COMPANION: the wording matches but the Companion differs). Both numbers are shown side by side everywhere; the strict (same-Companion) numbers stay the headline | you (rule), assistant (definition) | 2026-12-01 |
| 18 | Match quality of a pair: "words matching" = 2 x matched words / (words of both narrations) and "shorter text found" = matched words / words of the shorter narration (difflib on the first 260 words of each narration); bands 100%, 90-99%, 80-89%, 70-79%, under 70% | assistant (please confirm) | 2026-12-01 |
| 19 | "Source numbering" read as the Bukhari/Muslim hadith numbers (and the numbers of Abu Dawud, Tirmidhi, Nasa'i, Ibn Majah, Ahmad, Hakim, Ibn Hibban when both sides carry the same code) printed by Riyad (al-Fahl's takhrij) and Ma'alim; Mishkat prints none, so numbering is compared only for Riyad against Ma'alim | assistant (please confirm) | 2026-12-01 |
| 20 | Companion relation: same / not readable on one side / other / "via kin" (one entry names its Companion only through a son or grandson, "from his father"; possibly the same Companion). The via-kin pairs are counted with the other-Companion matches | assistant | 2026-12-01 |
| 21 | Every AND count has its OR counterpart: in both / in either, left out of both / of either, unresolved in both / in either, in neither / missing from at least one, other-Companion in both / in either; in the strict and the broadened view | you (rule), assistant (list of pairs) | 2026-12-01 |
| 22 | The whole book (ALL) is analysed next to the sahih set in every table, 16-category profile and list (`all__...` files) | you (rule) | 2026-12-01 |

## Open: needs you

1. **The 16 categories (decision 9).** Tell me if any definition should read differently, for example if "B" should mean "in Bukhari, whether or not elsewhere" (I read it as "in Bukhari and also elsewhere" because you paired it with B.O = Bukhari only). If you prefer the other reading, all counts can be re-derived from `master.csv` without re-matching: B(any) = B.O + B(with others).
2. **Grade classes (decision 12).** The placement of shadh, mursal, jayyid, hasan-sahih and the conditional grades is my default. Tell me if any should move (for example jayyid to sahih, or the conditional grades to da'if).
3. **Footnoted Arna'ut edition of Riyad.** The al-Risalah file has the text without his footnotes, so his side rests on the Sunan editions and the Sahihayn inference; 165 Riyad hadith have no Arna'ut evidence. If the footnoted Riyad edition is in your Drive library (or you can add it) his grade can be read for every hadith. Stage 2 will also read the Musnad Ahmad edition from your Drive.
4. **Two grading conflicts** (Albani's explicit label against a Bukhari/Muslim attribution). Both stay sahih in the combined count because the Sahihayn side is sahih: F#947 (Amr ibn al-As, "when you bury me ...", Muslim; Albani: da'if) and F#1021 (Abu al-Darda, the first ten verses of al-Kahf; Albani: first narration sahih, second shadh).
5. **Wording rule.** Confirm the reading in decision 3, or tell me another.
6. **Repository visibility.** The repository is public. Make it private in GitHub settings if you prefer.
7. **Extra grading voices (Stage 2).** Your "Sahih Hadith" folder holds collections by Albani (Sahih al-Jami', Silsila Sahiha, Mawsu'a), Azami, Anani, Samih, Muqbil, Hassani, Muqhim, Mahir al-Fahl's Muntakhab and others. Proposal: keep Albani + Arna'ut as the benchmark in every table, add each extra scholar as its own column, and add a "wide benchmark" (the most favourable of all voices) next to it. Say if you want the wide benchmark to replace the main one instead.
8. **Entries with no recorded source.** 31 Mishkat and 10 Ma'alim entries print no source at all (cell P11). Reading Bukhari, Muslim and Ahmad from your Drive will let me look them up by text.
9. **Source numbering (decision 19).** Is "the source numbering" the Bukhari/Muslim numbers printed in Riyad's takhrij and in Ma'alim? If you meant something else (for example the numbering of Mishkat or of the printed Riyad editions), say which and I will re-derive it from `master.csv`.
10. **Which view is the headline?** The tables lead with the strict (same-Companion) IN and show the broadened IN beside it. Other-Companion matches are mostly looser in wording (about 80% or more of them have under 70% of the words lining up), so I kept them as a separate family layer. Say if the broadened IN should lead instead, or if a still wider family layer (lower similarity across Companions) should be added.
11. **Wording bands (decision 18).** The bands count plain words of the two narrations. If you want the percentage on another basis (for example whole entries including the takhrij lines, or rare-word weighted), say so.

## Known limits (not questions)

- Matching is by text; the "unresolved" group is the only one that can still move into "in" (see METHOD.md and CROSSCHECK_LEFT_OUT.md).
- Tirmidhi's Drive edition has no Arna'ut grades, so Arna'ut's voice is missing where a hadith is only in Tirmidhi.
- Nasa'i's numbering differs between editions; matching is by text, so this does not affect the counts.
- Musnad Ahmad membership comes from the printed attributions until the Ahmad edition from your Drive has been read.

## Next

Stage 2: read the Bukhari, Muslim, Musnad Ahmad and Sahih Hadith collections from your Drive (PDFs without a text layer by vision), add each grader as a column, resolve the P11 entries, re-run Phases 2 to 4, then Phase 1 with the lenient group and the 16 categories, then the future phases (Adab al-Mufrad, Lu'lu wal-Marjan, Bulugh al-Maram).
