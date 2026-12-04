#!/usr/bin/env python3
"""Run one phase end to end: engine -> numbers/lists/master -> report.md + workbook.xlsx
Usage: python3 -I hm_run_phase.py <phase_no> <base> <Y> <Z> [scope] [classfield]
  scope = all | hadith ; classfield = class (Albani/Arna'ut benchmark, default) | wide_class (wide benchmark: no list files are written)
  phase 2: riyad mishkat maalim | phase 3: maalim riyad mishkat | phase 4: mishkat riyad maalim
"""
import sys

sys.path.insert(0, "/home/claude/scripts")
import hm_engine  # noqa: E402
import hm_report  # noqa: E402


def main():
    phase, base, Y, Z = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]
    scope = sys.argv[5] if len(sys.argv) > 5 else "all"
    clsfield = sys.argv[6] if len(sys.argv) > 6 else "class"
    NUM, GR, regions, rem, prof_all, prof_reg, disagree, R, out, checks, REG_NAME, REG = hm_engine.run(base, [Y, Z], phase, scope=scope, write_lists=(scope == "all" and clsfield == "class"), clsfield=clsfield)
    hm_report.write_report(NUM, REG_NAME, out + "/report.md")
    hm_report.write_workbook(NUM, GR, regions, rem, prof_all, prof_reg, disagree, R, REG_NAME, REG, [Y, Z], out + "/workbook.xlsx")
    print(out, "n", NUM["n"], "checks", len(checks), "failed", NUM["checks_failed"])


if __name__ == "__main__":
    main()
