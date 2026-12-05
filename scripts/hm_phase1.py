#!/usr/bin/env python3
"""Phase 1 (v4) - the two Riyad editions (1a) and Albani's file (1b) under the standing rules of 25 Nov 2026:
lenient group L = sahih + hasan, D' = da'if + other, U = ungraded (L + D' + U = whole book), the 16 source categories with the completion cells P1..P11,
Albani / Arna'ut / combined with AND and OR, and every number reconciled.

Reads : masters_v4.pkl (Riyad rows, keyed by al-Fahl number), compare.json + phase1a_real_differences_by_hadith.csv (Phase 1a), phase1b_albani_entries.csv (Phase 1b)
Writes: /home/claude/outputs/v4/phase1/{report.md, workbook.xlsx, phase1a_by_hadith.csv, phase1b_albani_file_94.csv, lists/real_differences_at_least_3.txt, numbers.json}
Run   : python3 -I hm_phase1.py
"""
import collections
import csv
import json
import os
import pickle
import re
import sys
import time

import xlsxwriter

sys.path.insert(0, "/home/claude/scripts")
from hm_engine import CAT16, CAT16_DEF, CLASS_NAME, CLASSES, GROUP_NAME, GROUPS, PART, PART_DEF, cat16, fcls, flags, part_of  # noqa: E402
from phase2_build import fam_label  # noqa: E402

D = "/home/claude/work/data/"
OLD = "/home/claude/outputs/"
OUT = os.environ.get("HM_OUT", "/home/claude/outputs/v4/") + "phase1/"
os.makedirs(OUT + "lists", exist_ok=True)
G6 = ["ALL", "S", "H", "L", "DO", "U"]          # groups shown in the wide tables (D and O are inside D'; DOU = D' + U)
GH = {"ALL": "whole book", "S": "S sahih", "H": "H hasan", "L": "L = S+H", "DO": "D' = D+O", "U": "U ungraded"}
BH = {"paired": "paired", "notpaired": "only in Fahl", "same": "no wording difference", "wd": "wording differences (any)", "a1": ">=1 real", "a2": ">=2 real", "a3": ">=3 real", "a4": ">=4 real", "real": "REAL by rule"}
GALL = [g for g, _ in GROUPS]
GFUN = dict(GROUPS)


def clean(t):
    return re.sub(r"\s+", " ", str(t)).strip()


def md(head, rows):
    out = ["| " + " | ".join(str(h) for h in head) + " |", "|" + "---|" * len(head)]
    for r in rows:
        out.append("| " + " | ".join(str(x) for x in r) + " |")
    return "\n".join(out) + "\n"


# ------------------------------------------------------------------------------------------------- load
masters = pickle.load(open(D + "masters_v4.pkl", "rb"))
RIY = masters["riyad"]
for r in RIY:
    r["_c"] = r["class"]
    r["_f"] = flags(r)
BY_F = {r["id"]: r for r in RIY}
assert len(RIY) == 1896 and len(BY_F) == 1896

cmp_ = {c["fahl_num"]: c for c in json.load(open(D + "compare.json", encoding="utf-8"))}
rule = {int(r["fahl_number"]): r for r in csv.DictReader(open(OLD + "phase1a_real_differences_by_hadith.csv", encoding="utf-8-sig"))}
assert len(cmp_) == 1892 and len(rule) == 1892
alb_file = list(csv.DictReader(open(OLD + "phase1b_albani_entries.csv", encoding="utf-8-sig")))
assert len(alb_file) == 94

BUCKETS = [("paired", "paired with a Risalah block"), ("notpaired", "only in al-Fahl (no Risalah counterpart)"),
           ("same", "no wording difference (identical or spelling/spacing/connector/blessing conventions only)"),
           ("wd", "status WORDING_DIFFERENCES (any difference, also in the takhrij tail)"),
           ("a1", "at least 1 real wording difference in the body"), ("a2", "at least 2"), ("a3", "at least 3"), ("a4", "at least 4"),
           ("real", "REAL difference by your rule (3 if the texts match <90%, 4 if >=90%)")]


