#!/usr/bin/env python3
"""Quality of every matched pair (v3): how close the wording is, whether the Companion agrees, whether the source numbers agree.

For each direction (X, Y) and each entry x of X that has a counterpart y in Y (status IN_CONFIRMED, IN_PROBABLE, DIFF_COMPANION or UNCERTAIN)
store, in /home/claude/work/data/quality_all.pkl  Q[(X, Y)][x] = {
  "yid", "status",
  "cmp":    "same" | "unknown" | "different" | "via_kin"   (Companion/narrator names of the two entries, hm_tiers.compat; via_kin = names differ but one entry gives its Companion only through "from his father/grandfather"),
  "la","lb": number of words of the two main narrations (first 260 words, as in the matching),
  "M":      words matched in order (difflib on the two narrations),
  "both":   2M/(la+lb)          share of ALL words of both narrations that line up in order (1.0 = identical wording),
  "exc":    M/min(la,lb)        share of the SHORTER narration found in order in the longer one (1.0 = the shorter is a pure excerpt),
  "idf_x","idf_y": the weighted coverages used by the matching (rare words count more),
  "num":    "agree" | "differ" | "none" | "mishkat"   source-number relation (only Riyad <-> Ma'alim carry source numbers),
  "num_detail": text}
Run: python3 -I hm_quality.py
"""
import difflib
import pickle
import re
import sys

sys.path.insert(0, "/home/claude/scripts")
from hm_tiers import BM, compat  # noqa: E402

D = "/home/claude/work/data/"
CAP = 260
COMPARABLE = {"B", "M", "D", "T", "N", "J", "A", "H", "I"}
KEEP = ("IN_CONFIRMED", "IN_PROBABLE", "DIFF_COMPANION", "UNCERTAIN")


def fmt(s):
    return ",".join(f"{c}{n}" for c, n in sorted(s)) or "-"


KIN = re.compile(r"(?:^| )عن (?:ابيه|ابيها|جده|جدها)(?: |$)")


def kin(d):
    """the entry names its Companion only through a son/grandson ('X from his father / from his grandfather')"""
    return bool(KIN.search(" ".join(d["full"][:16])))


def numrel(X, Y, A, B):
    if "mishkat" in (X, Y):
        return "mishkat", ""
    a, b = A.get("anchors") or set(), B.get("anchors") or set()
    detail = f"{SHORT[X]}: {fmt(a)} | {SHORT[Y]}: {fmt(b)}"
    if BM(a) & BM(b):
        return "agree", detail
    if BM(a) and BM(b):
        return "differ", detail
    ca = {c for c, _ in a} & {c for c, _ in b} & COMPARABLE
    if ca:
        shared = {x for x in a & b if x[0] in COMPARABLE}
        return ("agree" if shared else "differ"), detail
    return "none", detail


SHORT = {"riyad": "Riyad", "mishkat": "Mishkat", "maalim": "Ma'alim"}


def main():
    c = pickle.load(open(D + "corpora.pkl", "rb"))
    DOC = {k: {d["id"]: d for d in c[k]} for k in ("riyad", "mishkat", "maalim")}
    ST = pickle.load(open(D + "status_all.pkl", "rb"))
    Q = {}
    for (X, Y), st in ST.items():
        q = {}
        for xid, (s, yid, mm, sc) in st.items():
            if s not in KEEP or yid is None:
                continue
            A, B = DOC[X][xid], DOC[Y][yid]
            a, b = A["body"][:CAP], B["body"][:CAP]
            if a and b:
                sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
                M = sum(bl.size for bl in sm.get_matching_blocks())
                both, exc = 2.0 * M / (len(a) + len(b)), M / min(len(a), len(b))
            else:
                M, both, exc = 0, 0.0, 0.0
            cp = compat(A, B)
            nr, nd = numrel(X, Y, A, B)
            cmpv = "same" if cp else "unknown" if cp is None else ("via_kin" if (kin(A) or kin(B)) else "different")
            q[xid] = {"yid": yid, "status": s, "cmp": cmpv, "la": len(a), "lb": len(b), "M": M,
                      "both": round(both, 4), "exc": round(exc, 4), "idf_x": mm["cAB"] if mm else None, "idf_y": mm["cBA"] if mm else None, "num": nr, "num_detail": nd}
        Q[(X, Y)] = q
        print(X, "->", Y, len(q), "pairs", flush=True)
    pickle.dump(Q, open(D + "quality_all.pkl", "wb"))


if __name__ == "__main__":
    main()
