#!/usr/bin/env python3
"""Parse the Shamela text exports of the Sunan (Abu Dawud, Ibn Majah, Nasa'i = Arna'ut / al-Risalah editions,
Tirmidhi = Bashar edition) into one record per numbered hadith, with the editor's grade taken from the footnotes.

Output: /home/claude/work/data/sunan.pkl  (dict: book -> list of records) and sunan_summary.json
Record: book, no, chapter, raw (text without footnote markers), pages, fns [(k, text)], grades [(k, family, late, stem)],
        main (family of first grade-bearing footnote), best (most favourable), tirmidhi_own (Tirmidhi's own verdict, T only)

Run: python3 -I hm_sunan.py
"""
import collections
import glob
import json
import os
import pickle
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arnorm import norm_loose, strip_diacritics  # noqa: E402

SRC = "/home/claude/work/txt_drive/"
OUT = "/home/claude/work/data/"
BOOKS = {
    "D": ("abu_dawud_arnaut", 5274),
    "J": ("ibn_majah_arnaut", 4341),
    "N": ("nasai_risala", 5758),
    "T": ("tirmidhi_bashar", 3956),
}
PAGE_RE = re.compile(r"^=====PAGE (\S+) \| seq (\d+)=====$")
FN_SEP = "-----FOOTNOTES-----"
MARK = re.compile(r"\((\d{1,3})\)")
FN_START = re.compile(r"^\((\d{1,3})\)\s*(.*)$")
HAD_START = re.compile(r"^\*?\s*(\d{1,4})\s*[-–]\s*(\S.*)$")
ARDIG = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")
HEADING = re.compile(r"^(?:\d+\s*[-–]\s*)?(?:باب|كتاب|تفريع|[اأإآ]بواب|جماع|ذكر|مقدمة)(?:\s|$)")

