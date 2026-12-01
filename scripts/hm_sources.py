#!/usr/bin/env python3
"""Per-hadith source-book sets for every Riyad hadith (al-Fahl numbering).

Evidence streams (kept separate so every claim can be audited):
  nawawi : Nawawi's own attribution words inside the Riyad text ("رواه البخاري", "متفق عليه", ...)
  fahl   : al-Fahl's takhrij footnotes ("أخرجه: البخاري 1/ 2 (1)، ومسلم ...") incl. "انظر الحديث (n)" pointers
  mishkat: attribution line of the matched Mishkat entry (same hadith, tiers IN_TEXT only)
  maalim : reference codes of the matched Ma'alim entry (خ م د ت ن جه مي حم ك حب هق ...)

Source codes: B Bukhari, M Muslim, D Abu Dawud, T Tirmidhi, N Nasa'i, J Ibn Majah, A Ahmad, MAL Malik (Muwatta),
              DAR Darimi, HAK Hakim, BAY Bayhaqi, TAB Tabarani, HIB Ibn Hibban, KHZ Ibn Khuzayma, DQ Daraqutni, OTH other named.
Writes /home/claude/work/data/sources.pkl : {riyad_id: {stream: set(codes), 'B_taliq': bool, ...}}
Run: python3 -I hm_sources.py
"""
import collections
import json
import os
import pickle
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from arnorm import norm_formula  # noqa: E402

D = "/home/claude/work/data/"
ARDIG = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")

# (code, regex over NORMALISED text — norm_formula output: no diacritics, alef/ya/ta-marbuta unified)
NAMES = [
    ("B", r"البخاري|البخاريه|للبخاري"),
    ("M", r"مسلم"),
    ("D", r"ابو داود|ابوداود|سنن ابي داود"),
    ("T", r"الترمذي"),
    ("N", r"النسايي|النساي|النسائي"),
    ("J", r"ابن ماجه|ابن ماجة"),
    ("A", r"احمد"),
    ("MAL", r"مالك|الموطا"),
    ("DAR", r"الدارمي"),
    ("HAK", r"الحاكم"),
    ("BAY", r"البيهقي"),
    ("TAB", r"الطبراني"),
    ("HIB", r"ابن حبان"),
    ("KHZ", r"ابن خزيمه"),
    ("DQ", r"الدارقطني"),
    ("OTH", r"ابو يعلي|البزار|الطيالسي|عبد الرزاق|ابن ابي شيبه|الحميدي|ابن السني|ابو نعيم|ابن ابي الدنيا|الدارمي|ابن عدي|العقيلي|ابن جرير|البغوي|الخطيب|ابو عوانه|ابن الجارود|الشافعي"),
]
SINGLE = {
    "البخاري": "B", "البخاريه": "B", "لبخاري": "B", "للبخاري": "B", "مسلم": "M", "الترمذي": "T", "النسايي": "N", "النسائي": "N",
    "احمد": "A", "مالك": "MAL", "الموطا": "MAL", "الدارمي": "DAR", "الحاكم": "HAK", "البيهقي": "BAY", "الطبراني": "TAB",
    "الدارقطني": "DQ", "البزار": "OTH", "الطيالسي": "OTH", "الحميدي": "OTH", "ابوداود": "D", "الشيخان": "BM",
    "الدراقطني": "DQ", "للدراقطني": "DQ", "الجوزي": "OTH", "الديلمي": "OTH", "العقيلي": "OTH",
    "الدرامي": "DAR", "للدارمي": "DAR", "لدارمي": "DAR", "الشافعي": "OTH", "للشافعي": "OTH", "لشافعي": "OTH", "رزين": "OTH", "لرزين": "OTH", "البغوي": "OTH",
}
BIGRAM = {("ابو", "داود"): "D", ("ابي", "داود"): "D", ("ابن", "ماجه"): "J", ("ابن", "ماجة"): "J", ("ابن", "حبان"): "HIB",
          ("ابن", "خزيمه"): "KHZ", ("ابو", "يعلي"): "OTH", ("عبد", "الرزاق"): "OTH", ("ابو", "نعيم"): "OTH", ("ابن", "السني"): "OTH",
          ("ابن", "ماجهي"): "J", ("ابو", "داو"): "D", ("ابي", "داو"): "D", ("ابن", "عساكر"): "OTH", ("ابن", "عدي"): "OTH", ("ابن", "الجارود"): "OTH",
          ("شرح", "السنه"): "OTH", ("شرح", "السنة"): "OTH", ("شعب", "الايمان"): "BAY", ("دلايل", "النبوه"): "BAY", ("دلائل", "النبوة"): "BAY"}
