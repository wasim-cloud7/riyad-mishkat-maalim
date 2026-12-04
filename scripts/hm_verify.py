#!/usr/bin/env python3
"""Independent re-count (does not import hm_engine) of the numbers of every phase straight from master.csv and in_quality_*.csv; compares with numbers.json.
Checks: 16 source categories per grade group, L + D' + U = n, the four states per target, every AND/OR region (strict and broad), the word-match bands of the INs, the Companion and numbering relations.
Usage: python3 -I hm_verify.py [phase_dir ...]"""
import csv
import json
import os
import sys

OUT = os.environ.get("HM_OUT", "/home/claude/outputs/v4/")
GRP = {"B": "B", "M": "M", "D": "4S", "T": "4S", "N": "4S", "J": "4S", "A": "MA", "MAL": "MW"}
CAT = ["B.O", "B", "M.O", "M", "BMA", "BMAO", "B.P.M.O", "B.P.M", "4S.O", "4S", "MW.O", "MW", "MA.O", "MA", "OB.O", "OB"]
CLS = {"ALL": None, "S": {"S"}, "H": {"H"}, "L": {"S", "H"}, "D": {"D"}, "O": {"O"}, "DO": {"D", "O"}, "U": {"U"}, "DOU": {"D", "O", "U"}}
BANDS = ["100", "90", "80", "70", "lt70"]


def groups(src):
    return {GRP.get(c, "OB") for c in src.split(",") if c}


def cats(g):
    n = len(g)
    c = set()
    if g == {"B"}: c.add("B.O")
    if "B" in g and n >= 2: c.add("B")
    if g == {"M"}: c.add("M.O")
    if "M" in g and n >= 2: c.add("M")
    if g == {"B", "M"}: c.add("BMAO")
    if {"B", "M"} <= g and n >= 3: c.add("BMA")
    if g and g <= {"B", "M"}: c.add("B.P.M.O")
    if g & {"B", "M"} and n >= 2 and (g - {"B", "M"}): c.add("B.P.M")
    for key, nm in (("4S", "4S"), ("MW", "MW"), ("MA", "MA"), ("OB", "OB")):
        if g == {key}: c.add(nm + ".O")
        if key in g and n >= 2: c.add(nm)
    return c


def band(v):
    return "100" if v >= 0.999 else "90" if v >= 0.90 else "80" if v >= 0.80 else "70" if v >= 0.70 else "lt70"


