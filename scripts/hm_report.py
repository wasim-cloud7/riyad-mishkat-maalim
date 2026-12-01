#!/usr/bin/env python3
"""Write report.md and workbook.xlsx for one engine run (see hm_engine.run).  Run through hm_run_phase.py   (v3)"""
import collections
import re
import sys

sys.path.insert(0, "/home/claude/scripts")
import xlsxwriter  # noqa: E402

from hm_engine import (ALLCODES, BANDS, CAT16, CAT16_DEF, CLASS_NAME, CLASSES, CMPREL, GROUP_NAME, GROUPS, GRP6, NUMREL, PART, PART_DEF, REL, SHORT, STATE4, STATE4_NAME, cat16,  # noqa: E402
                       clean, ident, part_of, where)

GORDER = ["ALL", "S", "H", "L", "D", "O", "DO", "U", "DOU"]
GSHOW = ["ALL", "S", "H", "L", "DO", "U", "DOU"]
BANDX = {"100": "100% (shorter text entirely inside)", "90": "90-99%", "80": "80-89%", "70": "70-79%", "lt70": "under 70%"}


def pc(a, b):
    return f"{100.0 * a / b:.1f}%" if b else "-"


def cp(v, n):
    return f"{v} ({100.0 * v / n:.0f}%)" if n else f"{v}"


def md(header, rows):
    s = "| " + " | ".join(str(h) for h in header) + " |\n|" + "|".join("---" for _ in header) + "|\n"
    for r in rows:
        s += "| " + " | ".join(str(x) for x in r) + " |\n"
    return s + "\n"