# ------------------------------------------------------------------ footnote classification
VARIANT_START = re.compile(
    r"^(?:في|فى)\s*\(|^(?:في|فى)\s+(?:الاصل|النسخ|الاصول|هامش|حاشيه|نسخه|م|ك|ر|هـ|ص|س|ع|ط)\b|^المثبت|^قوله|^كذا|^تحرف|^تصحف|^سقط|^ليس|^ليست|^زياده|"
    r"^في\s+(?:بعض|كل)|^وقع في|^هذه الزياده|^هذا الحرف|^في نسخه|^ضبط|^بالاصل|^بلفظ|^وفي رواية|^انظر|^تقدم|^سلف|^سيأتي|^مكرر|^وهو في|^وهو عند|^واخرجه|^اخرجه|^رواه|^وهذا الحديث|"
    r"^بعدها|^قبلها|^كلمه|^كلمتا|^كلمات|^مقاله|^مقالتا|^قول ابي داود|^هكذا|^جا[ءي]? (?:في|هذا|هنا)|^في\s+[اأ-ي]\s+و|^في\s+[اأ-ي]\b|^في هامش|^في هوامش|^وفي هامش|^وقع|^وجاء|^والمثبت|^ذكر|^وعليها|^هذا الحديث في|^في الاصل|^في اصولنا|^زاد|^زياده"
)
LEAD = [
    ("SAHIH_LIGHAYRIHI", r"^(?:المرفوع منه|مرفوعه|مرفوع الحديث|المرفوع) صحيح (?:لغيره|بشواهده|بطرقه)"),
    ("SAHIH", r"^(?:المرفوع منه|مرفوعه|المرفوع) صحيح"),
    ("HASAN", r"^(?:المرفوع منه|مرفوعه|المرفوع) حسن"),
    ("DAIF", r"^(?:المرفوع منه|مرفوعه|المرفوع) ضعيف"),
    ("MAWQUF", r"^(?:اثر|هذا اثر|اثر صحيح|الاثر) (?:صحيح|حسن|ضعيف)"),
    ("SAHIH_LIGHAYRIHI", r"^(?:و|ف)?(?:هذا )?(?:حديث )?صحيح (?:لغيره|بطرقه|بشواهده|بمتابعاته|بمجموع)"),
    ("HASAN_LIGHAYRIHI", r"^(?:و|ف)?(?:هذا )?(?:حديث )?حسن (?:لغيره|بطرقه|بشواهده|بمتابعاته|بمجموع)"),
    ("SAHIH_LIGHAYRIHI", r"^(?:و)?(?:هذا )?(?:حديث )?صحيح (?:ان شاء الله )?(?:و)?(?:لكن )?(?:هذا|هذه|في) (?:اسناد|الاسناد|اسناده)"),
    ("SAHIH_LIGHAYRIHI", r"^(?:و|ف)?بعضه صحيح لغيره"),
    ("SAHIH_LIGHAYRIHI", r"^(?:و|ف)?(?:حديث )?صحيح (?:ان شاء الله )?(?:و)?(?:لكن )?هذا"),
    ("SAHIH_MURSAL", r"^(?:و|ف)?مرسل (?:صحيح|حسن|رجاله ثقات)"),
    ("SAHIH", r"^(?:و|ف)?(?:هذا )?(?:اسناده|اسناد) (?:علي|على) شرط (?:مسلم|الشيخين|البخاري)"),
    ("DAIF", r"^(?:و|ف)?(?:اسناده|اسناد) (?:مسلسل بالضعفاء|منقطع|معضل|تالف|لين|فيه ضعف|فيه جهاله|مرسل|فيه انقطاع)|^(?:و|ف)?فيه ضعف"),
    ("MAWDU", r"^(?:و|ف)?(?:حديث )?(?:موضوع|مكذوب)"),
    ("MAWQUF", r"^(?:و|ف)?(?:هذا )?(?:اثر|الاثر) (?:اسناده|اسناد|هذا الاثر|هذا) ?(?:صحيح|حسن|قوي|ضعيف)"),
    ("MAWQUF", r"^(?:و|ف)?(?:هذا )?(?:اسناد|حديث) هذا الاثر (?:صحيح|حسن|ضعيف)|^(?:و|ف)?(?:هذا )?حديث مرسل|^(?:و|ف)?(?:هذا )?اسناد مرسل"),
    ("DAIF", r"^(?:و|ف)?(?:هذا )?(?:اسناد|الاسناد) (?:منقطع|معضل|تالف|لين)"),
    ("RIJAL_THIQAT", r"^(?:و|ف)?رجال ثقات"),
    ("SAHIH", r"^(?:و|ف)?(?:هذا )?اسناداه? صحيحان?\b|^(?:و|ف)?(?:هذا )?اسناد(?:ه)? صحيح|^(?:و|ف)?(?:هذا )?حديث صحيح|^(?:و|ف)?صحيح(?: الاسناد)?\b"),
    ("HASAN", r"^(?:و|ف)?(?:هذا )?(?:اسناده|اسناد|حديث) حسن|^(?:و|ف)?حسن(?: الاسناد)?\b"),
    ("JAYYID", r"^(?:و|ف)?(?:اسناده|اسناد|حديث|هذا حديث) (?:قوي|جيد)"),
    ("MUHTAMAL_TAHSIN", r"^(?:و|ف)?(?:اسناده|حديث) (?:محتمل|يحتمل) للتحسين"),
    ("DAIF", r"^(?:و|ف)?(?:هذا )?(?:اسناده|اسناد|الاسناد|حديث|الحديث|هذا حديث) (?:ضعيف|واه|منكر|موضوع|شاذ)|^(?:و|ف)?ضعيف"),
    ("RIJAL_THIQAT", r"^(?:و|ف)?(?:رجاله|رجال اسناده) (?:كلهم )?ثقات"),
    ("MAWQUF", r"^(?:و|ف)?(?:الصحيح|الراجح|والصحيح) (?:وقفه|موقوف)"),
]
LEAD_RE = [(fam, re.compile(pat)) for fam, pat in LEAD]
SUBJ_LG = re.compile(r"\b(صحيح|حسن) (?:لغيره|بطرقه|بشواهده)")
COND = re.compile(r"\b(?:ان كان|ان ثبت|ان صح|ان سلم|ان لم)\b")
LATE_S = re.compile(r"صحيح (?:لغيره|بشواهده|بطرقه)")
LATE_H = re.compile(r"حسن (?:لغيره|بشواهده|بطرقه)")


TYPO_MAP = {"حديت": "حديث", "صحح": "صحيح", "ضيف": "ضعيف", "قري": "قوي", "صحيج": "صحيح", "حسين": "حسن", "ضعبف": "ضعيف"}
TYPO = re.compile(r"\b(?:" + "|".join(TYPO_MAP) + r")\b")


