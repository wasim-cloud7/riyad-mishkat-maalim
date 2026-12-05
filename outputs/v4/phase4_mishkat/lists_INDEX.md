# Lists of phase 4: Mishkat as base (Riyad and Ma'alim as targets)

File name = <grade group>__<region>.txt.  Grade groups: sahih = sahih family (combined Albani/Arna'ut, either is enough); hasan = hasan family; sahih+hasan = lenient group L; daif+other = da'if and other verdicts (D'); ungraded = no grading found; daif+other+ungraded = D' + U. sahih+hasan + daif+other + ungraded = the whole book.
Regions: in_X / out_X / unres_X = found / clearly left out / unresolved against X; notin_X = out + unresolved; in_both = in Riyad AND Ma'alim; in_either = in Riyad OR Ma'alim; in_X_only = in X and not confirmed in the other; out_both = left out of both (AND); out_either = left out of at least one (OR); neither_confirmed = confirmed in neither (AND of 'not confirmed'); notin_either = not confirmed in at least one (OR); unres_either / unres_both = unresolved against at least one / against both.
Other Companion and BROAD regions (v3): othercompanion_X = the text matches in X but with another Companion (a text-family match); othercompanion_both / _either = in both / in at least one target; broad_in_X = IN with the same Companion OR text match with another Companion; broad_in_both (AND) / broad_in_either (OR); broad_in_X_only; broad_neither = in neither even broadly; broad_notin_X / broad_notin_either; broad_unres_X / _both / _either = weaker resemblance only after broadening. Group 'all' = the whole book (all grades). remaining_X_broad__... = entries of X left after also removing the other-Companion matches.
Every entry in every file carries a match line (words matching %, shorter text found %, Companion same / other, source numbers agree / differ) and the file's profile header (grade classes, 16 source categories, completion cells).
in_quality_<book>.csv (one level up) lists every matched pair with both texts side by side.

| file | grade group | region | hadith in file |
|---|---|---|---:|
| all__all.txt | whole book |  | 6283 |
| all__in_riyad.txt | whole book | included in Riyad | 1512 |
| all__out_riyad.txt | whole book | left out of Riyad (clear) | 4212 |
| all__unres_riyad.txt | whole book | unresolved vs Riyad | 559 |
| all__notin_riyad.txt | whole book | not confirmed in Riyad (out + unresolved) | 4771 |
| all__in_maalim.txt | whole book | included in Ma'alim | 2452 |
| all__out_maalim.txt | whole book | left out of Ma'alim (clear) | 3149 |
| all__unres_maalim.txt | whole book | unresolved vs Ma'alim | 682 |
| all__notin_maalim.txt | whole book | not confirmed in Ma'alim (out + unresolved) | 3831 |
| all__in_both.txt | whole book | AND: included in both Riyad and Ma'alim | 989 |
| all__in_either.txt | whole book | OR: included in Riyad or Ma'alim (or both) | 2975 |
| all__in_riyad_only.txt | whole book | in Riyad, not confirmed in Ma'alim | 523 |
| all__in_maalim_only.txt | whole book | in Ma'alim, not confirmed in Riyad | 1463 |
| all__out_both.txt | whole book | AND of left-out: clearly left out of both | 2552 |
| all__out_either.txt | whole book | OR of left-out: clearly left out of Riyad or of Ma'alim | 4809 |
| all__neither_confirmed.txt | whole book | AND: not confirmed in Riyad and not confirmed in Ma'alim (confirmed in neither) | 3308 |
| all__unres_either.txt | whole book | OR: unresolved against Riyad or Ma'alim (or both) | 1062 |
| all__unres_both.txt | whole book | AND: unresolved against both Riyad and Ma'alim | 179 |
| all__notin_either.txt | whole book | OR: not confirmed in Riyad or not confirmed in Ma'alim (at least one missing) | 5294 |
| all__othercompanion_riyad.txt | whole book | text matches in Riyad but with another Companion | 199 |
| all__othercompanion_maalim.txt | whole book | text matches in Ma'alim but with another Companion | 311 |
| all__othercompanion_both.txt | whole book | AND: other-Companion text match in both Riyad and Ma'alim | 74 |
| all__othercompanion_either.txt | whole book | OR: other-Companion text match in Riyad or Ma'alim | 436 |
| all__broad_in_riyad.txt | whole book | BROAD IN: in Riyad (same Companion) or text match with another Companion | 1711 |
| all__broad_in_maalim.txt | whole book | BROAD IN: in Ma'alim (same Companion) or text match with another Companion | 2763 |
| all__broad_in_both.txt | whole book | BROAD AND: broad-IN in both Riyad and Ma'alim | 1189 |
| all__broad_in_either.txt | whole book | BROAD OR: broad-IN in Riyad or Ma'alim (or both) | 3285 |
| all__broad_in_riyad_only.txt | whole book | broad-IN in Riyad, not in Ma'alim even broadly | 522 |
| all__broad_in_maalim_only.txt | whole book | broad-IN in Ma'alim, not in Riyad even broadly | 1574 |
| all__broad_neither.txt | whole book | BROAD AND: in neither Riyad nor Ma'alim even broadly | 2998 |
| all__broad_notin_riyad.txt | whole book | not broad-IN in Riyad (left out + weaker resemblance) | 4572 |
| all__broad_notin_maalim.txt | whole book | not broad-IN in Ma'alim (left out + weaker resemblance) | 3520 |
| all__broad_notin_either.txt | whole book | BROAD OR: not broad-IN in Riyad or not broad-IN in Ma'alim | 5094 |
| all__broad_unres_riyad.txt | whole book | weaker resemblance only in Riyad (after broadening) | 360 |
| all__broad_unres_maalim.txt | whole book | weaker resemblance only in Ma'alim (after broadening) | 371 |
| all__broad_unres_both.txt | whole book | BROAD AND: weaker resemblance only in both | 83 |
| all__broad_unres_either.txt | whole book | BROAD OR: weaker resemblance only in Riyad or Ma'alim | 648 |
| sahih__all.txt | sahih (S) |  | 4235 |
| sahih__in_riyad.txt | sahih (S) | included in Riyad | 1329 |
| sahih__out_riyad.txt | sahih (S) | left out of Riyad (clear) | 2527 |
| sahih__unres_riyad.txt | sahih (S) | unresolved vs Riyad | 379 |
| sahih__notin_riyad.txt | sahih (S) | not confirmed in Riyad (out + unresolved) | 2906 |
| sahih__in_maalim.txt | sahih (S) | included in Ma'alim | 2169 |
| sahih__out_maalim.txt | sahih (S) | left out of Ma'alim (clear) | 1593 |
| sahih__unres_maalim.txt | sahih (S) | unresolved vs Ma'alim | 473 |
| sahih__notin_maalim.txt | sahih (S) | not confirmed in Ma'alim (out + unresolved) | 2066 |
| sahih__in_both.txt | sahih (S) | AND: included in both Riyad and Ma'alim | 933 |
| sahih__in_either.txt | sahih (S) | OR: included in Riyad or Ma'alim (or both) | 2565 |
| sahih__in_riyad_only.txt | sahih (S) | in Riyad, not confirmed in Ma'alim | 396 |
| sahih__in_maalim_only.txt | sahih (S) | in Ma'alim, not confirmed in Riyad | 1236 |
| sahih__out_both.txt | sahih (S) | AND of left-out: clearly left out of both | 1189 |
| sahih__out_either.txt | sahih (S) | OR of left-out: clearly left out of Riyad or of Ma'alim | 2931 |
| sahih__neither_confirmed.txt | sahih (S) | AND: not confirmed in Riyad and not confirmed in Ma'alim (confirmed in neither) | 1670 |
| sahih__unres_either.txt | sahih (S) | OR: unresolved against Riyad or Ma'alim (or both) | 729 |
| sahih__unres_both.txt | sahih (S) | AND: unresolved against both Riyad and Ma'alim | 123 |
| sahih__notin_either.txt | sahih (S) | OR: not confirmed in Riyad or not confirmed in Ma'alim (at least one missing) | 3302 |
| sahih__othercompanion_riyad.txt | sahih (S) | text matches in Riyad but with another Companion | 150 |
| sahih__othercompanion_maalim.txt | sahih (S) | text matches in Ma'alim but with another Companion | 225 |
| sahih__othercompanion_both.txt | sahih (S) | AND: other-Companion text match in both Riyad and Ma'alim | 56 |
| sahih__othercompanion_either.txt | sahih (S) | OR: other-Companion text match in Riyad or Ma'alim | 319 |
| sahih__broad_in_riyad.txt | sahih (S) | BROAD IN: in Riyad (same Companion) or text match with another Companion | 1479 |
| sahih__broad_in_maalim.txt | sahih (S) | BROAD IN: in Ma'alim (same Companion) or text match with another Companion | 2394 |
| sahih__broad_in_both.txt | sahih (S) | BROAD AND: broad-IN in both Riyad and Ma'alim | 1099 |
| sahih__broad_in_either.txt | sahih (S) | BROAD OR: broad-IN in Riyad or Ma'alim (or both) | 2774 |
| sahih__broad_in_riyad_only.txt | sahih (S) | broad-IN in Riyad, not in Ma'alim even broadly | 380 |
| sahih__broad_in_maalim_only.txt | sahih (S) | broad-IN in Ma'alim, not in Riyad even broadly | 1295 |
| sahih__broad_neither.txt | sahih (S) | BROAD AND: in neither Riyad nor Ma'alim even broadly | 1461 |
| sahih__broad_notin_riyad.txt | sahih (S) | not broad-IN in Riyad (left out + weaker resemblance) | 2756 |
| sahih__broad_notin_maalim.txt | sahih (S) | not broad-IN in Ma'alim (left out + weaker resemblance) | 1841 |
| sahih__broad_notin_either.txt | sahih (S) | BROAD OR: not broad-IN in Riyad or not broad-IN in Ma'alim | 3136 |
| sahih__broad_unres_riyad.txt | sahih (S) | weaker resemblance only in Riyad (after broadening) | 229 |
| sahih__broad_unres_maalim.txt | sahih (S) | weaker resemblance only in Ma'alim (after broadening) | 248 |
| sahih__broad_unres_both.txt | sahih (S) | BROAD AND: weaker resemblance only in both | 52 |
| sahih__broad_unres_either.txt | sahih (S) | BROAD OR: weaker resemblance only in Riyad or Ma'alim | 425 |
| hasan__all.txt | hasan (H) |  | 545 |
| hasan__in_riyad.txt | hasan (H) | included in Riyad | 89 |
| hasan__out_riyad.txt | hasan (H) | left out of Riyad (clear) | 405 |
| hasan__unres_riyad.txt | hasan (H) | unresolved vs Riyad | 51 |
| hasan__notin_riyad.txt | hasan (H) | not confirmed in Riyad (out + unresolved) | 456 |
| hasan__in_maalim.txt | hasan (H) | included in Ma'alim | 141 |
| hasan__out_maalim.txt | hasan (H) | left out of Ma'alim (clear) | 350 |
| hasan__unres_maalim.txt | hasan (H) | unresolved vs Ma'alim | 54 |
| hasan__notin_maalim.txt | hasan (H) | not confirmed in Ma'alim (out + unresolved) | 404 |
| hasan__in_both.txt | hasan (H) | AND: included in both Riyad and Ma'alim | 38 |
| hasan__in_either.txt | hasan (H) | OR: included in Riyad or Ma'alim (or both) | 192 |
| hasan__in_riyad_only.txt | hasan (H) | in Riyad, not confirmed in Ma'alim | 51 |
| hasan__in_maalim_only.txt | hasan (H) | in Ma'alim, not confirmed in Riyad | 103 |
| hasan__out_both.txt | hasan (H) | AND of left-out: clearly left out of both | 282 |
| hasan__out_either.txt | hasan (H) | OR of left-out: clearly left out of Riyad or of Ma'alim | 473 |
| hasan__neither_confirmed.txt | hasan (H) | AND: not confirmed in Riyad and not confirmed in Ma'alim (confirmed in neither) | 353 |
| hasan__unres_either.txt | hasan (H) | OR: unresolved against Riyad or Ma'alim (or both) | 94 |
| hasan__unres_both.txt | hasan (H) | AND: unresolved against both Riyad and Ma'alim | 11 |
| hasan__notin_either.txt | hasan (H) | OR: not confirmed in Riyad or not confirmed in Ma'alim (at least one missing) | 507 |
| hasan__othercompanion_riyad.txt | hasan (H) | text matches in Riyad but with another Companion | 8 |
| hasan__othercompanion_maalim.txt | hasan (H) | text matches in Ma'alim but with another Companion | 27 |
| hasan__othercompanion_both.txt | hasan (H) | AND: other-Companion text match in both Riyad and Ma'alim | 1 |
| hasan__othercompanion_either.txt | hasan (H) | OR: other-Companion text match in Riyad or Ma'alim | 34 |
| hasan__broad_in_riyad.txt | hasan (H) | BROAD IN: in Riyad (same Companion) or text match with another Companion | 97 |
| hasan__broad_in_maalim.txt | hasan (H) | BROAD IN: in Ma'alim (same Companion) or text match with another Companion | 168 |
| hasan__broad_in_both.txt | hasan (H) | BROAD AND: broad-IN in both Riyad and Ma'alim | 45 |
| hasan__broad_in_either.txt | hasan (H) | BROAD OR: broad-IN in Riyad or Ma'alim (or both) | 220 |
| hasan__broad_in_riyad_only.txt | hasan (H) | broad-IN in Riyad, not in Ma'alim even broadly | 52 |
| hasan__broad_in_maalim_only.txt | hasan (H) | broad-IN in Ma'alim, not in Riyad even broadly | 123 |
| hasan__broad_neither.txt | hasan (H) | BROAD AND: in neither Riyad nor Ma'alim even broadly | 325 |
| hasan__broad_notin_riyad.txt | hasan (H) | not broad-IN in Riyad (left out + weaker resemblance) | 448 |
| hasan__broad_notin_maalim.txt | hasan (H) | not broad-IN in Ma'alim (left out + weaker resemblance) | 377 |
| hasan__broad_notin_either.txt | hasan (H) | BROAD OR: not broad-IN in Riyad or not broad-IN in Ma'alim | 500 |
| hasan__broad_unres_riyad.txt | hasan (H) | weaker resemblance only in Riyad (after broadening) | 43 |
| hasan__broad_unres_maalim.txt | hasan (H) | weaker resemblance only in Ma'alim (after broadening) | 27 |
| hasan__broad_unres_both.txt | hasan (H) | BROAD AND: weaker resemblance only in both | 7 |
| hasan__broad_unres_either.txt | hasan (H) | BROAD OR: weaker resemblance only in Riyad or Ma'alim | 63 |
| sahih+hasan__all.txt | lenient = sahih + hasan (L) |  | 4780 |
| sahih+hasan__in_riyad.txt | lenient = sahih + hasan (L) | included in Riyad | 1418 |
| sahih+hasan__out_riyad.txt | lenient = sahih + hasan (L) | left out of Riyad (clear) | 2932 |
| sahih+hasan__unres_riyad.txt | lenient = sahih + hasan (L) | unresolved vs Riyad | 430 |
| sahih+hasan__notin_riyad.txt | lenient = sahih + hasan (L) | not confirmed in Riyad (out + unresolved) | 3362 |
| sahih+hasan__in_maalim.txt | lenient = sahih + hasan (L) | included in Ma'alim | 2310 |
| sahih+hasan__out_maalim.txt | lenient = sahih + hasan (L) | left out of Ma'alim (clear) | 1943 |
| sahih+hasan__unres_maalim.txt | lenient = sahih + hasan (L) | unresolved vs Ma'alim | 527 |
| sahih+hasan__notin_maalim.txt | lenient = sahih + hasan (L) | not confirmed in Ma'alim (out + unresolved) | 2470 |
| sahih+hasan__in_both.txt | lenient = sahih + hasan (L) | AND: included in both Riyad and Ma'alim | 971 |
| sahih+hasan__in_either.txt | lenient = sahih + hasan (L) | OR: included in Riyad or Ma'alim (or both) | 2757 |
| sahih+hasan__in_riyad_only.txt | lenient = sahih + hasan (L) | in Riyad, not confirmed in Ma'alim | 447 |
| sahih+hasan__in_maalim_only.txt | lenient = sahih + hasan (L) | in Ma'alim, not confirmed in Riyad | 1339 |
| sahih+hasan__out_both.txt | lenient = sahih + hasan (L) | AND of left-out: clearly left out of both | 1471 |
| sahih+hasan__out_either.txt | lenient = sahih + hasan (L) | OR of left-out: clearly left out of Riyad or of Ma'alim | 3404 |
| sahih+hasan__neither_confirmed.txt | lenient = sahih + hasan (L) | AND: not confirmed in Riyad and not confirmed in Ma'alim (confirmed in neither) | 2023 |
| sahih+hasan__unres_either.txt | lenient = sahih + hasan (L) | OR: unresolved against Riyad or Ma'alim (or both) | 823 |
| sahih+hasan__unres_both.txt | lenient = sahih + hasan (L) | AND: unresolved against both Riyad and Ma'alim | 134 |
| sahih+hasan__notin_either.txt | lenient = sahih + hasan (L) | OR: not confirmed in Riyad or not confirmed in Ma'alim (at least one missing) | 3809 |
| sahih+hasan__othercompanion_riyad.txt | lenient = sahih + hasan (L) | text matches in Riyad but with another Companion | 158 |
| sahih+hasan__othercompanion_maalim.txt | lenient = sahih + hasan (L) | text matches in Ma'alim but with another Companion | 252 |
| sahih+hasan__othercompanion_both.txt | lenient = sahih + hasan (L) | AND: other-Companion text match in both Riyad and Ma'alim | 57 |
| sahih+hasan__othercompanion_either.txt | lenient = sahih + hasan (L) | OR: other-Companion text match in Riyad or Ma'alim | 353 |
| sahih+hasan__broad_in_riyad.txt | lenient = sahih + hasan (L) | BROAD IN: in Riyad (same Companion) or text match with another Companion | 1576 |
| sahih+hasan__broad_in_maalim.txt | lenient = sahih + hasan (L) | BROAD IN: in Ma'alim (same Companion) or text match with another Companion | 2562 |
| sahih+hasan__broad_in_both.txt | lenient = sahih + hasan (L) | BROAD AND: broad-IN in both Riyad and Ma'alim | 1144 |
| sahih+hasan__broad_in_either.txt | lenient = sahih + hasan (L) | BROAD OR: broad-IN in Riyad or Ma'alim (or both) | 2994 |
| sahih+hasan__broad_in_riyad_only.txt | lenient = sahih + hasan (L) | broad-IN in Riyad, not in Ma'alim even broadly | 432 |
| sahih+hasan__broad_in_maalim_only.txt | lenient = sahih + hasan (L) | broad-IN in Ma'alim, not in Riyad even broadly | 1418 |
| sahih+hasan__broad_neither.txt | lenient = sahih + hasan (L) | BROAD AND: in neither Riyad nor Ma'alim even broadly | 1786 |
| sahih+hasan__broad_notin_riyad.txt | lenient = sahih + hasan (L) | not broad-IN in Riyad (left out + weaker resemblance) | 3204 |
| sahih+hasan__broad_notin_maalim.txt | lenient = sahih + hasan (L) | not broad-IN in Ma'alim (left out + weaker resemblance) | 2218 |
| sahih+hasan__broad_notin_either.txt | lenient = sahih + hasan (L) | BROAD OR: not broad-IN in Riyad or not broad-IN in Ma'alim | 3636 |
| sahih+hasan__broad_unres_riyad.txt | lenient = sahih + hasan (L) | weaker resemblance only in Riyad (after broadening) | 272 |
| sahih+hasan__broad_unres_maalim.txt | lenient = sahih + hasan (L) | weaker resemblance only in Ma'alim (after broadening) | 275 |
| sahih+hasan__broad_unres_both.txt | lenient = sahih + hasan (L) | BROAD AND: weaker resemblance only in both | 59 |
| sahih+hasan__broad_unres_either.txt | lenient = sahih + hasan (L) | BROAD OR: weaker resemblance only in Riyad or Ma'alim | 488 |
| daif+other__all.txt | da'if + other (D') |  | 980 |
| daif+other__in_riyad.txt | da'if + other (D') | included in Riyad | 68 |
| daif+other__out_riyad.txt | da'if + other (D') | left out of Riyad (clear) | 826 |
| daif+other__unres_riyad.txt | da'if + other (D') | unresolved vs Riyad | 86 |
| daif+other__notin_riyad.txt | da'if + other (D') | not confirmed in Riyad (out + unresolved) | 912 |
| daif+other__in_maalim.txt | da'if + other (D') | included in Ma'alim | 92 |
| daif+other__out_maalim.txt | da'if + other (D') | left out of Ma'alim (clear) | 783 |
| daif+other__unres_maalim.txt | da'if + other (D') | unresolved vs Ma'alim | 105 |
| daif+other__notin_maalim.txt | da'if + other (D') | not confirmed in Ma'alim (out + unresolved) | 888 |
| daif+other__in_both.txt | da'if + other (D') | AND: included in both Riyad and Ma'alim | 8 |
| daif+other__in_either.txt | da'if + other (D') | OR: included in Riyad or Ma'alim (or both) | 152 |
| daif+other__in_riyad_only.txt | da'if + other (D') | in Riyad, not confirmed in Ma'alim | 60 |
| daif+other__in_maalim_only.txt | da'if + other (D') | in Ma'alim, not confirmed in Riyad | 84 |
| daif+other__out_both.txt | da'if + other (D') | AND of left-out: clearly left out of both | 696 |
| daif+other__out_either.txt | da'if + other (D') | OR of left-out: clearly left out of Riyad or of Ma'alim | 913 |
| daif+other__neither_confirmed.txt | da'if + other (D') | AND: not confirmed in Riyad and not confirmed in Ma'alim (confirmed in neither) | 828 |
| daif+other__unres_either.txt | da'if + other (D') | OR: unresolved against Riyad or Ma'alim (or both) | 158 |
| daif+other__unres_both.txt | da'if + other (D') | AND: unresolved against both Riyad and Ma'alim | 33 |
| daif+other__notin_either.txt | da'if + other (D') | OR: not confirmed in Riyad or not confirmed in Ma'alim (at least one missing) | 972 |
| daif+other__othercompanion_riyad.txt | da'if + other (D') | text matches in Riyad but with another Companion | 30 |
| daif+other__othercompanion_maalim.txt | da'if + other (D') | text matches in Ma'alim but with another Companion | 37 |
| daif+other__othercompanion_both.txt | da'if + other (D') | AND: other-Companion text match in both Riyad and Ma'alim | 14 |
| daif+other__othercompanion_either.txt | da'if + other (D') | OR: other-Companion text match in Riyad or Ma'alim | 53 |
| daif+other__broad_in_riyad.txt | da'if + other (D') | BROAD IN: in Riyad (same Companion) or text match with another Companion | 98 |
| daif+other__broad_in_maalim.txt | da'if + other (D') | BROAD IN: in Ma'alim (same Companion) or text match with another Companion | 129 |
| daif+other__broad_in_both.txt | da'if + other (D') | BROAD AND: broad-IN in both Riyad and Ma'alim | 30 |
| daif+other__broad_in_either.txt | da'if + other (D') | BROAD OR: broad-IN in Riyad or Ma'alim (or both) | 197 |
| daif+other__broad_in_riyad_only.txt | da'if + other (D') | broad-IN in Riyad, not in Ma'alim even broadly | 68 |
| daif+other__broad_in_maalim_only.txt | da'if + other (D') | broad-IN in Ma'alim, not in Riyad even broadly | 99 |
| daif+other__broad_neither.txt | da'if + other (D') | BROAD AND: in neither Riyad nor Ma'alim even broadly | 783 |
| daif+other__broad_notin_riyad.txt | da'if + other (D') | not broad-IN in Riyad (left out + weaker resemblance) | 882 |
| daif+other__broad_notin_maalim.txt | da'if + other (D') | not broad-IN in Ma'alim (left out + weaker resemblance) | 851 |
| daif+other__broad_notin_either.txt | da'if + other (D') | BROAD OR: not broad-IN in Riyad or not broad-IN in Ma'alim | 950 |
| daif+other__broad_unres_riyad.txt | da'if + other (D') | weaker resemblance only in Riyad (after broadening) | 56 |
| daif+other__broad_unres_maalim.txt | da'if + other (D') | weaker resemblance only in Ma'alim (after broadening) | 68 |
| daif+other__broad_unres_both.txt | da'if + other (D') | BROAD AND: weaker resemblance only in both | 16 |
| daif+other__broad_unres_either.txt | da'if + other (D') | BROAD OR: weaker resemblance only in Riyad or Ma'alim | 108 |
| ungraded__all.txt | ungraded (U) |  | 523 |
| ungraded__in_riyad.txt | ungraded (U) | included in Riyad | 26 |
| ungraded__out_riyad.txt | ungraded (U) | left out of Riyad (clear) | 454 |
| ungraded__unres_riyad.txt | ungraded (U) | unresolved vs Riyad | 43 |
| ungraded__notin_riyad.txt | ungraded (U) | not confirmed in Riyad (out + unresolved) | 497 |
| ungraded__in_maalim.txt | ungraded (U) | included in Ma'alim | 50 |
| ungraded__out_maalim.txt | ungraded (U) | left out of Ma'alim (clear) | 423 |
| ungraded__unres_maalim.txt | ungraded (U) | unresolved vs Ma'alim | 50 |
| ungraded__notin_maalim.txt | ungraded (U) | not confirmed in Ma'alim (out + unresolved) | 473 |
| ungraded__in_both.txt | ungraded (U) | AND: included in both Riyad and Ma'alim | 10 |
| ungraded__in_either.txt | ungraded (U) | OR: included in Riyad or Ma'alim (or both) | 66 |
| ungraded__in_riyad_only.txt | ungraded (U) | in Riyad, not confirmed in Ma'alim | 16 |
| ungraded__in_maalim_only.txt | ungraded (U) | in Ma'alim, not confirmed in Riyad | 40 |
| ungraded__out_both.txt | ungraded (U) | AND of left-out: clearly left out of both | 385 |
| ungraded__out_either.txt | ungraded (U) | OR of left-out: clearly left out of Riyad or of Ma'alim | 492 |
| ungraded__neither_confirmed.txt | ungraded (U) | AND: not confirmed in Riyad and not confirmed in Ma'alim (confirmed in neither) | 457 |
| ungraded__unres_either.txt | ungraded (U) | OR: unresolved against Riyad or Ma'alim (or both) | 81 |
| ungraded__unres_both.txt | ungraded (U) | AND: unresolved against both Riyad and Ma'alim | 12 |
| ungraded__notin_either.txt | ungraded (U) | OR: not confirmed in Riyad or not confirmed in Ma'alim (at least one missing) | 513 |
| ungraded__othercompanion_riyad.txt | ungraded (U) | text matches in Riyad but with another Companion | 11 |
| ungraded__othercompanion_maalim.txt | ungraded (U) | text matches in Ma'alim but with another Companion | 22 |
| ungraded__othercompanion_both.txt | ungraded (U) | AND: other-Companion text match in both Riyad and Ma'alim | 3 |
| ungraded__othercompanion_either.txt | ungraded (U) | OR: other-Companion text match in Riyad or Ma'alim | 30 |
| ungraded__broad_in_riyad.txt | ungraded (U) | BROAD IN: in Riyad (same Companion) or text match with another Companion | 37 |
| ungraded__broad_in_maalim.txt | ungraded (U) | BROAD IN: in Ma'alim (same Companion) or text match with another Companion | 72 |
| ungraded__broad_in_both.txt | ungraded (U) | BROAD AND: broad-IN in both Riyad and Ma'alim | 15 |
| ungraded__broad_in_either.txt | ungraded (U) | BROAD OR: broad-IN in Riyad or Ma'alim (or both) | 94 |
| ungraded__broad_in_riyad_only.txt | ungraded (U) | broad-IN in Riyad, not in Ma'alim even broadly | 22 |
| ungraded__broad_in_maalim_only.txt | ungraded (U) | broad-IN in Ma'alim, not in Riyad even broadly | 57 |
| ungraded__broad_neither.txt | ungraded (U) | BROAD AND: in neither Riyad nor Ma'alim even broadly | 429 |
| ungraded__broad_notin_riyad.txt | ungraded (U) | not broad-IN in Riyad (left out + weaker resemblance) | 486 |
| ungraded__broad_notin_maalim.txt | ungraded (U) | not broad-IN in Ma'alim (left out + weaker resemblance) | 451 |
| ungraded__broad_notin_either.txt | ungraded (U) | BROAD OR: not broad-IN in Riyad or not broad-IN in Ma'alim | 508 |
| ungraded__broad_unres_riyad.txt | ungraded (U) | weaker resemblance only in Riyad (after broadening) | 32 |
| ungraded__broad_unres_maalim.txt | ungraded (U) | weaker resemblance only in Ma'alim (after broadening) | 28 |
| ungraded__broad_unres_both.txt | ungraded (U) | BROAD AND: weaker resemblance only in both | 8 |
| ungraded__broad_unres_either.txt | ungraded (U) | BROAD OR: weaker resemblance only in Riyad or Ma'alim | 52 |
| daif+other+ungraded__all.txt | da'if + other + ungraded (everything not L) |  | 1503 |
| daif+other+ungraded__in_riyad.txt | da'if + other + ungraded (everything not L) | included in Riyad | 94 |
| daif+other+ungraded__out_riyad.txt | da'if + other + ungraded (everything not L) | left out of Riyad (clear) | 1280 |
| daif+other+ungraded__unres_riyad.txt | da'if + other + ungraded (everything not L) | unresolved vs Riyad | 129 |
| daif+other+ungraded__notin_riyad.txt | da'if + other + ungraded (everything not L) | not confirmed in Riyad (out + unresolved) | 1409 |
| daif+other+ungraded__in_maalim.txt | da'if + other + ungraded (everything not L) | included in Ma'alim | 142 |
| daif+other+ungraded__out_maalim.txt | da'if + other + ungraded (everything not L) | left out of Ma'alim (clear) | 1206 |
| daif+other+ungraded__unres_maalim.txt | da'if + other + ungraded (everything not L) | unresolved vs Ma'alim | 155 |
| daif+other+ungraded__notin_maalim.txt | da'if + other + ungraded (everything not L) | not confirmed in Ma'alim (out + unresolved) | 1361 |
| daif+other+ungraded__in_both.txt | da'if + other + ungraded (everything not L) | AND: included in both Riyad and Ma'alim | 18 |
| daif+other+ungraded__in_either.txt | da'if + other + ungraded (everything not L) | OR: included in Riyad or Ma'alim (or both) | 218 |
| daif+other+ungraded__in_riyad_only.txt | da'if + other + ungraded (everything not L) | in Riyad, not confirmed in Ma'alim | 76 |
| daif+other+ungraded__in_maalim_only.txt | da'if + other + ungraded (everything not L) | in Ma'alim, not confirmed in Riyad | 124 |
| daif+other+ungraded__out_both.txt | da'if + other + ungraded (everything not L) | AND of left-out: clearly left out of both | 1081 |
| daif+other+ungraded__out_either.txt | da'if + other + ungraded (everything not L) | OR of left-out: clearly left out of Riyad or of Ma'alim | 1405 |
| daif+other+ungraded__neither_confirmed.txt | da'if + other + ungraded (everything not L) | AND: not confirmed in Riyad and not confirmed in Ma'alim (confirmed in neither) | 1285 |
| daif+other+ungraded__unres_either.txt | da'if + other + ungraded (everything not L) | OR: unresolved against Riyad or Ma'alim (or both) | 239 |
| daif+other+ungraded__unres_both.txt | da'if + other + ungraded (everything not L) | AND: unresolved against both Riyad and Ma'alim | 45 |
| daif+other+ungraded__notin_either.txt | da'if + other + ungraded (everything not L) | OR: not confirmed in Riyad or not confirmed in Ma'alim (at least one missing) | 1485 |
| daif+other+ungraded__othercompanion_riyad.txt | da'if + other + ungraded (everything not L) | text matches in Riyad but with another Companion | 41 |
| daif+other+ungraded__othercompanion_maalim.txt | da'if + other + ungraded (everything not L) | text matches in Ma'alim but with another Companion | 59 |
| daif+other+ungraded__othercompanion_both.txt | da'if + other + ungraded (everything not L) | AND: other-Companion text match in both Riyad and Ma'alim | 17 |
| daif+other+ungraded__othercompanion_either.txt | da'if + other + ungraded (everything not L) | OR: other-Companion text match in Riyad or Ma'alim | 83 |
| daif+other+ungraded__broad_in_riyad.txt | da'if + other + ungraded (everything not L) | BROAD IN: in Riyad (same Companion) or text match with another Companion | 135 |
| daif+other+ungraded__broad_in_maalim.txt | da'if + other + ungraded (everything not L) | BROAD IN: in Ma'alim (same Companion) or text match with another Companion | 201 |
| daif+other+ungraded__broad_in_both.txt | da'if + other + ungraded (everything not L) | BROAD AND: broad-IN in both Riyad and Ma'alim | 45 |
| daif+other+ungraded__broad_in_either.txt | da'if + other + ungraded (everything not L) | BROAD OR: broad-IN in Riyad or Ma'alim (or both) | 291 |
| daif+other+ungraded__broad_in_riyad_only.txt | da'if + other + ungraded (everything not L) | broad-IN in Riyad, not in Ma'alim even broadly | 90 |
| daif+other+ungraded__broad_in_maalim_only.txt | da'if + other + ungraded (everything not L) | broad-IN in Ma'alim, not in Riyad even broadly | 156 |
| daif+other+ungraded__broad_neither.txt | da'if + other + ungraded (everything not L) | BROAD AND: in neither Riyad nor Ma'alim even broadly | 1212 |
| daif+other+ungraded__broad_notin_riyad.txt | da'if + other + ungraded (everything not L) | not broad-IN in Riyad (left out + weaker resemblance) | 1368 |
| daif+other+ungraded__broad_notin_maalim.txt | da'if + other + ungraded (everything not L) | not broad-IN in Ma'alim (left out + weaker resemblance) | 1302 |
| daif+other+ungraded__broad_notin_either.txt | da'if + other + ungraded (everything not L) | BROAD OR: not broad-IN in Riyad or not broad-IN in Ma'alim | 1458 |
| daif+other+ungraded__broad_unres_riyad.txt | da'if + other + ungraded (everything not L) | weaker resemblance only in Riyad (after broadening) | 88 |
| daif+other+ungraded__broad_unres_maalim.txt | da'if + other + ungraded (everything not L) | weaker resemblance only in Ma'alim (after broadening) | 96 |
| daif+other+ungraded__broad_unres_both.txt | da'if + other + ungraded (everything not L) | BROAD AND: weaker resemblance only in both | 24 |
| daif+other+ungraded__broad_unres_either.txt | da'if + other + ungraded (everything not L) | BROAD OR: weaker resemblance only in Riyad or Ma'alim | 160 |
| remaining_riyad__all.txt | whole book | remaining Riyad entries after removing those found in Mishkat | 299 |
| remaining_riyad_broad__all.txt | whole book | remaining Riyad entries after removing those found in Mishkat even with another Companion (broad) | 194 |
| remaining_riyad__sahih+hasan.txt | lenient = sahih + hasan (L) | remaining Riyad entries after removing those found in Mishkat | 286 |
| remaining_riyad_broad__sahih+hasan.txt | lenient = sahih + hasan (L) | remaining Riyad entries after removing those found in Mishkat even with another Companion (broad) | 188 |
| remaining_riyad__sahih.txt | sahih (S) | remaining Riyad entries after removing those found in Mishkat | 282 |
| remaining_riyad_broad__sahih.txt | sahih (S) | remaining Riyad entries after removing those found in Mishkat even with another Companion (broad) | 185 |
| remaining_riyad__hasan.txt | hasan (H) | remaining Riyad entries after removing those found in Mishkat | 4 |
| remaining_riyad_broad__hasan.txt | hasan (H) | remaining Riyad entries after removing those found in Mishkat even with another Companion (broad) | 3 |
| remaining_riyad__daif+other.txt | da'if + other (D') | remaining Riyad entries after removing those found in Mishkat | 4 |
| remaining_riyad_broad__daif+other.txt | da'if + other (D') | remaining Riyad entries after removing those found in Mishkat even with another Companion (broad) | 2 |
| remaining_riyad__ungraded.txt | ungraded (U) | remaining Riyad entries after removing those found in Mishkat | 9 |
| remaining_riyad_broad__ungraded.txt | ungraded (U) | remaining Riyad entries after removing those found in Mishkat even with another Companion (broad) | 4 |
| remaining_riyad__daif+other+ungraded.txt | da'if + other + ungraded (everything not L) | remaining Riyad entries after removing those found in Mishkat | 13 |
| remaining_riyad_broad__daif+other+ungraded.txt | da'if + other + ungraded (everything not L) | remaining Riyad entries after removing those found in Mishkat even with another Companion (broad) | 6 |
| remaining_maalim__all.txt | whole book | remaining Ma'alim entries after removing those found in Mishkat | 1100 |
| remaining_maalim_broad__all.txt | whole book | remaining Ma'alim entries after removing those found in Mishkat even with another Companion (broad) | 908 |
| remaining_maalim__sahih+hasan.txt | lenient = sahih + hasan (L) | remaining Ma'alim entries after removing those found in Mishkat | 920 |
| remaining_maalim_broad__sahih+hasan.txt | lenient = sahih + hasan (L) | remaining Ma'alim entries after removing those found in Mishkat even with another Companion (broad) | 753 |
| remaining_maalim__sahih.txt | sahih (S) | remaining Ma'alim entries after removing those found in Mishkat | 824 |
| remaining_maalim_broad__sahih.txt | sahih (S) | remaining Ma'alim entries after removing those found in Mishkat even with another Companion (broad) | 675 |
| remaining_maalim__hasan.txt | hasan (H) | remaining Ma'alim entries after removing those found in Mishkat | 96 |
| remaining_maalim_broad__hasan.txt | hasan (H) | remaining Ma'alim entries after removing those found in Mishkat even with another Companion (broad) | 78 |
| remaining_maalim__daif+other.txt | da'if + other (D') | remaining Ma'alim entries after removing those found in Mishkat | 31 |
| remaining_maalim_broad__daif+other.txt | da'if + other (D') | remaining Ma'alim entries after removing those found in Mishkat even with another Companion (broad) | 26 |
| remaining_maalim__ungraded.txt | ungraded (U) | remaining Ma'alim entries after removing those found in Mishkat | 149 |
| remaining_maalim_broad__ungraded.txt | ungraded (U) | remaining Ma'alim entries after removing those found in Mishkat even with another Companion (broad) | 129 |
| remaining_maalim__daif+other+ungraded.txt | da'if + other + ungraded (everything not L) | remaining Ma'alim entries after removing those found in Mishkat | 180 |
| remaining_maalim_broad__daif+other+ungraded.txt | da'if + other + ungraded (everything not L) | remaining Ma'alim entries after removing those found in Mishkat even with another Companion (broad) | 155 |
| albani_source_conflicts.txt | Albani's sources disagree | A2/A3/A4/A5 | 168 |
| extra_voices_disagree_with_benchmark.txt | extra graders differ from the benchmark | voices | 95 |
| disagreements_albani_vs_arnaut.txt | graded by both, different classes | Albani vs Arna'ut | 618 |
