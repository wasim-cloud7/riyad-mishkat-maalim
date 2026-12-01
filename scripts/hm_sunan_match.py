#!/usr/bin/env python3
"""Match every Riyad (al-Fahl), Mishkat and Ma'alim hadith to numbered hadith of the four Sunan by TEXT.

For each base doc: candidates come from an idf-weighted inverted index over the Sunan texts; each candidate is verified by
 (1) idf-weighted coverage of the base body tokens inside the Sunan text,
 (2) ordered overlap (difflib matching blocks) of the base body inside the Sunan text,
 (3) companion-name agreement when the base doc names its companion.
Writes /home/claude/work/data/sunan_matches.pkl : {(corpus, id): [ {book,no,cov,ord,names_ok,strength,anchor_hit} ... ]}
Run: python3 -I hm_sunan_match.py
"""
import collections
import difflib
import os
import pickle
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hm_build import toks_of  # noqa: E402

D = "/home/claude/work/data/"


def build_stem(corpora):
    vocab = collections.Counter()
    for corp in ("riyad", "mishkat", "maalim"):
        for d in corpora[corp]:
            vocab.update(toks_of(d["text"]))
    NOSTEM = {"الله", "الذي", "التي", "الذين", "الي", "الا", "الان", "اللهم", "الناس"}
    cache = {}

    def stem(t):
        if t in cache:
            return cache[t]
        s = t
        if len(s) > 3 and s[0] in "وف" and vocab.get(s[1:], 0) >= 15:
            s = s[1:]
        if len(s) >= 5 and s.startswith("ال") and s not in NOSTEM:
            s = s[2:]
        elif len(s) >= 5 and s[0] in "وفبكل" and s[1:3] == "ال" and vocab.get(s[1:], 0) >= 15:
            s = s[3:]
        cache[t] = s
        return s

    return stem


def main():
    t0 = time.time()
    c = pickle.load(open(D + "corpora.pkl", "rb"))
    sun = pickle.load(open(D + "sunan.pkl", "rb"))
    idf = c["idf"]
    stem = build_stem(c)

    # ---- Sunan docs
    sdocs = []
    for b in ("D", "J", "N", "T"):
        for r in sun[b]:
            toks = [stem(t) for t in toks_of(r["raw"])]
            sdocs.append({"book": b, "no": r["no"], "toks": toks, "set": frozenset(toks)})
    post = collections.defaultdict(list)
    for i, d in enumerate(sdocs):
        for t in d["set"]:
            post[t].append(i)
    byno = {(d["book"], d["no"]): i for i, d in enumerate(sdocs)}
    print("sunan docs", len(sdocs), "vocab", len(post), "%.1fs" % (time.time() - t0))

    out = {}
    stats = collections.Counter()
    for corp in ("riyad", "mishkat", "maalim"):
        for doc in c[corp]:
            body = [t for t in doc["body"] if t]
            T = set(body)
            key = (corp, doc["id"])
            if len(T) < 4:
                stats[corp + ":short"] += 1
                continue
            w = {t: idf.get(t, 7.0) for t in T}
            tot = sum(w.values())
            acc = collections.Counter()
            for t in T:
                pl = post.get(t)
                if pl and len(pl) <= 5000:
                    for i in pl:
                        acc[i] += w[t]
            cands = [i for i, _ in acc.most_common(12)]
            # anchor-hit candidates (numbers quoted in al-Fahl / Ma'alim) are always examined
            anch = {}
            for a in doc.get("anchors") or ():
                bk, no = a
                if bk in ("D", "J", "N", "T") and (bk, no) in byno:
                    anch[byno[(bk, no)]] = True
                    if byno[(bk, no)] not in cands:
                        cands.append(byno[(bk, no)])
            names1 = doc.get("names1") or frozenset()
            res = []
            for i in cands:
                sd = sdocs[i]
                inter = T & sd["set"]
                cov = sum(w[t] for t in inter) / tot
                if cov < 0.60:
                    continue
                sm = difflib.SequenceMatcher(None, body, sd["toks"], autojunk=False)
                blocks = [m for m in sm.get_matching_blocks() if m.size >= 2]
                ordc = sum(m.size for m in blocks) / len(body)
                names_ok = (not names1) or bool(names1 & sd["set"])
                short = len(body) < 10
                if short:
                    strength = "strong" if (cov >= 0.95 and ordc >= 0.9 and names_ok) else None
                elif cov >= 0.90 and ordc >= 0.85 and names_ok:
                    strength = "strong"
                elif cov >= 0.80 and ordc >= 0.70 and names_ok:
                    strength = "medium"
                elif cov >= 0.70 and ordc >= 0.60 and names_ok:
                    strength = "weak"
                else:
                    strength = None
                if strength is None and i in anch and cov >= 0.60 and ordc >= 0.5:
                    strength = "anchor"
                if strength:
                    res.append({"book": sd["book"], "no": sd["no"], "cov": round(cov, 3), "ord": round(ordc, 3), "names_ok": names_ok,
                                "strength": strength, "anchor_hit": i in anch})
            if res:
                res.sort(key=lambda r: (-{"strong": 3, "medium": 2, "anchor": 2, "weak": 1}[r["strength"]], -r["ord"], -r["cov"]))
                out[key] = res
                stats[corp + ":matched"] += 1
                stats[corp + ":" + res[0]["strength"]] += 1
            stats[corp + ":total"] += 1
        print(corp, {k: v for k, v in stats.items() if k.startswith(corp)}, "%.1fs" % (time.time() - t0))
    pickle.dump(out, open(D + "sunan_matches.pkl", "wb"))
    print("saved", len(out))


if __name__ == "__main__":
    main()