NARR_PREV = {"بن", "ابن", "ابو", "ابي", "عبد", "ام", "اخي", "ابنه", "جد"}
VERB = re.compile(r"(?<![ء-ي])(?:رواه|رواها|رواهما|رواهم|ورواه|وراه|رواية|روايه|اخرجه|واخرجه|اخرجاه|رويناه|روينا|متفق عليه|اتفقا عليه|لمسلم|للبخاري|رواه الشيخان|في صحيح|في صحيحيهما|في الصحيحين|في سنن|في مسند|في الموطا|في كتاب)(?![ء-ي])")
STOP = re.compile(r"(?:\.|\bقال\b|\bوقال\b|\bباسناد\b|\bبسند\b|\bبهذا\b|\bواسناده\b|\bوهو\b|\bوفي\b|\bوله\b|\bبالفاظ\b|\bبلفظ\b|\bبمعناه\b|\bبنحوه\b|\bاسناده\b|\bفي كتاب\b)")

PAGE_MARK = re.compile(r"⦗[^⦘]*⦘")
FOOT = re.compile(r"\(\d{1,3}\)")


def _strip(t):
    return t[1:] if len(t) > 3 and t[0] in "ولفب" else t


def names_in(span):
    """token-based: whole-word names, optional one-letter conjunction/preposition prefix (و ل ف ب)"""
    toks = span.split()
    out = set()
    for i, t in enumerate(toks):
        prev = toks[i - 1] if i else ""
        cands = [t, _strip(t), _strip(_strip(t))]
        for c0 in list(cands):
            if c0.startswith("لل") and len(c0) > 4:
                cands.append("ال" + c0[2:])          # للترمذي -> الترمذي ; وللنسائي -> النسائي
        if t in ("سعيد", "وسعيد") and toks[i + 1: i + 3] in (["في", "سننه"], ["في", "سنن"]):
            out.add("OTH")
        if t in ("ابن", "وابن") and toks[i + 1: i + 2] == ["ابي"] and toks[i + 2: i + 3] in (["شيبه"], ["الدنيا"], ["عاصم"]):
            out.add("OTH")
        # bigram names (ابو داود ...)
        if i + 1 < len(toks):
            for a in cands:
                code = BIGRAM.get((a, toks[i + 1]))
                if code:
                    out.add(code)
        for a in cands:
            code = SINGLE.get(a)
            if code:
                if code in ("M", "A", "MAL") and prev in NARR_PREV:
                    continue
                if code == "BM":
                    out |= {"B", "M"}
                else:
                    out.add(code)
                break
    return out


def nawawi_sources(raw):
    s = norm_formula(PAGE_MARK.sub(" ", FOOT.sub(" ", raw)))
    found, taliq = set(), False
    if "متفق عليه" in s or "اتفقا عليه" in s or re.search(r"\bرواه الشيخان\b", s) or "في الصحيحين" in s:
        found |= {"B", "M"}
    for m in VERB.finditer(s):
        seg = s[m.end(): m.end() + 110]
        cut = STOP.search(seg)
        if cut:
            seg = seg[: cut.start()]
        got = names_in(" " + seg)
        # the verb itself may carry a name ("لمسلم", "للبخاري", "في صحيح مسلم")
        got |= names_in(" " + s[m.start(): m.end()])
        found |= got
        if "B" in got and re.search(r"تعليقا", s[m.end(): m.end() + 140]):
            taliq = True
    return found, taliq


