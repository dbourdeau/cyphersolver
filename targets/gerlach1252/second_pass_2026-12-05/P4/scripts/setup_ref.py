"""setup_ref.py <P folder> : second pass of gerlach1252 pp.124-160, sub-batch setup.
Reads <P>/config.json {"P": "P1", "pages": [[page, scan, src], ...]} with src one of p124-137, p138-150, A, B, C.
1. Copies the frozen first-pass files of each source used (BLIND, FREEZE*, PACKET_INDEX, decode_once.txt, judge/*, key_frozen.tsv,
   PROMPT, SHEET) read-only to ref/<src>/ and writes ref_md5.txt.
2. Writes ref/BLIND_<P>_pass1.tsv = the frozen rows of the sub-batch's pages, in config order, unchanged except the page label of
   scan 0150 (batch B wrote '157a'; MAPPING.tsv and NOTES.md give p.157), and ref/judge_<P>.tsv = the judges' lines of those pages
   (page label normalised to the BLIND form, no 'p.'), with the source of each row."""
import sys, os, json, shutil, hashlib, stat
W = sys.argv[1]; C = json.load(open(f"{W}/config.json"))
BL = "/home/claude/os_push/pm_gerlach1252/blind"
SRC = {"p124-137": f"{BL}/p124-137", "p138-150": f"{BL}/p138-150", "A": f"{BL}/p141-160/A", "B": f"{BL}/p141-160/B", "C": f"{BL}/p141-160/C"}
BFILE = {"p124-137": "BLIND_all.tsv"}
used = []
for pg, sc, s in C["pages"]:
    if s not in used: used.append(s)
md5 = []
for s in used:
    d = f"{W}/ref/{s}"; os.makedirs(d, exist_ok=True)
    for root, _, fs in os.walk(SRC[s]):
        for fn in fs:
            if fn.endswith((".jpg", ".png")): continue
            src = os.path.join(root, fn); rel = os.path.relpath(src, SRC[s]); dst = os.path.join(d, rel)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if not os.path.exists(dst): shutil.copy2(src, dst); os.chmod(dst, stat.S_IRUSR | stat.S_IRGRP | stat.S_IROTH)
            md5.append(f"{hashlib.md5(open(dst, 'rb').read()).hexdigest()}  {s}/{rel}")
open(f"{W}/ref_md5.txt", "w").write("\n".join(sorted(md5, key=lambda x: x.split('  ')[1])) + "\n")
rows, jrows = [], []
for pg, sc, s in C["pages"]:
    bf = f"{W}/ref/{s}/{BFILE.get(s, 'BLIND.tsv')}"
    lab = "157a" if sc == "0150" else pg
    for l in open(bf, encoding="utf-8").read().split("\n")[1:]:
        f = l.split("\t")
        if len(f) > 2 and f[0] == lab:
            f = f + [""] * (5 - len(f)); f[0] = pg; rows.append(f[:5])
    for l in open(f"{W}/ref/{s}/judge/judge.tsv", encoding="utf-8").read().split("\n")[1:]:
        f = l.split("\t")
        if len(f) > 2 and f[0].replace("p.", "") == lab and f[1].startswith("L"):  # skip per-page TOTAL rows (batch C)
            jrows.append([pg, f[1], f[2], f[3], f[4], f[5], s, sc])
open(f"{W}/ref/BLIND_{C['P']}_pass1.tsv", "w", encoding="utf-8").write("page\tline\ttokens\tclear_before\tnotes\n" + "\n".join("\t".join(r) for r in rows) + "\n")
open(f"{W}/ref/judge_{C['P']}.tsv", "w", encoding="utf-8").write("page\tline\treading\tS\tE\tN\tsrc\tscan\n" + "\n".join("\t".join(r) for r in jrows) + "\n")
print(len(md5), "ref files;", len(rows), "BLIND rows;", len(jrows), "judge rows;", {p: sum(1 for r in rows if r[0] == p) for p, _, _ in C["pages"]})
