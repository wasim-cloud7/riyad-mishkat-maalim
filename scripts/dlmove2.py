#!/usr/bin/env python3
"""Move Google Drive downloads (saved by the connector as mcp-Google_Drive-blob-<ts>-<tag>.<ext> under any tool-results folder of this
Claude project, main session or sub-agent) into a destination folder, renaming them.
usage: python3 dlmove2.py <dest_dir> <tag>:<name> [<tag>:<name> ...]
tag = the last token of the saved file name (mcp-Google_Drive-blob-1796248050420-q6fq1t.html -> q6fq1t)"""
import glob, os, shutil, sys
ROOT = "/root/.claude/projects/-home-claude/"
dest = sys.argv[1]
os.makedirs(dest, exist_ok=True)
for a in sys.argv[2:]:
    tag, name = a.split(":", 1)
    hits = glob.glob(ROOT + f"**/tool-results/mcp-Google_Drive-blob-*-{tag}.*", recursive=True)
    if len(hits) != 1:
        print("PROBLEM", tag, name, hits); continue
    shutil.move(hits[0], os.path.join(dest, name))
    print("ok", name, os.path.getsize(os.path.join(dest, name)))