FN_NAMES = [
    ("B", r"البخاري"), ("M", r"مسلم"), ("D", r"أبو داود|أبي داود"), ("T", r"الترمذي"),
    ("N", r"النسائي"), ("J", r"ابن ماجه"), ("A", r"أحمد"), ("MAL", r"مالك"),
    ("DAR", r"الدارمي"), ("HAK", r"الحاكم"), ("BAY", r"البيهقي"), ("TAB", r"الطبراني"),
    ("HIB", r"ابن حبان"), ("KHZ", r"ابن خزيمة"), ("DQ", r"الدارقطني"),
    ("OTH", r"أبو يعلى|البزار|الطيالسي|عبد الرزاق|ابن أبي شيبة|الحميدي|ابن السني|أبو نعيم|ابن أبي الدنيا|ابن الجارود|أبو عوانة|الشافعي|الخطيب|ابن عدي|العقيلي"),
]
FN_RE = [(c, re.compile(p)) for c, p in FN_NAMES]
PTR = re.compile(r"انظر الحديث\s*\(?\s*(\d+)\s*\)?")


FN_FIRST = [
    ("B", r"البخاري"), ("M", r"مسلم"), ("D", r"أبو داود|أبي داود"), ("T", r"الترمذي"),
    ("N", r"النسائي"), ("J", r"ابن ماجه"), ("A", r"أحمد|الإمام أحمد"), ("MAL", r"مالك"),
    ("DAR", r"الدارمي"), ("HAK", r"الحاكم"), ("BAY", r"البيهقي"), ("TAB", r"الطبراني"),
    ("HIB", r"ابن حبان"), ("KHZ", r"ابن خزيمة"), ("DQ", r"الدارقطني"),
    ("OTH", r"أبو يعلى|البزار|الطيالسي|عبد الرزاق|ابن أبي شيبة|الحميدي|ابن السني|أبو نعيم|ابن أبي الدنيا|ابن الجارود|أبو عوانة|الشافعي|الخطيب|ابن عدي|العقيلي|ابن أبي عاصم|الطحاوي|إسماعيل القاضي|ابن المبارك|البغوي|ابن الأعرابي"),
]
FN_RE = [(c, re.compile(r"^(?:و|ف)?(?:" + p + r")(?![ء-ي])")) for c, p in FN_FIRST]
LEAD = re.compile(r"^\s*(?:و?أخرجه|و?أخرجها|و?أخرجهما|و?أخرج[^:،.]{0,40}|و?ورواه|ورواية[^:،.]{0,30}أخرجها)\s*:?\s*")
PTR = re.compile(r"انظر الحديث\s*\(?\s*(\d+)\s*\)?")


def fahl_sources(footnotes):
    found, ptrs = set(), []
    for fn in footnotes or []:
        fn = fn.translate(ARDIG)
        m = PTR.search(fn)
        if m and len(fn) < 60:
            ptrs.append(int(m.group(1)))
            continue
        if not re.match(r"\s*(?:وأخرجه|أخرجه|أخرجها|أخرجهما|وأخرج|أخرج|وهو في|هو في|والحديث في)", fn):
            continue
        for sent in re.split(r"(?<=[.؛])\s+", fn):
            lead_cut = LEAD.sub("", sent, count=1) if LEAD.match(sent) else sent
            for clause in re.split(r"،", lead_cut):
                cl = clause.strip()
                cl2 = re.sub(r"^\s*(?:و?أخرجه|و?أخرجها)\s*:?\s*", "", cl)
                for code, rx in FN_RE:
                    mm = rx.match(cl2)
                    if mm and re.search(r"\d", cl2[: mm.end() + 70]):
                        found.add(code)
                        break
    return found, ptrs


MISHKAT_TAIL = re.compile(r"(?:رواه|رواها|رواهما|رواهم|ورواه|متفق عليه)")