def bucket_flags(r):
    fid = r["id"]
    if fid not in rule:
        return {"paired": 0, "notpaired": 1, "same": 0, "wd": 0, "a1": 0, "a2": 0, "a3": 0, "a4": 0, "real": 0}
    x = rule[fid]
    return {"paired": 1, "notpaired": 0, "same": int(x["phase1_status"] != "WORDING_DIFFERENCES"), "wd": int(x["phase1_status"] == "WORDING_DIFFERENCES"),
            "a1": int(x["at_least_1"]), "a2": int(x["at_least_2"]), "a3": int(x["at_least_3"]), "a4": int(x["at_least_4"]), "real": int(x["REAL_DIFFERENCE_by_rule"] == "YES")}


for r in RIY:
    r["_b"] = bucket_flags(r)

NUM = {"generated": time.strftime("%Y-%m-%d %H:%M"), "checks": [], "n_fahl": len(RIY)}


def chk(label, ok):
    NUM["checks"].append((label, bool(ok)))
    if not ok:
        print("CHECK FAILED:", label)


# ------------------------------------------------------------------------------------------------- 1a tables
def group_rows(g):
    return [r for r in RIY if GFUN[g](r)]


def bsum(rows, key):
    return sum(r["_b"][key] for r in rows)


A = []          # report lines
A.append("# Phase 1 under the standing rules (v4): the two Riyad as-Saliheen editions and Albani's file\n")
A.append(f"Generated {NUM['generated']}. Base = al-Fahl numbering (1,896 hadith). Grades = benchmark of Albani and/or Arna'ut (the more favourable decides); "
         "L = sahih family + hasan family (lenient), D' = da'if + other verdicts, U = ungraded, **L + D' + U = whole book**. "
         "Source categories = the 16 you defined (B.O, B, M.O, M, BMA, BMAO, B.P.M.O, B.P.M, 4S.O, 4S, MW.O, MW, MA.O, MA, OB.O, OB) plus the completion cells P1..P11 that partition every hadith exactly once. "
         "Wording rule (your words of 22 Nov 2026): one real difference is not enough; three real differences are a real difference; four real differences count even when 90% of the wording matches; "
         "the headline reading is: threshold 3 when the texts match <90%, threshold 4 when they match >=90%.\n")

# --- 1. the editions
A.append("## 1a. The two editions (al-Fahl vs al-Risalah / Arna'ut)\n")
st = collections.Counter(x["phase1_status"] for x in rule.values())
A.append(f"Aligned pairs: {len(rule)} of 1,896 al-Fahl hadith (4 al-Fahl hadith have no counterpart in al-Risalah: "
         f"{', '.join('F#' + str(r['id']) for r in RIY if r['id'] not in rule)}; one Risalah block has no counterpart in al-Fahl). Status of the pairs: " +
         ", ".join(f"{k} {v}" for k, v in st.most_common()) + ".\n")
chk("paired + only-in-Fahl = 1896", len(rule) + sum(1 for r in RIY if r["id"] not in rule) == 1896)
chk("status counts add up to the pairs", sum(st.values()) == len(rule))

# 1a-1: groups x buckets
A.append("### 1a-1. Wording differences by grade group (every row adds up; L + D' + U = whole book)\n")
rows_ = []
tab_groups = {}
for g in GALL:
    rs = group_rows(g)
    row = [GROUP_NAME[g], len(rs)] + [bsum(rs, k) for k, _ in BUCKETS]
    tab_groups[g] = row
    rows_.append(row)
A.append(md(["group", "hadith"] + [BH[k] for k, _ in BUCKETS], rows_))
A.append("Columns: " + "; ".join(f"**{BH[k]}** = {v}" for k, v in BUCKETS) + ".\n")
for k, _ in BUCKETS:
    pass
