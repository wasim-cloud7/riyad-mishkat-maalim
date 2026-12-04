#!/usr/bin/env python3
"""Parse the Shamela text export of Musnad Ahmad (al-Risalah edition, ed. Shu'ayb al-Arna'ut et al., 45 text volumes,
hadith numbered 1 to 27,647) into one record per numbered hadith with the editor's grade taken from the footnotes.

It re-uses the Sunan parser (hm_sunan.py): same record layout, same footnote classifier, same grade families.
Differences from the Sunan books: numbers have up to five digits; headings are "مسند ..." / "حديث ..." lines (not "باب").

Output: /home/claude/work/data/ahmad.pkl  ({"A": [records]})  and ahmad_summary.json
Run: python3 -I hm_ahmad.py
"""
import collections
import json
import os
import pickle
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import hm_sunan  # noqa: E402

OUT = "/home/claude/work/data/"
# five-digit hadith numbers; Zawa'id entries carry a bullet before the number ("• 267 - ", "° 519 - ", "* 14 - ", "(*) 3830 - ")
hm_sunan.HAD_START = re.compile(r"^(?:(?:[*•°\"]|\(\*\)|\(•\))\s*)*(\d{1,5})\s*[-–]\s*(\S.*)$")
hm_sunan.BOOKS["A"] = ("musnad_ahmad_risala", 27647)


def main():
    recs, info = hm_sunan.parse_book("A")
    # a compact view of the grade distribution by family of the first grade-bearing footnote
    dist = collections.Counter(r["main"] for r in recs)
    info["main_dist"] = {str(k): v for k, v in dist.most_common()}
    pickle.dump({"A": recs}, open(OUT + "ahmad.pkl", "wb"))
    json.dump(info, open(OUT + "ahmad_summary.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(json.dumps(info, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