OPENERS = {"عن", "وعن", "عنه", "وعنه", "عنها", "وعنها", "عنهما", "وعنهما", "عنهم", "وعنهم"}
MISH_VERB = re.compile(r"(?<![ء-ي])(?:[وفبل]{0,2}رواية|[وفبل]{0,2}روايه|رواه|رواء|رواها|رواهما|رواهم|رواهن|ورواه|وراه|روي|وروي|ورويا|ورواهما|وفي روايه|"
                       r"اخرجه|واخرجه|اخرجها|اخرجهما|اخرجاه|واخرجاه|وزاد|زاد|وكذا|وكذلك|هكذا في|هكذا رواه|في صحيح|وفي صحيح|"
                       r"روايات ل|هذا لفظ|ولفظه ل|لفظه ل|هكذا وجدت في|وجدته في|وجدتها في|وفي شرح السنه|في شرح السنه|وفي شعب الايمان|وفي المجتبي|ولكن ذكره|ولكن ذكرها|ولكن ذكرهما)(?![ء-ي])")
IN_VERBS = {"هكذا وجدت في", "وجدته في", "وجدتها في", "وكذا", "وكذلك", "هكذا في", "في صحيح", "وفي صحيح", "وفي شرح السنه", "في شرح السنه", "وفي شعب الايمان", "وفي المجتبي"}
NEG = {"لم", "ولم", "ليس", "وليس", "لن"}
_DELIMS = re.compile(r"[.:؛;]")
DELIM = "قططق"


def mishkat_segments(raw):
    """Split an entry into sentences at '.' and ':' (a colon opens a quoted wording; guillemets are NOT boundaries because
    book names are quoted: رواه في «شرح السنة»; the Arabic comma is not a boundary either: رواه أحمد، وأبو داود) and normalise
    each piece, so an attribution phrase never bleeds into the next sentence or into a quoted wording."""
    t = _DELIMS.sub(" " + DELIM + " ", PAGE_MARK.sub(" ", raw))
    toks = re.sub(r"(.)\1{2,}", r"\1", norm_formula(t)).split()     # also collapses typing slips: "ماجهيييييي"
    segs, cur = [], []
    for w in toks:
        if w == DELIM:
            if cur:
                segs.append(cur)
                cur = []
        else:
            cur.append(w)
    if cur:
        segs.append(cur)
    return segs


def head_names(sg):
    """Book name(s) a sentence opens with ('والدارمي عن ابن عباس', 'وابن ماجه', 'ومسلم'); the two-word names (ابن ماجه, أبو داود)
    are read through their first word.  A bare Muslim/Ahmad/Malik is skipped (مالك لا تطلب ...; 'أحمد' as a person), only the
    prefixed forms (ومسلم, وأحمد, ومالك, للبخاري ...) count."""
    w0 = sg[0]
    probe = [w0] + ([sg[1]] if len(sg) > 1 and w0 in ("ابو", "ابي", "ابن", "وابن", "وابو", "وابي", "عبد", "وعبد", "شرح", "وشرح", "شعب", "وشعب") else [])
    got = names_in(" " + " ".join(probe))
    if got & {"M", "A", "MAL"} and w0 in ("مسلم", "احمد", "مالك"):
        got -= {"M", "A", "MAL"}
    return got


def mishkat_sources(text, family=None):
    segs = mishkat_segments(text)
    flat = " ".join(" ".join(sg) for sg in segs)
    found = set()
    if "متفق عليه" in flat or family == "SAHIHAYN":
        found |= {"B", "M"}
    for si, sg in enumerate(segs):
        s = " ".join(sg)
        for m in MISH_VERB.finditer(s):
            if m.group(0) in IN_VERBS and NEG & set(s[: m.start()].split()[-5:]):   # "لم أجده في صحيح مسلم" is not an attribution
                continue
            seg = s[m.end():]
            cut = re.search(r"(?:\bقال\b|\bوقال\b|\bباسناد\b|\bوفي\b)", seg)
            if cut:
                seg = seg[: cut.start()]
            seg = " ".join(seg.split()[:14])
            got = names_in(" " + seg)
            if not got and seg.split()[:1] in (["داود"], ["وداود"]):      # "رواه داود" = Abu Dawud (short form)
                got = {"D"}
            found |= got
        # "لم أجد هذا الحديث في الصحيحين إلا في جامع الترمذي"  (found only in the named book)
        m = re.search(r"لم اجد هذا الحديث في الصحيحين الا في (.{0,60})", s)
        if m:
            found |= names_in(" " + m.group(1))
        # "ذكرها صاحب الجامع عن الترمذي" / "ذكره صاحب الجامع برواية النسائي"
        for m in re.finditer(r"ذكر(?:ه|ها|هما) صاحب الجامع (?:عن|برواية|برواه) (.{0,60})", s):
            found |= names_in(" " + m.group(1))
        # a sentence that opens with a book name continues the list: "رواه أحمد والترمذي. والدارمي" / "رواه مسلم. وللبخاري معناه"
        # (the first sentence of a long entry is the wording itself, so it is only read when the whole entry is short)
        if sg[0] not in OPENERS and (si > 0 or sum(len(x) for x in segs) <= 30):
            found |= head_names(sg)
    return found