chk("L + D' + U = 1896 (hadith)", tab_groups["L"][1] + tab_groups["DO"][1] + tab_groups["U"][1] == 1896)
for ix, (k, _) in enumerate(BUCKETS):
    chk(f"bucket {k}: L + D' + U = ALL", tab_groups["L"][2 + ix] + tab_groups["DO"][2 + ix] + tab_groups["U"][2 + ix] == tab_groups["ALL"][2 + ix])
    chk(f"bucket {k}: S + H = L", tab_groups["S"][2 + ix] + tab_groups["H"][2 + ix] == tab_groups["L"][2 + ix])
chk("bucket real = 11", tab_groups["ALL"][2 + [k for k, _ in BUCKETS].index("real")] == 11)
chk("paired + only-in-Fahl = hadith (every group)", all(tab_groups[g][2] + tab_groups[g][3] == tab_groups[g][1] for g in GALL))
chk("same + wd = paired (every group)", all(tab_groups[g][4] + tab_groups[g][5] == tab_groups[g][2] for g in GALL))

# 1a-2: 16 categories x groups for several buckets
def cat_table(bucket, title):
    rows = []
    for c in CAT16:
        line = [c]
        for g in G6:
            line.append(sum(1 for r in group_rows(g) if cat16(r["_f"])[c] and (bucket is None or r["_b"][bucket])))
        rows.append(line)
    # partition cells
    prow = []
    for p in PART:
        line = [f"{p}  {PART_DEF[p]}"]
        for g in G6:
            line.append(sum(1 for r in group_rows(g) if part_of(r["_f"]) == p and (bucket is None or r["_b"][bucket])))
        prow.append(line)
    tot = ["TOTAL (the P cells add up to this)"] + [sum(1 for r in group_rows(g) if (bucket is None or r["_b"][bucket])) for g in G6]
    chk(f"{title}: P cells add up per group", all(sum(p[1 + i] for p in prow) == tot[1 + i] for i in range(len(G6))))
    chk(f"{title}: L + D' + U = ALL", tot[G6.index("L") + 1] + tot[G6.index("DO") + 1] + tot[G6.index("U") + 1] == tot[1])
    return rows, prow, tot


CATTABS = {}
A.append("### 1a-2. The 16 source categories of Riyad, by grade group\n")
A.append("A hadith can fall in several of the 16 categories (they overlap by design); the P cells below each table partition the hadith exactly once and add up to the total.\n")
for bucket, title in ((None, "all 1,896 hadith"), ("a1", "hadith with at least 1 real body wording difference between the editions"),
                      ("a3", "hadith with at least 3 real body wording differences"), ("real", "hadith with a REAL difference by your rule")):
    rows, prow, tot = cat_table(bucket, title)
    CATTABS[title] = (rows, prow, tot)
    A.append(f"**{title}**\n")
    A.append(md(["category"] + [GH[g] for g in G6], rows + [tot]))
    A.append(md(["completion cell"] + [GH[g] for g in G6], prow + [tot]))
A.append("Definitions: " + "; ".join(f"**{k}** {v}" for k, v in CAT16_DEF.items()) + ".\n")

# 1a-3: the real-difference lists
real_ids = sorted(f for f, x in rule.items() if x["REAL_DIFFERENCE_by_rule"] == "YES")
a3_ids = sorted(f for f, x in rule.items() if int(x["at_least_3"]))
A.append("### 1a-3. The hadith with a REAL difference by your rule\n")
rrows = []
for f in real_ids:
    r = BY_F[f]
    x = rule[f]
    rrows.append([f"F#{f}", f"R#{x['risalah_number_as_printed']}", x["fahl_chapter"], x["match_pct_body"], x["real_diffs_body"], r["class"], r["albani_class"] + "/" + r["arnaut_class"],
                  ",".join(r["sources"]) or "-", ",".join(k for k, v in cat16(r["_f"]).items() if v) or "-"])
