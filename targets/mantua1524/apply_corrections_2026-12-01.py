#!/usr/bin/env python3
"""Apply corrections_2026-12-01.tsv to a copy of Andrew Aymeloglu's files and regenerate the derived outputs.

    python3 targets/mantua1524/apply_corrections_2026-12-01.py

aaymeloglu/ is never written. The script copies key.json, the three transcriptions, reading-words.tsv, verify.py and
running_text.py into a temporary folder, rewrites the corrected rows (transcription text; reading, tier and note in
reading-words.tsv), recomputes units and key output with verify.py's own functions, runs verify.py (must print "ok")
and running_text.py there, and copies the corrected transcriptions, reading-words.tsv and the regenerated
reading_<doc>.md and decryption_<doc>.tsv into corrected_2026-12-01/. Prints the verify.py segment counts and the
running_text.py word counts. Decision by Daniel Bourdeau, 1 Dec 2026 (issue #697). Standard library only.
"""
import csv
import importlib.util
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "aaymeloglu")
OUT = os.path.join(HERE, "corrected_2026-12-01")
CORR = os.path.join(HERE, "corrections_2026-12-01.tsv")
TRANS = {"298r": "transcription-298.tsv", "298v": "transcription-298.tsv",
         "68r": "transcription-68r.tsv", "198r": "transcription-198r.tsv"}
COPY = ["key.json", "transcription-298.tsv", "transcription-68r.tsv", "transcription-198r.tsv",
        "reading-words.tsv", "verify.py", "running_text.py"]
GENERATED = ["reading_298.md", "reading_68r.md", "reading_198r.md",
             "decryption_298.tsv", "decryption_68r.tsv", "decryption_198r.tsv"]


def read_corrections():
    with open(CORR, encoding="utf-8", newline="") as f:
        return list(csv.DictReader([l for l in f if not l.startswith("#")], delimiter="\t"))


def rewrite(path, fn):
    """Rewrite the data rows of a tab-separated file with fn(cells, header) -> cells; comments kept as they are."""
    with open(path, encoding="utf-8", newline="") as f:
        lines = f.read().split("\n")
    header, out = None, []
    for line in lines:
        if line.startswith("#") or not line:
            out.append(line)
            continue
        cells = line.split("\t")
        if header is None:
            header = cells
            out.append(line)
            continue
        out.append("\t".join(fn(cells, header)))
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(out))


def main():
    corr = read_corrections()
    by_key = {(c["leaf"], c["line"], c["seq"]): c for c in corr}
    work = tempfile.mkdtemp(prefix="mantua1524_corr_")
    try:
        for name in COPY:
            shutil.copy2(os.path.join(SRC, name), os.path.join(work, name))
        spec = importlib.util.spec_from_file_location("verify_copy", os.path.join(work, "verify.py"))
        V = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(V)
        import json
        key = json.load(open(os.path.join(work, "key.json"), encoding="utf-8"))
        merges = {(p[0], p[1:]) for p in key["_merges"].split(",")}
        val = {s: d.get("value") for s, d in key.items() if not s.startswith("_")}
        texts = {}
        done = set()

        def fix_trans(cells, header):
            r = dict(zip(header, cells))
            k = (r["leaf"], r["line"], r["seq"])
            texts[k] = r["text"]
            c = by_key.get(k)
            if c and c["text"] != "-":
                if r["text"] != c["was_text"]:
                    sys.exit(f"{'.'.join(k)}: transcription is {r['text']!r}, expected {c['was_text']!r}")
                r["text"] = c["text"]
                texts[k] = c["text"]
                done.add(("t",) + k)
            return [r[h] for h in header]

        for name in sorted(set(TRANS.values())):
            rewrite(os.path.join(work, name), fix_trans)

        def fix_words(cells, header):
            r = dict(zip(header, cells))
            k = (r["leaf"], r["line"], r["seq"])
            c = by_key.get(k)
            if c:
                if r["reading"] != c["was_reading"] or r["tier"] != c["was_tier"]:
                    sys.exit(f"{'.'.join(k)}: reading/tier {r['reading']!r}/{r['tier']!r} not as expected")
                u = V.units(texts[k], merges)
                r["units"] = " ".join(u)
                r["key_output"] = "".join(val[x] if x not in V.CODE and val.get(x) else f"[{x}]" for x in u)
                r["reading"], r["tier"], r["note"] = c["reading"], c["tier"], c["note"]
                done.add(("w",) + k)
            return [r[h] for h in header]

        rewrite(os.path.join(work, "reading-words.tsv"), fix_words)
        missing = [k for k in by_key if ("w",) + k not in done]
        if missing:
            sys.exit(f"corrections not applied: {missing}")
        v = subprocess.run([sys.executable, "-I", os.path.join(work, "verify.py")], capture_output=True, text=True)
        print(v.stdout, end="")
        if v.returncode:
            sys.exit("verify.py failed on the corrected copy:\n" + v.stderr)
        rt = subprocess.run([sys.executable, "-I", os.path.join(work, "running_text.py")], capture_output=True, text=True)
        print(rt.stdout, end="")
        if rt.returncode:
            sys.exit("running_text.py failed on the corrected copy:\n" + rt.stderr)
        os.makedirs(OUT, exist_ok=True)
        for name in ["transcription-298.tsv", "transcription-68r.tsv", "transcription-198r.tsv", "reading-words.tsv"] + GENERATED:
            shutil.copy2(os.path.join(work, name), os.path.join(OUT, name))
        print(f"wrote {len(GENERATED) + 4} files to {os.path.relpath(OUT, HERE)}/")
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == "__main__":
    main()
