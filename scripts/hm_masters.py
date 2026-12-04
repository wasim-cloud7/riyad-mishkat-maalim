#!/usr/bin/env python3
"""Build the v2 master tables for the three books (Riyad 1,896 / Mishkat 6,283 / Ma'alim 3,373) so that the same engine can run
with any of them as the BASE.  One row per numbered entry with:
  - sources (own attribution + takhrij; cross-book attributions only for non-six books)  -> 16-category engine
  - grading evidence ladder: Albani (A2/A3/A1), Arna'ut (N2 = footnotes of the Sunan editions, N1 = Sahihayn-inferred), extra voices
  - classes S / H / O / D / U (S = sahih family, H = hasan family, O = other verdicts, D = da'if/mawdu, U = ungraded) + lenient L = S+H
  - 3-state presence (IN / OUT / UNRES) against the other two books and the matched entry ids
Writes /home/claude/work/data/masters_v4.pkl and status_all.pkl
Run: python3 -I hm_masters.py
"""
import collections
import csv
import json
import os
import pickle
import re
import sys

sys.path.insert(0, "/home/claude/scripts")
import hm_status  # noqa: E402
from hm_sources import maalim_sources, mishkat_final  # noqa: E402
from phase2_build import DAIF_SET, HASAN_SET, OTHER_SET, RANK, SAHIH_SET, STRICT_SAHIH, fam_label  # noqa: E402

D = "/home/claude/work/data/"
SIX = {"B", "M", "D", "T", "N", "J"}
SUN4 = {"D", "T", "N", "J"}
ARN_MAP = {"SAHIH": "SAHIH", "SAHIH_LIGHAYRIHI": "SAHIH_LIGHAYRIHI", "HASAN": "HASAN", "HASAN_LIGHAYRIHI": "HASAN_LIGHAYRIHI", "JAYYID": "JAYYID",
           "MUHTAMAL_TAHSIN": "OTHER", "COND_SAHIH": "OTHER", "COND_HASAN": "OTHER", "MAWQUF": "OTHER", "SAHIH_MURSAL": "SAHIH_MURSAL",
           "DAIF": "DAIF", "MAWDU": "MAWDU", "RIJAL_THIQAT": None}
OPEN = {"عن", "وعن", "عنه", "وعنه", "عنها", "وعنها", "عنهما", "وعنهما", "عنهم", "وعنهم"}
INSET = ("IN_CONFIRMED", "IN_PROBABLE")
CORP = ("riyad", "mishkat", "maalim")


INCL = "INCLUDED_L"          # voice of a collection that prints no grade per hadith: inclusion = at least hasan ("lenient sahih" = sahih or hasan), never stricter
RANK = dict(RANK, **{INCL: 4})


def cls_of(fam):
    if fam == INCL:
        return "H"
    if fam in SAHIH_SET:
        return "S"
    if fam in HASAN_SET:
        return "H"
    if fam in DAIF_SET:
        return "D"
    if fam in OTHER_SET:
        return "O"
    return "U"


def tri(status):
    if status in INSET:
        return "IN"
    if status == "NOT_IN":
        return "OUT"
    return "UNRES"


PLAIN_FAMS = STRICT_SAHIH | {"HASAN", "JAYYID", "HASAN_SAHIH"}   # a plain verdict beats a li-ghayrihi verdict of the same rank (v4: tie-break by strictness)


def best(fams):
    """most favourable family; equal rank -> the plain verdict (SAHIH / HASAN ...) before the li-ghayrihi one, then the first listed"""
    fams = [f for f in fams if f and f not in ("UNGRADED", "NOT_STUDIED", "NO_LABEL")]
    return max(fams, key=lambda k: (RANK.get(k, 0), k in PLAIN_FAMS)) if fams else "UNGRADED"


SJ_TOK = {"خ": {"B"}, "م": {"M"}, "ق": {"B", "M"}, "د": {"D"}, "ت": {"T"}, "ن": {"N"}, "هـ": {"J"}, "ه": {"J"}, "جه": {"J"}, "4": {"D", "T", "N", "J"},
          "حم": {"A"}, "مالك": {"MAL"}}


