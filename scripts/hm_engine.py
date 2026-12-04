#!/usr/bin/env python3
"""Generic counting engine: run any of the three books as BASE against the other two (Y, Z).

Implements the standing rules:
  * benchmark = Albani and/or Arna'ut (most favourable verdict); classes S / H / O / D / U; lenient L = S + H; D' = D + O ; L + D' + U = whole set
  * every hadith carries its grade pair (Albani, Arna'ut) and pair type; disagreement types are counted
  * region algebra (AND / OR / left-out) for every grade group, 3x3 grids, union identities
  * 16 source categories (B.O, B, M.O, M, BMA, BMAO, B.P.M.O, B.P.M, 4S.O, 4S, MW.O, MW, MA.O, MA, OB.O, OB) + disjoint completion partition
    P1..P11 that always sums to the set total, 63 exact patterns, per-book membership, the user's six standing partition counts
  * every list file starts with a profile header (classes, pairs, 16 categories, completion check)
Outputs (per phase): numbers.json, report.md, workbook.xlsx, master.csv, lists/*.txt
"""
import collections
import csv
import datetime
import itertools
import json
import os
import pickle
import re
import sys

sys.path.insert(0, "/home/claude/scripts")
from phase2_build import DAIF_SET, HASAN_SET, OTHER_SET, SAHIH_SET  # noqa: E402

D = "/home/claude/work/data/"
OUTROOT = os.environ.get("HM_OUT", "/home/claude/outputs/v4/")
MASTERS = os.environ.get("HM_MASTERS", D + "masters_v4.pkl")
SHORT = {"riyad": "Riyad", "mishkat": "Mishkat", "maalim": "Ma'alim"}
SUN4 = {"D", "T", "N", "J"}
SIX = {"B", "M", "D", "T", "N", "J"}
CLASSES = ["S", "H", "O", "D", "U"]
CLASS_NAME = {"S": "sahih family", "H": "hasan family", "O": "other verdict (shadh/mursal/layyin/conditional)", "D": "da'if/mawdu", "U": "ungraded"}
GROUPS = [("ALL", lambda r: True), ("S", lambda r: r["_c"] == "S"), ("H", lambda r: r["_c"] == "H"), ("L", lambda r: r["_c"] in "SH"),
          ("D", lambda r: r["_c"] == "D"), ("O", lambda r: r["_c"] == "O"), ("DO", lambda r: r["_c"] in "DO"), ("U", lambda r: r["_c"] == "U"),
          ("DOU", lambda r: r["_c"] in "DOU")]
GROUP_NAME = {"ALL": "whole book", "S": "sahih (S)", "H": "hasan (H)", "L": "lenient = sahih + hasan (L)", "D": "da'if/mawdu (D)", "O": "other verdicts (O)",
              "DO": "da'if + other (D')", "U": "ungraded (U)", "DOU": "da'if + other + ungraded (everything not L)"}
CAT16 = ["B.O", "B", "M.O", "M", "BMA", "BMAO", "B.P.M.O", "B.P.M", "4S.O", "4S", "MW.O", "MW", "MA.O", "MA", "OB.O", "OB"]
CAT16_DEF = {
    "B.O": "in Bukhari and in none of the other five groups", "B": "in Bukhari and also in at least one other group",
    "M.O": "in Muslim and in none of the other groups", "M": "in Muslim and also in at least one other group",
    "BMA": "in Bukhari AND Muslim and also in at least one more group", "BMAO": "in Bukhari AND Muslim and nothing else (muttafaq 'alayh only)",
    "B.P.M.O": "in Bukhari and/or Muslim and nothing else", "B.P.M": "in Bukhari and/or Muslim plus at least one other group",
    "4S.O": "in the four Sunan (D/T/N/J) and nothing else", "4S": "in the four Sunan and also in another group",
    "MW.O": "in Muwatta and nothing else", "MW": "in Muwatta and also in another group",
    "MA.O": "in Musnad Ahmad and nothing else", "MA": "in Musnad Ahmad and also in another group",
    "OB.O": "in other books only", "OB": "in other books and also in another group"}