def main():
    dirs = sys.argv[1:] or ["phase2_riyad", "phase3_maalim", "phase4_mishkat", "phase3_maalim_hadith", "phase4_mishkat_hadith"]
    bad = 0
    nchecks = 0
    for d in dirs:
        rows = list(csv.DictReader(open(OUT + d + "/master.csv", encoding="utf-8-sig")))
        N = json.load(open(OUT + d + "/numbers.json"))
        Y, Z = N["targets"]
        # -------- 16 categories, per grade group
        for gname, cl in CLS.items():
            sel = [r for r in rows if cl is None or r["class"] in cl]
            cnt = {c: 0 for c in CAT}
            for r in sel:
                for c in cats(groups(r["sources"])):
                    cnt[c] += 1
            nn = N["profile"][gname]
            ok = (nn["n"] == len(sel)) and all(nn["cat16"][c] == cnt[c] for c in CAT)
            flag_bad = sum(1 for r in sel if (set(r["cat16_flags"].split(",")) & set(CAT)) != cats(groups(r["sources"])))
            nchecks += 1
            if not ok or flag_bad:
                bad += 1
                print("MISMATCH categories", d, gname, "n", nn["n"], len(sel), "flag_bad", flag_bad, {c: (nn["cat16"][c], cnt[c]) for c in CAT if nn["cat16"][c] != cnt[c]})
        # -------- whole-book identity
        cc = {k: sum(1 for r in rows if r["class"] in v) for k, v in {"L": {"S", "H"}, "DO": {"D", "O"}, "U": {"U"}}.items()}
        tot = cc["L"] + cc["DO"] + cc["U"]
        nchecks += 1
        if tot != len(rows):
            bad += 1
        # -------- states and regions
        for gname, cl in CLS.items():
            sel = [r for r in rows if cl is None or r["class"] in cl]
            sy = [r[f"state_{Y}"] for r in sel]
            sz = [r[f"state_{Z}"] for r in sel]
            bi = lambda s: s in ("IN", "FAM")  # noqa: E731
            exp = {
                "in_Y": sum(s == "IN" for s in sy), "out_Y": sum(s == "OUT" for s in sy), "unres_Y": sum(s in ("FAM", "UNRES") for s in sy), "fam_Y": sum(s == "FAM" for s in sy),
                "bin_Y": sum(bi(s) for s in sy), "bunres_Y": sum(s == "UNRES" for s in sy),
                "in_Z": sum(s == "IN" for s in sz), "out_Z": sum(s == "OUT" for s in sz), "unres_Z": sum(s in ("FAM", "UNRES") for s in sz), "fam_Z": sum(s == "FAM" for s in sz),
                "bin_Z": sum(bi(s) for s in sz), "bunres_Z": sum(s == "UNRES" for s in sz),
                "in_both": sum(a == "IN" and b == "IN" for a, b in zip(sy, sz)), "in_either": sum(a == "IN" or b == "IN" for a, b in zip(sy, sz)),
                "out_both": sum(a == "OUT" and b == "OUT" for a, b in zip(sy, sz)), "out_either": sum(a == "OUT" or b == "OUT" for a, b in zip(sy, sz)),
                "unres_both": sum(a in ("FAM", "UNRES") and b in ("FAM", "UNRES") for a, b in zip(sy, sz)), "unres_either": sum(a in ("FAM", "UNRES") or b in ("FAM", "UNRES") for a, b in zip(sy, sz)),
                "neither_confirmed": sum(a != "IN" and b != "IN" for a, b in zip(sy, sz)), "notin_either": sum(a != "IN" or b != "IN" for a, b in zip(sy, sz)),
                "bin_both": sum(bi(a) and bi(b) for a, b in zip(sy, sz)), "bin_either": sum(bi(a) or bi(b) for a, b in zip(sy, sz)),
                "bneither": sum(not bi(a) and not bi(b) for a, b in zip(sy, sz)), "bnotin_either": sum(not bi(a) or not bi(b) for a, b in zip(sy, sz)),
                "bunres_both": sum(a == "UNRES" and b == "UNRES" for a, b in zip(sy, sz)), "bunres_either": sum(a == "UNRES" or b == "UNRES" for a, b in zip(sy, sz)),
                "fam_both": sum(a == "FAM" and b == "FAM" for a, b in zip(sy, sz)), "fam_either": sum(a == "FAM" or b == "FAM" for a, b in zip(sy, sz)),
                "bin_Y_only": sum(bi(a) and not bi(b) for a, b in zip(sy, sz)), "bin_Z_only": sum(bi(b) and not bi(a) for a, b in zip(sy, sz)),
                "in_Y_only": sum(a == "IN" and b != "IN" for a, b in zip(sy, sz)), "in_Z_only": sum(b == "IN" and a != "IN" for a, b in zip(sy, sz))}
            nchecks += 1
            diff = {k: (v, N["regions"][gname][k]) for k, v in exp.items() if N["regions"][gname][k] != v}
            if diff:
                bad += 1
                print("MISMATCH regions", d, gname, diff)
        # -------- quality of the INs and other-Companion matches
        gcls = {r["id"]: r["class"] for r in rows}
        for T in (Y, Z):
            if not os.path.exists(OUT + d + f"/in_quality_{T}.csv"):
                continue   # hadith-scope runs write no lists / quality files
            q = list(csv.DictReader(open(OUT + d + f"/in_quality_{T}.csv", encoding="utf-8-sig")))
            for r in q:
                r["_cls"] = gcls[r["base id"]]
            for gname, cl in CLS.items():
                for stname, key in (("IN (same Companion)", "IN"), ("text matches, other Companion", "FAM"), ("weaker resemblance only", "UNRES")):
                    sel = [r for r in q if (cl is None or r["_cls"] in cl) and r["state vs " + T.capitalize() if False else "state vs " + {"riyad": "Riyad", "mishkat": "Mishkat", "maalim": "Ma'alim"}[T]] == stname]
                    nn = N["inq"][T][gname][key]
                    bb = {b: sum(1 for r in sel if band(float(r["words matching (0-1)"])) == b) for b in BANDS}
                    xx = {b: sum(1 for r in sel if band(float(r["shorter found (0-1)"])) == b) for b in BANDS}
                    ok = (nn["n"] == len(sel)) and bb == nn["bands_both"] and xx == nn["bands_exc"]
                    cmpc = {k: sum(1 for r in sel if r["Companion"].startswith(pref)) for k, pref in (("same", "same Companion"), ("unknown", "Companion not readable"), ("different", "other Companion"), ("via_kin", "names differ"))}
                    ok = ok and all(nn["cmp"][k] == v for k, v in cmpc.items())
                    nchecks += 1
                    if not ok:
                        bad += 1
                        print("MISMATCH quality", d, T, gname, key, nn["n"], len(sel), bb, nn["bands_both"])
        print(d, "n", len(rows), "L", cc["L"], "D'", cc["DO"], "U", cc["U"], "sum", tot, "OK" if tot == len(rows) else "BAD")
    print(f"{nchecks} independent comparisons; verification", "PASSED" if bad == 0 else f"FAILED ({bad})")


if __name__ == "__main__":
    main()
