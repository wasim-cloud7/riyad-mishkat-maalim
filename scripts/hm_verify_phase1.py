#!/usr/bin/env python3
"""Independent recount of the Phase 1 (v4) numbers from phase1a_by_hadith.csv and the numbers.json written by hm_phase1.py"""
import csv
import json
import os

OUT = os.environ.get("HM_OUT", "/home/claude/outputs/v4/") + "phase1/"
rows = list(csv.DictReader(open(OUT + "phase1a_by_hadith.csv", encoding="utf-8-sig")))
num = json.load(open(OUT + "numbers.json", encoding="utf-8"))
assert len(rows) == 1896
G = {"ALL": lambda r: True, "S": lambda r: r["class"] == "S", "H": lambda r: r["class"] == "H", "L": lambda r: r["class"] in ("S", "H"), "D": lambda r: r["class"] == "D",
     "O": lambda r: r["class"] == "O", "DO": lambda r: r["class"] in ("D", "O"), "U": lambda r: r["class"] == "U", "DOU": lambda r: r["class"] in ("D", "O", "U")}
B = {"paired": lambda r: r["wording_status"] != "ONLY_IN_FAHL", "notpaired": lambda r: r["wording_status"] == "ONLY_IN_FAHL", "same": lambda r: r["wording_status"] not in ("ONLY_IN_FAHL", "WORDING_DIFFERENCES"),
     "wd": lambda r: r["wording_status"] == "WORDING_DIFFERENCES", "a1": lambda r: r["at_least_1"] == "1", "a2": lambda r: r["at_least_2"] == "1", "a3": lambda r: r["at_least_3"] == "1",
     "a4": lambda r: r["at_least_4"] == "1", "real": lambda r: r["REAL_by_rule"] == "YES"}
bad = 0
n = 0
for g, gf in G.items():
    rs = [r for r in rows if gf(r)]
    ref = num["groups"][g]
    for k, bf in B.items():
        n += 1
        if sum(1 for r in rs if bf(r)) != ref[k]:
            bad += 1
            print("MISMATCH", g, k, sum(1 for r in rs if bf(r)), ref[k])
    n += 1
    if len(rs) != ref["hadith"]:
        bad += 1
        print("MISMATCH hadith", g)
# L + D' + U, categories partition, cells
cells = {}
for r in rows:
    cells[r["completion_cell"]] = cells.get(r["completion_cell"], 0) + 1
n += 1
bad += sum(cells.values()) != 1896
cats = ["B.O", "B", "M.O", "M", "BMA", "BMAO", "B.P.M.O", "B.P.M", "4S.O", "4S", "MW.O", "MW", "MA.O", "MA", "OB.O", "OB"]
# category recount from the sources column (independent of hm_engine.cat16)
for r in rows:
    u = set(filter(None, r["sources"].split(",")))
    b, m, s, a, w, o = "B" in u, "M" in u, bool(u & {"D", "T", "N", "J"}), "A" in u, "MAL" in u, bool(u - {"B", "M", "D", "T", "N", "J", "A", "MAL"})
    oth = lambda *x: any(x)  # noqa: E731
    want = {"B.O": b and not oth(m, s, a, w, o), "B": b and oth(m, s, a, w, o), "M.O": m and not oth(b, s, a, w, o), "M": m and oth(b, s, a, w, o), "BMA": b and m and oth(s, a, w, o),
            "BMAO": b and m and not oth(s, a, w, o), "B.P.M.O": (b or m) and not oth(s, a, w, o), "B.P.M": (b or m) and oth(s, a, w, o), "4S.O": s and not oth(b, m, a, w, o),
            "4S": s and oth(b, m, a, w, o), "MW.O": w and not oth(b, m, s, a, o), "MW": w and oth(b, m, s, a, o), "MA.O": a and not oth(b, m, s, w, o), "MA": a and oth(b, m, s, w, o),
            "OB.O": o and not oth(b, m, s, a, w), "OB": o and oth(b, m, s, a, w)}
    for c in cats:
        n += 1
        if bool(want[c]) != bool(int(r[c])):
            bad += 1
            print("MISMATCH category", r["fahl"], c)
print(f"Phase 1 verification: {n} independent comparisons, {bad} mismatches ->", "PASSED" if bad == 0 else "FAILED")
