#!/usr/bin/env python3
"""Generic text matcher: match every Riyad (al-Fahl), Mishkat and Ma'alim hadith to the records of ONE collection by TEXT.

Same method and thresholds as hm_sunan_match.py / hm_ahmad_match.py (idf-weighted candidate retrieval, idf coverage, ordered overlap with difflib,
companion-name agreement).  The collection is a pickle {key: [record, ...]} whose records have at least "no" and "raw" (the hadith text).
Output pickle: {(corpus, id): [ {book: code, no, cov, ord, names_ok, strength, anchor_hit} ... ]}, best first.

Modes: "full" (default) compares the whole base text (isnad included) with the record text, as for the Sunan/Ahmad books;
       "matn" is for collections that print only the Prophet's words (Sahih al-Jami', Silsila, the sahih compilations): the isnad preface of the base
       entry (everything up to 'قال رسول الله') is cut off, and a record that is an EXCERPT of the base text (>=10 words, 95%/90% found in order) also counts.
       Records may carry "names_raw" (text that names the Companion; used only for the Companion check).

Run: python3 -I hm_match_collection.py <records.pkl> <key> <code> <out.pkl> [mode] [anchor_code]
"""
import collections
import difflib
import os
import pickle
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hm_build import toks_of  # noqa: E402
from hm_sunan_match import build_stem  # noqa: E402

D = "/home/claude/work/data/"


def matn_of(body):
    for i in range(len(body) - 1):
        if body[i] == "رسول" and body[i + 1] == "الله":
            rest = body[i + 2:]
            if len(rest) >= 3:
                return rest
            break
    return body


def run(src_pkl, key, code, out_pkl, anchor_code=None, ncand=16, min_tokens=4, mode="full"):
    t0 = time.time()
    c = pickle.load(open(D + "corpora.pkl", "rb"))
    recs = pickle.load(open(src_pkl, "rb"))[key]
    idf = c["idf"]
    stem = build_stem(c)
    sdocs = []
    for r in recs:
        toks = [stem(t) for t in toks_of(r["raw"])]
        nset = frozenset(toks) | frozenset(stem(t) for t in toks_of(r.get("names_raw", "")))
        sdocs.append({"no": r["no"], "toks": toks, "set": frozenset(toks), "nset": nset})
    post = collections.defaultdict(list)
    for i, d in enumerate(sdocs):
        for t in d["set"]:
            post[t].append(i)
    byno = {d["no"]: i for i, d in enumerate(sdocs)}
    print(code, "docs", len(sdocs), "vocab", len(post), "%.1fs" % (time.time() - t0), flush=True)
    out = {}
    stats = collections.Counter()
    for corp in ("riyad", "mishkat", "maalim"):
        for doc in c[corp]:
            body = [t for t in doc["body"] if t]
            if mode == "matn":
                body = matn_of(body)
            T = set(body)
            k = (corp, doc["id"])
            if len(T) < min_tokens:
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
            cands = [i for i, _ in acc.most_common(ncand)]
            anch = {}
            if anchor_code:
                for a in doc.get("anchors") or ():
                    bk, no = a
                    if bk == anchor_code and no in byno:
                        anch[byno[no]] = True
                        if byno[no] not in cands:
                            cands.append(byno[no])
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
                names_ok = (not names1) or bool(names1 & sd["nset"])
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
                excerpt = False
                if mode == "matn" and strength is None and len(sd["toks"]) >= 10 and names_ok:
                    tcov = len(T & sd["set"]) / max(1, len(sd["set"]))
                    tord = sum(m.size for m in blocks) / len(sd["toks"])
                    if tcov >= 0.95 and tord >= 0.90:
                        strength, excerpt = "strong", True
                    elif tcov >= 0.90 and tord >= 0.85:
                        strength, excerpt = "medium", True
                if strength is None and i in anch and cov >= 0.60 and ordc >= 0.5:
                    strength = "anchor"
                if strength:
                    res.append({"book": code, "no": sd["no"], "cov": round(cov, 3), "ord": round(ordc, 3), "names_ok": names_ok,
                                "strength": strength, "anchor_hit": i in anch, "excerpt": excerpt})
            if res:
                res.sort(key=lambda r: (-{"strong": 3, "medium": 2, "anchor": 2, "weak": 1}[r["strength"]], -r["ord"], -r["cov"]))
                out[k] = res
                stats[corp + ":matched"] += 1
                stats[corp + ":" + res[0]["strength"]] += 1
            stats[corp + ":total"] += 1
        print(corp, {a: b for a, b in stats.items() if a.startswith(corp)}, "%.1fs" % (time.time() - t0), flush=True)
    pickle.dump(out, open(out_pkl, "wb"))
    print("saved", len(out), "->", out_pkl)
    return out


if __name__ == "__main__":
    a = sys.argv
    run(a[1], a[2], a[3], a[4], anchor_code=(a[6] if len(a) > 6 else None), mode=(a[5] if len(a) > 5 else "full"))