def sj_codes(src):
    """source letters printed in brackets in Sahih al-Jami' ('حم م' / 'ق 4' ...) -> the codes used for the entries' own sources"""
    out = set()
    for tok in re.split(r"[\s،,]+", src or ""):
        out |= SJ_TOK.get(tok.strip(), set())
    return out


# Suhaib's key (مفاتيح الرموز): (خ) Bukhari (م) Muslim (ت) Tirmidhi (س) Nasa'i (د) Abu Dawud (جة) Ibn Majah (حم) Ahmad (ط) Muwatta (مي) Darimi (خم) Bukhari mu'allaq (not a musnad narration of
# the Sahih) (خد) Adab al-Mufrad (ك) Hakim (خز) Ibn Khuzayma (هق) Bayhaqi (حب) Ibn Hibban (طب/طس/طص) Tabarani ...; every other token = another book
SU_SRC = {"خ": {"B"}, "م": {"M"}, "ق": {"B", "M"}, "ت": {"T"}, "س": {"N"}, "د": {"D"}, "جة": {"J"}, "حم": {"A"}, "ط": {"MAL"}, "مي": {"DAR"}, "ك": {"HAK"}, "خز": {"KHZ"}, "هق": {"BAY"},
          "حب": {"HIB"}, "طب": {"TAB"}, "طس": {"TAB"}, "طص": {"TAB"}, "قط": {"DQ"}, "خم": set()}


def su_codes(src):
    out = set()
    for tok in re.split(r"[\s،,]+", src or ""):
        tok = tok.strip()
        if tok:
            out |= SU_SRC.get(tok, {"OTH"})
    return out


