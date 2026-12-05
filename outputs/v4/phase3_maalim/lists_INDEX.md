# Lists of phase 3: Ma'alim as base (Riyad and Mishkat as targets)

File name = <grade group>__<region>.txt.  Grade groups: sahih = sahih family (combined Albani/Arna'ut, either is enough); hasan = hasan family; sahih+hasan = lenient group L; daif+other = da'if and other verdicts (D'); ungraded = no grading found; daif+other+ungraded = D' + U. sahih+hasan + daif+other + ungraded = the whole book.
Regions: in_X / out_X / unres_X = found / clearly left out / unresolved against X; notin_X = out + unresolved; in_both = in Riyad AND Mishkat; in_either = in Riyad OR Mishkat; in_X_only = in X and not confirmed in the other; out_both = left out of both (AND); out_either = left out of at least one (OR); neither_confirmed = confirmed in neither (AND of 'not confirmed'); notin_either = not confirmed in at least one (OR); unres_either / unres_both = unresolved against at least one / against both.
Other Companion and BROAD regions (v3): othercompanion_X = the text matches in X but with another Companion (a text-family match); othercompanion_both / _either = in both / in at least one target; broad_in_X = IN with the same Companion OR text match with another Companion; broad_in_both (AND) / broad_in_either (OR); broad_in_X_only; broad_neither = in neither even broadly; broad_notin_X / broad_notin_either; broad_unres_X / _both / _either = weaker resemblance only after broadening. Group 'all' = the whole book (all grades). remaining_X_broad__... = entries of X left after also removing the other-Companion matches.
Every entry in every file carries a match line (words matching %, shorter text found %, Companion same / other, source numbers agree / differ) and the file's profile header (grade classes, 16 source categories, completion cells).
in_quality_<book>.csv (one level up) lists every matched pair with both texts side by side.

| file | grade group | region | hadith in file |
|---|---|---|---:|
| all__all.txt | whole book |  | 3373 |
| all__in_riyad.txt | whole book | included in Riyad | 1068 |
| all__out_riyad.txt | whole book | left out of Riyad (clear) | 2078 |
| all__unres_riyad.txt | whole book | unresolved vs Riyad | 227 |
| all__notin_riyad.txt | whole book | not confirmed in Riyad (out + unresolved) | 2305 |
| all__in_mishkat.txt | whole book | included in Mishkat | 2273 |
| all__out_mishkat.txt | whole book | left out of Mishkat (clear) | 736 |
| all__unres_mishkat.txt | whole book | unresolved vs Mishkat | 364 |
| all__notin_mishkat.txt | whole book | not confirmed in Mishkat (out + unresolved) | 1100 |
| all__in_both.txt | whole book | AND: included in both Riyad and Mishkat | 950 |
| all__in_either.txt | whole book | OR: included in Riyad or Mishkat (or both) | 2391 |
| all__in_riyad_only.txt | whole book | in Riyad, not confirmed in Mishkat | 118 |
| all__in_mishkat_only.txt | whole book | in Mishkat, not confirmed in Riyad | 1323 |
| all__out_both.txt | whole book | AND of left-out: clearly left out of both | 652 |
| all__out_either.txt | whole book | OR of left-out: clearly left out of Riyad or of Mishkat | 2162 |
| all__neither_confirmed.txt | whole book | AND: not confirmed in Riyad and not confirmed in Mishkat (confirmed in neither) | 982 |
| all__unres_either.txt | whole book | OR: unresolved against Riyad or Mishkat (or both) | 530 |
| all__unres_both.txt | whole book | AND: unresolved against both Riyad and Mishkat | 61 |
| all__notin_either.txt | whole book | OR: not confirmed in Riyad or not confirmed in Mishkat (at least one missing) | 2423 |
| all__othercompanion_riyad.txt | whole book | text matches in Riyad but with another Companion | 97 |
| all__othercompanion_mishkat.txt | whole book | text matches in Mishkat but with another Companion | 182 |
| all__othercompanion_both.txt | whole book | AND: other-Companion text match in both Riyad and Mishkat | 31 |
| all__othercompanion_either.txt | whole book | OR: other-Companion text match in Riyad or Mishkat | 248 |
| all__broad_in_riyad.txt | whole book | BROAD IN: in Riyad (same Companion) or text match with another Companion | 1165 |
| all__broad_in_mishkat.txt | whole book | BROAD IN: in Mishkat (same Companion) or text match with another Companion | 2455 |
| all__broad_in_both.txt | whole book | BROAD AND: broad-IN in both Riyad and Mishkat | 1068 |
| all__broad_in_either.txt | whole book | BROAD OR: broad-IN in Riyad or Mishkat (or both) | 2552 |
| all__broad_in_riyad_only.txt | whole book | broad-IN in Riyad, not in Mishkat even broadly | 97 |
| all__broad_in_mishkat_only.txt | whole book | broad-IN in Mishkat, not in Riyad even broadly | 1387 |
| all__broad_neither.txt | whole book | BROAD AND: in neither Riyad nor Mishkat even broadly | 821 |
| all__broad_notin_riyad.txt | whole book | not broad-IN in Riyad (left out + weaker resemblance) | 2208 |
| all__broad_notin_mishkat.txt | whole book | not broad-IN in Mishkat (left out + weaker resemblance) | 918 |
| all__broad_notin_either.txt | whole book | BROAD OR: not broad-IN in Riyad or not broad-IN in Mishkat | 2305 |
| all__broad_unres_riyad.txt | whole book | weaker resemblance only in Riyad (after broadening) | 130 |
| all__broad_unres_mishkat.txt | whole book | weaker resemblance only in Mishkat (after broadening) | 182 |
| all__broad_unres_both.txt | whole book | BROAD AND: weaker resemblance only in both | 23 |
| all__broad_unres_either.txt | whole book | BROAD OR: weaker resemblance only in Riyad or Mishkat | 289 |
| sahih__all.txt | sahih (S) |  | 2897 |
| sahih__in_riyad.txt | sahih (S) | included in Riyad | 1027 |
| sahih__out_riyad.txt | sahih (S) | left out of Riyad (clear) | 1669 |
| sahih__unres_riyad.txt | sahih (S) | unresolved vs Riyad | 201 |
| sahih__notin_riyad.txt | sahih (S) | not confirmed in Riyad (out + unresolved) | 1870 |
| sahih__in_mishkat.txt | sahih (S) | included in Mishkat | 2073 |
| sahih__out_mishkat.txt | sahih (S) | left out of Mishkat (clear) | 533 |
| sahih__unres_mishkat.txt | sahih (S) | unresolved vs Mishkat | 291 |
| sahih__notin_mishkat.txt | sahih (S) | not confirmed in Mishkat (out + unresolved) | 824 |
| sahih__in_both.txt | sahih (S) | AND: included in both Riyad and Mishkat | 913 |
| sahih__in_either.txt | sahih (S) | OR: included in Riyad or Mishkat (or both) | 2187 |
| sahih__in_riyad_only.txt | sahih (S) | in Riyad, not confirmed in Mishkat | 114 |
| sahih__in_mishkat_only.txt | sahih (S) | in Mishkat, not confirmed in Riyad | 1160 |
| sahih__out_both.txt | sahih (S) | AND of left-out: clearly left out of both | 456 |
| sahih__out_either.txt | sahih (S) | OR of left-out: clearly left out of Riyad or of Mishkat | 1746 |
| sahih__neither_confirmed.txt | sahih (S) | AND: not confirmed in Riyad and not confirmed in Mishkat (confirmed in neither) | 710 |
| sahih__unres_either.txt | sahih (S) | OR: unresolved against Riyad or Mishkat (or both) | 440 |
| sahih__unres_both.txt | sahih (S) | AND: unresolved against both Riyad and Mishkat | 52 |
| sahih__notin_either.txt | sahih (S) | OR: not confirmed in Riyad or not confirmed in Mishkat (at least one missing) | 1984 |
| sahih__othercompanion_riyad.txt | sahih (S) | text matches in Riyad but with another Companion | 83 |
| sahih__othercompanion_mishkat.txt | sahih (S) | text matches in Mishkat but with another Companion | 142 |
| sahih__othercompanion_both.txt | sahih (S) | AND: other-Companion text match in both Riyad and Mishkat | 25 |
| sahih__othercompanion_either.txt | sahih (S) | OR: other-Companion text match in Riyad or Mishkat | 200 |
| sahih__broad_in_riyad.txt | sahih (S) | BROAD IN: in Riyad (same Companion) or text match with another Companion | 1110 |
| sahih__broad_in_mishkat.txt | sahih (S) | BROAD IN: in Mishkat (same Companion) or text match with another Companion | 2215 |
| sahih__broad_in_both.txt | sahih (S) | BROAD AND: broad-IN in both Riyad and Mishkat | 1017 |
| sahih__broad_in_either.txt | sahih (S) | BROAD OR: broad-IN in Riyad or Mishkat (or both) | 2308 |
| sahih__broad_in_riyad_only.txt | sahih (S) | broad-IN in Riyad, not in Mishkat even broadly | 93 |
| sahih__broad_in_mishkat_only.txt | sahih (S) | broad-IN in Mishkat, not in Riyad even broadly | 1198 |
| sahih__broad_neither.txt | sahih (S) | BROAD AND: in neither Riyad nor Mishkat even broadly | 589 |
| sahih__broad_notin_riyad.txt | sahih (S) | not broad-IN in Riyad (left out + weaker resemblance) | 1787 |
| sahih__broad_notin_mishkat.txt | sahih (S) | not broad-IN in Mishkat (left out + weaker resemblance) | 682 |
| sahih__broad_notin_either.txt | sahih (S) | BROAD OR: not broad-IN in Riyad or not broad-IN in Mishkat | 1880 |
| sahih__broad_unres_riyad.txt | sahih (S) | weaker resemblance only in Riyad (after broadening) | 118 |
| sahih__broad_unres_mishkat.txt | sahih (S) | weaker resemblance only in Mishkat (after broadening) | 149 |
| sahih__broad_unres_both.txt | sahih (S) | BROAD AND: weaker resemblance only in both | 20 |
| sahih__broad_unres_either.txt | sahih (S) | BROAD OR: weaker resemblance only in Riyad or Mishkat | 247 |
| hasan__all.txt | hasan (H) |  | 230 |
| hasan__in_riyad.txt | hasan (H) | included in Riyad | 36 |
| hasan__out_riyad.txt | hasan (H) | left out of Riyad (clear) | 185 |
| hasan__unres_riyad.txt | hasan (H) | unresolved vs Riyad | 9 |
| hasan__notin_riyad.txt | hasan (H) | not confirmed in Riyad (out + unresolved) | 194 |
| hasan__in_mishkat.txt | hasan (H) | included in Mishkat | 134 |
| hasan__out_mishkat.txt | hasan (H) | left out of Mishkat (clear) | 65 |
| hasan__unres_mishkat.txt | hasan (H) | unresolved vs Mishkat | 31 |
| hasan__notin_mishkat.txt | hasan (H) | not confirmed in Mishkat (out + unresolved) | 96 |
| hasan__in_both.txt | hasan (H) | AND: included in both Riyad and Mishkat | 33 |
| hasan__in_either.txt | hasan (H) | OR: included in Riyad or Mishkat (or both) | 137 |
| hasan__in_riyad_only.txt | hasan (H) | in Riyad, not confirmed in Mishkat | 3 |
| hasan__in_mishkat_only.txt | hasan (H) | in Mishkat, not confirmed in Riyad | 101 |
| hasan__out_both.txt | hasan (H) | AND of left-out: clearly left out of both | 60 |
| hasan__out_either.txt | hasan (H) | OR of left-out: clearly left out of Riyad or of Mishkat | 190 |
| hasan__neither_confirmed.txt | hasan (H) | AND: not confirmed in Riyad and not confirmed in Mishkat (confirmed in neither) | 93 |
| hasan__unres_either.txt | hasan (H) | OR: unresolved against Riyad or Mishkat (or both) | 37 |
| hasan__unres_both.txt | hasan (H) | AND: unresolved against both Riyad and Mishkat | 3 |
| hasan__notin_either.txt | hasan (H) | OR: not confirmed in Riyad or not confirmed in Mishkat (at least one missing) | 197 |
| hasan__othercompanion_riyad.txt | hasan (H) | text matches in Riyad but with another Companion | 4 |
| hasan__othercompanion_mishkat.txt | hasan (H) | text matches in Mishkat but with another Companion | 17 |
| hasan__othercompanion_both.txt | hasan (H) | AND: other-Companion text match in both Riyad and Mishkat | 2 |
| hasan__othercompanion_either.txt | hasan (H) | OR: other-Companion text match in Riyad or Mishkat | 19 |
| hasan__broad_in_riyad.txt | hasan (H) | BROAD IN: in Riyad (same Companion) or text match with another Companion | 40 |
| hasan__broad_in_mishkat.txt | hasan (H) | BROAD IN: in Mishkat (same Companion) or text match with another Companion | 151 |
| hasan__broad_in_both.txt | hasan (H) | BROAD AND: broad-IN in both Riyad and Mishkat | 37 |
| hasan__broad_in_either.txt | hasan (H) | BROAD OR: broad-IN in Riyad or Mishkat (or both) | 154 |
| hasan__broad_in_riyad_only.txt | hasan (H) | broad-IN in Riyad, not in Mishkat even broadly | 3 |
| hasan__broad_in_mishkat_only.txt | hasan (H) | broad-IN in Mishkat, not in Riyad even broadly | 114 |
| hasan__broad_neither.txt | hasan (H) | BROAD AND: in neither Riyad nor Mishkat even broadly | 76 |
| hasan__broad_notin_riyad.txt | hasan (H) | not broad-IN in Riyad (left out + weaker resemblance) | 190 |
| hasan__broad_notin_mishkat.txt | hasan (H) | not broad-IN in Mishkat (left out + weaker resemblance) | 79 |
| hasan__broad_notin_either.txt | hasan (H) | BROAD OR: not broad-IN in Riyad or not broad-IN in Mishkat | 193 |
| hasan__broad_unres_riyad.txt | hasan (H) | weaker resemblance only in Riyad (after broadening) | 5 |
| hasan__broad_unres_mishkat.txt | hasan (H) | weaker resemblance only in Mishkat (after broadening) | 14 |
| hasan__broad_unres_both.txt | hasan (H) | BROAD AND: weaker resemblance only in both | 1 |
| hasan__broad_unres_either.txt | hasan (H) | BROAD OR: weaker resemblance only in Riyad or Mishkat | 18 |
| sahih+hasan__all.txt | lenient = sahih + hasan (L) |  | 3127 |
| sahih+hasan__in_riyad.txt | lenient = sahih + hasan (L) | included in Riyad | 1063 |
| sahih+hasan__out_riyad.txt | lenient = sahih + hasan (L) | left out of Riyad (clear) | 1854 |
| sahih+hasan__unres_riyad.txt | lenient = sahih + hasan (L) | unresolved vs Riyad | 210 |
| sahih+hasan__notin_riyad.txt | lenient = sahih + hasan (L) | not confirmed in Riyad (out + unresolved) | 2064 |
| sahih+hasan__in_mishkat.txt | lenient = sahih + hasan (L) | included in Mishkat | 2207 |
| sahih+hasan__out_mishkat.txt | lenient = sahih + hasan (L) | left out of Mishkat (clear) | 598 |
| sahih+hasan__unres_mishkat.txt | lenient = sahih + hasan (L) | unresolved vs Mishkat | 322 |
| sahih+hasan__notin_mishkat.txt | lenient = sahih + hasan (L) | not confirmed in Mishkat (out + unresolved) | 920 |
| sahih+hasan__in_both.txt | lenient = sahih + hasan (L) | AND: included in both Riyad and Mishkat | 946 |
| sahih+hasan__in_either.txt | lenient = sahih + hasan (L) | OR: included in Riyad or Mishkat (or both) | 2324 |
| sahih+hasan__in_riyad_only.txt | lenient = sahih + hasan (L) | in Riyad, not confirmed in Mishkat | 117 |
| sahih+hasan__in_mishkat_only.txt | lenient = sahih + hasan (L) | in Mishkat, not confirmed in Riyad | 1261 |
| sahih+hasan__out_both.txt | lenient = sahih + hasan (L) | AND of left-out: clearly left out of both | 516 |
| sahih+hasan__out_either.txt | lenient = sahih + hasan (L) | OR of left-out: clearly left out of Riyad or of Mishkat | 1936 |
| sahih+hasan__neither_confirmed.txt | lenient = sahih + hasan (L) | AND: not confirmed in Riyad and not confirmed in Mishkat (confirmed in neither) | 803 |
| sahih+hasan__unres_either.txt | lenient = sahih + hasan (L) | OR: unresolved against Riyad or Mishkat (or both) | 477 |
| sahih+hasan__unres_both.txt | lenient = sahih + hasan (L) | AND: unresolved against both Riyad and Mishkat | 55 |
| sahih+hasan__notin_either.txt | lenient = sahih + hasan (L) | OR: not confirmed in Riyad or not confirmed in Mishkat (at least one missing) | 2181 |
| sahih+hasan__othercompanion_riyad.txt | lenient = sahih + hasan (L) | text matches in Riyad but with another Companion | 87 |
| sahih+hasan__othercompanion_mishkat.txt | lenient = sahih + hasan (L) | text matches in Mishkat but with another Companion | 159 |
| sahih+hasan__othercompanion_both.txt | lenient = sahih + hasan (L) | AND: other-Companion text match in both Riyad and Mishkat | 27 |
| sahih+hasan__othercompanion_either.txt | lenient = sahih + hasan (L) | OR: other-Companion text match in Riyad or Mishkat | 219 |
| sahih+hasan__broad_in_riyad.txt | lenient = sahih + hasan (L) | BROAD IN: in Riyad (same Companion) or text match with another Companion | 1150 |
| sahih+hasan__broad_in_mishkat.txt | lenient = sahih + hasan (L) | BROAD IN: in Mishkat (same Companion) or text match with another Companion | 2366 |
| sahih+hasan__broad_in_both.txt | lenient = sahih + hasan (L) | BROAD AND: broad-IN in both Riyad and Mishkat | 1054 |
| sahih+hasan__broad_in_either.txt | lenient = sahih + hasan (L) | BROAD OR: broad-IN in Riyad or Mishkat (or both) | 2462 |
| sahih+hasan__broad_in_riyad_only.txt | lenient = sahih + hasan (L) | broad-IN in Riyad, not in Mishkat even broadly | 96 |
| sahih+hasan__broad_in_mishkat_only.txt | lenient = sahih + hasan (L) | broad-IN in Mishkat, not in Riyad even broadly | 1312 |
| sahih+hasan__broad_neither.txt | lenient = sahih + hasan (L) | BROAD AND: in neither Riyad nor Mishkat even broadly | 665 |
| sahih+hasan__broad_notin_riyad.txt | lenient = sahih + hasan (L) | not broad-IN in Riyad (left out + weaker resemblance) | 1977 |
| sahih+hasan__broad_notin_mishkat.txt | lenient = sahih + hasan (L) | not broad-IN in Mishkat (left out + weaker resemblance) | 761 |
| sahih+hasan__broad_notin_either.txt | lenient = sahih + hasan (L) | BROAD OR: not broad-IN in Riyad or not broad-IN in Mishkat | 2073 |
| sahih+hasan__broad_unres_riyad.txt | lenient = sahih + hasan (L) | weaker resemblance only in Riyad (after broadening) | 123 |
| sahih+hasan__broad_unres_mishkat.txt | lenient = sahih + hasan (L) | weaker resemblance only in Mishkat (after broadening) | 163 |
| sahih+hasan__broad_unres_both.txt | lenient = sahih + hasan (L) | BROAD AND: weaker resemblance only in both | 21 |
| sahih+hasan__broad_unres_either.txt | lenient = sahih + hasan (L) | BROAD OR: weaker resemblance only in Riyad or Mishkat | 265 |
| daif+other__all.txt | da'if + other (D') |  | 77 |
| daif+other__in_riyad.txt | da'if + other (D') | included in Riyad | 3 |
| daif+other__out_riyad.txt | da'if + other (D') | left out of Riyad (clear) | 66 |
| daif+other__unres_riyad.txt | da'if + other (D') | unresolved vs Riyad | 8 |
| daif+other__notin_riyad.txt | da'if + other (D') | not confirmed in Riyad (out + unresolved) | 74 |
| daif+other__in_mishkat.txt | da'if + other (D') | included in Mishkat | 46 |
| daif+other__out_mishkat.txt | da'if + other (D') | left out of Mishkat (clear) | 21 |
| daif+other__unres_mishkat.txt | da'if + other (D') | unresolved vs Mishkat | 10 |
| daif+other__notin_mishkat.txt | da'if + other (D') | not confirmed in Mishkat (out + unresolved) | 31 |
| daif+other__in_both.txt | da'if + other (D') | AND: included in both Riyad and Mishkat | 3 |
| daif+other__in_either.txt | da'if + other (D') | OR: included in Riyad or Mishkat (or both) | 46 |
| daif+other__in_riyad_only.txt | da'if + other (D') | in Riyad, not confirmed in Mishkat | 0 |
| daif+other__in_mishkat_only.txt | da'if + other (D') | in Mishkat, not confirmed in Riyad | 43 |
| daif+other__out_both.txt | da'if + other (D') | AND of left-out: clearly left out of both | 20 |
| daif+other__out_either.txt | da'if + other (D') | OR of left-out: clearly left out of Riyad or of Mishkat | 67 |
| daif+other__neither_confirmed.txt | da'if + other (D') | AND: not confirmed in Riyad and not confirmed in Mishkat (confirmed in neither) | 31 |
| daif+other__unres_either.txt | da'if + other (D') | OR: unresolved against Riyad or Mishkat (or both) | 17 |
| daif+other__unres_both.txt | da'if + other (D') | AND: unresolved against both Riyad and Mishkat | 1 |
| daif+other__notin_either.txt | da'if + other (D') | OR: not confirmed in Riyad or not confirmed in Mishkat (at least one missing) | 74 |
| daif+other__othercompanion_riyad.txt | da'if + other (D') | text matches in Riyad but with another Companion | 5 |
| daif+other__othercompanion_mishkat.txt | da'if + other (D') | text matches in Mishkat but with another Companion | 5 |
| daif+other__othercompanion_both.txt | da'if + other (D') | AND: other-Companion text match in both Riyad and Mishkat | 1 |
| daif+other__othercompanion_either.txt | da'if + other (D') | OR: other-Companion text match in Riyad or Mishkat | 9 |
| daif+other__broad_in_riyad.txt | da'if + other (D') | BROAD IN: in Riyad (same Companion) or text match with another Companion | 8 |
| daif+other__broad_in_mishkat.txt | da'if + other (D') | BROAD IN: in Mishkat (same Companion) or text match with another Companion | 51 |
| daif+other__broad_in_both.txt | da'if + other (D') | BROAD AND: broad-IN in both Riyad and Mishkat | 8 |
| daif+other__broad_in_either.txt | da'if + other (D') | BROAD OR: broad-IN in Riyad or Mishkat (or both) | 51 |
| daif+other__broad_in_riyad_only.txt | da'if + other (D') | broad-IN in Riyad, not in Mishkat even broadly | 0 |
| daif+other__broad_in_mishkat_only.txt | da'if + other (D') | broad-IN in Mishkat, not in Riyad even broadly | 43 |
| daif+other__broad_neither.txt | da'if + other (D') | BROAD AND: in neither Riyad nor Mishkat even broadly | 26 |
| daif+other__broad_notin_riyad.txt | da'if + other (D') | not broad-IN in Riyad (left out + weaker resemblance) | 69 |
| daif+other__broad_notin_mishkat.txt | da'if + other (D') | not broad-IN in Mishkat (left out + weaker resemblance) | 26 |
| daif+other__broad_notin_either.txt | da'if + other (D') | BROAD OR: not broad-IN in Riyad or not broad-IN in Mishkat | 69 |
| daif+other__broad_unres_riyad.txt | da'if + other (D') | weaker resemblance only in Riyad (after broadening) | 3 |
| daif+other__broad_unres_mishkat.txt | da'if + other (D') | weaker resemblance only in Mishkat (after broadening) | 5 |
| daif+other__broad_unres_both.txt | da'if + other (D') | BROAD AND: weaker resemblance only in both | 0 |
| daif+other__broad_unres_either.txt | da'if + other (D') | BROAD OR: weaker resemblance only in Riyad or Mishkat | 8 |
| ungraded__all.txt | ungraded (U) |  | 169 |
| ungraded__in_riyad.txt | ungraded (U) | included in Riyad | 2 |
| ungraded__out_riyad.txt | ungraded (U) | left out of Riyad (clear) | 158 |
| ungraded__unres_riyad.txt | ungraded (U) | unresolved vs Riyad | 9 |
| ungraded__notin_riyad.txt | ungraded (U) | not confirmed in Riyad (out + unresolved) | 167 |
| ungraded__in_mishkat.txt | ungraded (U) | included in Mishkat | 20 |
| ungraded__out_mishkat.txt | ungraded (U) | left out of Mishkat (clear) | 117 |
| ungraded__unres_mishkat.txt | ungraded (U) | unresolved vs Mishkat | 32 |
| ungraded__notin_mishkat.txt | ungraded (U) | not confirmed in Mishkat (out + unresolved) | 149 |
| ungraded__in_both.txt | ungraded (U) | AND: included in both Riyad and Mishkat | 1 |
| ungraded__in_either.txt | ungraded (U) | OR: included in Riyad or Mishkat (or both) | 21 |
| ungraded__in_riyad_only.txt | ungraded (U) | in Riyad, not confirmed in Mishkat | 1 |
| ungraded__in_mishkat_only.txt | ungraded (U) | in Mishkat, not confirmed in Riyad | 19 |
| ungraded__out_both.txt | ungraded (U) | AND of left-out: clearly left out of both | 116 |
| ungraded__out_either.txt | ungraded (U) | OR of left-out: clearly left out of Riyad or of Mishkat | 159 |
| ungraded__neither_confirmed.txt | ungraded (U) | AND: not confirmed in Riyad and not confirmed in Mishkat (confirmed in neither) | 148 |
| ungraded__unres_either.txt | ungraded (U) | OR: unresolved against Riyad or Mishkat (or both) | 36 |
| ungraded__unres_both.txt | ungraded (U) | AND: unresolved against both Riyad and Mishkat | 5 |
| ungraded__notin_either.txt | ungraded (U) | OR: not confirmed in Riyad or not confirmed in Mishkat (at least one missing) | 168 |
| ungraded__othercompanion_riyad.txt | ungraded (U) | text matches in Riyad but with another Companion | 5 |
| ungraded__othercompanion_mishkat.txt | ungraded (U) | text matches in Mishkat but with another Companion | 18 |
| ungraded__othercompanion_both.txt | ungraded (U) | AND: other-Companion text match in both Riyad and Mishkat | 3 |
| ungraded__othercompanion_either.txt | ungraded (U) | OR: other-Companion text match in Riyad or Mishkat | 20 |
| ungraded__broad_in_riyad.txt | ungraded (U) | BROAD IN: in Riyad (same Companion) or text match with another Companion | 7 |
| ungraded__broad_in_mishkat.txt | ungraded (U) | BROAD IN: in Mishkat (same Companion) or text match with another Companion | 38 |
| ungraded__broad_in_both.txt | ungraded (U) | BROAD AND: broad-IN in both Riyad and Mishkat | 6 |
| ungraded__broad_in_either.txt | ungraded (U) | BROAD OR: broad-IN in Riyad or Mishkat (or both) | 39 |
| ungraded__broad_in_riyad_only.txt | ungraded (U) | broad-IN in Riyad, not in Mishkat even broadly | 1 |
| ungraded__broad_in_mishkat_only.txt | ungraded (U) | broad-IN in Mishkat, not in Riyad even broadly | 32 |
| ungraded__broad_neither.txt | ungraded (U) | BROAD AND: in neither Riyad nor Mishkat even broadly | 130 |
| ungraded__broad_notin_riyad.txt | ungraded (U) | not broad-IN in Riyad (left out + weaker resemblance) | 162 |
| ungraded__broad_notin_mishkat.txt | ungraded (U) | not broad-IN in Mishkat (left out + weaker resemblance) | 131 |
| ungraded__broad_notin_either.txt | ungraded (U) | BROAD OR: not broad-IN in Riyad or not broad-IN in Mishkat | 163 |
| ungraded__broad_unres_riyad.txt | ungraded (U) | weaker resemblance only in Riyad (after broadening) | 4 |
| ungraded__broad_unres_mishkat.txt | ungraded (U) | weaker resemblance only in Mishkat (after broadening) | 14 |
| ungraded__broad_unres_both.txt | ungraded (U) | BROAD AND: weaker resemblance only in both | 2 |
| ungraded__broad_unres_either.txt | ungraded (U) | BROAD OR: weaker resemblance only in Riyad or Mishkat | 16 |
| daif+other+ungraded__all.txt | da'if + other + ungraded (everything not L) |  | 246 |
| daif+other+ungraded__in_riyad.txt | da'if + other + ungraded (everything not L) | included in Riyad | 5 |
| daif+other+ungraded__out_riyad.txt | da'if + other + ungraded (everything not L) | left out of Riyad (clear) | 224 |
| daif+other+ungraded__unres_riyad.txt | da'if + other + ungraded (everything not L) | unresolved vs Riyad | 17 |
| daif+other+ungraded__notin_riyad.txt | da'if + other + ungraded (everything not L) | not confirmed in Riyad (out + unresolved) | 241 |
| daif+other+ungraded__in_mishkat.txt | da'if + other + ungraded (everything not L) | included in Mishkat | 66 |
| daif+other+ungraded__out_mishkat.txt | da'if + other + ungraded (everything not L) | left out of Mishkat (clear) | 138 |
| daif+other+ungraded__unres_mishkat.txt | da'if + other + ungraded (everything not L) | unresolved vs Mishkat | 42 |
| daif+other+ungraded__notin_mishkat.txt | da'if + other + ungraded (everything not L) | not confirmed in Mishkat (out + unresolved) | 180 |
| daif+other+ungraded__in_both.txt | da'if + other + ungraded (everything not L) | AND: included in both Riyad and Mishkat | 4 |
| daif+other+ungraded__in_either.txt | da'if + other + ungraded (everything not L) | OR: included in Riyad or Mishkat (or both) | 67 |
| daif+other+ungraded__in_riyad_only.txt | da'if + other + ungraded (everything not L) | in Riyad, not confirmed in Mishkat | 1 |
| daif+other+ungraded__in_mishkat_only.txt | da'if + other + ungraded (everything not L) | in Mishkat, not confirmed in Riyad | 62 |
| daif+other+ungraded__out_both.txt | da'if + other + ungraded (everything not L) | AND of left-out: clearly left out of both | 136 |
| daif+other+ungraded__out_either.txt | da'if + other + ungraded (everything not L) | OR of left-out: clearly left out of Riyad or of Mishkat | 226 |
| daif+other+ungraded__neither_confirmed.txt | da'if + other + ungraded (everything not L) | AND: not confirmed in Riyad and not confirmed in Mishkat (confirmed in neither) | 179 |
| daif+other+ungraded__unres_either.txt | da'if + other + ungraded (everything not L) | OR: unresolved against Riyad or Mishkat (or both) | 53 |
| daif+other+ungraded__unres_both.txt | da'if + other + ungraded (everything not L) | AND: unresolved against both Riyad and Mishkat | 6 |
| daif+other+ungraded__notin_either.txt | da'if + other + ungraded (everything not L) | OR: not confirmed in Riyad or not confirmed in Mishkat (at least one missing) | 242 |
| daif+other+ungraded__othercompanion_riyad.txt | da'if + other + ungraded (everything not L) | text matches in Riyad but with another Companion | 10 |
| daif+other+ungraded__othercompanion_mishkat.txt | da'if + other + ungraded (everything not L) | text matches in Mishkat but with another Companion | 23 |
| daif+other+ungraded__othercompanion_both.txt | da'if + other + ungraded (everything not L) | AND: other-Companion text match in both Riyad and Mishkat | 4 |
| daif+other+ungraded__othercompanion_either.txt | da'if + other + ungraded (everything not L) | OR: other-Companion text match in Riyad or Mishkat | 29 |
| daif+other+ungraded__broad_in_riyad.txt | da'if + other + ungraded (everything not L) | BROAD IN: in Riyad (same Companion) or text match with another Companion | 15 |
| daif+other+ungraded__broad_in_mishkat.txt | da'if + other + ungraded (everything not L) | BROAD IN: in Mishkat (same Companion) or text match with another Companion | 89 |
| daif+other+ungraded__broad_in_both.txt | da'if + other + ungraded (everything not L) | BROAD AND: broad-IN in both Riyad and Mishkat | 14 |
| daif+other+ungraded__broad_in_either.txt | da'if + other + ungraded (everything not L) | BROAD OR: broad-IN in Riyad or Mishkat (or both) | 90 |
| daif+other+ungraded__broad_in_riyad_only.txt | da'if + other + ungraded (everything not L) | broad-IN in Riyad, not in Mishkat even broadly | 1 |
| daif+other+ungraded__broad_in_mishkat_only.txt | da'if + other + ungraded (everything not L) | broad-IN in Mishkat, not in Riyad even broadly | 75 |
| daif+other+ungraded__broad_neither.txt | da'if + other + ungraded (everything not L) | BROAD AND: in neither Riyad nor Mishkat even broadly | 156 |
| daif+other+ungraded__broad_notin_riyad.txt | da'if + other + ungraded (everything not L) | not broad-IN in Riyad (left out + weaker resemblance) | 231 |
| daif+other+ungraded__broad_notin_mishkat.txt | da'if + other + ungraded (everything not L) | not broad-IN in Mishkat (left out + weaker resemblance) | 157 |
| daif+other+ungraded__broad_notin_either.txt | da'if + other + ungraded (everything not L) | BROAD OR: not broad-IN in Riyad or not broad-IN in Mishkat | 232 |
| daif+other+ungraded__broad_unres_riyad.txt | da'if + other + ungraded (everything not L) | weaker resemblance only in Riyad (after broadening) | 7 |
| daif+other+ungraded__broad_unres_mishkat.txt | da'if + other + ungraded (everything not L) | weaker resemblance only in Mishkat (after broadening) | 19 |
| daif+other+ungraded__broad_unres_both.txt | da'if + other + ungraded (everything not L) | BROAD AND: weaker resemblance only in both | 2 |
| daif+other+ungraded__broad_unres_either.txt | da'if + other + ungraded (everything not L) | BROAD OR: weaker resemblance only in Riyad or Mishkat | 24 |
| remaining_riyad__all.txt | whole book | remaining Riyad entries after removing those found in Ma'alim | 633 |
| remaining_riyad_broad__all.txt | whole book | remaining Riyad entries after removing those found in Ma'alim even with another Companion (broad) | 538 |
| remaining_riyad__sahih+hasan.txt | lenient = sahih + hasan (L) | remaining Riyad entries after removing those found in Ma'alim | 565 |
| remaining_riyad_broad__sahih+hasan.txt | lenient = sahih + hasan (L) | remaining Riyad entries after removing those found in Ma'alim even with another Companion (broad) | 472 |
| remaining_riyad__sahih.txt | sahih (S) | remaining Riyad entries after removing those found in Ma'alim | 524 |
| remaining_riyad_broad__sahih.txt | sahih (S) | remaining Riyad entries after removing those found in Ma'alim even with another Companion (broad) | 435 |
| remaining_riyad__hasan.txt | hasan (H) | remaining Riyad entries after removing those found in Ma'alim | 41 |
| remaining_riyad_broad__hasan.txt | hasan (H) | remaining Riyad entries after removing those found in Ma'alim even with another Companion (broad) | 37 |
| remaining_riyad__daif+other.txt | da'if + other (D') | remaining Riyad entries after removing those found in Ma'alim | 56 |
| remaining_riyad_broad__daif+other.txt | da'if + other (D') | remaining Riyad entries after removing those found in Ma'alim even with another Companion (broad) | 54 |
| remaining_riyad__ungraded.txt | ungraded (U) | remaining Riyad entries after removing those found in Ma'alim | 12 |
| remaining_riyad_broad__ungraded.txt | ungraded (U) | remaining Riyad entries after removing those found in Ma'alim even with another Companion (broad) | 12 |
| remaining_riyad__daif+other+ungraded.txt | da'if + other + ungraded (everything not L) | remaining Riyad entries after removing those found in Ma'alim | 68 |
| remaining_riyad_broad__daif+other+ungraded.txt | da'if + other + ungraded (everything not L) | remaining Riyad entries after removing those found in Ma'alim even with another Companion (broad) | 66 |
| remaining_mishkat__all.txt | whole book | remaining Mishkat entries after removing those found in Ma'alim | 3831 |
| remaining_mishkat_broad__all.txt | whole book | remaining Mishkat entries after removing those found in Ma'alim even with another Companion (broad) | 3516 |
| remaining_mishkat__sahih+hasan.txt | lenient = sahih + hasan (L) | remaining Mishkat entries after removing those found in Ma'alim | 2470 |
| remaining_mishkat_broad__sahih+hasan.txt | lenient = sahih + hasan (L) | remaining Mishkat entries after removing those found in Ma'alim even with another Companion (broad) | 2215 |
| remaining_mishkat__sahih.txt | sahih (S) | remaining Mishkat entries after removing those found in Ma'alim | 2066 |
| remaining_mishkat_broad__sahih.txt | sahih (S) | remaining Mishkat entries after removing those found in Ma'alim even with another Companion (broad) | 1838 |
| remaining_mishkat__hasan.txt | hasan (H) | remaining Mishkat entries after removing those found in Ma'alim | 404 |
| remaining_mishkat_broad__hasan.txt | hasan (H) | remaining Mishkat entries after removing those found in Ma'alim even with another Companion (broad) | 377 |
| remaining_mishkat__daif+other.txt | da'if + other (D') | remaining Mishkat entries after removing those found in Ma'alim | 888 |
| remaining_mishkat_broad__daif+other.txt | da'if + other (D') | remaining Mishkat entries after removing those found in Ma'alim even with another Companion (broad) | 851 |
| remaining_mishkat__ungraded.txt | ungraded (U) | remaining Mishkat entries after removing those found in Ma'alim | 473 |
| remaining_mishkat_broad__ungraded.txt | ungraded (U) | remaining Mishkat entries after removing those found in Ma'alim even with another Companion (broad) | 450 |
| remaining_mishkat__daif+other+ungraded.txt | da'if + other + ungraded (everything not L) | remaining Mishkat entries after removing those found in Ma'alim | 1361 |
| remaining_mishkat_broad__daif+other+ungraded.txt | da'if + other + ungraded (everything not L) | remaining Mishkat entries after removing those found in Ma'alim even with another Companion (broad) | 1301 |
| albani_source_conflicts.txt | Albani's sources disagree | A2/A3/A4/A5 | 55 |
| extra_voices_disagree_with_benchmark.txt | extra graders differ from the benchmark | voices | 57 |
| disagreements_albani_vs_arnaut.txt | graded by both, different classes | Albani vs Arna'ut | 189 |