A.append(md(["Fahl", "Risalah (printed)", "chapter", "match % (body)", "real diffs (body)", "benchmark class", "Albani/Arna'ut", "sources", "categories"], rrows))
A.append(f"All {len(a3_ids)} hadith with at least 3 real differences (the 11 above are among them) are in `lists/real_differences_at_least_3.txt` with the differing words of both editions.\n")
chk("11 real by rule", len(real_ids) == 11)

# --- 2. grades (Phase 1 base = Riyad): per scholar and combined, AND / OR
A.append("## 1c. Grades of the Riyad hadith: Albani, Arna'ut, combined (AND / OR)\n")
cnt = {k: collections.Counter(r[k] for r in RIY) for k in ("albani_class", "arnaut_class", "class")}
grows = []
for nm, k in (("Albani", "albani_class"), ("Arna'ut", "arnaut_class"), ("Combined (either)", "class")):
    c = cnt[k]
    grows.append([nm] + [c[x] for x in CLASSES] + [c["S"] + c["H"], c["D"] + c["O"], sum(c.values())])
    chk(f"{nm}: classes add up to 1896", sum(c.values()) == 1896)
A.append(md(["voice", "S", "H", "O", "D", "U", "L = S+H", "D' = D+O", "total"], grows))
both = collections.Counter()
for r in RIY:
    for c in CLASSES:
        if r["albani_class"] == c and r["arnaut_class"] == c:
            both[c] += 1
ao = []
for c in CLASSES:
    a_, n_ = cnt["albani_class"][c], cnt["arnaut_class"][c]
    ao.append([c, a_, n_, both[c], sum(1 for r in RIY if r["albani_class"] == c or r["arnaut_class"] == c), sum(1 for r in RIY if r["albani_class"] == c and r["arnaut_class"] != c),
               sum(1 for r in RIY if r["arnaut_class"] == c and r["albani_class"] != c)])
Lb = sum(1 for r in RIY if r["albani_class"] in "SH" and r["arnaut_class"] in "SH")
Le = sum(1 for r in RIY if r["albani_class"] in "SH" or r["arnaut_class"] in "SH")
ao.append(["L = S+H", cnt["albani_class"]["S"] + cnt["albani_class"]["H"], cnt["arnaut_class"]["S"] + cnt["arnaut_class"]["H"], Lb, Le,
           sum(1 for r in RIY if r["albani_class"] in "SH" and r["arnaut_class"] not in "SH"), sum(1 for r in RIY if r["arnaut_class"] in "SH" and r["albani_class"] not in "SH")])
A.append(md(["class", "Albani", "Arna'ut", "both (AND)", "either (OR)", "only Albani", "only Arna'ut"], ao))
A.append("The full grade analysis of Riyad (rungs, families, disagreements with the matn) is in section 1 of `phase2_riyad/report.md`; the wide benchmark (all extra voices) is in `phase2_riyad_wide/report.md`.\n")

# ------------------------------------------------------------------------------------------------- 1b
A.append("## 1b. Albani's file of Riyad as-Saliheen\n")
A.append("The file holds only the pages on which Albani wrote a footnote: 94 hadith of the 1,896 (5.0%). His label in the file is his voice for those hadith (rung A2). For the other 1,802 hadith his voice "
         "comes from the other rungs of the evidence ladder (his Mishkat label A3, Sahih al-Jami' A4, Silsila Sahiha A5, Sahihayn inference A1), so the verdicts reconcile to the whole book.\n")