def write_report(NUM, REG_NAME, path):
    base, (Y, Z) = NUM["base"], NUM["targets"]
    B, y, z = SHORT[base], SHORT[Y], SHORT[Z]
    N = NUM["n"]
    c = NUM["classes"]
    prof = NUM["profile"]
    reg = NUM["regions"]
    L = []
    A = L.append
    A(f"# {B} as base: mapping against {y} and {z}  (v3, all standing rules)\n")
    A(f"Generated {NUM['generated']} - scope: {'all numbered entries' if NUM['scope'] == 'all' else 'hadith entries only (continuation lines removed)'} - {N} entries. "
      f"Benchmark = Albani and/or Arna'ut (the most favourable of the two decides). L = sahih family + hasan family (lenient); D' = da'if + other verdicts; U = ungraded; **L + D' + U = whole book**.\n")
    A("**What is in this report (your messages of 30 Nov 2026):** (1) every table has a column ALL (the whole book) next to sahih (S), hasan (H), lenient (L), da'if + other (D'), ungraded (U) and DOU "
      "(everything that is not L), and every group has its own list files; (2) the **broadened IN**: a hadith whose wording is found in the other book under *another Companion* is counted separately "
      "('other Companion') and added to the same-Companion IN as BROAD IN, and the two numbers always stand side by side (section 3); (3) how good the INs are: word-match bands "
      "(100% / 90-99% / 80-89% / 70-79% / under 70%), same or other Companion, and whether the Bukhari/Muslim source numbers agree (section 4); (4) every AND count has its OR counterpart "
      "(section 3b).\n")
    # ------------------------------------------------------------- 1 grades
    A("## 1. Grades (per scholar and combined; every row adds up to the total)\n")
    rows = []
    for k, nm in (("albani", "Albani"), ("arnaut", "Arna'ut"), ("combined", "Combined (either)")):
        d = c[k]
        rows.append([nm] + [d[x] for x in CLASSES] + [d["S"] + d["H"], d["D"] + d["O"], sum(d.values())])
    A(md(["voice", "S sahih fam.", "H hasan fam.", "O other", "D da'if", "U ungraded", "L = S+H", "D' = D+O", "total"], rows))
    A(f"Strict sahih (excluding li-ghayrihi) in the combined view: {NUM['strict_sahih_combined']}. Evidence rungs - Albani: {NUM['rungs']['albani_rung']}; Arna'ut: {NUM['rungs']['arnaut_rung']}. "
      f"(A2 Albani's Riyad file, A3 Albani's Mishkat label, A1 Sahihayn-inferred, N2 Arna'ut footnote in the Sunan editions, N1 Sahihayn-inferred, A0/N0 no evidence.)\n")
    A("Families per scholar:\n")
    fam = NUM["families"]
    allf = sorted({f for d in fam.values() for f in d}, key=lambda f: -sum(d.get(f, 0) for d in fam.values()))
    A(md(["family", "Albani", "Arna'ut", "Combined"], [[f, fam["albani_family"].get(f, 0), fam["arnaut_family"].get(f, 0), fam["combined_family"].get(f, 0)] for f in allf] +
         [["total", sum(fam["albani_family"].values()), sum(fam["arnaut_family"].values()), sum(fam["combined_family"].values())]]))
    A("The two scholars, AND and OR (by both = the same class from Albani AND Arna'ut; by either = at least one of them):\n")
    so = NUM["scholar_and_or"]
    A(md(["class", "Albani", "Arna'ut", "both (AND)", "either (OR)", "only Albani", "only Arna'ut"], [[k, v["Albani"], v["Arna'ut"], v["both (AND)"], v["either (OR)"], v["only Albani"], v["only Arna'ut"]] for k, v in so.items()]))
    # ------------------------------------------------------------- 2 pair types
    A("## 2. Albani vs Arna'ut on the same hadith (pair types)\n")
    pm = NUM["pair_matrix_class(Albani rows x Arna'ut cols)"]
    A(md(["Albani \\ Arna'ut"] + CLASSES + ["total"], [[a] + [pm[a][n] for n in CLASSES] + [sum(pm[a].values())] for a in CLASSES]))
    A(f"Graded by both: {NUM['both_graded']}; only Albani: {NUM['only_albani_graded']}; only Arna'ut: {NUM['only_arnaut_graded']}; neither: {NUM['neither_graded']} (sum {N}).\n")
    A(md(["disagreement type", "count"], [[k, v] for k, v in NUM["named_disagreements"].items()]))
    A(f"Arna'ut's own Sunan-isnad grade lower than the Sahihayn inference: {NUM['arnaut_internal_conflict(Sunan isnad weaker than Sahihayn inference)']} hadith. "
      "Each hadith's pair is printed in every list file and in the Master/Disagreements sheets of the workbook.\n")
    # ------------------------------------------------------------- 3 presence
    A(f"## 3. Presence in {y} and {z} by grade group\n")
    A(f"Every hadith of {B} gets one of four states against each target: **IN** = the same hadith is there (same Companion; confirmed or probable); **other Companion** = the wording matches but "
      f"the Companion differs (a text-family match; not counted as IN in the strict view); **weaker** = only a weaker resemblance (unresolved); **left out** = nothing comparable. "
      f"**BROAD IN = IN + other Companion.**\n")
    A("### 3a. The four states against each target (each block adds up to the group size)\n")
    st = NUM["states4"]
    for T in (Y, Z):
        rows = [[STATE4_NAME[s]] + [st[g][T][s] for g in GORDER] for s in STATE4]
        rows.insert(0, ["group size"] + [prof[g]["n"] for g in GORDER])
        rows.append([f"BROAD IN in {SHORT[T]} (IN + other Companion)"] + [st[g][T]["IN"] + st[g][T]["FAM"] for g in GORDER])
        A(f"**Against {SHORT[T]}**\n")
        A(md(["state"] + [f"{g}" for g in GORDER], rows))
    A("### 3b. Every AND with its OR (strict = same-Companion IN; broad = with other-Companion text matches)\n")
    keys = NUM["and_or_pair_keys"]
    rows = []
    for i, (lab, a, o) in enumerate(keys):
        rows.append([lab, "AND (both)"] + [reg[g][a] for g in GORDER])
        rows.append(["", "OR (either / at least one)"] + [reg[g][o] for g in GORDER])
    A(md(["pair", "kind"] + [f"{g} ({prof[g]['n']})" for g in GORDER], rows))
    A("In the 'not confirmed' pairs the AND line is 'in neither' and the OR line is 'missing from at least one of the two' (= group size - in both).\n")
    A("### 3c. All regions (strict and broad), one by one\n")
    rn_order = ["in_Y", "out_Y", "unres_Y", "fam_Y", "bin_Y", "in_Z", "out_Z", "unres_Z", "fam_Z", "bin_Z", "in_both", "in_either", "bin_both", "bin_either",
                "in_Y_only", "in_Z_only", "bin_Y_only", "bin_Z_only", "out_both", "out_either", "neither_confirmed", "notin_either", "bneither", "bnotin_either",
                "unres_both", "unres_either", "bunres_both", "bunres_either", "fam_both", "fam_either"]
    A(md(["region"] + [f"{g} ({prof[g]['n']})" for g in GORDER], [[REG_NAME[r]] + [reg[g][r] for g in GORDER] for r in rn_order]))
    A("The identities |Y or Z| = |Y| + |Z| - |both|, in_both + Y_only + Z_only + neither = group size, in + other Companion + weaker + left out = group size (and their broad versions) hold for every group (see Checks).\n")
    oe = NUM["or_examples"]
    rows = [[k, v] for k, v in oe.items()]
    rows += [[f"L in {y} + L in {z} (OR), broadened", reg["L"]["bin_either"]], [f"L in {y} AND in {z}, broadened", reg["L"]["bin_both"]],
             [f"DOU in {y} + DOU in {z} (OR), broadened", reg["DOU"]["bin_either"]], [f"DOU in {y} AND in {z}, broadened", reg["DOU"]["bin_both"]],
             ["L in neither, even broadly (AND)", reg["L"]["bneither"]], ["L missing from at least one, even broadly (OR)", reg["L"]["bnotin_either"]],
             ["whole book in either (OR), same Companion / broadened", f"{reg['ALL']['in_either']} / {reg['ALL']['bin_either']}"],
             ["whole book in both (AND), same Companion / broadened", f"{reg['ALL']['in_both']} / {reg['ALL']['bin_both']}"]]
    A(md(["the combined counts you described", "count"], rows))
    A("3x3 grid (strict IN / OUT / UNRES), rows = " + y + ", columns = " + z + ", for the whole book and for the lenient group L:\n")
    for g in ("ALL", "L"):
        g3 = NUM["grid3x3"][g]
        A(f"{g}: {GROUP_NAME[g]}\n")
        A(md([y + " \\ " + z, "IN", "OUT", "UNRES"], [[a] + [g3[f"{Y}:{a} x {Z}:{b}"] for b in ("IN", "OUT", "UNRES")] for a in ("IN", "OUT", "UNRES")]))
    A("4x4 grid (IN same Companion / other Companion / weaker / left out) for the whole book and for L:\n")
    for g in ("ALL", "L"):
        g4 = NUM["grid4x4"][g]
        A(f"{g}: {GROUP_NAME[g]}\n")
        A(md([y + " \\ " + z, "IN", "other Companion", "weaker", "left out"], [[STATE4_NAME[a]] + [g4[f"{Y}:{a} x {Z}:{b}"] for b in STATE4] for a in STATE4]))
    # ------------------------------------------------------------- 4 quality of the matches
    A("## 4. How good are the matches: wording, Companion, source numbers\n")
    A("'Words matching' = the share of ALL words of the two narrations (first 260 words each) that line up in order: 100% = identical wording. 'Shorter text found' = the share of the shorter "
      "narration found in order inside the longer one (100% = a pure excerpt; this catches abridged or extended narrations). 'Relation': identical (100% both ways); excerpt (shorter 95%+ inside the longer, "
      "not identical); close (70%+ of all words line up); looser (matched mainly on rare words or on part of the text). The status itself was decided on rare-word-weighted overlap, so a few "
      "IN pairs show a modest percentage. Source numbers = the Bukhari/Muslim (and other) hadith numbers printed by Riyad (al-Fahl's takhrij) and by Ma'alim; Mishkat prints none, so the numbering "
      "comparison exists only for the pair Riyad / Ma'alim.\n")
    inq = NUM["inq"]
    for T in (Y, Z):
        numok = {base, T} == {"riyad", "maalim"}
        for state, title in (("IN", f"IN in {SHORT[T]} (same Companion)"), ("FAM", f"Text matches in {SHORT[T]} but with another Companion"), ("UNRES", f"Weaker resemblance only in {SHORT[T]} (for comparison)")):
            tabs = {g: inq[T][g][state] for g in GSHOW}
            if state == "UNRES":
                rows = [["pairs"] + [tabs[g]["n"] for g in GSHOW]]
                rows += [[f"words matching {dict(BANDS)[k]}"] + [cp(tabs[g]["bands_both"][k], tabs[g]["n"]) for g in GSHOW] for k, _ in BANDS]
                A(f"### {title}\n")
                A(md(["measure"] + GSHOW, rows))
                continue
            rows = [["pairs"] + [tabs[g]["n"] for g in GSHOW]]
            if state == "IN":
                rows += [["  of which confirmed"] + [tabs[g]["status"].get("IN_CONFIRMED", 0) for g in GSHOW], ["  of which probable"] + [tabs[g]["status"].get("IN_PROBABLE", 0) for g in GSHOW]]
            rows += [[f"words matching {dict(BANDS)[k]}"] + [cp(tabs[g]["bands_both"][k], tabs[g]["n"]) for g in GSHOW] for k, _ in BANDS]
            rows += [[f"shorter text found {BANDX[k]}"] + [cp(tabs[g]["bands_exc"][k], tabs[g]["n"]) for g in GSHOW] for k, _ in BANDS]
            rows += [[f"relation: {dict(REL)[k]}"] + [cp(tabs[g]["relation"][k], tabs[g]["n"]) for g in GSHOW] for k, _ in REL]
            rows += [[f"Companion: {dict(CMPREL)[k]}"] + [cp(tabs[g]["cmp"][k], tabs[g]["n"]) for g in GSHOW] for k, _ in CMPREL if (state == "IN" and k in ("same", "unknown")) or (state == "FAM" and k in ("different", "via_kin"))]
            if numok:
                rows += [[f"{dict(NUMREL)[k]}"] + [cp(tabs[g]["num"][k], tabs[g]["n"]) for g in GSHOW] for k in ("agree", "differ", "none")]
            rows += [["average words matching"] + [f"{100 * tabs[g]['mean_both']:.0f}%" if tabs[g]["mean_both"] is not None else "-" for g in GSHOW]]
            A(f"### {title}\n")
            A(md(["measure"] + GSHOW, rows))
        if numok:
            A(f"**Source numbering against wording, same-Companion IN ({B} / {SHORT[T]})**: rows = numbers agree / differ / not comparable; columns = words-matching band.\n")
            for g in ("ALL", "L"):
                t = inq[T][g]["IN"]
                A(f"{g}: {GROUP_NAME[g]}\n")
                A(md(["source numbers"] + [dict(BANDS)[k] for k, _ in BANDS] + ["total"],
                     [[dict(NUMREL)[nk]] + [t["num_x_band_both"][nk][k] for k, _ in BANDS] + [t["num"][nk]] for nk in ("agree", "differ", "none")]))
            A("'Source numbers differ' with matching text usually means the two books cite different narrations (or editions' numbering) of the same hadith; every such pair is in `in_quality_" + T + ".csv` with both numbers.\n")
        else:
            A(f"Source numbering does not apply to {B} / {SHORT[T]} (Mishkat prints no source numbers).\n")
    A(f"`in_quality_{Y}.csv` and `in_quality_{Z}.csv` list every matched pair of this phase with the two texts side by side, the percentages, the Companion relation and the numbers.\n")
    # ------------------------------------------------------------- 5 categories
    A("## 5. The 16 source categories and the completion check\n")
    A("Definitions (reading to be confirmed): " + "; ".join(f"**{k}** = {v}" for k, v in CAT16_DEF.items()) + ".\n")
    sets = GSHOW
    A(md(["category"] + [f"{g} ({prof[g]['n']})" for g in sets], [[k] + [prof[g]["cat16"][k] for g in sets] for k in CAT16]))
    A("Disjoint completion cells (always add up to the set size):\n")
    A(md(["cell"] + sets, [[f"{p} {PART_DEF[p]}" for p in PART][i:i + 1] + [prof[g]["part"][p] for g in sets] for i, p in enumerate(PART)] + [["sum"] + [prof[g]["part_sum"] for g in sets]]))
    A("The six standing counts (Bukhari/Muslim, six books, Ahmad, Muwatta), with their AND/OR pairs (in Bukhari AND Muslim / in Bukhari or Muslim):\n")
    keys = list(prof["ALL"]["standing"].keys())
    A(md(["count"] + sets, [[k] + [prof[g]["standing"][k] for g in sets] for k in keys]))
    A("The same 16 categories and completion cells for every region (in Y, in both, other Companion, broad, ...) are in the workbook sheet Cat16_by_set.\n")
    # ------------------------------------------------------------- 6 remaining
    A(f"## 6. Remaining entries of {y} and {z} after removing the ones found in {B}\n")
    rows = []
    for T in (Y, Z):
        i = NUM["remaining"][T]
        rows.append([SHORT[T], i["total"], i["hadith_entries"], i["removed_incl_probable"], i["removed_broad"], i["remaining_incl_probable"], i["remaining_broad"], i["remaining_strict"],
                     i["remaining_hadith_entries_incl"]])
    A(md(["book", "entries", "hadith entries", "removed (same Companion)", "removed (broad, + other Companion)", "remaining (same Companion)", "remaining (broad)", "remaining (strict: confirmed only)",
          "remaining hadith entries (same Companion)"], rows))
    for T in (Y, Z):
        i = NUM["remaining"][T]
        A(f"Remaining in {SHORT[T]} by grade group (same-Companion removal): " + ", ".join(f"{g} {i['remaining_by_group'][g]}" for g in GORDER) + ".\n")
        A(f"Remaining in {SHORT[T]} by grade group (broad removal): " + ", ".join(f"{g} {i['remaining_broad_by_group'][g]}" for g in GORDER) + ".\n")
    # ------------------------------------------------------------- 7 checks
    A("## 7. Integrity checks\n")
    A(f"{len(NUM['checks'])} reconciliation checks run; failed: {NUM['checks_failed'] or 'none'}.\n")
    open(path, "w", encoding="utf-8").write("\n".join(L))


