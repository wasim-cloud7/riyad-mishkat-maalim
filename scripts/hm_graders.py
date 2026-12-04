#!/usr/bin/env python3
"""Parse the extra grader collections of the user's Drive library (Shamela text exports) into one record per hadith:
  AZ  = al-Jami' al-Kamil (M. Diya' al-Rahman al-A'zami): "• hadith ..." then a grade line "صحيح:" / "حسن:" / "متفق عليه:"
  MQ1 = al-Jami' al-Sahih mimma laysa fi al-Sahihayn (Muqbil al-Wadi'i):  "N - قال ... (full isnad) ..." then "هذا حديث صحيح/حسن ..."
  MQ2 = al-Sahih al-Musnad mimma laysa fi al-Sahihayn (Muqbil): same layout
  SU  = al-Jami' al-Sahih li-l-Sunan wa-l-Masanid (Suhaib 'Abd al-Jabbar): entries "(م) ، عن ..." (no per-hadith grade; inclusion = sahih)
  MF  = al-Muntakhab min Sahih al-Sunna (Mahir al-Fahl), 23 pages (inclusion = sahih)
Record = {no (running number in the collection), raw (hadith text incl. isnad as printed), grade_raw, family, vol/loc}.
Output: /home/claude/work/data/graders.pkl  {"AZ": [...], ...}   and graders_summary.json
Run: python3 -I hm_graders.py
"""
import collections
import glob
import json
import os
import pickle
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arnorm import strip_diacritics  # noqa: E402

SRC = "/home/claude/work/txt_drive/"
OUT = "/home/claude/work/data/"
PAGE = re.compile(r"^=====PAGE (\S+) \| seq (\d+)=====$")


def lines_of(book_dir):
    out = []
    for f in sorted(glob.glob(os.path.join(SRC, book_dir, "*.txt")), key=lambda p: (len(os.path.basename(p)), os.path.basename(p))):
        fn = os.path.basename(f)
        if not fn[0].isdigit() and book_dir != "mahir_muntakhab":
            continue
        in_fn = False
        for ln in open(f, encoding="utf-8"):
            ln = ln.rstrip("\n")
            m = PAGE.match(ln)
            if m:
                in_fn = False
                continue
            if ln.strip() == "-----FOOTNOTES-----":
                in_fn = True
                continue
            if in_fn:
                continue            # footnotes (they carry no hadith text of the collection)
            out.append((fn, ln.strip()))
    return out


def norm(s):
    return re.sub(r"\s+", " ", strip_diacritics(s)).strip()


# ------------------------------------------------------------------ Azami
AZ_GRADE = re.compile(r"^(صحيح(?: لغيره| لذاته| وجادة)?|حسن(?: لغيره| لذاته)?|متفق عليه|متفق علية|إسناده [^:]{0,30}|رجاله [^:]{0,30}|ضعيف[^:]{0,20})\s*:\s*(.*)$")


def parse_az():
    ls = lines_of("azami_jami_kamil")
    recs, cur = [], None
    for fn, s in ls:
        if not s:
            continue
        if s.startswith("•"):
            if cur:
                recs.append(cur)
            cur = {"file": fn, "lines": [s.lstrip("• ").strip()], "grade_raw": None}
            continue
        if cur is None:
            continue
        m = AZ_GRADE.match(norm(s)) if cur["grade_raw"] is None else None
        if m:
            cur["grade_raw"] = m.group(1)
            cur["after"] = m.group(2)[:200]
            continue
        if cur["grade_raw"] is None:
            cur["lines"].append(s)
    if cur:
        recs.append(cur)
    out = []
    for i, r in enumerate(recs, 1):
        g = norm(r["grade_raw"] or "")
        if g.startswith("متفق"):
            fam = "SAHIHAYN"
        elif g.startswith("صحيح"):
            fam = "SAHIH_LIGHAYRIHI" if "لغيره" in g else "SAHIH"
        elif g.startswith("حسن"):
            fam = "HASAN_LIGHAYRIHI" if "لغيره" in g else "HASAN"
        elif g.startswith("ضعيف"):
            fam = "DAIF"
        elif g:
            fam = "OTHER"
        else:
            fam = "NO_LABEL"
        out.append({"no": i, "raw": re.sub(r"\s+", " ", " ".join(r["lines"])).strip(), "grade_raw": g, "family": fam, "loc": r["file"]})
    return [r for r in out if r["family"] != "NO_LABEL"]