PLURAL_N = {"الاثنين": 2, "الاثنان": 2, "الثلاثه": 3, "الثلاث": 3, "الاربعه": 4, "الاربع": 4, "الخمسه": 5, "الخمس": 5, "الستة": 6, "السته": 6, "الست": 6,
            "السبعه": 7, "السبع": 7, "الثمانيه": 8, "التسعه": 9, "العشره": 10}
PLURAL = re.compile(r"(?:رواهما|رواهم|رواهن)|الاحاديث (\S+)|الحديثين")


def mishkat_all(mis):
    """{num: set(codes)} for every Mishkat entry: own attribution, plus (a) plural phrases that cover the previous entries
    ("رواهما", "روى البيهقي الأحاديث الأربعة في شعب الإيمان") and (b) continuation lines that open with "عن <book>"."""
    own = {k: set(mishkat_sources(e["text"], e.get("family"))) for k, e in mis.items()}
    for k, e in mis.items():
        s = norm_formula(PAGE_MARK.sub(" ", e["text"]))
        toks = s.split()
        if not own[k] and len(toks) > 2 and toks[0] == "عن":
            got = names_in(" " + " ".join(toks[1:4]))
            if got:
                own[k] = set(got)
    filled = 0
    for j in sorted(mis):
        s = norm_formula(PAGE_MARK.sub(" ", mis[j]["text"]))
        m = PLURAL.search(s)
        if not m or not own[j]:
            continue
        n = 3 if ("رواهم" in s or "رواهن" in s) else (2 if ("رواهما" in s or "الحديثين" in s) else 0)
        g = m.group(1)
        if g in PLURAL_N:
            n = PLURAL_N[g]
        for i in range(j - n + 1, j):
            if i in mis and not own[i]:
                own[i] = set(own[j])
                filled += 1
    return own


def mishkat_inherit(mis, own):
    """Continuation entries (they do not open with a narrator: 'وفي رواية له ...', 'وهو عن ابن عباس متصلا', a note of Tabrizi)
    that record no source of their own belong to the previous entry: they take its sources.  Returns {num: set(codes)} for
    the entries that inherited (the caller keeps them flagged 'inherited')."""
    got = {}
    for k in sorted(mis):
        if own[k]:
            continue
        toks = norm_formula(PAGE_MARK.sub(" ", mis[k]["text"])).split()
        if not toks or toks[0] in OPENERS:
            continue
        prev = own.get(k - 1) or got.get(k - 1)
        if prev:
            got[k] = set(prev)
    return got


def mishkat_taliq(mis):
    """Entries that quote Bukhari's mu'allaq (taliq) statements: 'وعن البخاري تعليقا قال ...' -> source B (taliq), never a
    Sahihayn musnad narration."""
    return {k for k, e in mis.items() if norm_formula(PAGE_MARK.sub(" ", e["text"])).split()[:3] == ["وعن", "البخاري", "تعليقا"]}

def mishkat_final(mis):
    """Final Mishkat attribution per entry: own attribution (+ plural coverage, + 'عن <book>' lines), Bukhari's ta'liq entries
    (source B, flagged), and continuation entries without any source of their own inheriting the previous entry's sources.
    Returns ({num: set(codes)}, {"inherited": set(num), "taliq": set(num)})."""
    own = mishkat_all(mis)
    tq = mishkat_taliq(mis)
    for k in tq:
        if not own[k]:
            own[k] = {"B"}
    inh = mishkat_inherit(mis, own)
    final = {k: (own[k] or inh.get(k, set())) for k in mis}
    return final, {"inherited": set(inh), "taliq": tq}