lab_cls = collections.Counter()
lab_fam = collections.Counter()
file_rows = []
for a in alb_file:
    f = int(a["mapped_fahl_number"])
    fam = fam_label(a["albani_label"]) if a["albani_label"].strip() not in ("", "-") else "NO_LABEL"
    cl = "N" if fam in ("NO_LABEL", "UNGRADED", "NOT_STUDIED") else fcls(fam)
    lab_cls[cl] += 1
    lab_fam[fam] += 1
    r = BY_F[f]
    file_rows.append({"albani_number": a["albani_number"], "fahl": f, "chapter": a["fahl_chapter"], "label_in_file": a["albani_label"], "file_family": fam, "file_class": cl,
                      "albani_ladder_class": r["albani_class"], "albani_rung": r["albani_rung"], "arnaut_class": r["arnaut_class"], "arnaut_rung": r["arnaut_rung"], "arnaut_raw": r["arnaut_raw"],
                      "combined_class": r["class"], "wide_class": r["wide_class"], "sources": ",".join(r["sources"]), "categories": ",".join(k for k, v in cat16(r["_f"]).items() if v),
                      "text_start": clean(r["text"])[:240], "footnote": clean(a["albani_footnote"])[:400], "_row": r})
chk("94 file entries mapped to distinct Fahl numbers or repeated", len(file_rows) == 94)
A.append("### 1b-1. His labels in the file\n")
A.append(md(["family", "entries"], [[k, v] for k, v in lab_fam.most_common()] + [["TOTAL", sum(lab_fam.values())]]))
A.append(md(["class", "entries"], [["S sahih family", lab_cls["S"]], ["H hasan family", lab_cls["H"]], ["O other verdict (shadh, mixed)", lab_cls["O"]], ["D da'if", lab_cls["D"]],
                                    ["no label (comment only)", lab_cls["N"]], ["L = S+H", lab_cls["S"] + lab_cls["H"]], ["D' = D+O", lab_cls["D"] + lab_cls["O"]], ["TOTAL", sum(lab_cls.values())]]))
chk("94 = S+H+O+D+no label", sum(lab_cls.values()) == 94)

A.append("### 1b-2. Reconciling to the Riyad total (1,896)\n")
rung = collections.Counter(r["albani_rung"].split("_")[0] for r in RIY)
A.append("Where Albani's verdict for each of the 1,896 hadith comes from: " + ", ".join(f"{k} {rung[k]}" for k in ("A2", "A3", "A4", "A5", "A1", "A0")) + f" (sum {sum(rung.values())}). "
         "A2 = his Riyad file (the 94 pages minus the 8 comments without a label = 86), A3 his Mishkat label, A4 his Sahih al-Jami' grade, A5 the Silsila Sahiha, A1 Sahihayn inference, A0 nothing.\n")
chk("rungs add up to 1896", sum(rung.values()) == 1896)
rec = [["file labels only (94 pages)", lab_cls["S"], lab_cls["H"], lab_cls["O"], lab_cls["D"], lab_cls["N"], lab_cls["S"] + lab_cls["H"], lab_cls["D"] + lab_cls["O"], 94],
       ["Albani, full ladder (all hadith)"] + [cnt["albani_class"][c] for c in CLASSES] + [cnt["albani_class"]["S"] + cnt["albani_class"]["H"], cnt["albani_class"]["D"] + cnt["albani_class"]["O"], 1896],
       ["Arna'ut, full ladder"] + [cnt["arnaut_class"][c] for c in CLASSES] + [cnt["arnaut_class"]["S"] + cnt["arnaut_class"]["H"], cnt["arnaut_class"]["D"] + cnt["arnaut_class"]["O"], 1896],
       ["Combined (either)"] + [cnt["class"][c] for c in CLASSES] + [cnt["class"]["S"] + cnt["class"]["H"], cnt["class"]["D"] + cnt["class"]["O"], 1896]]
A.append(md(["voice", "S", "H", "O", "D", "U (no label for the file row)", "L = S+H", "D' = D+O", "total"], rec))
A.append("Your gate was: Albani's sahih + da'if must reconcile to the Riyad total. With the file alone it cannot (it covers 94 hadith); with the ladder it does: L + D' + U = 1,896 for Albani, for Arna'ut and combined.\n")