def main():
    c = pickle.load(open(D + "corpora.pkl", "rb"))
    DOC = {k: {d["id"]: d for d in c[k]} for k in CORP}
    srcs = pickle.load(open(D + "sources.pkl", "rb"))
    f = json.load(open(D + "riyad_fahl.json", encoding="utf-8"))
    chap = {int(k): v for k, v in f["chapters"].items()}
    alb = {a["fahl_num"]: a for a in json.load(open(D + "albani.json", encoding="utf-8")) if a["kind"] == "hadith" and a.get("fahl_num")}
    mis = {e["num"]: e for e in json.load(open(D + "mishkat.json", encoding="utf-8"))}
    mal = {e["seq"]: e for e in json.load(open(D + "maalim.json", encoding="utf-8")) if e["kind"] == "hadith"}
    cw = {int(r["fahl_number"]): r for r in csv.DictReader(open("/home/claude/outputs/phase1a_numbering_crosswalk.csv", encoding="utf-8-sig")) if (r["fahl_number"] or "").strip().isdigit()}
    own_verdicts = {n for n, p, t in json.load(open(D + "fahl_own_verdicts.json", encoding="utf-8"))}
    MIS_OWN, MIS_FLAGS = mishkat_final(mis)
    SM = pickle.load(open(D + "sunan_matches.pkl", "rb"))
    sun = pickle.load(open(D + "sunan.pkl", "rb"))
    SUN = {(b, r["no"]): r for b, recs in sun.items() for r in recs}
    TM = pickle.load(open(D + "tirmidhi2_matches.pkl", "rb"))
    T2 = {r["no"]: r for r in pickle.load(open(D + "tirmidhi2.pkl", "rb"))["T2"]}
    ALB = pickle.load(open(D + "albani_coll.pkl", "rb"))
    SJR = {r["no"]: r for r in ALB["SJ"]}
    SSR = {r["no"]: r for r in ALB["SS"]}
    SJM = pickle.load(open(D + "sj_matches.pkl", "rb"))
    SSM = pickle.load(open(D + "ss_matches.pkl", "rb"))
    AM = pickle.load(open(D + "ahmad_matches.pkl", "rb"))
    AH = {r["no"]: r for r in pickle.load(open(D + "ahmad.pkl", "rb"))["A"]}
    GR = pickle.load(open(D + "graders.pkl", "rb"))
    GREC = {k: {r["no"]: r for r in v} for k, v in GR.items()}
    GM = {k: pickle.load(open(D + f"{k}_matches.pkl", "rb")) for k in GR}
    VNAME = {"AZ": "Azami", "MQ1": "Muqbil_JamiSahih", "MQ2": "Muqbil_SahihMusnad", "SU": "Suhaib", "MF": "Mahir_Muntakhab"}

    # ---------------- statuses in all six directions
    sp = D + "status_all.pkl"
    if os.path.exists(sp):
        ST = pickle.load(open(sp, "rb"))
    else:
        ST = {}
        for X in CORP:
            for Y in CORP:
                if X != Y:
                    ST[(X, Y)] = hm_status.all_status(X, Y)
                    print("status", X, "->", Y, dict(collections.Counter(v[0] for v in ST[(X, Y)].values())), flush=True)
        pickle.dump(ST, open(sp, "wb"))

    def label_of(corp, eid):
        """(family, raw label) of Albani's own grading on an entry, for Mishkat entries only"""
        if corp == "mishkat" and eid in mis:
            lbl = mis[eid]["label"]
            return fam_label(lbl), lbl
        return None, None

    rows = {k: [] for k in CORP}

    def sunan_evidence(corp, eid, srcset):
        res = SM.get((corp, eid), [])
        n2, tirm, shown = [], [], []
        for r in res:
            if r["strength"] == "weak" and r["book"] not in srcset:
                continue
            rec = SUN[(r["book"], r["no"])]
            if r["book"] == "T":
                tirm.append((r["no"], rec.get("tirmidhi_own") or ""))
                shown.append(f"T{r['no']}({r['strength']}; own: {rec.get('tirmidhi_own') or '-'})")
                continue
            fam = ARN_MAP.get(rec["main"]) if rec["main"] else None
            shown.append(f"{r['book']}{r['no']}({r['strength']}; {rec['main'] or 'no grade'})")
            if fam:
                n2.append((r["book"], r["no"], fam, r["strength"]))
        return n2, tirm, shown

    def tirm2_evidence(corp, eid, srcset):
        """Arna'ut's footnote grade(s) of the matched narration(s) in Sunan al-Tirmidhi (al-Risalah edition); joins the Sunan rung N2"""
        n2, shown = [], []
        for r in TM.get((corp, eid), []):
            if r["strength"] == "weak" and "T" not in srcset:
                continue
            rec = T2[r["no"]]
            fam = ARN_MAP.get(rec["main"]) if rec["main"] else None
            shown.append(f"T2:{r['no']}({r['strength']}; {rec['main'] or 'no grade'}; own: {rec.get('tirmidhi_own') or '-'})")
            if fam:
                n2.append(("T2", r["no"], fam, r["strength"]))
        return n2, shown

    def albani_coll_evidence(corp, eid, srcset):
        """A4 = Albani's printed grade in Sahih al-Jami' (matched by text); A5 = inclusion in his Silsila Sahiha (sahih unless the closing verdict reads hasan).
        strong/medium matches always count; a weak match counts only when one of the entry's sources is among the sources printed in Sahih al-Jami'.
        returns (sj, ss, shown) with sj/ss = (family, raw) or None"""
        sj = ss = None
        shown = []
        for r in SJM.get((corp, eid), []):
            rec = SJR[r["no"]]
            ok = r["strength"] in ("strong", "medium") or (r["strength"] == "weak" and (sj_codes(rec["sources"]) & srcset))
            if not ok:
                continue
            shown.append(f"SJ{rec['no']}({r['strength']}{'/excerpt' if r.get('excerpt') else ''}; {rec['grade_raw'] or 'no label'})")
            if sj is None and rec["family"] in ("SAHIH", "HASAN", "DAIF"):
                sj = (rec["family"], rec["grade_raw"] + f" [SJ {rec['no']}]")
        for r in SSM.get((corp, eid), []):
            if r["strength"] not in ("strong", "medium"):
                continue
            rec = SSR[r["no"]]
            fam = "HASAN" if rec["verdict"] == "HASAN" else "SAHIH"
            shown.append(f"SS{rec['no']}({r['strength']}{'/excerpt' if r.get('excerpt') else ''}; {fam.lower()})")
            if ss is None:
                ss = (fam, f"Silsila Sahiha {rec['no']}" + (" (verdict hasan)" if fam == "HASAN" else ""))
        return sj, ss, shown

    def ahmad_evidence(corp, eid, srcset):
        """Arna'ut's footnote grade(s) of the matched narration(s) in Musnad Ahmad (al-Risalah edition); same match rules as the Sunan books"""
        n3, shown = [], []
        for r in AM.get((corp, eid), []):
            if r["strength"] == "weak" and "A" not in srcset:
                continue
            rec = AH[r["no"]]
            fam = ARN_MAP.get(rec["main"]) if rec["main"] else None
            shown.append(f"A{r['no']}({r['strength']}; {rec['main'] or 'no grade'})")
            if fam:
                n3.append(("A", r["no"], fam, r["strength"]))
        return n3, shown

    def voice_of(k, rec, num):
        """(family, raw) of one matched record of an extra collection; family None = the record gives no usable voice.
        SU (Suhaib): his own definition 'الحديث الصحيح في هذا الكتاب يشمل الصحيح والحسن والصحيح لغيره والحسن لغيره' -> inclusion = lenient (INCLUDED_L); a hadith he marks
        '(ضعيف)' is a da'if voice.  MF (Mahir): inclusion in a selection of authentic hadith -> INCLUDED_L.  MQ with no grade sentence -> INCLUDED_L.
        AZ / MQ with a grade -> that grade."""
        f, g = rec["family"], rec["grade_raw"]
        if k == "SU":
            if "(ضعيف)" in rec["raw"]:
                return "DAIF", f"marked (ضعيف) by the author [SU {num}]"
            return INCL, f"included (his 'sahih' = sahih or hasan) [SU {num}]"
        if k == "MF":
            return INCL, f"included in the selection [MF {num}]"
        if f == "NO_LABEL":
            return INCL, f"included, no grade sentence [{k} {num}]"
        if f == "OTHER":
            return None, f"{g or 'other'} [{k} {num}]"
        return f, f"{g or f.lower()} [{k} {num}]"

    def voices_for(corp, eid):
        """Extra graders = collections of authenticated hadith in the user's Drive library, matched by text (strong/medium only).
        returns ({voice name: (family, raw)}, [match strings]); the voice of a collection = that of its best-ranked usable match"""
        ev, shown = {}, []
        for k in GR:
            got = None
            for r in GM[k].get((corp, eid), []):
                if r["strength"] not in ("strong", "medium"):
                    continue
                rec = GREC[k][r["no"]]
                num = rec.get("book_no", rec["no"])
                fam, raw = voice_of(k, rec, num)
                shown.append(f"{k}{num}({r['strength']}{'/excerpt' if r.get('excerpt') else ''}; {raw.split(' [')[0]})")
                if got is None and fam:
                    got = (fam, raw)
            if got:
                ev[VNAME[k]] = got
        return ev, shown

    SU_REC = {r["no"]: r for r in GR["SU"]}
    SU_MATCH = GM["SU"]

    def voice_src(corp, eid):
        """source codes printed for the matched hadith in Suhaib's book (his key) and in Albani's Sahih al-Jami' (bracket codes); strong/medium text matches only.
        Used (a) to fill the sources of an entry that has no source at all (neither its own nor from a matched entry of the other books), (b) as an audit of the Bukhari/Muslim membership."""
        out = set()
        for r in SU_MATCH.get((corp, eid), []):
            if r["strength"] in ("strong", "medium"):
                out |= su_codes(SU_REC[r["no"]]["src"])
        for r in SJM.get((corp, eid), []):
            if r["strength"] in ("strong", "medium"):
                out |= sj_codes(SJR[r["no"]]["sources"])
        return out

    def make_row(corp, eid, text, own_src, cross, extra):
        """common ladder.  own_src = attribution/takhrij of the entry itself; cross = other books' attributions of matched entries"""
        if own_src:
            u = (set(own_src) | set(cross)) - SIX | (set(own_src) & SIX)
        else:
            u = set(cross)
        d = DOC[corp][eid]
        others = [k for k in CORP if k != corp]
        stat = {o: ST[(corp, o)][eid] for o in others}
        row = {"base": corp, "id": eid, "text": text, "sources": sorted(u), "own_sources": sorted(own_src), "src_from_matches_only": (not own_src and bool(u)),
               "kind": "hadith" if (d["full"] and d["full"][0] in OPEN) or corp == "riyad" else "continuation"}
        for o in others:
            st, yid, mm, sc = stat[o][0], stat[o][1], stat[o][2], stat[o][3]
            row["status_" + o] = st
            row["s3_" + o] = tri(st)
            row["id_" + o] = yid or ""
            row["score_" + o] = sc if sc is not None else ""
        row.update(extra)
        return row, u, stat

    # =============================================================== RIYAD
    for rid in sorted(DOC["riyad"]):
        d = DOC["riyad"][rid]
        s = srcs[rid]
        up = set(s["nawawi"]) | set(s["fahl"])
        cross = set(s["mishkat"]) | set(s["maalim"])
        naw = set(s["nawawi"])
        if rid == 1013:
            up.discard("B")
            naw.discard("B")
        sahihayn_primary = bool(naw & {"B", "M"}) or (bool(set(s["fahl"]) & {"B", "M"}) and not bool(naw))
        vsrc = voice_src("riyad", rid)
        row, u, stat = make_row("riyad", rid, d["text"], up, (cross | vsrc) if (not up and not cross) else cross, {
            "chapter_no": d["chapter"], "chapter": chap.get(d["chapter"], {}).get("title", ""),
            "risalah_no": cw.get(rid, {}).get("risalah_number_as_printed", ""), "fahl_isnad_note": rid in own_verdicts,
            "nawawi_attrib": d["attrib"]})
        a = alb.get(rid)
        a_file_fam = fam_label(a["label"]) if a else None
        mst, mtid = stat["mishkat"][0], stat["mishkat"][1]
        mfam, mlabel = (None, None)
        if mtid and mst == "IN_CONFIRMED":
            mfam, mlabel = label_of("mishkat", mtid)
        sj, ss, shown_alb = albani_coll_evidence("riyad", rid, u)
        alts = [("A2", a_file_fam if a else None), ("A3", mfam), ("A4", sj[0] if sj else None), ("A5", ss[0] if ss else None)]
        if a and a_file_fam != "NO_LABEL":
            a_fam, a_rung, a_raw = a_file_fam, "A2_Albani_Riyad_file", a["label"]
        elif mfam and mfam not in ("NOT_STUDIED", "NO_LABEL"):
            a_fam, a_rung, a_raw = mfam, "A3_Albani_Mishkat_label", mlabel
        elif sj:
            a_fam, a_rung, a_raw = sj[0], "A4_Albani_Sahih_al-Jami_label", sj[1]
        elif ss:
            a_fam, a_rung, a_raw = ss[0], "A5_Albani_Silsila_Sahiha", ss[1]
        elif sahihayn_primary:
            a_fam, a_rung, a_raw = "SAHIHAYN_INFERRED", "A1_Sahihayn_inferred", ""
        else:
            a_fam, a_rung, a_raw = "UNGRADED", "A0_no_evidence", ""
        n2, tirm, shown = sunan_evidence("riyad", rid, u)
        n2t, showt = tirm2_evidence("riyad", rid, u)
        n2 = n2 + n2t
        n3, shown3 = ahmad_evidence("riyad", rid, u)
        ev, vshown = voices_for("riyad", rid)
        shown = shown + showt + shown3 + shown_alb
        row.update(_arn(sahihayn_primary, n2, n3))
        row.update({"albani_family": a_fam, "albani_rung": a_rung, "albani_raw": a_raw or "", "sahihayn_primary": sahihayn_primary,
                    "sunan_matches": shown, "albani_alts": [(k, v) for k, v in alts if v and v not in ("NO_LABEL", "NOT_STUDIED")], "tirmidhi_own": tirm, "extra_voices": ev, "voice_matches": vshown})
        rows["riyad"].append(row)

    # =============================================================== MISHKAT
    for eid in sorted(DOC["mishkat"]):
        e = mis[eid]
        own = MIS_OWN[eid]
        cross = set()
        stR = ST[("mishkat", "riyad")][eid]
        if stR[0] == "IN_CONFIRMED" and stR[1] in srcs:
            cross |= (set(srcs[stR[1]]["nawawi"]) | set(srcs[stR[1]]["fahl"]))
        stA = ST[("mishkat", "maalim")][eid]
        if stA[0] == "IN_CONFIRMED" and stA[1] in mal:
            cross |= maalim_sources(mal[stA[1]].get("refs"), mal[stA[1]].get("flags"))
        vsrc = voice_src("mishkat", eid)
        row, u, stat = make_row("mishkat", eid, DOC["mishkat"][eid]["text"], own, (cross | vsrc) if (not own and not cross) else cross, {
            "book": e["book"] or "", "bab": e["bab"] or "", "fasl": e["fasl"] or "", "mishkat_label": e["label"] or "", "mishkat_family": e["family"],
            "src_inherited": eid in MIS_FLAGS["inherited"], "b_taliq": eid in MIS_FLAGS["taliq"]})
        # a Bukhari ta'liq quotation ("وعن البخاري تعليقا") is in Sahih al-Bukhari but is not a Sahihayn musnad narration
        sahihayn_primary = bool(set(own or cross) & {"B", "M"}) and eid not in MIS_FLAGS["taliq"]
        ofam = fam_label(e["label"]) if e["label"] else "NO_LABEL"
        ofam = e["family"] if e["family"] in ("NOT_STUDIED", "NO_LABEL") else ofam
        riy_fam = None
        if stR[0] == "IN_CONFIRMED" and stR[1] in alb:
            ff = fam_label(alb[stR[1]]["label"])
            if ff != "NO_LABEL":
                riy_fam = (ff, alb[stR[1]]["label"])
        sj, ss, shown_alb = albani_coll_evidence("mishkat", eid, u)
        alts = [("A3", ofam if ofam not in ("NOT_STUDIED", "NO_LABEL") else None), ("A2", riy_fam[0] if riy_fam else None), ("A4", sj[0] if sj else None), ("A5", ss[0] if ss else None)]
        if ofam not in ("NOT_STUDIED", "NO_LABEL"):
            a_fam, a_rung, a_raw = ofam, "A3_Albani_Mishkat_own_label", e["label"] or ""
        elif riy_fam:
            a_fam, a_rung, a_raw = riy_fam[0], "A2_Albani_Riyad_file_via_match", riy_fam[1]
        elif sj:
            a_fam, a_rung, a_raw = sj[0], "A4_Albani_Sahih_al-Jami_label", sj[1]
        elif ss:
            a_fam, a_rung, a_raw = ss[0], "A5_Albani_Silsila_Sahiha", ss[1]
        elif sahihayn_primary:
            a_fam, a_rung, a_raw = "SAHIHAYN_INFERRED", "A1_Sahihayn_inferred", ""
        else:
            a_fam, a_rung, a_raw = "UNGRADED", "A0_no_evidence", ""
        n2, tirm, shown = sunan_evidence("mishkat", eid, u)
        n2t, showt = tirm2_evidence("mishkat", eid, u)
        n2 = n2 + n2t
        n3, shown3 = ahmad_evidence("mishkat", eid, u)
        ev, vshown = voices_for("mishkat", eid)
        shown = shown + showt + shown3 + shown_alb
        row.update(_arn(sahihayn_primary, n2, n3))
        row.update({"albani_family": a_fam, "albani_rung": a_rung, "albani_raw": a_raw, "sahihayn_primary": sahihayn_primary,
                    "sunan_matches": shown, "albani_alts": [(k, v) for k, v in alts if v and v not in ("NO_LABEL", "NOT_STUDIED")], "tirmidhi_own": tirm, "extra_voices": ev, "voice_matches": vshown})
        rows["mishkat"].append(row)

    # =============================================================== MA'ALIM
    for eid in sorted(DOC["maalim"]):
        e = mal[eid]
        own = maalim_sources(e.get("refs"), e.get("flags"))
        cross = set()
        stR = ST[("maalim", "riyad")][eid]
        if stR[0] == "IN_CONFIRMED" and stR[1] in srcs:
            cross |= (set(srcs[stR[1]]["nawawi"]) | set(srcs[stR[1]]["fahl"]))
        stM = ST[("maalim", "mishkat")][eid]
        if stM[0] == "IN_CONFIRMED" and stM[1] in mis:
            cross |= MIS_OWN[stM[1]]
        vsrc = voice_src("maalim", eid)
        row, u, stat = make_row("maalim", eid, DOC["maalim"][eid]["text"], own, (cross | vsrc) if (not own and not cross) else cross, {
            "bookno": e.get("bookno") or "", "chapter": e.get("chapter") or "", "flags": e.get("flags") or "", "refs": " ، ".join(e.get("refs") or []),
            "own_grade_lines": " | ".join(e.get("grades") or [])})
        sahihayn_primary = bool(set(own or cross) & {"B", "M"})
        riy_fam = None
        if stR[0] == "IN_CONFIRMED" and stR[1] in alb:
            ff = fam_label(alb[stR[1]]["label"])
            if ff != "NO_LABEL":
                riy_fam = (ff, alb[stR[1]]["label"])
        mfam = None
        if stM[0] == "IN_CONFIRMED" and stM[1] in mis:
            mf, ml = label_of("mishkat", stM[1])
            if mf not in (None, "NOT_STUDIED", "NO_LABEL"):
                mfam = (mf, ml)
        sj, ss, shown_alb = albani_coll_evidence("maalim", eid, u)
        alts = [("A2", riy_fam[0] if riy_fam else None), ("A3", mfam[0] if mfam else None), ("A4", sj[0] if sj else None), ("A5", ss[0] if ss else None)]
        if riy_fam:
            a_fam, a_rung, a_raw = riy_fam[0], "A2_Albani_Riyad_file_via_match", riy_fam[1]
        elif mfam:
            a_fam, a_rung, a_raw = mfam[0], "A3_Albani_Mishkat_label_via_match", mfam[1]
        elif sj:
            a_fam, a_rung, a_raw = sj[0], "A4_Albani_Sahih_al-Jami_label", sj[1]
        elif ss:
            a_fam, a_rung, a_raw = ss[0], "A5_Albani_Silsila_Sahiha", ss[1]
        elif sahihayn_primary:
            a_fam, a_rung, a_raw = "SAHIHAYN_INFERRED", "A1_Sahihayn_inferred", ""
        else:
            a_fam, a_rung, a_raw = "UNGRADED", "A0_no_evidence", ""
        n2, tirm, shown = sunan_evidence("maalim", eid, u)
        n2t, showt = tirm2_evidence("maalim", eid, u)
        n2 = n2 + n2t
        n3, shown3 = ahmad_evidence("maalim", eid, u)
        ev, vshown = voices_for("maalim", eid)
        shown = shown + showt + shown3 + shown_alb
        row.update(_arn(sahihayn_primary, n2, n3))
        # Ma'alim's own printed grade is kept as a separate voice (not part of the Albani/Arna'ut benchmark)
        own_fams = [fam_label(g) for g in (e.get("grades") or [])]
        if own_fams:
            ev["Maalim_own"] = (best(own_fams), " | ".join(e.get("grades") or []))
        row.update({"albani_family": a_fam, "albani_rung": a_rung, "albani_raw": a_raw, "sahihayn_primary": sahihayn_primary,
                    "sunan_matches": shown, "albani_alts": [(k, v) for k, v in alts if v and v not in ("NO_LABEL", "NOT_STUDIED")], "tirmidhi_own": tirm, "extra_voices": ev, "voice_matches": vshown})
        rows["maalim"].append(row)

    # ---------------- audit of the Bukhari/Muslim membership against the source codes printed by Suhaib / Albani (Sahih al-Jami')
    for k in CORP:
        for r in rows[k]:
            vs = voice_src(k, r["id"])
            r["voice_sources"] = sorted(vs)
            own_bm = bool(set(r["sources"]) & {"B", "M"})
            v_bm = bool(vs & {"B", "M"})
            r["bm_audit"] = ("" if not vs else "voice_adds_BM" if (v_bm and not own_bm) else "voice_lacks_BM" if (own_bm and not v_bm) else "consistent")

    # ---------------- classes, combined, pair types
    for k in CORP:
        for r in rows[k]:
            comb = best([r["albani_family"], r["arnaut_family"]])
            r["combined_family"] = comb
            r["albani_class"] = cls_of(r["albani_family"])
            r["arnaut_class"] = cls_of(r["arnaut_family"])
            r["class"] = cls_of(comb)
            r["strict_sahih"] = comb in STRICT_SAHIH
            r["lenient"] = "L" if r["class"] in ("S", "H") else ("D" if r["class"] in ("D", "O") else "U")
            r["pair"] = r["albani_class"] + "/" + r["arnaut_class"]
            wide = best([comb] + [v[0] for v in r["extra_voices"].values()])
            r["wide_family"] = wide
            r["wide_class"] = cls_of(wide)
    pickle.dump(rows, open(D + "masters_v4.pkl", "wb"))
    for k in CORP:
        cc = collections.Counter(r["class"] for r in rows[k])
        print(k, len(rows[k]), "classes", dict(cc), "kinds", dict(collections.Counter(r["kind"] for r in rows[k])))
        print("   albani rungs", dict(collections.Counter(r["albani_rung"].split("_")[0] for r in rows[k])), " arnaut rungs", dict(collections.Counter(r["arnaut_rung"].split("_")[0] for r in rows[k])))


