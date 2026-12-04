#!/usr/bin/env python3
"""Parse the Shamela text export of Sunan al-Tirmidhi, al-Risalah edition (ed. Shu'ayb al-Arna'ut et al., 6 volumes), whose footnotes carry
the editors' grade on each hadith (the Bashar edition has none).  Re-uses the Sunan parser (hm_sunan.py): same record layout, same footnote
classifier.  Records are stored under the book code "T2" (the Bashar edition keeps code "T").

Output: /home/claude/work/data/tirmidhi2.pkl ({"T2": [records]}) and tirmidhi2_summary.json
Run: python3 -I hm_tirmidhi2.py
"""
import collections
import json
import os
import pickle
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hm_sunan  # noqa: E402

OUT = "/home/claude/work/data/"
hm_sunan.BOOKS["TR"] = ("tirmidhi_risala", 3956)


def main():
    # parse under a temporary code, then add Tirmidhi's own verdict and re-label as T2
    recs, info = hm_sunan.parse_book("TR")
    for r in recs:
        m = hm_sunan.TIRM_VERDICT.search(hm_sunan.strip_diacritics(r["raw"]))
        r["tirmidhi_own"] = m.group(0) if m else None
        r["book"] = "T2"
    info["book"] = "T2"
    info["main_dist"] = {str(k): v for k, v in collections.Counter(r["main"] for r in recs).most_common()}
    pickle.dump({"T2": recs}, open(OUT + "tirmidhi2.pkl", "wb"))
    json.dump(info, open(OUT + "tirmidhi2_summary.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(info, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