A.append("### 1b-3. The 94 file hadith against Arna'ut's voice and the combined benchmark\n")
mx = collections.Counter((fr["file_class"], fr["arnaut_class"]) for fr in file_rows)
labels = ["S", "H", "O", "D", "N"]
A.append(md(["Albani's file label \\ Arna'ut (ladder)"] + CLASSES + ["total"], [[{"N": "no label"}.get(a_, a_)] + [mx[(a_, b)] for b in CLASSES] + [sum(mx[(a_, b)] for b in CLASSES)] for a_ in labels] +
            [["total"] + [sum(mx[(a_, b)] for a_ in labels) for b in CLASSES] + [94]]))
agree = sum(mx[(c, c)] for c in "SHOD")
crossL = sum(v for (a_, b), v in mx.items() if a_ in ("S", "H") and b in ("D", "O")) + sum(v for (a_, b), v in mx.items() if a_ in ("D", "O") and b in ("S", "H"))
A.append(f"Same class in both: {agree}. On opposite sides of the lenient line (one says sahih/hasan, the other da'if/other): {crossL}. "
         f"Combined class of the 94: " + ", ".join(f"{c} {sum(1 for fr in file_rows if fr['combined_class'] == c)}" for c in CLASSES) + ".\n")
chk("94-cell matrix adds up", sum(mx.values()) == 94)
dis = [fr for fr in file_rows if fr["file_class"] in "SHOD" and fr["file_class"] != fr["arnaut_class"] and fr["arnaut_class"] != "U"]
A.append(f"Entries where Albani's file label and Arna'ut's grade are different classes (both graded): {len(dis)}; every one is in `phase1b_albani_file_94.csv` (columns label_in_file / arnaut_raw) and in `lists/` of Phase 2 (disagreements_albani_vs_arnaut.txt) with the matn.\n")

A.append("### 1b-4. The 16 categories for the 94 hadith of Albani's file\n")
rows94 = [fr["_row"] for fr in file_rows]
grp94 = {"ALL": lambda r: True, "S": lambda r: r["class"] == "S", "H": lambda r: r["class"] == "H", "L": lambda r: r["class"] in "SH", "DO": lambda r: r["class"] in "DO", "U": lambda r: r["class"] == "U"}
t94 = []
for c in CAT16:
    t94.append([c] + [sum(1 for r in rows94 if grp94[g](r) and cat16(r["_f"])[c]) for g in G6])
p94 = [[f"{p}  {PART_DEF[p]}"] + [sum(1 for r in rows94 if grp94[g](r) and part_of(r["_f"]) == p) for g in G6] for p in PART]
tot94 = ["TOTAL"] + [sum(1 for r in rows94 if grp94[g](r)) for g in G6]
chk("94: P cells add up per group", all(sum(p[1 + i] for p in p94) == tot94[1 + i] for i in range(len(G6))))
chk("94: L + D' + U = ALL", tot94[4] + tot94[5] + tot94[6] == tot94[1])
A.append(md(["category"] + [GH[g] for g in G6], t94 + [tot94]))
A.append(md(["completion cell"] + [GH[g] for g in G6], p94 + [tot94]))

