#!/usr/bin/env python3
"""Parse Albani's two big collections from the Shamela text exports in the user's Drive library:
  SJ = Sahih al-Jami' al-Saghir wa Ziyadatuh (2 vols): one entry per hadith, the printed grade "(صحيح)" / "(حسن)" ... right under it
  SS = Silsilat al-Ahadith al-Sahiha (7 vols): numbered entries "N - hadith text", then takhrij and commentary; inclusion = sahih (Albani's verdict
       is in the commentary and is read only roughly, see verdict_of()).
Output: /home/claude/work/data/albani_coll.pkl  {"SJ": [rec], "SS": [rec]}   rec = {no, raw, ...}
        albani_coll_summary.json
Run: python3 -I hm_albani_coll.py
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
from phase2_build import fam_label  # noqa: E402

SRC = "/home/claude/work/txt_drive/"
OUT = "/home/claude/work/data/"
PAGE = re.compile(r"^=====PAGE (\S+) \| seq (\d+)=====$")
ARDIG = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")


def lines_of(book_dir, skip_names=()):
    out = []
    for f in sorted(glob.glob(os.path.join(SRC, book_dir, "*.txt"))):
        if os.path.basename(f) in skip_names:
            continue
        for ln in open(f, encoding="utf-8"):
            ln = ln.rstrip("\n")
            if PAGE.match(ln) or ln.strip() == "-----FOOTNOTES-----":
                continue
            out.append((os.path.basename(f), ln))
    return out


# ------------------------------------------------------------------ Sahih al-Jami'
SJ_START = re.compile(r"^(\d{1,5})(?:\s*/\s*(\d{1,3}))?\s*-\s*((?:\d+\s*-\s*)*)(.*)$")
SJ_GRADE = re.compile(r"^\(([^)]{2,40})\)\s*(.*)$")


def parse_sj():
    ls = lines_of("sahih_jami_albani")
    recs = []
    cur = None
    for fn, ln in ls:
        s = ln.strip()
        if not s:
            continue
        m = SJ_START.match(s)
        if m and not SJ_GRADE.match(s):
            if cur:
                recs.append(cur)
            no = m.group(1) + (("/" + m.group(2)) if m.group(2) else "")
            cur = {"no": no, "n_int": int(m.group(1)), "sub": int(m.group(2) or 0), "file": fn, "xnum": m.group(3).strip(" -"), "lines": [m.group(4)], "grade_raw": None, "tail": []}
            continue
        if cur is None:
            continue
        g = SJ_GRADE.match(s)
        if g and cur["grade_raw"] is None:
            cur["grade_raw"] = g.group(1)
            cur["tail"].append(g.group(2))
        elif cur["grade_raw"] is None:
            cur["lines"].append(s)
        else:
            cur["tail"].append(s)
    if cur:
        recs.append(cur)
    out = []
    for r in recs:
        matn = re.sub(r"\s+", " ", " ".join(r["lines"])).strip()
        matn = matn.strip("«»[]\" .")
        tail = re.sub(r"\s+", " ", " ".join(r["tail"])).strip()
        # companion phrase after the bracket of source codes: "[حم م] عن أنس. الصحيحة 774."
        cm = re.search(r"\]\s*((?:من حديث|عن|مرسلا|مرسلاً)\s*[^.\[\]]{0,120})", tail)
        comp = cm.group(1).strip() if cm else ""
        if comp.startswith("من حديث"):
            comp = "عن " + comp[len("من حديث"):].strip()
        src = re.search(r"\[([^\]]{1,60})\]", tail)
        refs = re.findall(r"(?:الصحيحة|الارواء|الإرواء|صحيح السنن|صحيح الترغيب|الروض النضير|المشكاة)\s*[\d، ]+", tail)
        sil = [int(x) for x in re.findall(r"الصحيحة\s*(\d+)", tail)]
        glabel = r["grade_raw"] or ""
        out.append({"no": r["no"], "n_int": r["n_int"], "sub": r["sub"], "file": r["file"], "raw": matn, "names_raw": comp, "matn": matn, "companion": comp, "grade_raw": glabel,
                    "family": fam_label(glabel) if glabel else "NO_LABEL", "sources": src.group(1) if src else "", "silsila": sil, "tail": tail[:300]})
    return out


# ------------------------------------------------------------------ Silsila Sahiha
SS_START = re.compile(r"^(\d{1,4})\s+[-–]\s+(\S.*)$")
SS_START7 = re.compile(r"^(\d{4})\s*[-–]\s*(\(.*)$")   # volume 7 (3001-4035) prints "3001- (hadith)"
SS_TAKHRIJ = re.compile(r"^(?:أخرجه|رواه|أخرجها|رواها|أخرجهما|رواهما|أخرجوه|رواهم|ورواه|وأخرجه|أخرجاه|رواهما|وأخرجها)\b")


def _lis(nums):
    import bisect
    tails, tails_idx, prev = [], [], [-1] * len(nums)
    for i, x in enumerate(nums):
        j = bisect.bisect_left(tails, x)
        if j == len(tails):
            tails.append(x)
            tails_idx.append(i)
        else:
            tails[j] = x
            tails_idx[j] = i
        prev[i] = tails_idx[j - 1] if j > 0 else -1
    out = []
    k = tails_idx[-1] if tails_idx else -1
    while k != -1:
        out.append(k)
        k = prev[k]
    return out[::-1]


def verdict_of(chunk):
    """rough reading of Albani's verdict from the last part of the commentary: returns SAHIH / HASAN / None.  Only phrases about the HADITH or its
    isnad are read ('فالحديث صحيح', 'وهذا إسناد حسن' ...); a chunk that mentions both is resolved by the LAST such phrase."""
    t = strip_diacritics(chunk)
    t = re.sub(r"\s+", " ", t)
    tail = t[-900:]
    pat = re.compile(r"(?:فالحديث|والحديث|الحديث|فهو|وهو|اسناده|واسناده|اسناد|هذا اسناد|وهذا اسناد|فاسناده|فالاسناد|والاسناد|وسنده|سنده)\s+(?:بهذا الطريق |بهذه الطرق |بمجموع الطرق |بمجموعهما |بمجموعها )?(?:ايضا )?(صحيح|حسن|جيد|قوي)")
    ms = list(pat.finditer(tail))
    if not ms:
        return None
    w = ms[-1].group(1)
    return "SAHIH" if w in ("صحيح",) else "HASAN"


def parse_ss():
    out = []
    for f in sorted(glob.glob(os.path.join(SRC, "silsila_sahiha_albani", "*.txt"))):
        base = os.path.basename(f)
        if not base[0].isdigit():
            continue          # "م 3", "م 4" are separate short files (introductions)
        ls = []
        for ln in open(f, encoding="utf-8"):
            ln = ln.rstrip("\n")
            if PAGE.match(ln) or ln.strip() == "-----FOOTNOTES-----":
                continue
            ls.append(ln.strip())
        cands = []
        for i, s in enumerate(ls):
            m = SS_START.match(s) or SS_START7.match(s)
            if m:
                cands.append((i, int(m.group(1)), m.group(2)))
        keep = _lis([c[1] for c in cands])
        starts = [cands[k] for k in keep]
        for a, (i, n, first) in enumerate(starts):
            j = starts[a + 1][0] if a + 1 < len(starts) else len(ls)
            chunk_lines = [first] + ls[i + 1:j]
            # hadith text = until the first takhrij line (or 1600 chars)
            h = []
            for t in chunk_lines:
                if h and SS_TAKHRIJ.match(strip_diacritics(t)):
                    break
                h.append(t)
                if sum(len(x) for x in h) > 1600:
                    break
            full = " ".join(chunk_lines)
            raw = re.sub(r"\s+", " ", " ".join(h)).strip()
            out.append({"no": n, "file": base, "raw": raw, "names_raw": re.sub(r"\s+", " ", full)[:1500], "verdict": verdict_of(full), "chunk_chars": len(full), "chunk_tail": re.sub(r"\s+", " ", full)[-260:]})
    return out


def main():
    sj = parse_sj()
    ss = parse_ss()
    info = {"SJ": {"n": len(sj), "families": dict(collections.Counter(r["family"] for r in sj)),
                   "labels": dict(collections.Counter(r["grade_raw"] for r in sj).most_common(12)), "max_no": max(r["n_int"] for r in sj),
                   "no_companion": sum(1 for r in sj if not r["companion"]), "with_silsila_ref": sum(1 for r in sj if r["silsila"])},
            "SS": {"n": len(ss), "verdicts": dict(collections.Counter(str(r["verdict"]) for r in ss)), "max_no": max(r["no"] for r in ss),
                   "per_file": dict(collections.Counter(r["file"] for r in ss)), "short_raw(<25 chars)": sum(1 for r in ss if len(r["raw"]) < 25)}}
    nos = sorted(set(r["no"] for r in ss))
    info["SS"]["missing_numbers_up_to_max"] = len(set(range(1, max(nos) + 1)) - set(nos))
    nj = sorted(set(r["n_int"] for r in sj))
    info["SJ"]["missing_numbers_up_to_max"] = len(set(range(1, max(nj) + 1)) - set(nj))
    pickle.dump({"SJ": sj, "SS": ss}, open(OUT + "albani_coll.pkl", "wb"))
    json.dump(info, open(OUT + "albani_coll_summary.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(info, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
