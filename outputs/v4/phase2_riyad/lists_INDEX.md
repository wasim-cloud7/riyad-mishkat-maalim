# Lists of phase 2: Riyad as base (Mishkat and Ma'alim as targets)

File name = <grade group>__<region>.txt.  Grade groups: sahih = sahih family (combined Albani/Arna'ut, either is enough); hasan = hasan family; sahih+hasan = lenient group L; daif+other = da'if and other verdicts (D'); ungraded = no grading found; daif+other+ungraded = D' + U. sahih+hasan + daif+other + ungraded = the whole book.
Regions: in_X / out_X / unres_X = found / clearly left out / unresolved against X; notin_X = out + unresolved; in_both = in Mishkat AND Ma'alim; in_either = in Mishkat OR Ma'alim; in_X_only = in X and not confirmed in the other; out_both = left out of both (AND); out_either = left out of at least one (OR); neither_confirmed = confirmed in neither (AND of 'not confirmed'); notin_either = not confirmed in at least one (OR); unres_either / unres_both = unresolved against at least one / against both.
Other Companion and BROAD regions (v3): othercompanion_X = the text matches in X but with another Companion (a text-family match); othercompanion_both / _either = in both / in at least one target; broad_in_X = IN with the same Companion OR text match with another Companion; broad_in_both (AND) / broad_in_either (OR); broad_in_X_only; broad_neither = in neither even broadly; broad_notin_X / broad_notin_either; broad_unres_X / _both / _either = weaker resemblance only after broadening. Group 'all' = the whole book (all grades). remaining_X_broad__... = entries of X left after also removing the other-Companion matches.
Every entry in every file carries a match line (words matching %, shorter text found %, Companion same / other, source numbers agree / differ) and the file's profile header (grade classes, 16 source categories, completion cells).
in_quality_<book>.csv (one level up) lists every matched pair with both texts side by side.

| file | grade group | region | hadith in file |
|---|---|---|---:|
| all__all.txt | whole book |  | 1896 |
| all__in_mishkat.txt | whole book | included in Mishkat | 1597 |
| all__out_mishkat.txt | whole book | left out of Mishkat (clear) | 133 |
| all__unres_mishkat.txt | whole book | unresolved vs Mishkat | 166 |
| all__notin_mishkat.txt | whole book | not confirmed in Mishkat (out + unresolved) | 299 |
| all__in_maalim.txt | whole book | included in Ma'alim | 1263 |
| all__out_maalim.txt | whole book | left out of Ma'alim (clear) | 481 |
| all__unres_maalim.txt | whole book | unresolved vs Ma'alim | 152 |
| all__notin_maalim.txt | whole book | not confirmed in Ma'alim (out + unresolved) | 633 |
| all__in_both.txt | whole book | AND: included in both Mishkat and Ma'alim | 1132 |
| all__in_either.txt | whole book | OR: included in Mishkat or Ma'alim (or both) | 1728 |
| all__in_mishkat_only.txt | whole book | in Mishkat, not confirmed in Ma'alim | 465 |
| all__in_maalim_only.txt | whole book | in Ma'alim, not confirmed in Mishkat | 131 |
| all__out_both.txt | whole book | AND of left-out: clearly left out of both | 74 |
| all__out_either.txt | whole book | OR of left-out: clearly left out of Mishkat or of Ma'alim | 540 |
| all__neither_confirmed.txt | whole book | AND: not confirmed in Mishkat and not confirmed in Ma'alim (confirmed in neither) | 168 |
| all__unres_either.txt | whole book | OR: unresolved against Mishkat or Ma'alim (or both) | 267 |
| all__unres_both.txt | whole book | AND: unresolved against both Mishkat and Ma'alim | 51 |
| all__notin_either.txt | whole book | OR: not confirmed in Mishkat or not confirmed in Ma'alim (at least one missing) | 764 |
| all__othercompanion_mishkat.txt | whole book | text matches in Mishkat but with another Companion | 103 |
| all__othercompanion_maalim.txt | whole book | text matches in Ma'alim but with another Companion | 93 |
| all__othercompanion_both.txt | whole book | AND: other-Companion text match in both Mishkat and Ma'alim | 36 |
| all__othercompanion_either.txt | whole book | OR: other-Companion text match in Mishkat or Ma'alim | 160 |
| all__broad_in_mishkat.txt | whole book | BROAD IN: in Mishkat (same Companion) or text match with another Companion | 1700 |
| all__broad_in_maalim.txt | whole book | BROAD IN: in Ma'alim (same Companion) or text match with another Companion | 1356 |
| all__broad_in_both.txt | whole book | BROAD AND: broad-IN in both Mishkat and Ma'alim | 1262 |
| all__broad_in_either.txt | whole book | BROAD OR: broad-IN in Mishkat or Ma'alim (or both) | 1794 |
| all__broad_in_mishkat_only.txt | whole book | broad-IN in Mishkat, not in Ma'alim even broadly | 438 |
| all__broad_in_maalim_only.txt | whole book | broad-IN in Ma'alim, not in Mishkat even broadly | 94 |
| all__broad_neither.txt | whole book | BROAD AND: in neither Mishkat nor Ma'alim even broadly | 102 |
| all__broad_notin_mishkat.txt | whole book | not broad-IN in Mishkat (left out + weaker resemblance) | 196 |
| all__broad_notin_maalim.txt | whole book | not broad-IN in Ma'alim (left out + weaker resemblance) | 540 |
| all__broad_notin_either.txt | whole book | BROAD OR: not broad-IN in Mishkat or not broad-IN in Ma'alim | 634 |
| all__broad_unres_mishkat.txt | whole book | weaker resemblance only in Mishkat (after broadening) | 63 |
| all__broad_unres_maalim.txt | whole book | weaker resemblance only in Ma'alim (after broadening) | 59 |
| all__broad_unres_both.txt | whole book | BROAD AND: weaker resemblance only in both | 10 |
| all__broad_unres_either.txt | whole book | BROAD OR: weaker resemblance only in Mishkat or Ma'alim | 112 |
| sahih__all.txt | sahih (S) |  | 1747 |
| sahih__in_mishkat.txt | sahih (S) | included in Mishkat | 1465 |
| sahih__out_mishkat.txt | sahih (S) | left out of Mishkat (clear) | 124 |
| sahih__unres_mishkat.txt | sahih (S) | unresolved vs Mishkat | 158 |
| sahih__notin_mishkat.txt | sahih (S) | not confirmed in Mishkat (out + unresolved) | 282 |
| sahih__in_maalim.txt | sahih (S) | included in Ma'alim | 1223 |
| sahih__out_maalim.txt | sahih (S) | left out of Ma'alim (clear) | 385 |
| sahih__unres_maalim.txt | sahih (S) | unresolved vs Ma'alim | 139 |
| sahih__notin_maalim.txt | sahih (S) | not confirmed in Ma'alim (out + unresolved) | 524 |
| sahih__in_both.txt | sahih (S) | AND: included in both Mishkat and Ma'alim | 1095 |
| sahih__in_either.txt | sahih (S) | OR: included in Mishkat or Ma'alim (or both) | 1593 |
| sahih__in_mishkat_only.txt | sahih (S) | in Mishkat, not confirmed in Ma'alim | 370 |
| sahih__in_maalim_only.txt | sahih (S) | in Ma'alim, not confirmed in Mishkat | 128 |
| sahih__out_both.txt | sahih (S) | AND of left-out: clearly left out of both | 66 |
| sahih__out_either.txt | sahih (S) | OR of left-out: clearly left out of Mishkat or of Ma'alim | 443 |
| sahih__neither_confirmed.txt | sahih (S) | AND: not confirmed in Mishkat and not confirmed in Ma'alim (confirmed in neither) | 154 |
| sahih__unres_either.txt | sahih (S) | OR: unresolved against Mishkat or Ma'alim (or both) | 246 |
| sahih__unres_both.txt | sahih (S) | AND: unresolved against both Mishkat and Ma'alim | 51 |
| sahih__notin_either.txt | sahih (S) | OR: not confirmed in Mishkat or not confirmed in Ma'alim (at least one missing) | 652 |
| sahih__othercompanion_mishkat.txt | sahih (S) | text matches in Mishkat but with another Companion | 95 |
| sahih__othercompanion_maalim.txt | sahih (S) | text matches in Ma'alim but with another Companion | 87 |
| sahih__othercompanion_both.txt | sahih (S) | AND: other-Companion text match in both Mishkat and Ma'alim | 36 |
| sahih__othercompanion_either.txt | sahih (S) | OR: other-Companion text match in Mishkat or Ma'alim | 146 |
| sahih__broad_in_mishkat.txt | sahih (S) | BROAD IN: in Mishkat (same Companion) or text match with another Companion | 1560 |
| sahih__broad_in_maalim.txt | sahih (S) | BROAD IN: in Ma'alim (same Companion) or text match with another Companion | 1310 |
| sahih__broad_in_both.txt | sahih (S) | BROAD AND: broad-IN in both Mishkat and Ma'alim | 1217 |
| sahih__broad_in_either.txt | sahih (S) | BROAD OR: broad-IN in Mishkat or Ma'alim (or both) | 1653 |
| sahih__broad_in_mishkat_only.txt | sahih (S) | broad-IN in Mishkat, not in Ma'alim even broadly | 343 |
| sahih__broad_in_maalim_only.txt | sahih (S) | broad-IN in Ma'alim, not in Mishkat even broadly | 93 |
| sahih__broad_neither.txt | sahih (S) | BROAD AND: in neither Mishkat nor Ma'alim even broadly | 94 |
| sahih__broad_notin_mishkat.txt | sahih (S) | not broad-IN in Mishkat (left out + weaker resemblance) | 187 |
| sahih__broad_notin_maalim.txt | sahih (S) | not broad-IN in Ma'alim (left out + weaker resemblance) | 437 |
| sahih__broad_notin_either.txt | sahih (S) | BROAD OR: not broad-IN in Mishkat or not broad-IN in Ma'alim | 530 |
| sahih__broad_unres_mishkat.txt | sahih (S) | weaker resemblance only in Mishkat (after broadening) | 63 |
| sahih__broad_unres_maalim.txt | sahih (S) | weaker resemblance only in Ma'alim (after broadening) | 52 |
| sahih__broad_unres_both.txt | sahih (S) | BROAD AND: weaker resemblance only in both | 10 |
| sahih__broad_unres_either.txt | sahih (S) | BROAD OR: weaker resemblance only in Mishkat or Ma'alim | 105 |
| hasan__all.txt | hasan (H) |  | 74 |
| hasan__in_mishkat.txt | hasan (H) | included in Mishkat | 70 |
| hasan__out_mishkat.txt | hasan (H) | left out of Mishkat (clear) | 3 |
| hasan__unres_mishkat.txt | hasan (H) | unresolved vs Mishkat | 1 |
| hasan__notin_mishkat.txt | hasan (H) | not confirmed in Mishkat (out + unresolved) | 4 |
| hasan__in_maalim.txt | hasan (H) | included in Ma'alim | 33 |
| hasan__out_maalim.txt | hasan (H) | left out of Ma'alim (clear) | 34 |
| hasan__unres_maalim.txt | hasan (H) | unresolved vs Ma'alim | 7 |
| hasan__notin_maalim.txt | hasan (H) | not confirmed in Ma'alim (out + unresolved) | 41 |
| hasan__in_both.txt | hasan (H) | AND: included in both Mishkat and Ma'alim | 32 |
| hasan__in_either.txt | hasan (H) | OR: included in Mishkat or Ma'alim (or both) | 71 |
| hasan__in_mishkat_only.txt | hasan (H) | in Mishkat, not confirmed in Ma'alim | 38 |
| hasan__in_maalim_only.txt | hasan (H) | in Ma'alim, not confirmed in Mishkat | 1 |
| hasan__out_both.txt | hasan (H) | AND of left-out: clearly left out of both | 2 |
| hasan__out_either.txt | hasan (H) | OR of left-out: clearly left out of Mishkat or of Ma'alim | 35 |
| hasan__neither_confirmed.txt | hasan (H) | AND: not confirmed in Mishkat and not confirmed in Ma'alim (confirmed in neither) | 3 |
| hasan__unres_either.txt | hasan (H) | OR: unresolved against Mishkat or Ma'alim (or both) | 8 |
| hasan__unres_both.txt | hasan (H) | AND: unresolved against both Mishkat and Ma'alim | 0 |
| hasan__notin_either.txt | hasan (H) | OR: not confirmed in Mishkat or not confirmed in Ma'alim (at least one missing) | 42 |
| hasan__othercompanion_mishkat.txt | hasan (H) | text matches in Mishkat but with another Companion | 1 |
| hasan__othercompanion_maalim.txt | hasan (H) | text matches in Ma'alim but with another Companion | 4 |
| hasan__othercompanion_both.txt | hasan (H) | AND: other-Companion text match in both Mishkat and Ma'alim | 0 |
| hasan__othercompanion_either.txt | hasan (H) | OR: other-Companion text match in Mishkat or Ma'alim | 5 |
| hasan__broad_in_mishkat.txt | hasan (H) | BROAD IN: in Mishkat (same Companion) or text match with another Companion | 71 |
| hasan__broad_in_maalim.txt | hasan (H) | BROAD IN: in Ma'alim (same Companion) or text match with another Companion | 37 |
| hasan__broad_in_both.txt | hasan (H) | BROAD AND: broad-IN in both Mishkat and Ma'alim | 36 |
| hasan__broad_in_either.txt | hasan (H) | BROAD OR: broad-IN in Mishkat or Ma'alim (or both) | 72 |
| hasan__broad_in_mishkat_only.txt | hasan (H) | broad-IN in Mishkat, not in Ma'alim even broadly | 35 |
| hasan__broad_in_maalim_only.txt | hasan (H) | broad-IN in Ma'alim, not in Mishkat even broadly | 1 |
| hasan__broad_neither.txt | hasan (H) | BROAD AND: in neither Mishkat nor Ma'alim even broadly | 2 |
| hasan__broad_notin_mishkat.txt | hasan (H) | not broad-IN in Mishkat (left out + weaker resemblance) | 3 |
| hasan__broad_notin_maalim.txt | hasan (H) | not broad-IN in Ma'alim (left out + weaker resemblance) | 37 |
| hasan__broad_notin_either.txt | hasan (H) | BROAD OR: not broad-IN in Mishkat or not broad-IN in Ma'alim | 38 |
| hasan__broad_unres_mishkat.txt | hasan (H) | weaker resemblance only in Mishkat (after broadening) | 0 |
| hasan__broad_unres_maalim.txt | hasan (H) | weaker resemblance only in Ma'alim (after broadening) | 3 |
| hasan__broad_unres_both.txt | hasan (H) | BROAD AND: weaker resemblance only in both | 0 |
| hasan__broad_unres_either.txt | hasan (H) | BROAD OR: weaker resemblance only in Mishkat or Ma'alim | 3 |
| sahih+hasan__all.txt | lenient = sahih + hasan (L) |  | 1821 |
| sahih+hasan__in_mishkat.txt | lenient = sahih + hasan (L) | included in Mishkat | 1535 |
| sahih+hasan__out_mishkat.txt | lenient = sahih + hasan (L) | left out of Mishkat (clear) | 127 |
| sahih+hasan__unres_mishkat.txt | lenient = sahih + hasan (L) | unresolved vs Mishkat | 159 |
| sahih+hasan__notin_mishkat.txt | lenient = sahih + hasan (L) | not confirmed in Mishkat (out + unresolved) | 286 |
| sahih+hasan__in_maalim.txt | lenient = sahih + hasan (L) | included in Ma'alim | 1256 |
| sahih+hasan__out_maalim.txt | lenient = sahih + hasan (L) | left out of Ma'alim (clear) | 419 |
| sahih+hasan__unres_maalim.txt | lenient = sahih + hasan (L) | unresolved vs Ma'alim | 146 |
| sahih+hasan__notin_maalim.txt | lenient = sahih + hasan (L) | not confirmed in Ma'alim (out + unresolved) | 565 |
| sahih+hasan__in_both.txt | lenient = sahih + hasan (L) | AND: included in both Mishkat and Ma'alim | 1127 |
| sahih+hasan__in_either.txt | lenient = sahih + hasan (L) | OR: included in Mishkat or Ma'alim (or both) | 1664 |
| sahih+hasan__in_mishkat_only.txt | lenient = sahih + hasan (L) | in Mishkat, not confirmed in Ma'alim | 408 |
| sahih+hasan__in_maalim_only.txt | lenient = sahih + hasan (L) | in Ma'alim, not confirmed in Mishkat | 129 |
| sahih+hasan__out_both.txt | lenient = sahih + hasan (L) | AND of left-out: clearly left out of both | 68 |
| sahih+hasan__out_either.txt | lenient = sahih + hasan (L) | OR of left-out: clearly left out of Mishkat or of Ma'alim | 478 |
| sahih+hasan__neither_confirmed.txt | lenient = sahih + hasan (L) | AND: not confirmed in Mishkat and not confirmed in Ma'alim (confirmed in neither) | 157 |
| sahih+hasan__unres_either.txt | lenient = sahih + hasan (L) | OR: unresolved against Mishkat or Ma'alim (or both) | 254 |
| sahih+hasan__unres_both.txt | lenient = sahih + hasan (L) | AND: unresolved against both Mishkat and Ma'alim | 51 |
| sahih+hasan__notin_either.txt | lenient = sahih + hasan (L) | OR: not confirmed in Mishkat or not confirmed in Ma'alim (at least one missing) | 694 |
| sahih+hasan__othercompanion_mishkat.txt | lenient = sahih + hasan (L) | text matches in Mishkat but with another Companion | 96 |
| sahih+hasan__othercompanion_maalim.txt | lenient = sahih + hasan (L) | text matches in Ma'alim but with another Companion | 91 |
| sahih+hasan__othercompanion_both.txt | lenient = sahih + hasan (L) | AND: other-Companion text match in both Mishkat and Ma'alim | 36 |
| sahih+hasan__othercompanion_either.txt | lenient = sahih + hasan (L) | OR: other-Companion text match in Mishkat or Ma'alim | 151 |
| sahih+hasan__broad_in_mishkat.txt | lenient = sahih + hasan (L) | BROAD IN: in Mishkat (same Companion) or text match with another Companion | 1631 |
| sahih+hasan__broad_in_maalim.txt | lenient = sahih + hasan (L) | BROAD IN: in Ma'alim (same Companion) or text match with another Companion | 1347 |
| sahih+hasan__broad_in_both.txt | lenient = sahih + hasan (L) | BROAD AND: broad-IN in both Mishkat and Ma'alim | 1253 |
| sahih+hasan__broad_in_either.txt | lenient = sahih + hasan (L) | BROAD OR: broad-IN in Mishkat or Ma'alim (or both) | 1725 |
| sahih+hasan__broad_in_mishkat_only.txt | lenient = sahih + hasan (L) | broad-IN in Mishkat, not in Ma'alim even broadly | 378 |
| sahih+hasan__broad_in_maalim_only.txt | lenient = sahih + hasan (L) | broad-IN in Ma'alim, not in Mishkat even broadly | 94 |
| sahih+hasan__broad_neither.txt | lenient = sahih + hasan (L) | BROAD AND: in neither Mishkat nor Ma'alim even broadly | 96 |
| sahih+hasan__broad_notin_mishkat.txt | lenient = sahih + hasan (L) | not broad-IN in Mishkat (left out + weaker resemblance) | 190 |
| sahih+hasan__broad_notin_maalim.txt | lenient = sahih + hasan (L) | not broad-IN in Ma'alim (left out + weaker resemblance) | 474 |
| sahih+hasan__broad_notin_either.txt | lenient = sahih + hasan (L) | BROAD OR: not broad-IN in Mishkat or not broad-IN in Ma'alim | 568 |
| sahih+hasan__broad_unres_mishkat.txt | lenient = sahih + hasan (L) | weaker resemblance only in Mishkat (after broadening) | 63 |
| sahih+hasan__broad_unres_maalim.txt | lenient = sahih + hasan (L) | weaker resemblance only in Ma'alim (after broadening) | 55 |
| sahih+hasan__broad_unres_both.txt | lenient = sahih + hasan (L) | BROAD AND: weaker resemblance only in both | 10 |
| sahih+hasan__broad_unres_either.txt | lenient = sahih + hasan (L) | BROAD OR: weaker resemblance only in Mishkat or Ma'alim | 108 |
| daif+other__all.txt | da'if + other (D') |  | 60 |
| daif+other__in_mishkat.txt | da'if + other (D') | included in Mishkat | 56 |
| daif+other__out_mishkat.txt | da'if + other (D') | left out of Mishkat (clear) | 2 |
| daif+other__unres_mishkat.txt | da'if + other (D') | unresolved vs Mishkat | 2 |
| daif+other__notin_mishkat.txt | da'if + other (D') | not confirmed in Mishkat (out + unresolved) | 4 |
| daif+other__in_maalim.txt | da'if + other (D') | included in Ma'alim | 4 |
| daif+other__out_maalim.txt | da'if + other (D') | left out of Ma'alim (clear) | 50 |
| daif+other__unres_maalim.txt | da'if + other (D') | unresolved vs Ma'alim | 6 |
| daif+other__notin_maalim.txt | da'if + other (D') | not confirmed in Ma'alim (out + unresolved) | 56 |
| daif+other__in_both.txt | da'if + other (D') | AND: included in both Mishkat and Ma'alim | 4 |
| daif+other__in_either.txt | da'if + other (D') | OR: included in Mishkat or Ma'alim (or both) | 56 |
| daif+other__in_mishkat_only.txt | da'if + other (D') | in Mishkat, not confirmed in Ma'alim | 52 |
| daif+other__in_maalim_only.txt | da'if + other (D') | in Ma'alim, not confirmed in Mishkat | 0 |
| daif+other__out_both.txt | da'if + other (D') | AND of left-out: clearly left out of both | 2 |
| daif+other__out_either.txt | da'if + other (D') | OR of left-out: clearly left out of Mishkat or of Ma'alim | 50 |
| daif+other__neither_confirmed.txt | da'if + other (D') | AND: not confirmed in Mishkat and not confirmed in Ma'alim (confirmed in neither) | 4 |
| daif+other__unres_either.txt | da'if + other (D') | OR: unresolved against Mishkat or Ma'alim (or both) | 8 |
| daif+other__unres_both.txt | da'if + other (D') | AND: unresolved against both Mishkat and Ma'alim | 0 |
| daif+other__notin_either.txt | da'if + other (D') | OR: not confirmed in Mishkat or not confirmed in Ma'alim (at least one missing) | 56 |
| daif+other__othercompanion_mishkat.txt | da'if + other (D') | text matches in Mishkat but with another Companion | 2 |
| daif+other__othercompanion_maalim.txt | da'if + other (D') | text matches in Ma'alim but with another Companion | 2 |
| daif+other__othercompanion_both.txt | da'if + other (D') | AND: other-Companion text match in both Mishkat and Ma'alim | 0 |
| daif+other__othercompanion_either.txt | da'if + other (D') | OR: other-Companion text match in Mishkat or Ma'alim | 4 |
| daif+other__broad_in_mishkat.txt | da'if + other (D') | BROAD IN: in Mishkat (same Companion) or text match with another Companion | 58 |
| daif+other__broad_in_maalim.txt | da'if + other (D') | BROAD IN: in Ma'alim (same Companion) or text match with another Companion | 6 |
| daif+other__broad_in_both.txt | da'if + other (D') | BROAD AND: broad-IN in both Mishkat and Ma'alim | 6 |
| daif+other__broad_in_either.txt | da'if + other (D') | BROAD OR: broad-IN in Mishkat or Ma'alim (or both) | 58 |
| daif+other__broad_in_mishkat_only.txt | da'if + other (D') | broad-IN in Mishkat, not in Ma'alim even broadly | 52 |
| daif+other__broad_in_maalim_only.txt | da'if + other (D') | broad-IN in Ma'alim, not in Mishkat even broadly | 0 |
| daif+other__broad_neither.txt | da'if + other (D') | BROAD AND: in neither Mishkat nor Ma'alim even broadly | 2 |
| daif+other__broad_notin_mishkat.txt | da'if + other (D') | not broad-IN in Mishkat (left out + weaker resemblance) | 2 |
| daif+other__broad_notin_maalim.txt | da'if + other (D') | not broad-IN in Ma'alim (left out + weaker resemblance) | 54 |
| daif+other__broad_notin_either.txt | da'if + other (D') | BROAD OR: not broad-IN in Mishkat or not broad-IN in Ma'alim | 54 |
| daif+other__broad_unres_mishkat.txt | da'if + other (D') | weaker resemblance only in Mishkat (after broadening) | 0 |
| daif+other__broad_unres_maalim.txt | da'if + other (D') | weaker resemblance only in Ma'alim (after broadening) | 4 |
| daif+other__broad_unres_both.txt | da'if + other (D') | BROAD AND: weaker resemblance only in both | 0 |
| daif+other__broad_unres_either.txt | da'if + other (D') | BROAD OR: weaker resemblance only in Mishkat or Ma'alim | 4 |
| ungraded__all.txt | ungraded (U) |  | 15 |
| ungraded__in_mishkat.txt | ungraded (U) | included in Mishkat | 6 |
| ungraded__out_mishkat.txt | ungraded (U) | left out of Mishkat (clear) | 4 |
| ungraded__unres_mishkat.txt | ungraded (U) | unresolved vs Mishkat | 5 |
| ungraded__notin_mishkat.txt | ungraded (U) | not confirmed in Mishkat (out + unresolved) | 9 |
| ungraded__in_maalim.txt | ungraded (U) | included in Ma'alim | 3 |
| ungraded__out_maalim.txt | ungraded (U) | left out of Ma'alim (clear) | 12 |
| ungraded__unres_maalim.txt | ungraded (U) | unresolved vs Ma'alim | 0 |
| ungraded__notin_maalim.txt | ungraded (U) | not confirmed in Ma'alim (out + unresolved) | 12 |
| ungraded__in_both.txt | ungraded (U) | AND: included in both Mishkat and Ma'alim | 1 |
| ungraded__in_either.txt | ungraded (U) | OR: included in Mishkat or Ma'alim (or both) | 8 |
| ungraded__in_mishkat_only.txt | ungraded (U) | in Mishkat, not confirmed in Ma'alim | 5 |
| ungraded__in_maalim_only.txt | ungraded (U) | in Ma'alim, not confirmed in Mishkat | 2 |
| ungraded__out_both.txt | ungraded (U) | AND of left-out: clearly left out of both | 4 |
| ungraded__out_either.txt | ungraded (U) | OR of left-out: clearly left out of Mishkat or of Ma'alim | 12 |
| ungraded__neither_confirmed.txt | ungraded (U) | AND: not confirmed in Mishkat and not confirmed in Ma'alim (confirmed in neither) | 7 |
| ungraded__unres_either.txt | ungraded (U) | OR: unresolved against Mishkat or Ma'alim (or both) | 5 |
| ungraded__unres_both.txt | ungraded (U) | AND: unresolved against both Mishkat and Ma'alim | 0 |
| ungraded__notin_either.txt | ungraded (U) | OR: not confirmed in Mishkat or not confirmed in Ma'alim (at least one missing) | 14 |
| ungraded__othercompanion_mishkat.txt | ungraded (U) | text matches in Mishkat but with another Companion | 5 |
| ungraded__othercompanion_maalim.txt | ungraded (U) | text matches in Ma'alim but with another Companion | 0 |
| ungraded__othercompanion_both.txt | ungraded (U) | AND: other-Companion text match in both Mishkat and Ma'alim | 0 |
| ungraded__othercompanion_either.txt | ungraded (U) | OR: other-Companion text match in Mishkat or Ma'alim | 5 |
| ungraded__broad_in_mishkat.txt | ungraded (U) | BROAD IN: in Mishkat (same Companion) or text match with another Companion | 11 |
| ungraded__broad_in_maalim.txt | ungraded (U) | BROAD IN: in Ma'alim (same Companion) or text match with another Companion | 3 |
| ungraded__broad_in_both.txt | ungraded (U) | BROAD AND: broad-IN in both Mishkat and Ma'alim | 3 |
| ungraded__broad_in_either.txt | ungraded (U) | BROAD OR: broad-IN in Mishkat or Ma'alim (or both) | 11 |
| ungraded__broad_in_mishkat_only.txt | ungraded (U) | broad-IN in Mishkat, not in Ma'alim even broadly | 8 |
| ungraded__broad_in_maalim_only.txt | ungraded (U) | broad-IN in Ma'alim, not in Mishkat even broadly | 0 |
| ungraded__broad_neither.txt | ungraded (U) | BROAD AND: in neither Mishkat nor Ma'alim even broadly | 4 |
| ungraded__broad_notin_mishkat.txt | ungraded (U) | not broad-IN in Mishkat (left out + weaker resemblance) | 4 |
| ungraded__broad_notin_maalim.txt | ungraded (U) | not broad-IN in Ma'alim (left out + weaker resemblance) | 12 |
| ungraded__broad_notin_either.txt | ungraded (U) | BROAD OR: not broad-IN in Mishkat or not broad-IN in Ma'alim | 12 |
| ungraded__broad_unres_mishkat.txt | ungraded (U) | weaker resemblance only in Mishkat (after broadening) | 0 |
| ungraded__broad_unres_maalim.txt | ungraded (U) | weaker resemblance only in Ma'alim (after broadening) | 0 |
| ungraded__broad_unres_both.txt | ungraded (U) | BROAD AND: weaker resemblance only in both | 0 |
| ungraded__broad_unres_either.txt | ungraded (U) | BROAD OR: weaker resemblance only in Mishkat or Ma'alim | 0 |
| daif+other+ungraded__all.txt | da'if + other + ungraded (everything not L) |  | 75 |
| daif+other+ungraded__in_mishkat.txt | da'if + other + ungraded (everything not L) | included in Mishkat | 62 |
| daif+other+ungraded__out_mishkat.txt | da'if + other + ungraded (everything not L) | left out of Mishkat (clear) | 6 |
| daif+other+ungraded__unres_mishkat.txt | da'if + other + ungraded (everything not L) | unresolved vs Mishkat | 7 |
| daif+other+ungraded__notin_mishkat.txt | da'if + other + ungraded (everything not L) | not confirmed in Mishkat (out + unresolved) | 13 |
| daif+other+ungraded__in_maalim.txt | da'if + other + ungraded (everything not L) | included in Ma'alim | 7 |
| daif+other+ungraded__out_maalim.txt | da'if + other + ungraded (everything not L) | left out of Ma'alim (clear) | 62 |
| daif+other+ungraded__unres_maalim.txt | da'if + other + ungraded (everything not L) | unresolved vs Ma'alim | 6 |
| daif+other+ungraded__notin_maalim.txt | da'if + other + ungraded (everything not L) | not confirmed in Ma'alim (out + unresolved) | 68 |
| daif+other+ungraded__in_both.txt | da'if + other + ungraded (everything not L) | AND: included in both Mishkat and Ma'alim | 5 |
| daif+other+ungraded__in_either.txt | da'if + other + ungraded (everything not L) | OR: included in Mishkat or Ma'alim (or both) | 64 |
| daif+other+ungraded__in_mishkat_only.txt | da'if + other + ungraded (everything not L) | in Mishkat, not confirmed in Ma'alim | 57 |
| daif+other+ungraded__in_maalim_only.txt | da'if + other + ungraded (everything not L) | in Ma'alim, not confirmed in Mishkat | 2 |
| daif+other+ungraded__out_both.txt | da'if + other + ungraded (everything not L) | AND of left-out: clearly left out of both | 6 |
| daif+other+ungraded__out_either.txt | da'if + other + ungraded (everything not L) | OR of left-out: clearly left out of Mishkat or of Ma'alim | 62 |
| daif+other+ungraded__neither_confirmed.txt | da'if + other + ungraded (everything not L) | AND: not confirmed in Mishkat and not confirmed in Ma'alim (confirmed in neither) | 11 |
| daif+other+ungraded__unres_either.txt | da'if + other + ungraded (everything not L) | OR: unresolved against Mishkat or Ma'alim (or both) | 13 |
| daif+other+ungraded__unres_both.txt | da'if + other + ungraded (everything not L) | AND: unresolved against both Mishkat and Ma'alim | 0 |
| daif+other+ungraded__notin_either.txt | da'if + other + ungraded (everything not L) | OR: not confirmed in Mishkat or not confirmed in Ma'alim (at least one missing) | 70 |
| daif+other+ungraded__othercompanion_mishkat.txt | da'if + other + ungraded (everything not L) | text matches in Mishkat but with another Companion | 7 |
| daif+other+ungraded__othercompanion_maalim.txt | da'if + other + ungraded (everything not L) | text matches in Ma'alim but with another Companion | 2 |
| daif+other+ungraded__othercompanion_both.txt | da'if + other + ungraded (everything not L) | AND: other-Companion text match in both Mishkat and Ma'alim | 0 |
| daif+other+ungraded__othercompanion_either.txt | da'if + other + ungraded (everything not L) | OR: other-Companion text match in Mishkat or Ma'alim | 9 |
| daif+other+ungraded__broad_in_mishkat.txt | da'if + other + ungraded (everything not L) | BROAD IN: in Mishkat (same Companion) or text match with another Companion | 69 |
| daif+other+ungraded__broad_in_maalim.txt | da'if + other + ungraded (everything not L) | BROAD IN: in Ma'alim (same Companion) or text match with another Companion | 9 |
| daif+other+ungraded__broad_in_both.txt | da'if + other + ungraded (everything not L) | BROAD AND: broad-IN in both Mishkat and Ma'alim | 9 |
| daif+other+ungraded__broad_in_either.txt | da'if + other + ungraded (everything not L) | BROAD OR: broad-IN in Mishkat or Ma'alim (or both) | 69 |
| daif+other+ungraded__broad_in_mishkat_only.txt | da'if + other + ungraded (everything not L) | broad-IN in Mishkat, not in Ma'alim even broadly | 60 |
| daif+other+ungraded__broad_in_maalim_only.txt | da'if + other + ungraded (everything not L) | broad-IN in Ma'alim, not in Mishkat even broadly | 0 |
| daif+other+ungraded__broad_neither.txt | da'if + other + ungraded (everything not L) | BROAD AND: in neither Mishkat nor Ma'alim even broadly | 6 |
| daif+other+ungraded__broad_notin_mishkat.txt | da'if + other + ungraded (everything not L) | not broad-IN in Mishkat (left out + weaker resemblance) | 6 |
| daif+other+ungraded__broad_notin_maalim.txt | da'if + other + ungraded (everything not L) | not broad-IN in Ma'alim (left out + weaker resemblance) | 66 |
| daif+other+ungraded__broad_notin_either.txt | da'if + other + ungraded (everything not L) | BROAD OR: not broad-IN in Mishkat or not broad-IN in Ma'alim | 66 |
| daif+other+ungraded__broad_unres_mishkat.txt | da'if + other + ungraded (everything not L) | weaker resemblance only in Mishkat (after broadening) | 0 |
| daif+other+ungraded__broad_unres_maalim.txt | da'if + other + ungraded (everything not L) | weaker resemblance only in Ma'alim (after broadening) | 4 |
| daif+other+ungraded__broad_unres_both.txt | da'if + other + ungraded (everything not L) | BROAD AND: weaker resemblance only in both | 0 |
| daif+other+ungraded__broad_unres_either.txt | da'if + other + ungraded (everything not L) | BROAD OR: weaker resemblance only in Mishkat or Ma'alim | 4 |
| remaining_mishkat__all.txt | whole book | remaining Mishkat entries after removing those found in Riyad | 4771 |
| remaining_mishkat_broad__all.txt | whole book | remaining Mishkat entries after removing those found in Riyad even with another Companion (broad) | 4570 |
| remaining_mishkat__sahih+hasan.txt | lenient = sahih + hasan (L) | remaining Mishkat entries after removing those found in Riyad | 3362 |
| remaining_mishkat_broad__sahih+hasan.txt | lenient = sahih + hasan (L) | remaining Mishkat entries after removing those found in Riyad even with another Companion (broad) | 3203 |
| remaining_mishkat__sahih.txt | sahih (S) | remaining Mishkat entries after removing those found in Riyad | 2906 |
| remaining_mishkat_broad__sahih.txt | sahih (S) | remaining Mishkat entries after removing those found in Riyad even with another Companion (broad) | 2755 |
| remaining_mishkat__hasan.txt | hasan (H) | remaining Mishkat entries after removing those found in Riyad | 456 |
| remaining_mishkat_broad__hasan.txt | hasan (H) | remaining Mishkat entries after removing those found in Riyad even with another Companion (broad) | 448 |
| remaining_mishkat__daif+other.txt | da'if + other (D') | remaining Mishkat entries after removing those found in Riyad | 912 |
| remaining_mishkat_broad__daif+other.txt | da'if + other (D') | remaining Mishkat entries after removing those found in Riyad even with another Companion (broad) | 882 |
| remaining_mishkat__ungraded.txt | ungraded (U) | remaining Mishkat entries after removing those found in Riyad | 497 |
| remaining_mishkat_broad__ungraded.txt | ungraded (U) | remaining Mishkat entries after removing those found in Riyad even with another Companion (broad) | 485 |
| remaining_mishkat__daif+other+ungraded.txt | da'if + other + ungraded (everything not L) | remaining Mishkat entries after removing those found in Riyad | 1409 |
| remaining_mishkat_broad__daif+other+ungraded.txt | da'if + other + ungraded (everything not L) | remaining Mishkat entries after removing those found in Riyad even with another Companion (broad) | 1367 |
| remaining_maalim__all.txt | whole book | remaining Ma'alim entries after removing those found in Riyad | 2305 |
| remaining_maalim_broad__all.txt | whole book | remaining Ma'alim entries after removing those found in Riyad even with another Companion (broad) | 2207 |
| remaining_maalim__sahih+hasan.txt | lenient = sahih + hasan (L) | remaining Ma'alim entries after removing those found in Riyad | 2064 |
| remaining_maalim_broad__sahih+hasan.txt | lenient = sahih + hasan (L) | remaining Ma'alim entries after removing those found in Riyad even with another Companion (broad) | 1976 |
| remaining_maalim__sahih.txt | sahih (S) | remaining Ma'alim entries after removing those found in Riyad | 1870 |
| remaining_maalim_broad__sahih.txt | sahih (S) | remaining Ma'alim entries after removing those found in Riyad even with another Companion (broad) | 1786 |
| remaining_maalim__hasan.txt | hasan (H) | remaining Ma'alim entries after removing those found in Riyad | 194 |
| remaining_maalim_broad__hasan.txt | hasan (H) | remaining Ma'alim entries after removing those found in Riyad even with another Companion (broad) | 190 |
| remaining_maalim__daif+other.txt | da'if + other (D') | remaining Ma'alim entries after removing those found in Riyad | 74 |
| remaining_maalim_broad__daif+other.txt | da'if + other (D') | remaining Ma'alim entries after removing those found in Riyad even with another Companion (broad) | 69 |
| remaining_maalim__ungraded.txt | ungraded (U) | remaining Ma'alim entries after removing those found in Riyad | 167 |
| remaining_maalim_broad__ungraded.txt | ungraded (U) | remaining Ma'alim entries after removing those found in Riyad even with another Companion (broad) | 162 |
| remaining_maalim__daif+other+ungraded.txt | da'if + other + ungraded (everything not L) | remaining Ma'alim entries after removing those found in Riyad | 241 |
| remaining_maalim_broad__daif+other+ungraded.txt | da'if + other + ungraded (everything not L) | remaining Ma'alim entries after removing those found in Riyad even with another Companion (broad) | 231 |
| albani_source_conflicts.txt | Albani's sources disagree | A2/A3/A4/A5 | 38 |
| extra_voices_disagree_with_benchmark.txt | extra graders differ from the benchmark | voices | 10 |
| disagreements_albani_vs_arnaut.txt | graded by both, different classes | Albani vs Arna'ut | 83 |