# ------------------------------------------------------------------------------------------------- write files
# by-hadith CSV
with open(OUT + "phase1a_by_hadith.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh)
    cols = ["fahl", "risalah_printed", "chapter", "wording_status", "match_pct_body", "real_diffs_body", "at_least_1", "at_least_2", "at_least_3", "at_least_4", "REAL_by_rule", "class", "albani_class",
            "arnaut_class", "wide_class", "sources", "completion_cell"] + CAT16 + ["text_start"]
    w.writerow(cols)
    for r in RIY:
        x = rule.get(r["id"])
        cat = cat16(r["_f"])
        w.writerow([r["id"], x["risalah_number_as_printed"] if x else "", x["fahl_chapter"] if x else "", x["phase1_status"] if x else "ONLY_IN_FAHL", x["match_pct_body"] if x else "",
                    x["real_diffs_body"] if x else "", x["at_least_1"] if x else "", x["at_least_2"] if x else "", x["at_least_3"] if x else "", x["at_least_4"] if x else "",
                    x["REAL_DIFFERENCE_by_rule"] if x else "", r["class"], r["albani_class"], r["arnaut_class"], r["wide_class"], ",".join(r["sources"]), part_of(r["_f"])] +
                   [int(bool(cat[c])) for c in CAT16] + [clean(r["text"])[:200]])
with open(OUT + "phase1b_albani_file_94.csv", "w", newline="", encoding="utf-8-sig") as fh:
    w = csv.writer(fh)
    cols = ["albani_number", "fahl", "chapter", "label_in_file", "file_family", "file_class", "albani_ladder_class", "albani_rung", "arnaut_class", "arnaut_rung", "arnaut_raw", "combined_class",
            "wide_class", "sources", "categories", "text_start", "footnote"]
    w.writerow(cols)
    for fr in file_rows:
        w.writerow([fr[c] for c in cols])

# list: >=3 real differences
with open(OUT + "lists/real_differences_at_least_3.txt", "w", encoding="utf-8") as fh:
    fh.write(f"Riyad hadith with at least 3 real wording differences in the body between al-Fahl and al-Risalah ({len(a3_ids)}); REAL BY RULE = yes for {len(real_ids)} of them\n" + "=" * 100 + "\n\n")
    for f in a3_ids:
        r, x, c = BY_F[f], rule[f], cmp_[f]
        fh.write(f"F#{f}  R#{x['risalah_number_as_printed']}  chapter {x['fahl_chapter']}  | match {x['match_pct_body']}%  real diffs in body {x['real_diffs_body']}  REAL BY RULE: {x['REAL_DIFFERENCE_by_rule']}\n")
        fh.write(f"   benchmark class {r['class']} (Albani {r['albani_class']} [{clean(r['albani_raw'])[:40]}], Arna'ut {r['arnaut_class']} [{clean(r['arnaut_raw'])[:40]}]); sources {','.join(r['sources']) or '-'}; "
                 f"categories {','.join(k for k, v in cat16(r['_f']).items() if v) or '-'}; cell {part_of(r['_f'])}\n")
        for d in c["diffs"]:
            if d["kind"] in ("different_wording", "extra_in_fahl", "extra_in_risalah", "minor_word_form") and d["hzone"] == "H":
                fh.write(f"   - {d['kind']}: Fahl [{clean(d['fahl'])[:160]}]  Risalah [{clean(d['risalah'])[:160]}]\n")
        fh.write("   text (Fahl): " + clean(r["text"])[:500] + "\n\n")

NUM["checks_failed"] = [l for l, ok in NUM["checks"] if not ok]
A.append(f"\n---\nChecks: {len(NUM['checks'])} reconciliation checks, failed: {NUM['checks_failed'] or 'none'}.\n")
open(OUT + "report.md", "w", encoding="utf-8").write("\n".join(A))
json.dump({"generated": NUM["generated"], "groups": {g: dict(zip(["name", "hadith"] + [k for k, _ in BUCKETS], tab_groups[g])) for g in GALL},
           "checks": len(NUM["checks"]), "checks_failed": NUM["checks_failed"], "real_ids": real_ids, "at_least_3": a3_ids,
           "albani_file_labels": dict(lab_fam), "albani_file_classes": dict(lab_cls), "albani_rungs": dict(rung)}, open(OUT + "numbers.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)

# workbook
wb = xlsxwriter.Workbook(OUT + "workbook.xlsx")
hb = wb.add_format({"bold": True, "bg_color": "#DDEBF7", "text_wrap": True, "valign": "top", "border": 1})
bf = wb.add_format({"bold": True})
tf = wb.add_format({"bold": True, "font_size": 12})
wrap = wb.add_format({"text_wrap": True, "valign": "top"})


def table(ws, r, title, head, rows):
    ws.write(r, 0, title, tf)
    r += 1
    for j, h in enumerate(head):
        ws.write(r, j, h, hb)
    for row in rows:
        r += 1
        for j, v in enumerate(row):
            ws.write(r, j, v)
    return r + 3


ws = wb.add_worksheet("README")
ws.set_column(0, 0, 150, wrap)
for i, line in enumerate(["Phase 1 under the standing rules (v4): editions (1a) and Albani's file (1b)", f"generated {NUM['generated']}",
                          "Groups: S sahih family, H hasan family, L = S+H (lenient), O other verdicts, D da'if, D' = D+O, U ungraded; L + D' + U = whole book (1,896).",
                          "16 categories: " + "; ".join(f"{k} = {v}" for k, v in CAT16_DEF.items()),
                          "Completion cells P1..P11: " + "; ".join(f"{k} {v}" for k, v in PART_DEF.items()),
                          "Sheets: 1a_groups, 1a_categories, 1b_labels, 1b_reconcile, 1b_94_vs_Arnaut, 1b_categories_94, 1a_by_hadith (all 1,896), 1b_albani_file_94"]):
    ws.write(i, 0, line, bf if i == 0 else wrap)
ws = wb.add_worksheet("1a_groups")
ws.set_column(0, 0, 44)
table(ws, 0, "Wording differences by grade group", ["group", "hadith"] + [BH[k] for k, _ in BUCKETS], [tab_groups[g] for g in GALL])
ws = wb.add_worksheet("1a_categories")
ws.set_column(0, 0, 60)
r_ = 0
for title, (rows, prow, tot) in CATTABS.items():
    r_ = table(ws, r_, title + " - 16 categories", ["category"] + [GH[g] for g in G6], rows + [tot])
    r_ = table(ws, r_, title + " - completion cells", ["cell"] + [GH[g] for g in G6], prow + [tot])
ws = wb.add_worksheet("1b_labels")
ws.set_column(0, 0, 44)
r_ = table(ws, 0, "Albani's labels in his Riyad file", ["family", "entries"], [[k, v] for k, v in lab_fam.most_common()] + [["TOTAL", 94]])
table(ws, r_, "Classes", ["class", "entries"], [[k, lab_cls[k]] for k in ("S", "H", "O", "D", "N")])
ws = wb.add_worksheet("1b_reconcile")
ws.set_column(0, 0, 40)
table(ws, 0, "Reconciliation to the Riyad total", ["voice", "S", "H", "O", "D", "U / no label", "L", "D'", "total"], rec)
ws = wb.add_worksheet("1b_94_vs_Arnaut")
ws.set_column(0, 0, 40)
table(ws, 0, "Albani's file label (rows) x Arna'ut ladder class (columns)", ["label \\ Arna'ut"] + CLASSES + ["total"],
      [[a_] + [mx[(a_, b)] for b in CLASSES] + [sum(mx[(a_, b)] for b in CLASSES)] for a_ in labels])
ws = wb.add_worksheet("1b_categories_94")
ws.set_column(0, 0, 60)
r_ = table(ws, 0, "16 categories of the 94", ["category"] + [GH[g] for g in G6], t94 + [tot94])
table(ws, r_, "Completion cells of the 94", ["cell"] + [GH[g] for g in G6], p94 + [tot94])
for nm, fn in (("1a_by_hadith", "phase1a_by_hadith.csv"), ("1b_albani_file_94", "phase1b_albani_file_94.csv")):
    ws = wb.add_worksheet(nm)
    for i, row in enumerate(csv.reader(open(OUT + fn, encoding="utf-8-sig"))):
        for j, v in enumerate(row):
            ws.write(i, j, v)
    ws.freeze_panes(1, 0)
wb.close()
print(OUT, "checks", len(NUM["checks"]), "failed", NUM["checks_failed"])