def _arn(sahihayn_primary, n2, n3=()):
    """Arna'ut ladder: N2 = footnote grade(s) of matched narration(s) in the Sunan editions; N3 = footnote grade(s) of matched narration(s) in
    Musnad Ahmad (al-Risalah); N1 = Sahihayn-inferred.  Family = the most favourable of the three; on a tie the order N2 > N3 > N1 names the rung."""
    n2_best = best([x[2] for x in n2]) if n2 else None
    n3_best = best([x[2] for x in n3]) if n3 else None
    n1 = "SAHIHAYN_INFERRED" if sahihayn_primary else None
    cands = [x for x in (n2_best, n3_best, n1) if x]
    fam = best(cands) if cands else "UNGRADED"
    if n2_best and fam == n2_best:
        rung = "N2_Sunan_footnote"
    elif n3_best and fam == n3_best:
        rung = "N3_Ahmad_footnote"
    elif n1 and fam == n1:
        rung = "N1_Sahihayn_inferred"
    else:
        rung = "N0_no_data"
    fn_best = best([x for x in (n2_best, n3_best) if x]) if (n2_best or n3_best) else None
    internal = bool(fn_best and n1 and RANK.get(fn_best, 0) < RANK.get(n1, 0))
    allf = list(n2) + list(n3)
    return {"arnaut_family": fam, "arnaut_rung": rung, "arnaut_n2": n2, "arnaut_n3": list(n3), "arnaut_n2_best": n2_best or "", "arnaut_n3_best": n3_best or "",
            "arnaut_internal_conflict": internal,
            "arnaut_raw": "; ".join(f"{b}{no}:{fm}" for b, no, fm, s in allf)}


if __name__ == "__main__":
    main()
