#!/usr/bin/env python3
"""Move Drive downloads (saved by the connector under tool-results/) into the project drive cache.
usage: python3 dlmove.py <dest_dir> <blobtag>:<name> [<blobtag>:<name> ...]
blobtag = the last token of the saved file name (mcp-Google_Drive-blob-<ts>-<tag>.html)"""
import glob, os, shutil, sys
TR = "/root/.claude/projects/-home-claude/ffbd1e4f-54c5-5273-8753-468de7cba2fc/tool-results/"
dest = sys.argv[1]
os.makedirs(dest, exist_ok=True)
for a in sys.argv[2:]:
    tag, name = a.split(":", 1)
    hits = glob.glob(TR + f"mcp-Google_Drive-blob-*-{tag}.*")
    if len(hits) != 1:
        print("PROBLEM", tag, hits); continue
    shutil.move(hits[0], os.path.join(dest, name))
    print("ok", name, os.path.getsize(os.path.join(dest, name)))