# Ma'alim reference codes (checked against sample entries 2026-11-26): ط = al-Muwatta (Malik), مه = Sahih Ibn Khuzayma,
# مخ = another musannaf (vol/page style, counted as 'other books'), ج = misprint of جه (Ibn Majah)
CODE_MAP = {"خ": "B", "م": "M", "د": "D", "ت": "T", "ن": "N", "س": "N", "جه": "J", "ج": "J", "مي": "DAR", "حم": "A", "ك": "HAK", "هق": "BAY", "حب": "HIB",
            "ط": "MAL", "مه": "KHZ", "مخ": "OTH"}


def maalim_sources(refs, flags):
    found = set()
    if flags and "ق" in flags:
        found |= {"B", "M"}
    if flags and "خ" in flags:
        found.add("B")
    if flags and "م" in flags:
        found.add("M")
    for r in refs or []:
        r = r.translate(ARDIG)
        for part in re.split(r"[،,/؛;]", r):
            part = part.strip()
            m = re.match(r"^(خ|م|د|ت|ن|س|جه|ج|مي|حم|ك|هق|حب|ط|مه|مخ)\s*ـ*\s*[\d]+", part)
            if m:
                found.add(CODE_MAP[m.group(1)])
    return found


def main():
    f = json.load(open(D + "riyad_fahl.json", encoding="utf-8"))
    H = f["hadiths"]
    c = pickle.load(open(D + "corpora.pkl", "rb"))
    cls = pickle.load(open(D + "classif.pkl", "rb"))
    mis_raw = {e["num"]: e for e in json.load(open(D + "mishkat.json", encoding="utf-8"))}
    mal_raw = {e["seq"]: e for e in json.load(open(D + "maalim.json", encoding="utf-8")) if e["kind"] == "hadith"}

    MIS_FINAL, _flags = mishkat_final(mis_raw)
    out = {}
    fahl_ptr = {}
    for h in H:
        n, t = nawawi_sources(h["raw"])
        fs, ptrs = fahl_sources(h.get("footnotes"))
        out[h["num"]] = {"nawawi": n, "B_taliq_nawawi": t, "fahl": fs, "mishkat": set(), "maalim": set(), "ptrs": ptrs}
    # resolve pointers (انظر الحديث n) once, two passes for chains
    for _ in range(3):
        for k, v in out.items():
            for p in v["ptrs"]:
                if p in out and p != k:
                    v["fahl"] |= out[p]["fahl"]
    # cross-book evidence (same-hadith matches only)
    good = {"IN_TEXT", "IN_ANCHOR_TEXT", "IN_ANCHOR_ONLY"}
    for rid, (tier, tid, m, ex) in cls[("riyad", "mishkat")].items():
        if tier in good and tid in mis_raw:
            out[rid]["mishkat"] = set(MIS_FINAL[tid])
    for rid, (tier, tid, m, ex) in cls[("riyad", "maalim")].items():
        if tier in good and tid in mal_raw:
            e = mal_raw[tid]
            out[rid]["maalim"] = maalim_sources(e.get("refs"), e.get("flags"))
    pickle.dump(out, open(D + "sources.pkl", "wb"))
    # quick report
    def cnt(stream):
        cc = collections.Counter()
        for v in out.values():
            for x in v[stream]:
                cc[x] += 1
        return cc
    for s in ("nawawi", "fahl", "mishkat", "maalim"):
        print(s, "hadith with >=1 source:", sum(1 for v in out.values() if v[s]), dict(cnt(s).most_common()))
    u = {k: v["nawawi"] | v["fahl"] | v["mishkat"] | v["maalim"] for k, v in out.items()}
    print("union with >=1 source:", sum(1 for v in u.values() if v), "of", len(u))
    print("none at all:", [k for k, v in u.items() if not v][:30])


if __name__ == "__main__":
    main()