def classify_fn(text):
    """-> (family or None, late family or None, kind, stem)"""
    n = norm_loose(text)
    n = TYPO.sub(lambda m: TYPO_MAP[m.group(0)], n[:600]) + n[600:]
    lead = n[:120]
    if VARIANT_START.search(lead):
        return None, None, "variant", lead[:30]
    fam = None
    for f, rx in LEAD_RE:
        if rx.search(lead):
            fam = f
            break
    if fam is None:
        m = SUBJ_LG.search(lead[:90])
        if m and not re.search(r"^(?:روايه|قال|ذكر|وصله|في)\b", lead):
            fam = "SAHIH_LIGHAYRIHI" if m.group(1) == "صحيح" else "HASAN_LIGHAYRIHI"
    if fam is None:
        return None, None, "other", " ".join(lead.split()[:4])
    late = None
    head = n[:420]
    if fam in ("DAIF", "RIJAL_THIQAT", "MUHTAMAL_TAHSIN", "HASAN", "JAYYID", "SAHIH"):
        m_s = LATE_S.search(head)
        m_h = LATE_H.search(head)
        if fam in ("DAIF", "RIJAL_THIQAT", "MUHTAMAL_TAHSIN", "SAHIH_MURSAL"):
            if m_s:
                late = "SAHIH_LIGHAYRIHI"
            elif m_h:
                late = "HASAN_LIGHAYRIHI"
    if fam in ("SAHIH", "HASAN") and COND.search(lead):
        return "COND_" + fam, late, "grade", " ".join(lead.split()[:4])
    return fam, late, "grade", " ".join(lead.split()[:4])


RANK = {"MAWDU": 0, "SAHIH_MURSAL": 3, "SAHIH": 9, "SAHIH_LIGHAYRIHI": 8, "HASAN": 7, "HASAN_LIGHAYRIHI": 6, "JAYYID": 6, "MUHTAMAL_TAHSIN": 5, "COND_SAHIH": 5, "COND_HASAN": 4,
        "RIJAL_THIQAT": 3, "MAWQUF": 2, "DAIF": 1}

TIRM_VERDICT = re.compile(r"هذا حديث (?:حسن صحيح|حسن غريب|صحيح غريب|حسن|صحيح|غريب|ضعيف|منكر)|حديث (?:حسن صحيح|حسن غريب|صحيح غريب|حسن|صحيح|غريب)")


# ------------------------------------------------------------------ page parsing
def read_pages(book_dir):
    pages = []  # list of dict(body=[lines], fns={k:text})
    files = sorted(glob.glob(os.path.join(SRC, book_dir, "*.txt")))
    for f in files:
        cur = None
        in_fn = False
        last_k = None
        for line in open(f, encoding="utf-8"):
            line = line.rstrip("\n")
            m = PAGE_RE.match(line)
            if m:
                cur = {"file": os.path.basename(f), "page": m.group(1), "body": [], "fns": collections.OrderedDict(), "cont": ""}
                pages.append(cur)
                in_fn = False
                last_k = None
                continue
            if cur is None:
                continue
            if line.strip() == FN_SEP:
                in_fn = True
                last_k = None
                continue
            if not in_fn:
                if line.strip():
                    cur["body"].append(line)
            else:
                s = line.strip()
                if not s:
                    continue
                fm = FN_START.match(s)
                if fm:
                    last_k = int(fm.group(1))
                    cur["fns"][last_k] = fm.group(2)
                elif s.startswith("="):
                    # continuation of the previous page's last footnote
                    if last_k is None:
                        cur["cont"] += " " + s.lstrip("= ")
                    else:
                        cur["fns"][last_k] += " " + s.lstrip("= ")
                elif last_k is not None:
                    cur["fns"][last_k] += " " + s
                else:
                    cur["cont"] += " " + s
    return pages


def _lis(nums):
    """indices of a longest strictly increasing subsequence"""
    import bisect
    tails = []
    tails_idx = []
    prev = [-1] * len(nums)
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