# ------------------------------------------------------------------ Muqbil
MQ_START = re.compile(r"^(\d{1,4})\s*-\s*(قال\s.*)$")
MQ_NEXT = re.compile(r"^(?:\d{1,4}\s*-\s*(?:باب|ما\s|قال|قوله|كتاب|سورة|الطالب|فضل)|سورة\s|كتاب\s)")
MQ_V = [re.compile(r"قال\s+ابو\s+عبد\s+الرحمن\s*:?\s*(?:هذا\s+|وهذا\s+)?(?:حديث|الحديث|سنده|اسناده|اسناد)\s+(صحيح|حسن|ضعيف)(\s+لغيره)?"),
        re.compile(r"(?:^|\s)(?:هذا|وهذا)\s+حديث\s+(صحيح|حسن|ضعيف)(\s+لغيره)?"),
        re.compile(r"(?:^|\s)(?:الحديث|سنده|اسناده|وسنده|واسناده)\s+(صحيح|حسن|ضعيف)(\s+لغيره)?")]
MQ_CUT = re.compile(r"(?:قال\s+ابو\s+عبد\s+الرحمن|(?:^|\s)(?:هذا|وهذا)\s+حديث\s+(?:صحيح|حسن|ضعيف)|الحديث\s+(?:اخرجه|رجاله|صحيح|حسن))")


def parse_mq(book_dir):
    ls = lines_of(book_dir)
    recs, cur = [], None
    for fn, s in ls:
        if not s:
            continue
        m = MQ_START.match(s)
        if m:
            if cur:
                recs.append(cur)
            cur = {"file": fn, "n": int(m.group(1)), "lines": [m.group(2)]}
            continue
        if cur is None:
            continue
        if MQ_NEXT.match(norm(s)):
            recs.append(cur)
            cur = None
            continue
        cur["lines"].append(s)
    if cur:
        recs.append(cur)
    out = []
    for seq, r in enumerate(recs, 1):
        full = norm(" ".join(r["lines"]))
        g, lig = "", ""
        for pat in MQ_V:
            mm = pat.search(full)
            if mm:
                g, lig = mm.group(1), (mm.group(2) or "")
                break
        cut = MQ_CUT.search(full)
        raw = (full[:cut.start()] if cut and cut.start() > 40 else full[:2500]).strip()
        if g == "صحيح":
            fam = "SAHIH_LIGHAYRIHI" if lig else "SAHIH"
        elif g == "حسن":
            fam = "HASAN_LIGHAYRIHI" if lig else "HASAN"
        elif g == "ضعيف":
            fam = "DAIF"
        else:
            fam = "NO_LABEL"
        out.append({"no": seq, "book_no": r["n"], "raw": raw, "grade_raw": (g + lig).strip(), "family": fam, "loc": r["file"]})
    return out


# ------------------------------------------------------------------ Suhaib
SU_START = re.compile(r"^\(([^)]{1,12})\)\s*[،,]\s*(.+)$")
SU_HEADING_STOP = re.compile(r"^\(\d+\)")


def parse_su():
    ls = lines_of("suhaib_jami_sahih")
    recs, cur = [], None
    for fn, s in ls:
        if not s:
            continue
        m = SU_START.match(s)
        if m and not re.match(r"^\d+$", m.group(1).strip()):
            if cur:
                recs.append(cur)
            cur = {"file": fn, "src": m.group(1), "lines": [m.group(2)]}
            continue
        if cur is None:
            continue
        # continuation lines of the same hadith (wrapped) until a short heading-like line; keep up to 6 lines
        if len(cur["lines"]) < 6 and not SU_HEADING_STOP.match(s):
            cur["lines"].append(s)
    if cur:
        recs.append(cur)
    out = []
    for i, r in enumerate(recs, 1):
        out.append({"no": i, "raw": re.sub(r"\s+", " ", " ".join(r["lines"])).strip(), "grade_raw": "", "family": "SAHIH", "src": r["src"], "loc": r["file"]})
    return out


# ------------------------------------------------------------------ Mahir
def parse_mf():
    ls = lines_of("mahir_muntakhab")
    recs = []
    for fn, s in ls:
        m = re.match(r"^(?:\(\d+\)\s*)?[-–]\s*(عن\s.*)$", s)
        if m:
            recs.append(m.group(1))
    return [{"no": i, "raw": re.sub(r"\s+", " ", t).strip(), "grade_raw": "", "family": "SAHIH", "loc": "Muntakhab"} for i, t in enumerate(recs, 1)]


def main():
    res = {"AZ": parse_az(), "MQ1": parse_mq("muqbil_jami_sahih"), "MQ2": parse_mq("muqbil_sahih_musnad"), "SU": parse_su(), "MF": parse_mf()}
    info = {}
    for k, v in res.items():
        info[k] = {"n": len(v), "families": dict(collections.Counter(r["family"] for r in v)), "median_chars": sorted(len(r["raw"]) for r in v)[len(v) // 2] if v else 0,
                   "empty": sum(1 for r in v if len(r["raw"]) < 15)}
    pickle.dump(res, open(OUT + "graders.pkl", "wb"))
    json.dump(info, open(OUT + "graders_summary.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(info, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