PART = ["P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "P9", "P10", "P11"]
PART_DEF = {"P1": "B.O  Bukhari only", "P2": "M.O  Muslim only", "P3": "BMAO  Bukhari+Muslim only", "P4": "4S.O  four Sunan only", "P5": "MA.O  Ahmad only",
            "P6": "MW.O  Muwatta only", "P7": "OB.O  other books only", "P8": "BMA  Bukhari+Muslim plus other group(s)",
            "P9": "exactly one of Bukhari/Muslim plus other group(s)", "P10": "no Bukhari/Muslim, two or more other groups", "P11": "no source recorded"}
ALLCODES = ["B", "M", "D", "T", "N", "J", "A", "MAL", "DAR", "HAK", "BAY", "KHZ", "TAB", "HIB", "DQ", "OTH"]
GRP6 = ["B", "M", "4S", "MA", "MW", "OB"]
INS = ("IN_CONFIRMED", "IN_PROBABLE")
STATE4 = ["IN", "FAM", "UNRES", "OUT"]
STATE4_NAME = {"IN": "IN (same Companion)", "FAM": "text matches, other Companion", "UNRES": "weaker resemblance only", "OUT": "left out (nothing comparable)"}
BANDS = [("100", "100% (identical wording)"), ("90", "90-99%"), ("80", "80-89%"), ("70", "70-79%"), ("lt70", "under 70%")]
NUMREL = [("agree", "source numbers agree"), ("differ", "source numbers differ"), ("none", "no comparable numbers"), ("mishkat", "Mishkat prints no source numbers")]
CMPREL = [("same", "same Companion"), ("unknown", "Companion not readable on one side"), ("different", "other Companion"),
          ("via_kin", "names differ, but one entry names its Companion only through his son/grandson ('from his father/grandfather'): possibly the same Companion")]
REL = [("identical", "identical wording (100%)"), ("excerpt", "one text is an excerpt of the other (the shorter is 95%+ inside the longer)"),
       ("close", "close wording (70%+ of all words line up in order)"), ("loose", "looser (matched mainly on rare words or on part of the text)")]


def fcls(f):
    """class letter of a grade family (inclusion-only voices count as lenient = H)"""
    return "H" if f == "INCLUDED_L" else "S" if f in SAHIH_SET else "H" if f in HASAN_SET else "D" if f in DAIF_SET else "O" if f in OTHER_SET else "U"


def albani_conflict(r):
    """Albani's different sources (A2 Riyad file / A3 Mishkat label / A4 Sahih al-Jami' / A5 Silsila Sahiha) give different classes"""
    return len({fcls(f) for k, f in r.get("albani_alts", [])}) > 1


def band_of(v):
    return "100" if v >= 0.999 else "90" if v >= 0.90 else "80" if v >= 0.80 else "70" if v >= 0.70 else "lt70"


def st4(r, y):
    """4 states against target y: IN (same Companion, confirmed or probable), FAM (text matches but the Companion differs), UNRES (weaker resemblance only), OUT"""
    s = r["status_" + y]
    return "IN" if s in INS else "FAM" if s == "DIFF_COMPANION" else "OUT" if s == "NOT_IN" else "UNRES"


def flags(r):
    u = set(r["sources"])
    return ("B" in u, "M" in u, bool(u & SUN4), "A" in u, "MAL" in u, bool(u - SIX - {"A", "MAL"}))


def part_of(f):
    b, m, s, a, w, o = f
    k = sum(f)
    if k == 0:
        return "P11"
    if k == 1:
        return "P1" if b else "P2" if m else "P4" if s else "P5" if a else "P6" if w else "P7"
    if b and m:
        return "P3" if k == 2 else "P8"
    if b or m:
        return "P9"
    return "P10"


def cat16(f):
    b, m, s, a, w, o = f
    oth = lambda *x: any(x)  # noqa: E731
    return {"B.O": b and not oth(m, s, a, w, o), "B": b and oth(m, s, a, w, o), "M.O": m and not oth(b, s, a, w, o), "M": m and oth(b, s, a, w, o),
            "BMA": b and m and oth(s, a, w, o), "BMAO": b and m and not oth(s, a, w, o), "B.P.M.O": (b or m) and not oth(s, a, w, o),
            "B.P.M": (b or m) and oth(s, a, w, o), "4S.O": s and not oth(b, m, a, w, o), "4S": s and oth(b, m, a, w, o),
            "MW.O": w and not oth(b, m, s, a, o), "MW": w and oth(b, m, s, a, o), "MA.O": a and not oth(b, m, s, w, o), "MA": a and oth(b, m, s, w, o),
            "OB.O": o and not oth(b, m, s, a, w), "OB": o and oth(b, m, s, a, w)}


def standing(rows):
    c = collections.Counter()
    for r in rows:
        u = set(r["sources"])
        six = bool(u & SIX)
        bm = bool(u & {"B", "M"})
        c["in Bukhari or Muslim"] += bm
        c["in Bukhari AND Muslim"] += ("B" in u and "M" in u)
        c["in Bukhari, not Muslim"] += ("B" in u and "M" not in u)
        c["in Muslim, not Bukhari"] += ("M" in u and "B" not in u)
        c["outside Bukhari and Muslim"] += (not bm)
        c["in the six books (siha sitta)"] += six
        c["outside the six books"] += (not six)
        c["in Musnad Ahmad, outside the six books"] += ("A" in u and not six)
        c["outside six books and outside Ahmad"] += (not six and "A" not in u)
        c["in Muwatta only (outside six and Ahmad)"] += ("MAL" in u and not six and "A" not in u)
        c["outside six, Ahmad and Muwatta"] += (not six and "A" not in u and "MAL" not in u)
    keys = ["in Bukhari or Muslim", "in Bukhari AND Muslim", "in Bukhari, not Muslim", "in Muslim, not Bukhari", "outside Bukhari and Muslim",
            "in the six books (siha sitta)", "outside the six books", "in Musnad Ahmad, outside the six books", "outside six books and outside Ahmad",
            "in Muwatta only (outside six and Ahmad)", "outside six, Ahmad and Muwatta"]
    return {k: c[k] for k in keys}


def profile(rows):
    n = len(rows)
    cl = collections.Counter(r["_c"] for r in rows)
    c16 = collections.Counter()
    part = collections.Counter()
    pat = collections.Counter()
    mem = collections.Counter()
    depth = collections.Counter()
    for r in rows:
        f = r["_f"]
        for k, v in cat16(f).items():
            c16[k] += bool(v)
        part[part_of(f)] += 1
        pat["+".join(g for g, x in zip(GRP6, f) if x) or "none"] += 1
        depth[sum(f)] += 1
        for code in r["sources"]:
            mem[code] += 1
    return {"n": n, "cls": {k: cl[k] for k in CLASSES}, "L": cl["S"] + cl["H"], "DO": cl["D"] + cl["O"],
            "cat16": {k: c16[k] for k in CAT16}, "part": {k: part[k] for k in PART}, "part_sum": sum(part.values()),
            "patterns": dict(pat), "members": {k: mem[k] for k in ALLCODES if mem[k]}, "depth": dict(sorted(depth.items())), "standing": standing(rows),
            "pairs": dict(collections.Counter(r["pair"] for r in rows))}


def clean(t):
    return re.sub(r"\s+", " ", str(t)).strip()


def ident(r):
    b = r["base"]
    if b == "riyad":
        return f"F#{r['id']} | Risalah no. {r.get('risalah_no', '')}"
    if b == "mishkat":
        return f"Mishkat #{r['id']}"
    return f"Ma'alim block {r['id']} (book no. {r.get('bookno', '')})"


def where(r):
    b = r["base"]
    if b == "riyad":
        return f"Ch.{r['chapter_no']} {r['chapter']}"
    if b == "mishkat":
        return clean(f"{r['book']} / {r['bab']} / {r['fasl']}")
    return clean(r.get("chapter", ""))


def header(r, ynames):
    gr = (f"Albani: {r['albani_family']} [{r['albani_rung'].split('_')[0]}]" + (f" «{clean(r['albani_raw'])}»" if r["albani_raw"] else "") +
          f" | Arna'ut: {r['arnaut_family']} [{r['arnaut_rung'].split('_')[0]}]" + (f" ({r['arnaut_raw']})" if r["arnaut_raw"] else "") +
          f" | pair {r['pair']} | combined {r['combined_family']} -> {r['_c']}")
    st = " | ".join(f"{SHORT[y]}: {r['status_' + y]}" + (f" (#{r['id_' + y]})" if r["id_" + y] != "" else "") for y in ynames)
    ex = ""
    if r.get("extra_voices"):
        ex = "\n   extra voices: " + "; ".join(f"{k}: {v[0]} «{clean(v[1])}»" for k, v in r["extra_voices"].items())
    if r.get("tirmidhi_own"):
        ex += "\n   Tirmidhi's own verdict on matched narration: " + "; ".join(f"T{n}: {v or '-'}" for n, v in r["tirmidhi_own"])
    if albani_conflict(r):
        ex += "\n   Albani's own sources disagree: " + "; ".join(f"{k} {f}" for k, f in r["albani_alts"])
    return (f"[{ident(r)}] {where(r)}\n   {gr}\n   Sources: {','.join(r['sources']) or '-'} | cell {part_of(r['_f'])} | {st}{ex}")


def prof_text(p, label):
    L = [f"Set: {label} - {p['n']} entries"]
    L.append("Grade classes: " + ", ".join(f"{k} {p['cls'][k]}" for k in CLASSES) + f"  (L = S+H = {p['L']}; D' = D+O = {p['DO']}; L + D' + U = {p['L'] + p['DO'] + p['cls']['U']})")
    L.append("16 source categories: " + " | ".join(f"{k} {p['cat16'][k]}" for k in CAT16))
    L.append("Completion (disjoint cells): " + " + ".join(f"{k} {p['part'][k]}" for k in PART) + f" = {p['part_sum']}" + ("  OK" if p["part_sum"] == p["n"] else "  MISMATCH"))
    L.append("Standing counts: " + " | ".join(f"{k} {v}" for k, v in p["standing"].items()))
    top = sorted(p["pairs"].items(), key=lambda x: -x[1])
    L.append("Albani/Arna'ut pair types: " + ", ".join(f"{k} {v}" for k, v in top))
    return "\n".join(L)


def write_list(path, title, intro, rows, ynames, label, closest=None):
    p = profile(rows)
    with open(path, "w", encoding="utf-8-sig") as f:
        f.write(title + "\n" + "=" * len(title) + "\n" + intro.strip() + "\n\n")
        f.write("PROFILE OF THIS LIST\n" + prof_text(p, label) + "\n\n" + "#" * 78 + "\n\n")
        for r in rows:
            f.write(header(r, ynames) + "\n")
            if closest:
                for y in ynames:
                    cl = closest(r, y)
                    if cl:
                        f.write(cl + "\n")
            f.write("   " + clean(r["text"]) + "\n" + "-" * 78 + "\n")
    return p


def run(base, ynames, phase_no, scope="all", write_lists=True, clsfield="class"):
    rows_all = pickle.load(open(MASTERS, "rb"))
    QQ = pickle.load(open(D + "quality_all.pkl", "rb"))
    M = {k: {r["id"]: r for r in v} for k, v in rows_all.items()}
    for k, v in rows_all.items():
        for r in v:
            r["_c"] = r[clsfield]
            r["_f"] = flags(r)
            for o in rows_all:
                if o != k:
                    r["q_" + o] = QQ[(k, o)].get(r["id"])
    Y, Z = ynames
    R = [r for r in rows_all[base] if scope == "all" or r["kind"] == "hadith"]
    N = len(R)
    out = os.path.join(OUTROOT, f"phase{phase_no}_{base}" + ("" if scope == "all" else "_" + scope) + ("" if clsfield == "class" else "_" + clsfield.replace("_class", "")))
    os.makedirs(out + "/lists", exist_ok=True)
    NUM = {"base": base, "targets": ynames, "scope": scope, "n": N, "generated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"), "classfield": clsfield}
    checks = []

    def chk(name, ok, detail=""):
        checks.append((name, bool(ok), detail))

    # ------------------------------------------------ grades
    fam = {k: collections.Counter(r[k] for r in R) for k in ("albani_family", "arnaut_family", "combined_family")}
    rung = {k: collections.Counter(r[k].split("_")[0] for r in R) for k in ("albani_rung", "arnaut_rung")}
    cls = {k: collections.Counter(r[k] for r in R) for k in ("albani_class", "arnaut_class", "_c")}
    NUM["families"] = {k: dict(v) for k, v in fam.items()}
    NUM["rungs"] = {k: dict(v) for k, v in rung.items()}
    NUM["classes"] = {"albani": {c: cls["albani_class"][c] for c in CLASSES}, "arnaut": {c: cls["arnaut_class"][c] for c in CLASSES}, "combined": {c: cls["_c"][c] for c in CLASSES}}
    for nm in ("albani", "arnaut", "combined"):
        chk(f"classes of {nm} add up to {N}", sum(NUM["classes"][nm].values()) == N)
    NUM["strict_sahih_combined"] = sum(1 for r in R if r["strict_sahih"])
    NUM["arnaut_internal_conflict(Sunan isnad weaker than Sahihayn inference)"] = sum(1 for r in R if r["arnaut_internal_conflict"])
    # pair matrix
    pm = collections.Counter((r["albani_class"], r["arnaut_class"]) for r in R)
    NUM["pair_matrix_class(Albani rows x Arna'ut cols)"] = {a: {n: pm[(a, n)] for n in CLASSES} for a in CLASSES}
    pf = collections.Counter((r["albani_family"], r["arnaut_family"]) for r in R)
    NUM["pair_matrix_family"] = {f"{a} || {n}": v for (a, n), v in sorted(pf.items(), key=lambda x: -x[1])}
    both = [r for r in R if r["albani_class"] != "U" and r["arnaut_class"] != "U"]
    NUM["both_graded"] = len(both)
    NUM["only_albani_graded"] = sum(1 for r in R if r["albani_class"] != "U" and r["arnaut_class"] == "U")
    NUM["only_arnaut_graded"] = sum(1 for r in R if r["albani_class"] == "U" and r["arnaut_class"] != "U")
    NUM["neither_graded"] = sum(1 for r in R if r["albani_class"] == "U" and r["arnaut_class"] == "U")
    chk("graded-by-both + only-Albani + only-Arna'ut + neither = N", NUM["both_graded"] + NUM["only_albani_graded"] + NUM["only_arnaut_graded"] + NUM["neither_graded"] == N)
    named = {
        "sahih by Albani / da'if by Arna'ut (S/D)": pm[("S", "D")], "sahih by Arna'ut / da'if by Albani (D/S)": pm[("D", "S")],
        "hasan by Albani / da'if by Arna'ut (H/D)": pm[("H", "D")], "hasan by Arna'ut / da'if by Albani (D/H)": pm[("D", "H")],
        "sahih by Albani / hasan by Arna'ut (S/H)": pm[("S", "H")], "sahih by Arna'ut / hasan by Albani (H/S)": pm[("H", "S")],
        "any pair involving 'other verdict' (O) with both graded": sum(pm[(a, n)] for a in CLASSES for n in CLASSES if (a == "O" or n == "O") and a != "U" and n != "U"),
        "agree (same class, both graded)": sum(pm[(c, c)] for c in "SHOD"),
        "disagree (different class, both graded)": len(both) - sum(pm[(c, c)] for c in "SHOD")}
    NUM["named_disagreements"] = named
    disagree = [r for r in both if r["albani_class"] != r["arnaut_class"]]
    # ------------------------------------------------ extra voices (v4): Azami, Muqbil (2 books), Suhaib, Mahir, Ma'alim's own printed grade
    voice_names = sorted({v for r in R for v in r["extra_voices"]})
    vsum = {}
    for v in voice_names:
        rv = [r for r in R if v in r["extra_voices"]]
        fam_c = collections.Counter(r["extra_voices"][v][0] for r in rv)
        cl_c = collections.Counter(fcls(r["extra_voices"][v][0]) for r in rv)
        vs = collections.Counter((r["class"], fcls(r["extra_voices"][v][0])) for r in rv)
        incl = all(f in ("INCLUDED_L", "DAIF") for f in fam_c)       # inclusion-only collection (no grade per hadith)
        vsum[v] = {"entries": len(rv), "inclusion_only": incl, "families": dict(fam_c), "classes": {c: cl_c[c] for c in CLASSES},
                   "combined_class_x_voice_class": {a: {b: vs[(a, b)] for b in CLASSES} for a in CLASSES},
                   "voice_lifts_combined_to_L": sum(1 for r in rv if r["class"] not in "SH" and fcls(r["extra_voices"][v][0]) in "SH"),
                   "voice_da_if_while_combined_L": sum(1 for r in rv if r["class"] in "SH" and fcls(r["extra_voices"][v][0]) == "D"),
                   # explicit voices: same class as the benchmark; inclusion voices: the benchmark also has the hadith in L (S or H)
                   "agree_with_combined": sum(1 for r in rv if (r["class"] in "SH") == (fcls(r["extra_voices"][v][0]) in "SH") and r["class"] != "U") if incl
                   else sum(1 for r in rv if r["class"] == fcls(r["extra_voices"][v][0]))}
        chk(f"voice {v}: classes add up to its {len(rv)} entries", sum(cl_c.values()) == len(rv))
    NUM["voices"] = vsum
    wcn = collections.Counter(r["wide_class"] for r in R)
    NUM["wide"] = {"classes": {c: wcn[c] for c in CLASSES}, "L": wcn["S"] + wcn["H"], "DO": wcn["D"] + wcn["O"], "total": sum(wcn.values()),
                   "moves_from_combined": {f"{a}->{b}": n for (a, b), n in sorted(collections.Counter((r["class"], r["wide_class"]) for r in R if r["class"] != r["wide_class"]).items())},
                   "entries_with_any_extra_voice": sum(1 for r in R if any(v != "Maalim_own" for v in r["extra_voices"])),
                   "entries_with_no_voice_at_all": sum(1 for r in R if not r["extra_voices"]),
                   "ungraded_by_benchmark_but_voiced": sum(1 for r in R if r["class"] == "U" and r["extra_voices"])}
    chk(f"wide classes add up to {N}", NUM["wide"]["total"] == N)
    chk("wide: L + D' + U = N", NUM["wide"]["L"] + NUM["wide"]["DO"] + wcn["U"] == N)
    chk("wide L is never smaller than the benchmark L", NUM["wide"]["L"] >= NUM["classes"]["combined"]["S"] + NUM["classes"]["combined"]["H"] if clsfield == "class" else True)
    conf = [r for r in R if albani_conflict(r)]
    NUM["albani_conflicts"] = {"entries": len(conf), "by_primary_rung": dict(collections.Counter(r["albani_rung"].split("_")[0] for r in conf)),
                               "by_class_set": dict(collections.Counter("/".join(sorted({fcls(f) for k, f in r["albani_alts"]})) for r in conf))}
    chk("named disagreement identity", named["agree (same class, both graded)"] + named["disagree (different class, both graded)"] == len(both))
    # AND / OR of the two scholars, per class
    sc_and_or = {}
    for nm, cs in (("sahih (S)", "S"), ("hasan (H)", "H"), ("lenient L = S+H", "SH"), ("da'if (D)", "D"), ("other (O)", "O"), ("da'if + other (D')", "DO"),
                   ("ungraded (U)", "U"), ("graded (S, H, O or D)", "SHOD")):
        al = sum(1 for r in R if r["albani_class"] in cs)
        an = sum(1 for r in R if r["arnaut_class"] in cs)
        ab = sum(1 for r in R if r["albani_class"] in cs and r["arnaut_class"] in cs)
        ar = sum(1 for r in R if r["albani_class"] in cs or r["arnaut_class"] in cs)
        sc_and_or[nm] = {"Albani": al, "Arna'ut": an, "both (AND)": ab, "either (OR)": ar, "only Albani": al - ab, "only Arna'ut": an - ab}
        chk(f"[scholars] {nm}: either = Albani + Arna'ut - both", ar == al + an - ab)
    NUM["scholar_and_or"] = sc_and_or

    # ------------------------------------------------ region algebra
    def sY(r):
        return r["s3_" + Y]

    def sZ(r):
        return r["s3_" + Z]
    def fY(r):
        return st4(r, Y)

    def fZ(r):
        return st4(r, Z)
    BI = ("IN", "FAM")   # broadened IN = same Companion or text matches with another Companion
    REG_B = [("fam_Y", lambda r: fY(r) == "FAM"), ("fam_Z", lambda r: fZ(r) == "FAM"), ("fam_both", lambda r: fY(r) == "FAM" and fZ(r) == "FAM"),
             ("fam_either", lambda r: fY(r) == "FAM" or fZ(r) == "FAM"),
             ("bin_Y", lambda r: fY(r) in BI), ("bin_Z", lambda r: fZ(r) in BI), ("bin_both", lambda r: fY(r) in BI and fZ(r) in BI), ("bin_either", lambda r: fY(r) in BI or fZ(r) in BI),
             ("bin_Y_only", lambda r: fY(r) in BI and fZ(r) not in BI), ("bin_Z_only", lambda r: fZ(r) in BI and fY(r) not in BI),
             ("bneither", lambda r: fY(r) not in BI and fZ(r) not in BI), ("bnotin_Y", lambda r: fY(r) not in BI), ("bnotin_Z", lambda r: fZ(r) not in BI),
             ("bnotin_either", lambda r: fY(r) not in BI or fZ(r) not in BI),
             ("bunres_Y", lambda r: fY(r) == "UNRES"), ("bunres_Z", lambda r: fZ(r) == "UNRES"), ("bunres_both", lambda r: fY(r) == "UNRES" and fZ(r) == "UNRES"),
             ("bunres_either", lambda r: fY(r) == "UNRES" or fZ(r) == "UNRES")]
    REG = [("in_Y", lambda r: sY(r) == "IN"), ("out_Y", lambda r: sY(r) == "OUT"), ("unres_Y", lambda r: sY(r) == "UNRES"), ("notin_Y", lambda r: sY(r) != "IN"),
           ("in_Z", lambda r: sZ(r) == "IN"), ("out_Z", lambda r: sZ(r) == "OUT"), ("unres_Z", lambda r: sZ(r) == "UNRES"), ("notin_Z", lambda r: sZ(r) != "IN"),
           ("in_both", lambda r: sY(r) == "IN" and sZ(r) == "IN"), ("in_either", lambda r: sY(r) == "IN" or sZ(r) == "IN"),
           ("in_Y_only", lambda r: sY(r) == "IN" and sZ(r) != "IN"), ("in_Z_only", lambda r: sZ(r) == "IN" and sY(r) != "IN"),
           ("out_both", lambda r: sY(r) == "OUT" and sZ(r) == "OUT"), ("out_either", lambda r: sY(r) == "OUT" or sZ(r) == "OUT"),
           ("neither_confirmed", lambda r: sY(r) != "IN" and sZ(r) != "IN"), ("unres_either", lambda r: sY(r) == "UNRES" or sZ(r) == "UNRES"),
           ("unres_both", lambda r: sY(r) == "UNRES" and sZ(r) == "UNRES"), ("notin_either", lambda r: sY(r) != "IN" or sZ(r) != "IN")] + REG_B
    REG_NAME = {
        "in_Y": f"included in {SHORT[Y]}", "out_Y": f"left out of {SHORT[Y]} (clear)", "unres_Y": f"unresolved vs {SHORT[Y]}", "notin_Y": f"not confirmed in {SHORT[Y]} (out + unresolved)",
        "in_Z": f"included in {SHORT[Z]}", "out_Z": f"left out of {SHORT[Z]} (clear)", "unres_Z": f"unresolved vs {SHORT[Z]}", "notin_Z": f"not confirmed in {SHORT[Z]} (out + unresolved)",
        "in_both": f"AND: included in both {SHORT[Y]} and {SHORT[Z]}", "in_either": f"OR: included in {SHORT[Y]} or {SHORT[Z]} (or both)",
        "in_Y_only": f"in {SHORT[Y]}, not confirmed in {SHORT[Z]}", "in_Z_only": f"in {SHORT[Z]}, not confirmed in {SHORT[Y]}",
        "out_both": f"AND of left-out: clearly left out of both", "out_either": f"OR of left-out: clearly left out of {SHORT[Y]} or of {SHORT[Z]}",
        "neither_confirmed": f"AND: not confirmed in {SHORT[Y]} and not confirmed in {SHORT[Z]} (confirmed in neither)", "unres_either": "OR: unresolved against {0} or {1} (or both)".format(SHORT[Y], SHORT[Z]),
        "unres_both": f"AND: unresolved against both {SHORT[Y]} and {SHORT[Z]}", "notin_either": f"OR: not confirmed in {SHORT[Y]} or not confirmed in {SHORT[Z]} (at least one missing)"}
    REG_NAME.update({
        "fam_Y": f"text matches in {SHORT[Y]} but with another Companion", "fam_Z": f"text matches in {SHORT[Z]} but with another Companion",
        "fam_both": f"AND: other-Companion text match in both {SHORT[Y]} and {SHORT[Z]}", "fam_either": f"OR: other-Companion text match in {SHORT[Y]} or {SHORT[Z]}",
        "bin_Y": f"BROAD IN: in {SHORT[Y]} (same Companion) or text match with another Companion", "bin_Z": f"BROAD IN: in {SHORT[Z]} (same Companion) or text match with another Companion",
        "bin_both": f"BROAD AND: broad-IN in both {SHORT[Y]} and {SHORT[Z]}", "bin_either": f"BROAD OR: broad-IN in {SHORT[Y]} or {SHORT[Z]} (or both)",
        "bin_Y_only": f"broad-IN in {SHORT[Y]}, not in {SHORT[Z]} even broadly", "bin_Z_only": f"broad-IN in {SHORT[Z]}, not in {SHORT[Y]} even broadly",
        "bneither": f"BROAD AND: in neither {SHORT[Y]} nor {SHORT[Z]} even broadly", "bnotin_Y": f"not broad-IN in {SHORT[Y]} (left out + weaker resemblance)",
        "bnotin_Z": f"not broad-IN in {SHORT[Z]} (left out + weaker resemblance)", "bnotin_either": f"BROAD OR: not broad-IN in {SHORT[Y]} or not broad-IN in {SHORT[Z]}",
        "bunres_Y": f"weaker resemblance only in {SHORT[Y]} (after broadening)", "bunres_Z": f"weaker resemblance only in {SHORT[Z]} (after broadening)",
        "bunres_both": f"BROAD AND: weaker resemblance only in both", "bunres_either": f"BROAD OR: weaker resemblance only in {SHORT[Y]} or {SHORT[Z]}"})
    GR = {g: [r for r in R if f(r)] for g, f in GROUPS}
    chk("L + D' + U = whole set", len(GR["L"]) + len(GR["DO"]) + len(GR["U"]) == N)
    chk("S + H = L", len(GR["S"]) + len(GR["H"]) == len(GR["L"]))
    regions = {}
    for g, rows_g in GR.items():
        regions[g] = {}
        for rn, fn in REG:
            regions[g][rn] = [r for r in rows_g if fn(r)]
    NUM["regions"] = {g: {rn: len(v) for rn, v in d.items()} for g, d in regions.items()}
    for g in GR:
        c = NUM["regions"][g]
        n = len(GR[g])
        chk(f"[{g}] union identity |Y or Z| = |Y|+|Z|-|both|", c["in_either"] == c["in_Y"] + c["in_Z"] - c["in_both"])
        chk(f"[{g}] left-out union identity", c["out_either"] == c["out_Y"] + c["out_Z"] - c["out_both"])
        chk(f"[{g}] in_both + Y_only + Z_only + neither_confirmed = {n}", c["in_both"] + c["in_Y_only"] + c["in_Z_only"] + c["neither_confirmed"] == n)
        chk(f"[{g}] in + out + unresolved vs {Y} = {n}", c["in_Y"] + c["out_Y"] + c["unres_Y"] == n)
        chk(f"[{g}] in + out + unresolved vs {Z} = {n}", c["in_Z"] + c["out_Z"] + c["unres_Z"] == n)
        # AND/OR counterparts and the broadened-IN (other-Companion) identities
        chk(f"[{g}] unresolved: either = Y + Z - both", c["unres_either"] == c["unres_Y"] + c["unres_Z"] - c["unres_both"])
        chk(f"[{g}] not confirmed: at-least-one-missing = Y + Z - confirmed-in-neither", c["notin_either"] == c["notin_Y"] + c["notin_Z"] - c["neither_confirmed"])
        chk(f"[{g}] not confirmed in at least one = {n} - in both", c["notin_either"] == n - c["in_both"])
        for T_, k_in, k_fam, k_bin, k_out, k_bun in ((Y, "in_Y", "fam_Y", "bin_Y", "out_Y", "bunres_Y"), (Z, "in_Z", "fam_Z", "bin_Z", "out_Z", "bunres_Z")):
            chk(f"[{g}] {T_}: same-Companion IN + other-Companion + weaker + left out = {n}", c[k_in] + c[k_fam] + c[k_bun] + c[k_out] == n)
            chk(f"[{g}] {T_}: broad IN = IN + other-Companion", c[k_bin] == c[k_in] + c[k_fam])
        chk(f"[{g}] strict unresolved = other-Companion + weaker (Y)", c["unres_Y"] == c["fam_Y"] + c["bunres_Y"])
        chk(f"[{g}] strict unresolved = other-Companion + weaker (Z)", c["unres_Z"] == c["fam_Z"] + c["bunres_Z"])
        chk(f"[{g}] broad union identity", c["bin_either"] == c["bin_Y"] + c["bin_Z"] - c["bin_both"])
        chk(f"[{g}] broad in_both + Y_only + Z_only + neither = {n}", c["bin_both"] + c["bin_Y_only"] + c["bin_Z_only"] + c["bneither"] == n)
        chk(f"[{g}] broad not-in: at-least-one-missing = {n} - broad both", c["bnotin_either"] == n - c["bin_both"])
        chk(f"[{g}] broad unresolved: either = Y + Z - both", c["bunres_either"] == c["bunres_Y"] + c["bunres_Z"] - c["bunres_both"])
        chk(f"[{g}] other-Companion: either = Y + Z - both", c["fam_either"] == c["fam_Y"] + c["fam_Z"] - c["fam_both"])
        chk(f"[{g}] broad regions contain the strict ones", c["bin_both"] >= c["in_both"] and c["bin_either"] >= c["in_either"] and c["bneither"] <= c["neither_confirmed"])
    grid = {}
    for g, rows_g in GR.items():
        gg = collections.Counter((sY(r), sZ(r)) for r in rows_g)
        grid[g] = {f"{Y}:{a} x {Z}:{b}": gg[(a, b)] for a in ("IN", "OUT", "UNRES") for b in ("IN", "OUT", "UNRES")}
        chk(f"[{g}] 3x3 grid sums to {len(rows_g)}", sum(gg.values()) == len(rows_g))
    NUM["grid3x3"] = grid
    grid4 = {}
    states_by_target = {}
    for g, rows_g in GR.items():
        gg = collections.Counter((fY(r), fZ(r)) for r in rows_g)
        grid4[g] = {f"{Y}:{a} x {Z}:{b}": gg[(a, b)] for a in STATE4 for b in STATE4}
        chk(f"[{g}] 4x4 grid sums to {len(rows_g)}", sum(gg.values()) == len(rows_g))
        states_by_target[g] = {T_: {s: sum(1 for r in rows_g if st4(r, T_) == s) for s in STATE4} for T_ in (Y, Z)}
    NUM["grid4x4"] = grid4
    NUM["states4"] = states_by_target
    # explicit AND / OR pairs (every AND count has its OR counterpart)
    PAIRS = [("included, same Companion (IN)", "in_both", "in_either"),
             ("included, broadened (same Companion or other-Companion text match)", "bin_both", "bin_either"),
             ("text matches with another Companion (not IN)", "fam_both", "fam_either"),
             ("left out (clear)", "out_both", "out_either"),
             ("weaker resemblance only, strict (includes other-Companion matches)", "unres_both", "unres_either"),
             ("weaker resemblance only, after broadening", "bunres_both", "bunres_either"),
             ("not confirmed (strict): in neither  /  at least one missing", "neither_confirmed", "notin_either"),
             ("not confirmed (broadened): in neither  /  at least one missing", "bneither", "bnotin_either")]
    NUM["and_or_pairs"] = {g: [[lab, NUM["regions"][g][a], NUM["regions"][g][o]] for lab, a, o in PAIRS] for g in GR}
    NUM["and_or_pair_keys"] = [[lab, a, o] for lab, a, o in PAIRS]
    # group-level OR/AND of the two lenient/da'if families as the user described
    NUM["or_examples"] = {
        f"L in {SHORT[Y]} + L in {SHORT[Z]} (OR)": NUM["regions"]["L"]["in_either"], f"L in {SHORT[Y]} AND in {SHORT[Z]}": NUM["regions"]["L"]["in_both"],
        f"DOU in {SHORT[Y]} + DOU in {SHORT[Z]} (OR)": NUM["regions"]["DOU"]["in_either"], f"DOU in {SHORT[Y]} AND in {SHORT[Z]}": NUM["regions"]["DOU"]["in_both"],
        f"L left out of {SHORT[Y]} + L left out of {SHORT[Z]} (OR)": NUM["regions"]["L"]["out_either"], f"L left out of both (AND)": NUM["regions"]["L"]["out_both"],
        f"DOU left out of {SHORT[Y]} or {SHORT[Z]} (OR)": NUM["regions"]["DOU"]["out_either"], f"DOU left out of both (AND)": NUM["regions"]["DOU"]["out_both"]}

    # ------------------------------------------------ quality of the matches: wording, Companion, source numbering
    def rel_of(q):
        return "identical" if q["both"] >= 0.999 else "excerpt" if q["exc"] >= 0.95 else "close" if q["both"] >= 0.70 else "loose"

    def qual_tables(sel, T_):
        qs = [r["q_" + T_] for r in sel]
        out = {"n": len(sel), "noq": sum(1 for q in qs if not q), "status": dict(collections.Counter(r["status_" + T_] for r in sel))}
        qs = [q for q in qs if q]
        out["bands_both"] = {k: sum(1 for q in qs if band_of(q["both"]) == k) for k, _ in BANDS}
        out["bands_exc"] = {k: sum(1 for q in qs if band_of(q["exc"]) == k) for k, _ in BANDS}
        out["relation"] = {k: sum(1 for q in qs if rel_of(q) == k) for k, _ in REL}
        out["cmp"] = {k: sum(1 for q in qs if q["cmp"] == k) for k, _ in CMPREL}
        out["num"] = {k: sum(1 for q in qs if q["num"] == k) for k, _ in NUMREL}
        out["num_x_band_both"] = {nk: {bk: sum(1 for q in qs if q["num"] == nk and band_of(q["both"]) == bk) for bk, _ in BANDS} for nk, _ in NUMREL}
        out["num_x_relation"] = {nk: {rk: sum(1 for q in qs if q["num"] == nk and rel_of(q) == rk) for rk, _ in REL} for nk, _ in NUMREL}
        out["cmp_x_band_both"] = {ck: {bk: sum(1 for q in qs if q["cmp"] == ck and band_of(q["both"]) == bk) for bk, _ in BANDS} for ck, _ in CMPREL}
        out["cmp_x_num"] = {ck: {nk: sum(1 for q in qs if q["cmp"] == ck and q["num"] == nk) for nk, _ in NUMREL} for ck, _ in CMPREL}
        out["mean_both"] = round(sum(q["both"] for q in qs) / len(qs), 4) if qs else None
        out["mean_exc"] = round(sum(q["exc"] for q in qs) / len(qs), 4) if qs else None
        return out
    NUM["inq"] = {}
    for T_ in ynames:
        NUM["inq"][T_] = {}
        for g, rows_g in GR.items():
            d_ = {s: qual_tables([r for r in rows_g if st4(r, T_) == s], T_) for s in ("IN", "FAM", "UNRES")}
            NUM["inq"][T_][g] = d_
            for s, t in d_.items():
                n_ = t["n"]
                chk(f"[{g}] quality vs {T_} / {s}: every pair has quality data", t["noq"] == 0)
                chk(f"[{g}] quality vs {T_} / {s}: wording bands add up to {n_}", sum(t["bands_both"].values()) == n_ and sum(t["bands_exc"].values()) == n_ and sum(t["relation"].values()) == n_)
                chk(f"[{g}] quality vs {T_} / {s}: Companion and numbering relations add up to {n_}", sum(t["cmp"].values()) == n_ and sum(t["num"].values()) == n_)
            chk(f"[{g}] {T_}: IN count equals the region count", d_["IN"]["n"] == NUM["regions"][g]["in_Y" if T_ == Y else "in_Z"])
            chk(f"[{g}] {T_}: other-Companion count equals the region count", d_["FAM"]["n"] == NUM["regions"][g]["fam_Y" if T_ == Y else "fam_Z"])
            chk(f"[{g}] {T_}: every IN has a same/unknown Companion and every other-Companion match a different (or kin-named) one",
                d_["IN"]["cmp"]["different"] == 0 and d_["IN"]["cmp"]["via_kin"] == 0 and d_["FAM"]["cmp"]["same"] == 0 and d_["FAM"]["cmp"]["unknown"] == 0)

    # ------------------------------------------------ source categories
    prof_all = {g: profile(GR[g]) for g in GR}
    NUM["profile"] = {g: {k: v for k, v in p.items() if k != "patterns"} for g, p in prof_all.items()}
    NUM["patterns"] = {g: prof_all[g]["patterns"] for g in ("ALL", "S", "L", "DOU")}
    for g, p in prof_all.items():
        chk(f"[{g}] completion partition sums to {p['n']}", p["part_sum"] == p["n"])
        chk(f"[{g}] B.P.M.O = B.O + M.O + BMAO", p["cat16"]["B.P.M.O"] == p["cat16"]["B.O"] + p["cat16"]["M.O"] + p["cat16"]["BMAO"])
    prof_reg = {}
    for g in ("ALL", "S", "H", "L", "DO", "U", "DOU"):
        prof_reg[g] = {rn: profile(v) for rn, v in regions[g].items()}
    NUM["profile_regions"] = {g: {rn: {"n": p["n"], "cat16": p["cat16"], "part": p["part"], "cls": p["cls"]} for rn, p in d.items()} for g, d in prof_reg.items()}

    # ------------------------------------------------ remaining entries of Y and Z after removing the base
    INS = ("IN_CONFIRMED", "IN_PROBABLE")
    rem = {}
    for T in ynames:
        TR = [r for r in rows_all[T]]
        fwd_incl = {r["id_" + T] for r in R if r["status_" + T] in INS and r["id_" + T] != ""}
        fwd_strict = {r["id_" + T] for r in R if r["status_" + T] == "IN_CONFIRMED" and r["id_" + T] != ""}
        rev_incl = {r["id"] for r in TR if r["status_" + base] in INS}
        rev_strict = {r["id"] for r in TR if r["status_" + base] == "IN_CONFIRMED"}
        removed = fwd_incl | rev_incl
        removed_s = fwd_strict | rev_strict
        rest = [r for r in TR if r["id"] not in removed]
        rest_s = [r for r in TR if r["id"] not in removed_s]
        BR = INS + ("DIFF_COMPANION",)   # broadened: a text match with another Companion also counts as "found"
        removed_b = {r["id_" + T] for r in R if r["status_" + T] in BR and r["id_" + T] != ""} | {r["id"] for r in TR if r["status_" + base] in BR}
        rest_b = [r for r in TR if r["id"] not in removed_b]
        full = [r for r in TR if r["kind"] == "hadith"]
        info = {"total": len(TR), "hadith_entries": len(full), "removed_incl_probable": len(removed), "removed_confirmed": len(removed_s),
                "remaining_incl_probable": len(rest), "remaining_strict": len(rest_s),
                "remaining_hadith_entries_incl": sum(1 for r in rest if r["kind"] == "hadith"), "remaining_hadith_entries_strict": sum(1 for r in rest_s if r["kind"] == "hadith"),
                "forward_matched": len(fwd_incl), "reverse_matched": len(rev_incl)}
        info["removed_broad"] = len(removed_b)
        info["remaining_broad"] = len(rest_b)
        info["remaining_hadith_entries_broad"] = sum(1 for r in rest_b if r["kind"] == "hadith")
        info["remaining_broad_by_group"] = {g: sum(1 for r in rest_b if dict(GROUPS)[g](r)) for g, _ in GROUPS}
        info["remaining_broad_profile"] = {k: v for k, v in profile(rest_b).items() if k not in ("patterns",)}
        chk(f"[remaining in {T}] broadened removal removes at least the strict removal", removed <= removed_b and len(rest_b) <= len(rest))
        chk(f"[remaining in {T}] broad classes + completion consistent", sum(info["remaining_broad_profile"]["cls"].values()) == len(rest_b) and info["remaining_broad_profile"]["part_sum"] == len(rest_b))
        rem[T] = {"info": info, "rows": rest, "rows_broad": rest_b}
        info["remaining_profile"] = {k: v for k, v in profile(rest).items() if k not in ("patterns",)}
        info["all_profile"] = {k: v for k, v in profile(TR).items() if k not in ("patterns",)}
        info["removed_profile"] = {k: v for k, v in profile([r for r in TR if r["id"] in removed]).items() if k not in ("patterns",)}
        pr = info["remaining_profile"]
        chk(f"[remaining in {T}] classes + completion consistent", sum(pr["cls"].values()) == len(rest) and pr["part_sum"] == len(rest))
        # remaining lenient/da'if/ungraded
        info["remaining_by_group"] = {g: sum(1 for r in rest if dict(GROUPS)[g](r)) for g, _ in GROUPS}
    NUM["remaining"] = {T: rem[T]["info"] for T in ynames}

    # ------------------------------------------------ write lists
    def opening(t, n=7):
        return " ".join(clean(t).split()[:n])

    def closest(r, y):
        """one line on the match in target y (wording %, Companion, source numbers); weaker matches also show the closest text"""
        st = r["status_" + y]
        yid = r["id_" + y]
        if yid == "" or st == "NOT_IN":
            return ""
        e = M[y].get(yid)
        q = r.get("q_" + y)
        if not e or not q:
            return ""
        cmpn = {"same": "same Companion", "unknown": "Companion not readable on one side",
                "different": f"OTHER COMPANION (opens «{opening(r['text'])}» / there «{opening(e['text'])}»)",
                "via_kin": f"Companion named through his son/grandson, possibly the same (opens «{opening(r['text'])}» / there «{opening(e['text'])}»)"}[q["cmp"]]
        num = {"agree": "source numbers agree", "differ": "source numbers DIFFER", "none": "no comparable source numbers", "mishkat": "Mishkat prints no source numbers"}[q["num"]]
        head = (f"   {SHORT[y]}: #{yid} {st} | words matching {100 * q['both']:.0f}% (shorter text found {100 * q['exc']:.0f}%) | {cmpn} | {num}" +
                (f" [{q['num_detail']}]" if q["num"] in ("agree", "differ") else ""))
        if st in INS:
            return head
        return head + f"\n   closest text in {SHORT[y]} (score {r['score_' + y]}): {clean(e['text'])[:170]}"

    def rfile(rn):
        m = {"fam_Y": "othercompanion_Y", "fam_Z": "othercompanion_Z", "fam_both": "othercompanion_both", "fam_either": "othercompanion_either",
             "bin_Y": "broad_in_Y", "bin_Z": "broad_in_Z", "bin_both": "broad_in_both", "bin_either": "broad_in_either", "bin_Y_only": "broad_in_Y_only",
             "bin_Z_only": "broad_in_Z_only", "bneither": "broad_neither", "bnotin_Y": "broad_notin_Y", "bnotin_Z": "broad_notin_Z", "bnotin_either": "broad_notin_either",
             "bunres_Y": "broad_unres_Y", "bunres_Z": "broad_unres_Z", "bunres_both": "broad_unres_both", "bunres_either": "broad_unres_either"}
        return m.get(rn, rn).replace("_Y", "_" + Y).replace("_Z", "_" + Z)

    intro = (f"BASE = {SHORT[base]} ({N} entries{'' if scope == 'all' else ', hadith entries only'}); targets: {SHORT[Y]} and {SHORT[Z]}.\n"
             "Benchmark: a hadith is sahih/hasan when Albani and/or Arna'ut grade it so (either one is enough); L = sahih family + hasan family (lenient), "
             "D' = da'if + other verdicts, U = ungraded/awaiting; L + D' + U = the whole set.\n"
             "Evidence rungs - Albani: A2 his Riyad file, A3 his Mishkat label, A4 his printed grade in Sahih al-Jami' (text-matched), A5 inclusion in his Silsila Sahiha (sahih unless the closing verdict reads hasan), "
             "A1 Sahihayn-inferred; Arna'ut: N2 his footnote on the text-matched narration in the Sunan editions (Abu Dawud, Ibn Majah, Nasa'i, Tirmidhi - al-Risalah), N3 his footnote on the matched narration in "
             "Musnad Ahmad (al-Risalah), N1 Sahihayn-inferred. Extra voices (shown per hadith, NOT part of the benchmark): Azami, Muqbil (2 books), Suhaib, Mahir, Ma'alim's own grade.\nStatuses: IN = same hadith found (same Companion, confirmed or probable); OTHER COMPANION = the wording matches but the Companion differs "
             "(counted as IN only in the BROAD regions); UNRES = weaker resemblance (strict view: also the other-Companion matches); OUT = nothing comparable found.\n"
             "Match lines: 'words matching' = share of ALL words of both narrations that line up in order (100% = identical wording); 'shorter text found' = share of the shorter narration "
             "found in order inside the longer one (100% = pure excerpt); source numbers = the Bukhari/Muslim (and other) hadith numbers printed by Riyad (al-Fahl takhrij) and Ma'alim.")
    nfiles = 0
    index = []
    if write_lists:
        GFILE = {"ALL": "all", "S": "sahih", "H": "hasan", "L": "sahih+hasan", "DO": "daif+other", "U": "ungraded", "DOU": "daif+other+ungraded"}
        for g in ("ALL", "S", "H", "L", "DO", "U", "DOU"):
            for rn in [None] + [r[0] for r in REG]:
                rows_l = GR[g] if rn is None else regions[g][rn]
                rname = "all" if rn is None else rfile(rn)
                nm = f"{GFILE[g]}__{rname}"
                lab = f"{GROUP_NAME[g]}" + ("" if rn is None else f" / {REG_NAME[rn]}")
                write_list(f"{out}/lists/{nm}.txt", f"{SHORT[base]}: {lab}", intro, rows_l, ynames, lab, closest)
                index.append((nm + ".txt", GROUP_NAME[g], "" if rn is None else REG_NAME[rn], len(rows_l)))
                nfiles += 1
        for T in ynames:
            for g in ("ALL", "L", "S", "H", "DO", "U", "DOU"):
                # remaining entries belong to T: they are rendered with T as base
                other = [x for x in ("riyad", "mishkat", "maalim") if x != T]
                for variant, key, tag in (("strict", "rows", ""), ("broad", "rows_broad", "_broad")):
                    rows_l = [r for r in rem[T][key] if dict(GROUPS)[g](r)]
                    desc = (f"remaining {SHORT[T]} entries after removing those found in {SHORT[base]}" if variant == "strict" else
                            f"remaining {SHORT[T]} entries after removing those found in {SHORT[base]} even with another Companion (broad)")
                    index.append((f"remaining_{T}{tag}__{GFILE[g]}.txt", GROUP_NAME[g], desc, len(rows_l)))
                    write_list(f"{out}/lists/remaining_{T}{tag}__{GFILE[g]}.txt", f"Remaining {SHORT[T]} entries: {desc}: {GROUP_NAME[g]}",
                               f"Entries of {SHORT[T]} that have no counterpart in {SHORT[base]} (forward or reverse match; "
                               + ("same-Companion IN only" if variant == "strict" else "same Companion or text match with another Companion")
                               + f"). Grades are those of the {SHORT[T]} entry itself.\n" + intro.split("\n", 1)[1], rows_l, other, f"remaining {SHORT[T]} / {GROUP_NAME[g]}")
                    nfiles += 1
        write_list(f"{out}/lists/albani_source_conflicts.txt", f"{SHORT[base]}: hadith where Albani's own sources (Riyad file / Mishkat label / Sahih al-Jami' / Silsila) give different classes", intro, conf, ynames, "Albani source conflicts")
        index.append(("albani_source_conflicts.txt", "Albani's sources disagree", "A2/A3/A4/A5", len(conf)))
        nfiles += 1
        # a voice 'crosses the lenient line' when the benchmark puts the hadith in L (sahih/hasan) and the voice calls it da'if/other, or the benchmark says da'if/other and the voice says sahih/hasan
        vdis = [r for r in R if r["class"] != "U" and any(fcls(f) != "U" and ((r["class"] in "SH") != (fcls(f) in "SH")) for v, (f, raw) in r["extra_voices"].items())]
        write_list(f"{out}/lists/extra_voices_disagree_with_benchmark.txt", f"{SHORT[base]}: hadith where an extra voice (Azami / Muqbil / Suhaib / Mahir / Ma'alim's own grade) is on the other side of the lenient line from the Albani/Arna'ut benchmark", intro, vdis, ynames, "extra voices disagree")
        index.append(("extra_voices_disagree_with_benchmark.txt", "extra graders differ from the benchmark", "voices", len(vdis)))
        nfiles += 1
        NUM["voice_disagreement_entries"] = len(vdis)
        write_list(f"{out}/lists/disagreements_albani_vs_arnaut.txt", f"{SHORT[base]}: hadith graded by BOTH Albani and Arna'ut with different classes", intro, disagree, ynames, "grade disagreements")
        index.append(("disagreements_albani_vs_arnaut.txt", "graded by both, different classes", "Albani vs Arna'ut", len(disagree)))
        nfiles += 1
        # every matched pair with both texts (for reading the quality of the INs)
        for T_ in ynames:
            with open(f"{out}/in_quality_{T_}.csv", "w", encoding="utf-8-sig", newline="") as fq:
                w = csv.writer(fq)
                w.writerow(["base id", "label", "class", "Albani/Arna'ut", "state vs " + SHORT[T_], "status", "matched id", "words matching % (both texts)", "shorter text found %",
                            "relation", "wording band", "Companion", "source numbers", "number detail", "base opening", "matched opening", "base text", "matched text", "words matching (0-1)", "shorter found (0-1)"])
                for r in R:
                    q = r["q_" + T_]
                    if not q:
                        continue
                    e = M[T_][q["yid"]]
                    w.writerow([r["id"], ident(r), r["_c"], r["pair"], STATE4_NAME[st4(r, T_)], q["status"], q["yid"], round(100 * q["both"], 1), round(100 * q["exc"], 1), rel_of(q),
                                dict(BANDS)[band_of(q["both"])], dict(CMPREL)[q["cmp"]], dict(NUMREL)[q["num"]], q["num_detail"], opening(r["text"]), opening(e["text"]), clean(r["text"]), clean(e["text"]),
                                q["both"], q["exc"]])
        with open(f"{out}/lists/INDEX.md", "w", encoding="utf-8") as fi:
            fi.write(f"# Lists of phase {phase_no}: {SHORT[base]} as base ({SHORT[Y]} and {SHORT[Z]} as targets)\n\n")
            fi.write("File name = <grade group>__<region>.txt.  Grade groups: sahih = sahih family (combined Albani/Arna'ut, either is enough); hasan = hasan family; "
                     "sahih+hasan = lenient group L; daif+other = da'if and other verdicts (D'); ungraded = no grading found; daif+other+ungraded = D' + U. "
                     "sahih+hasan + daif+other + ungraded = the whole book.\nRegions: in_X / out_X / unres_X = found / clearly left out / unresolved against X; notin_X = out + unresolved; "
                     f"in_both = in {SHORT[Y]} AND {SHORT[Z]}; in_either = in {SHORT[Y]} OR {SHORT[Z]}; in_X_only = in X and not confirmed in the other; out_both = left out of both (AND); "
                     "out_either = left out of at least one (OR); neither_confirmed = confirmed in neither (AND of 'not confirmed'); notin_either = not confirmed in at least one (OR); "
                     "unres_either / unres_both = unresolved against at least one / against both.\n"
                     "Other Companion and BROAD regions (v3): othercompanion_X = the text matches in X but with another Companion (a text-family match); othercompanion_both / _either = in both / in at least one target; "
                     "broad_in_X = IN with the same Companion OR text match with another Companion; broad_in_both (AND) / broad_in_either (OR); broad_in_X_only; broad_neither = in neither even broadly; "
                     "broad_notin_X / broad_notin_either; broad_unres_X / _both / _either = weaker resemblance only after broadening. "
                     "Group 'all' = the whole book (all grades). remaining_X_broad__... = entries of X left after also removing the other-Companion matches.\n"
                     "Every entry in every file carries a match line (words matching %, shorter text found %, Companion same / other, source numbers agree / differ) and the file's profile header "
                     "(grade classes, 16 source categories, completion cells).\nin_quality_<book>.csv (one level up) lists every matched pair with both texts side by side.\n\n")
            fi.write("| file | grade group | region | hadith in file |\n|---|---|---|---:|\n")
            for fn, a, b, c in index:
                fi.write(f"| {fn} | {a} | {b} | {c} |\n")
    NUM["list_files"] = nfiles

    # ------------------------------------------------ master csv
    def qcols(r, T_):
        q = r["q_" + T_]
        if not q:
            return [st4(r, T_), "", "", "", "", ""]
        return [st4(r, T_), round(100 * q["both"], 1), round(100 * q["exc"], 1), rel_of(q), q["cmp"], q["num"]]

    cols = ["id", "label", "where", "class", "lenient", "combined_family", "albani_family", "albani_rung", "albani_raw", "arnaut_family", "arnaut_rung", "arnaut_raw", "pair", "wide_family", "wide_class", "extra_voices", "albani_alts",
            "sources", "cell", "cat16_flags", "status_" + Y, "id_" + Y, "score_" + Y, "status_" + Z, "id_" + Z, "score_" + Z] + [f"{k}_{T_}" for T_ in (Y, Z) for k in ("state", "words_pct", "shorter_pct", "relation", "companion", "numbers")] + ["kind", "sunan_matches", "voice_matches", "text"]
    with open(f"{out}/master.csv", "w", encoding="utf-8-sig", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        for r in R:
            c16 = ",".join(k for k, v in cat16(r["_f"]).items() if v)
            w.writerow([r["id"], ident(r), where(r), r["_c"], r["lenient"], r["combined_family"], r["albani_family"], r["albani_rung"], clean(r["albani_raw"]), r["arnaut_family"], r["arnaut_rung"],
                        r["arnaut_raw"], r["pair"], r["wide_family"], r["wide_class"],
                        "; ".join(f"{k}: {v[0]} ({clean(v[1])})" for k, v in r["extra_voices"].items()), "; ".join(f"{k}={f}" for k, f in r["albani_alts"]), ",".join(r["sources"]), part_of(r["_f"]), c16, r["status_" + Y], r["id_" + Y], r["score_" + Y], r["status_" + Z], r["id_" + Z], r["score_" + Z],
                        *[v for T_ in (Y, Z) for v in qcols(r, T_)], r["kind"], " ; ".join(r["sunan_matches"]), " ; ".join(r.get("voice_matches", [])), clean(r["text"])])
    NUM["checks"] = [{"check": a, "ok": b, "detail": c} for a, b, c in checks]
    NUM["checks_failed"] = [a for a, b, c in checks if not b]
    json.dump(NUM, open(f"{out}/numbers.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1, default=str)
    return NUM, GR, regions, rem, prof_all, prof_reg, disagree, R, out, checks, REG_NAME, REG


if __name__ == "__main__":
    b = sys.argv[1]
    NUM = run(b, sys.argv[2:4], int(sys.argv[4]))[0]
    print("n", NUM["n"], "failed checks:", NUM["checks_failed"])