def parse_book(book):
    book_dir, expected = BOOKS[book]
    pages = read_pages(book_dir)
    # ---- pass A: classify every body line
    events = []  # (kind, pi, line, n)
    for pi, pg in enumerate(pages):
        for line in pg["body"]:
            ln = strip_diacritics(line).strip()
            if ln.startswith("=====") or "al-Resalah" in ln:
                continue
            hm = HAD_START.match(ln)
            is_head = bool(HEADING.match(ln)) and len(ln) < 120
            if hm and not is_head:
                n = int(hm.group(1).translate(ARDIG))
                events.append(["C", pi, line.strip(), n, len(hm.group(0)) - len(hm.group(2))])
            elif is_head:
                events.append(["HEAD", pi, ln, None, 0])
            else:
                events.append(["L", pi, line.strip(), None, 0])
    cand = [i for i, e in enumerate(events) if e[0] == "C"]
    keep = _lis([events[i][3] for i in cand])
    keep_set = {cand[k] for k in keep}
    # fill dropped candidates lying between two kept ones when the gap matches exactly
    kept_sorted = sorted(keep_set)
    assigned = {}
    soft = 0
    for a_i, b_i in zip([None] + kept_sorted, kept_sorted + [None]):
        a = events[a_i][3] if a_i is not None else 0
        b = events[b_i][3] if b_i is not None else expected + 1
        drops = [i for i in cand if i not in keep_set and (a_i is None or i > a_i) and (b_i is None or i < b_i)]
        if drops and b - a - 1 >= len(drops):
            if b - a - 1 == len(drops):
                for off, i in enumerate(drops):
                    assigned[i] = a + 1 + off
                    soft += 1
            else:
                # more missing numbers than dropped candidates: assign only if exactly one dropped and the dropped
                # candidate looks like a hadith (isnad opening)
                for i in drops:
                    txt = strip_diacritics(events[i][2])
                    if re.match(r"^\d{1,4}\s*[-–]\s*(حدثنا|اخبرنا|حدثني|اخبرني|عن|سمعت)", txt) and len(drops) == 1:
                        assigned[i] = a + 1
                        soft += 1
    recs = []
    cur = None
    chapter = ""
    for i, e in enumerate(events):
        kind, pi, line, n, off = e
        if kind == "C" and (i in keep_set or i in assigned):
            num = n if i in keep_set else assigned[i]
            cur = {"book": book, "no": num, "chapter": chapter, "lines": [(pi, line[off:] if off else line)], "pages": {pi}}
            recs.append(cur)
        elif kind in ("HEAD", "C"):
            # headings, and numbered chapter lines that are not part of the hadith sequence
            cur = None
            chapter = strip_diacritics(line)
        else:
            if cur is not None:
                cur["lines"].append((pi, line))
                cur["pages"].add(pi)
    # build text + footnotes
    gdist = collections.Counter()
    for r in recs:
        txt = []
        marks = []
        for pi, ln in r["lines"]:
            for m in MARK.finditer(ln):
                marks.append((pi, int(m.group(1))))
            txt.append(MARK.sub("", ln))
        r["raw"] = re.sub(r"\s+", " ", " ".join(txt)).strip()
        fns = []
        seen = set()
        for pi, k in marks:
            if (pi, k) in seen:
                continue
            seen.add((pi, k))
            t = pages[pi]["fns"].get(k)
            if t is not None:
                fns.append((k, t, pi))
        grades = []
        for k, t, pi in fns:
            fam, late, kind, stem = classify_fn(t)
            if kind == "grade":
                grades.append((k, fam, late, stem))
        r["fns"] = [(k, t) for k, t, pi in fns]
        r["grades"] = grades
        if grades:
            g0 = grades[0]
            r["main"] = g0[2] if (g0[2] and g0[1] in ("DAIF", "RIJAL_THIQAT", "MUHTAMAL_TAHSIN")) else g0[1]
            fams = [(g[2] if (g[2] and g[1] in ("DAIF", "RIJAL_THIQAT", "MUHTAMAL_TAHSIN")) else g[1]) for g in grades]
            r["best"] = max(fams, key=lambda f: RANK.get(f, 0))
            r["worst"] = min(fams, key=lambda f: RANK.get(f, 0))
        else:
            r["main"] = r["best"] = r["worst"] = None
        if book == "T":
            m = TIRM_VERDICT.search(strip_diacritics(r["raw"]))
            r["tirmidhi_own"] = m.group(0) if m else None
        r["pages"] = sorted(r["pages"])
        del r["lines"]
        gdist[r["main"]] += 1
    nos = [r["no"] for r in recs]
    missing = sorted(set(range(1, expected + 1)) - set(nos))
    dup = [n for n, c in collections.Counter(nos).items() if c > 1]
    info = {"book": book, "parsed": len(recs), "expected": expected, "max_no": max(nos) if nos else 0, "missing_n": len(missing),
            "missing_head": missing[:25], "dups": dup[:10], "soft_accepts": soft, "main_dist": dict(gdist), "pages": len(pages)}
    return recs, info


def main():
    allrecs = {}
    infos = {}
    for b in ("D", "J", "N", "T"):
        recs, info = parse_book(b)
        allrecs[b] = recs
        infos[b] = info
        print(b, json.dumps(info, ensure_ascii=False))
    pickle.dump(allrecs, open(OUT + "sunan.pkl", "wb"))
    json.dump(infos, open(OUT + "sunan_summary.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
