"""Replay every frozen step of this folder from the shipped files and compare the outputs with the shipped ones.

Usage (from the repository root):
    python targets/rome1455/test/replay.py [--manzoni PATH]

The scripts were run in a work folder whose layout differs from this one (blind/, blindA/, blindB/, reading2/ and
Prabal Gupta's files at ../upstream/outside_prabal-rje_2026-11-19/). This script rebuilds that layout in a temporary
folder from the shipped files, runs the scripts there unchanged, and compares what they write with the shipped files.

Language-model corpus (two texts, read by transfer_test.py from corpus/ next to it):
- morosini1588_plain.txt = targets/morosini1588/plaintext_by_record.txt of this repository (copied in);
- manzoni_promessi_sposi.txt = Project Gutenberg eBook 45334, A. Manzoni, I promessi sposi (public domain), the plain
  text file https://www.gutenberg.org/cache/epub/45334/pg45334.txt. Give a local copy with --manzoni, or the script
  downloads it. Either way the SHA-256 below must match.
"""
import argparse, hashlib, os, shutil, subprocess, sys, tempfile, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
SHA = {"morosini1588_plain.txt": "19a3787d1e634a4f4d468242b85fb28ab176cdf9de47b36c0b1a945122b1c6c1",
       "manzoni_promessi_sposi.txt": "4cdd962f1910a49091b945eff4233798b8c13f74b011cee75a8cccc7467d3612"}
MANZONI_URL = "https://www.gutenberg.org/cache/epub/45334/pg45334.txt"
PRABAL = REPO / "targets/sforza1598/outside_prabal-rje_2026-11-19"
LAYOUT = {  # shipped name -> path in the work folder
    "SIGNS.md": "blind/SIGNS.md", "R5523_blind.txt": "blind/R5523_blind.txt",
    "R5535_blind.txt": "blind/R5535_blind.txt", "R5537_blind.txt": "blind/R5537_blind.txt",
    "R5520_blindA.txt": "blindA/R5520_blindA.txt", "R5541_blindA.txt": "blindA/R5541_blindA.txt",
    "R5520_blindB.txt": "blindB/R5520_blindB.txt", "R5541_blindB.txt": "blindB/R5541_blindB.txt",
}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def run(cmd, cwd):
    r = subprocess.run([sys.executable] + cmd, cwd=cwd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"FAILED: {' '.join(cmd)}\n{r.stdout}\n{r.stderr}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manzoni", help="local copy of Gutenberg eBook 45334 (pg45334.txt)")
    a = ap.parse_args()
    bad = 0
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "work"
        work.mkdir()
        for f in HERE.iterdir():
            if f.is_file():
                dest = work / LAYOUT.get(f.name, f.name)
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(f, dest)
        shutil.copytree(HERE / "reading2", work / "reading2")
        up = Path(tmp) / "upstream/outside_prabal-rje_2026-11-19"
        for sub in ("key/R5523_p1_key.tsv", "transcription/R5523_p1_signs.txt"):
            (up / sub).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(PRABAL / sub, up / sub)
        corpus = work / "corpus"
        corpus.mkdir()
        shutil.copyfile(REPO / "targets/morosini1588/plaintext_by_record.txt", corpus / "morosini1588_plain.txt")
        if a.manzoni:
            shutil.copyfile(a.manzoni, corpus / "manzoni_promessi_sposi.txt")
        else:
            urllib.request.urlretrieve(MANZONI_URL, corpus / "manzoni_promessi_sposi.txt")
        for name, h in SHA.items():
            if sha(corpus / name) != h:
                sys.exit(f"corpus file {name} has the wrong SHA-256; the scores need the exact text used")
        expected = {f: sha(HERE / f) for f in ("shape_key_R5523.tsv", "label_to_shape_R5523.tsv", "alignment_R5523.txt",
                                               "R5535_settled.txt", "R5537_settled.txt", "R5520_settled.txt",
                                               "R5541_settled.txt", "RESULT_v1.json", "RESULT_add1.json",
                                               "READ_SHARE.json")}
        for f in expected:  # remove the outputs, so that each is written afresh
            (work / f).unlink()
        run(["map_labels.py"], work)
        run(["settle.py", "R5535", "blind/R5535_blind.txt", "SETTLEMENT_R5535.tsv", "R5535_settled.txt"], work)
        run(["settle.py", "R5537", "blind/R5537_blind.txt", "SETTLEMENT_R5537.tsv", "R5537_settled.txt"], work)
        run(["build_settled_AB.py", "R5520"], work)
        run(["build_settled_AB.py", "R5541"], work)
        run(["transfer_test.py"], work)
        run(["transfer_test_addendum.py"], work)
        run(["read_share.py"], work)
        for f, h in expected.items():
            ok = (work / f).exists() and sha(work / f) == h
            bad += not ok
            print(("same " if ok else "DIFF ") + f)
        # the shipped decode_frozen_*.txt are the rule-A decodes laid out by manuscript line
        pairs = {"R5523": "decode_A_R5523_control.txt", "R5535": "decode_A_R5535.txt", "R5537": "decode_A_R5537.txt",
                 "R5520": "decode_A_R5520_add1.txt", "R5541": "decode_A_R5541_add1.txt"}
        for rec, f in pairs.items():
            lines = [l.split(" ", 1)[1] if " " in l else "" for l in (HERE / f"decode_frozen_{rec}.txt").read_text().splitlines()
                     if l.startswith("L")]
            ok = "".join(lines).replace("/", "") == (work / f).read_text().strip()
            bad += not ok
            print(("same " if ok else "DIFF ") + f"decode_frozen_{rec}.txt (rule-A decode)")
    print("differences:", bad)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