def write_workbook(NUM, GR, regions, rem, prof_all, prof_reg, disagree, R, REG_NAME, REG, ynames, path):
    Y, Z = ynames
    wb = xlsxwriter.Workbook(path, {"constant_memory": False})
    H = wb.add_format({"bold": True, "bg_color": "#DDE7F3", "border": 1, "text_wrap": True, "valign": "top"})
    T = wb.add_format({"bold": True, "font_size": 12})
    W = wb.add_format({"text_wrap": True, "valign": "top"})

    def table(ws, r0, title, header, rows):
        ws.write(r0, 0, title, T)
        for j, h in enumerate(header):
            ws.write(r0 + 1, j, h, H)
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                ws.write(r0 + 2 + i, j, v)
        return r0 + len(rows) + 4

    ws = wb.add_worksheet("README")
    ws.set_column(0, 0, 150, W)
    lines = [f"Base: {SHORT[NUM['base']]} ({NUM['n']} entries; scope {NUM['scope']}); targets {SHORT[Y]} and {SHORT[Z]}; generated {NUM['generated']}. Version v3.",
             "Benchmark: Albani and/or Arna'ut; the most favourable verdict decides. Classes: S sahih family (sahih, sahih li-ghayrihi, Sahihayn, inferred from Sahihayn), H hasan family (hasan, hasan li-ghayrihi, jayyid, hasan-sahih), "
             "O other (shadh, mursal, layyin, conditional), D da'if/mawdu, U ungraded/awaiting action.",
             "L = S + H (lenient). D' = D + O. DOU = D + O + U (everything not L). L + D' + U = the whole set. ALL = the whole book.",
             "Rungs: A2 = Albani's own label in his Riyad file; A3 = Albani's label on the matching Mishkat entry (or the entry's own label in Mishkat); A1 = Sahihayn-inferred. "
             "N2 = Arna'ut's footnote grade on the matching narration in the Abu Dawud / Ibn Majah / Nasa'i editions (Risalah); N1 = Sahihayn-inferred. Tirmidhi's own verdicts are kept separate (not Arna'ut).",
             "States against a target: IN = same hadith, same Companion (IN_CONFIRMED or IN_PROBABLE); FAM = 'other Companion': the wording matches but the Companion differs (DIFF_COMPANION); "
             "UNRES = weaker resemblance (UNCERTAIN); OUT = NOT_IN. Strict view: UNRES = FAM + weaker. BROAD IN = IN + FAM.",
             "Match quality: words matching % = 2*matched/(words of both narrations); shorter text found % = matched/words of the shorter narration; source numbers compare the Bukhari/Muslim (and other) numbers printed by Riyad and Ma'alim.",
             "16 categories: " + "; ".join(f"{k} = {v}" for k, v in CAT16_DEF.items()),
             "Completion cells P1..P11 are disjoint and always sum to the set size: " + "; ".join(f"{k} = {v}" for k, v in PART_DEF.items()),
             "Sheets: Grades, Scholars_AND_OR, PairTypes, States4, AND_OR, Regions, Grid3x3, Grid4x4, IN_quality, Cat16, Cat16_by_set, Patterns, Members, Remaining, Checks, Disagreements, Master."]
    for i, l in enumerate(lines):
        ws.write(i, 0, l, W)

    ws = wb.add_worksheet("Grades")
    ws.set_column(0, 0, 34)
    r = 0
    c = NUM["classes"]
    r = table(ws, r, "Classes per voice", ["voice"] + CLASSES + ["L=S+H", "D'=D+O", "total"],
              [[nm] + [c[k][x] for x in CLASSES] + [c[k]["S"] + c[k]["H"], c[k]["D"] + c[k]["O"], sum(c[k].values())] for k, nm in (("albani", "Albani"), ("arnaut", "Arna'ut"), ("combined", "Combined"))])
    fam = NUM["families"]
    allf = sorted({f for d in fam.values() for f in d}, key=lambda f: -sum(d.get(f, 0) for d in fam.values()))
    r = table(ws, r, "Families per voice", ["family", "Albani", "Arna'ut", "Combined"], [[f, fam["albani_family"].get(f, 0), fam["arnaut_family"].get(f, 0), fam["combined_family"].get(f, 0)] for f in allf])
    r = table(ws, r, "Evidence rungs", ["rung", "count"], [[f"Albani {k}", v] for k, v in NUM["rungs"]["albani_rung"].items()] + [[f"Arna'ut {k}", v] for k, v in NUM["rungs"]["arnaut_rung"].items()])

    ws = wb.add_worksheet("Scholars_AND_OR")
    ws.set_column(0, 0, 34)
    table(ws, 0, "Albani and Arna'ut: by both (AND) and by either (OR), per class", ["class", "Albani", "Arna'ut", "both (AND)", "either (OR)", "only Albani", "only Arna'ut"],
          [[k, v["Albani"], v["Arna'ut"], v["both (AND)"], v["either (OR)"], v["only Albani"], v["only Arna'ut"]] for k, v in NUM["scholar_and_or"].items()])

    ws = wb.add_worksheet("PairTypes")
    ws.set_column(0, 0, 60)
    pm = NUM["pair_matrix_class(Albani rows x Arna'ut cols)"]
    r = table(ws, 0, "Class matrix (rows Albani, columns Arna'ut)", ["Albani \\ Arna'ut"] + CLASSES + ["total"], [[a] + [pm[a][n] for n in CLASSES] + [sum(pm[a].values())] for a in CLASSES])
    r = table(ws, r, "Named disagreement types", ["type", "count"], [[k, v] for k, v in NUM["named_disagreements"].items()])
    r = table(ws, r, "Family matrix (Albani || Arna'ut)", ["pair", "count"], [[k, v] for k, v in NUM["pair_matrix_family"].items()])

    ws = wb.add_worksheet("States4")
    ws.set_column(0, 0, 58)
    r = 0
    for T_ in ynames:
        r = table(ws, r, f"Four states against {SHORT[T_]} by grade group", ["state"] + [f"{g}: {GROUP_NAME[g]}" for g in GORDER],
                  [["group size"] + [NUM["profile"][g]["n"] for g in GORDER]] + [[STATE4_NAME[s]] + [NUM["states4"][g][T_][s] for g in GORDER] for s in STATE4] +
                  [["BROAD IN (IN + other Companion)"] + [NUM["states4"][g][T_]["IN"] + NUM["states4"][g][T_]["FAM"] for g in GORDER]])

    ws = wb.add_worksheet("AND_OR")
    ws.set_column(0, 1, 62)
    rows = []
    for lab, a, o in NUM["and_or_pair_keys"]:
        rows.append([lab, "AND (both)"] + [NUM["regions"][g][a] for g in GORDER])
        rows.append(["", "OR (either / at least one)"] + [NUM["regions"][g][o] for g in GORDER])
    table(ws, 0, "Every AND with its OR, by grade group", ["pair", "kind"] + [f"{g}: {GROUP_NAME[g]}" for g in GORDER], rows)

    ws = wb.add_worksheet("Regions")
    ws.set_column(0, 0, 70)
    rn = [x[0] for x in REG]
    table(ws, 0, "Counts by grade group and region (AND / OR / left-out / other Companion / broad)", ["region"] + [f"{g}: {GROUP_NAME[g]}" for g in GORDER],
          [[REG_NAME[x]] + [NUM["regions"][g][x] for g in GORDER] for x in rn])
    ws = wb.add_worksheet("Grid3x3")
    ws.set_column(0, 0, 28)
    r = 0
    for g in GORDER:
        gg = NUM["grid3x3"][g]
        r = table(ws, r, f"{g}: {GROUP_NAME[g]} ({NUM['profile'][g]['n']}) - rows {SHORT[Y]}, columns {SHORT[Z]}", [SHORT[Y] + " \\ " + SHORT[Z], "IN", "OUT", "UNRES"],
                  [[a] + [gg[f"{Y}:{a} x {Z}:{b}"] for b in ("IN", "OUT", "UNRES")] for a in ("IN", "OUT", "UNRES")])
    ws = wb.add_worksheet("Grid4x4")
    ws.set_column(0, 0, 34)
    r = 0
    for g in GORDER:
        gg = NUM["grid4x4"][g]
        r = table(ws, r, f"{g}: {GROUP_NAME[g]} ({NUM['profile'][g]['n']}) - rows {SHORT[Y]}, columns {SHORT[Z]}", [SHORT[Y] + " \\ " + SHORT[Z]] + [STATE4_NAME[b] for b in STATE4],
                  [[STATE4_NAME[a]] + [gg[f"{Y}:{a} x {Z}:{b}"] for b in STATE4] for a in STATE4])

    ws = wb.add_worksheet("IN_quality")
    ws.set_column(0, 0, 70)
    r = 0
    for T_ in ynames:
        numok = {NUM["base"], T_} == {"riyad", "maalim"}
        for state, title in (("IN", "IN (same Companion)"), ("FAM", "text matches, other Companion"), ("UNRES", "weaker resemblance only")):
            tabs = {g: NUM["inq"][T_][g][state] for g in GORDER}
            rows = [["pairs"] + [tabs[g]["n"] for g in GORDER]]
            if state == "IN":
                rows += [["  confirmed"] + [tabs[g]["status"].get("IN_CONFIRMED", 0) for g in GORDER], ["  probable"] + [tabs[g]["status"].get("IN_PROBABLE", 0) for g in GORDER]]
            rows += [[f"words matching {dict(BANDS)[k]}"] + [tabs[g]["bands_both"][k] for g in GORDER] for k, _ in BANDS]
            rows += [[f"shorter text found {BANDX[k]}"] + [tabs[g]["bands_exc"][k] for g in GORDER] for k, _ in BANDS]
            rows += [[f"relation: {dict(REL)[k]}"] + [tabs[g]["relation"][k] for g in GORDER] for k, _ in REL]
            rows += [[f"Companion: {dict(CMPREL)[k]}"] + [tabs[g]["cmp"][k] for g in GORDER] for k, _ in CMPREL]
            rows += [[f"{dict(NUMREL)[k]}"] + [tabs[g]["num"][k] for g in GORDER] for k, _ in NUMREL if (numok and k != "mishkat") or (not numok and k == "mishkat")]
            if numok:
                for nk in ("agree", "differ", "none"):
                    rows += [[f"numbers {nk} x words matching {dict(BANDS)[k]}"] + [tabs[g]["num_x_band_both"][nk][k] for g in GORDER] for k, _ in BANDS]
            rows += [["average words matching (0-1)"] + [tabs[g]["mean_both"] if tabs[g]["mean_both"] is not None else "" for g in GORDER],
                     ["average shorter-text found (0-1)"] + [tabs[g]["mean_exc"] if tabs[g]["mean_exc"] is not None else "" for g in GORDER]]
            r = table(ws, r, f"Against {SHORT[T_]}: {title}", ["measure"] + [f"{g}: {GROUP_NAME[g]}" for g in GORDER], rows)

    ws = wb.add_worksheet("Cat16")
    ws.set_column(0, 0, 44)
    sets = ["ALL", "S", "H", "L", "D", "O", "DO", "U", "DOU"]
    pr = NUM["profile"]
    r = table(ws, 0, "16 source categories by grade group", ["category", "definition"] + [f"{g} ({pr[g]['n']})" for g in sets], [[k, CAT16_DEF[k]] + [pr[g]["cat16"][k] for g in sets] for k in CAT16])
    r = table(ws, r, "Disjoint completion cells (sum = set size)", ["cell", "definition"] + sets, [[p, PART_DEF[p]] + [pr[g]["part"][p] for g in sets] for p in PART] + [["sum", ""] + [pr[g]["part_sum"] for g in sets]])
    keys = list(pr["ALL"]["standing"].keys())
    r = table(ws, r, "Standing counts", ["count", ""] + sets, [[k, ""] + [pr[g]["standing"][k] for g in sets] for k in keys])
    r = table(ws, r, "Source depth (number of source groups)", ["groups", ""] + sets, [[d, ""] + [pr[g]["depth"].get(str(d), pr[g]["depth"].get(d, 0)) for g in sets] for d in range(0, 7)])

    ws = wb.add_worksheet("Cat16_by_set")
    hdr = ["group", "region", "n"] + CLASSES + CAT16 + PART
    rows = []
    for g in ("ALL", "S", "H", "L", "DO", "U", "DOU"):
        for rname, p in prof_reg[g].items():
            rows.append([g, REG_NAME[rname], p["n"]] + [p["cls"][k] for k in CLASSES] + [p["cat16"][k] for k in CAT16] + [p["part"][k] for k in PART])
    ws.set_column(0, 1, 36)
    table(ws, 0, "16 categories and completion cells for every group x region set", hdr, rows)

    ws = wb.add_worksheet("Patterns")
    pats = sorted({p for g in NUM["patterns"] for p in NUM["patterns"][g]}, key=lambda p: -NUM["patterns"]["ALL"].get(p, 0))
    ws.set_column(0, 0, 30)
    table(ws, 0, "Exact source-group patterns (B, M, 4S, MA, MW, OB)", ["pattern"] + list(NUM["patterns"].keys()), [[p] + [NUM["patterns"][g].get(p, 0) for g in NUM["patterns"]] for p in pats])
    ws = wb.add_worksheet("Members")
    ws.set_column(0, 0, 20)
    table(ws, 0, "Membership per individual book (a hadith can be in several)", ["book"] + sets, [[code] + [pr[g]["members"].get(code, 0) for g in sets] for code in ALLCODES])

    ws = wb.add_worksheet("Remaining")
    ws.set_column(0, 0, 44)
    r = 0
    for T_ in ynames:
        i = NUM["remaining"][T_]
        r = table(ws, r, f"{SHORT[T_]} entries not found in {SHORT[NUM['base']]}", ["measure", "count"], [[k, v] for k, v in i.items() if not isinstance(v, dict)])
        rp, ap, mp, bp = i["remaining_profile"], i["all_profile"], i["removed_profile"], i["remaining_broad_profile"]
        r = table(ws, r, f"{SHORT[T_]}: grade classes (all / removed / remaining same-Companion / remaining broad)", ["class", "all", "removed", "remaining", "remaining (broad)"],
                  [[k, ap["cls"][k], mp["cls"][k], rp["cls"][k], bp["cls"][k]] for k in CLASSES] +
                  [["L=S+H", ap["L"], mp["L"], rp["L"], bp["L"]], ["D'=D+O", ap["DO"], mp["DO"], rp["DO"], bp["DO"]], ["total", ap["n"], mp["n"], rp["n"], bp["n"]]])
        r = table(ws, r, f"{SHORT[T_]}: 16 source categories (all / removed / remaining / remaining broad)", ["category", "all", "removed", "remaining", "remaining (broad)"],
                  [[k, ap["cat16"][k], mp["cat16"][k], rp["cat16"][k], bp["cat16"][k]] for k in CAT16] +
                  [[p, ap["part"][p], mp["part"][p], rp["part"][p], bp["part"][p]] for p in PART] + [["completion sum", ap["part_sum"], mp["part_sum"], rp["part_sum"], bp["part_sum"]]])

    ws = wb.add_worksheet("Checks")
    ws.set_column(0, 0, 100)
    table(ws, 0, "Reconciliation checks", ["check", "ok", "detail"], [[x["check"], "OK" if x["ok"] else "FAILED", x["detail"]] for x in NUM["checks"]])

    from hm_engine import st4  # noqa: E402

    def rowvals(r):
        out = [r["id"], ident(r), where(r), r["_c"], r["lenient"], r["combined_family"], r["albani_family"], r["albani_rung"], clean(r["albani_raw"]), r["arnaut_family"], r["arnaut_rung"], r["arnaut_raw"],
               r["pair"], ",".join(r["sources"]), part_of(r["_f"]), ",".join(k for k, v in cat16(r["_f"]).items() if v)]
        for T_ in (Y, Z):
            q = r["q_" + T_]
            out += [r["status_" + T_], r["id_" + T_], st4(r, T_), round(100 * q["both"], 1) if q else "", round(100 * q["exc"], 1) if q else "", q["cmp"] if q else "", q["num"] if q else ""]
        out += [r["kind"], " ; ".join(r["sunan_matches"]), clean(r["text"])]
        return out
    mh = ["id", "label", "where", "class", "lenient", "combined", "albani", "albani rung", "albani raw", "arnaut", "arnaut rung", "arnaut raw", "pair", "sources", "cell", "categories"]
    for T_ in (Y, Z):
        mh += [f"status {SHORT[T_]}", f"id {SHORT[T_]}", f"state {SHORT[T_]}", f"words matching % {SHORT[T_]}", f"shorter found % {SHORT[T_]}", f"Companion {SHORT[T_]}", f"numbers {SHORT[T_]}"]
    mh += ["kind", "Sunan matches", "text"]
    for nm, rows_ in (("Disagreements", disagree), ("Master", R)):
        ws = wb.add_worksheet(nm)
        for j, h in enumerate(mh):
            ws.write(0, j, h, H)
        for i, rr in enumerate(rows_):
            for j, v in enumerate(rowvals(rr)):
                ws.write(i + 1, j, v)
        ws.freeze_panes(1, 2)
        ws.autofilter(0, 0, max(len(rows_), 1), len(mh) - 1)
        ws.set_column(0, 0, 8)
        ws.set_column(1, 2, 26)
        ws.set_column(len(mh) - 1, len(mh) - 1, 90)
    wb.close()
