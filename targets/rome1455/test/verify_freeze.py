"""Check the two frozen manifests against the files in this folder and the repository, and print the RFC 3161 stamps.

The manifests were written in the work folder, so they name files by work-folder paths; this script finds each file
here by its base name (or, for Prabal Gupta's files, at its repository path) and compares SHA-256.
Usage (from the repository root): python targets/rome1455/test/verify_freeze.py
The .tsr receipts can also be checked with: openssl ts -reply -in MANIFEST.tsr -text
"""
import hashlib
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
ALIAS = {
    "R5523_p1_key.tsv": REPO / "targets/sforza1598/outside_prabal-rje_2026-11-19/key/R5523_p1_key.tsv",
    "R5523_p1_signs.txt": REPO / "targets/sforza1598/outside_prabal-rje_2026-11-19/transcription/R5523_p1_signs.txt",
    "READING.md": Path(__file__).resolve().parent / "READING_first_reader.md",
}
RENAMED = {"blind/SIGNS.md": "SIGNS.md", "blind/R5523_blind.txt": "R5523_blind.txt",
           "blind/R5535_blind.txt": "R5535_blind.txt", "blind/R5537_blind.txt": "R5537_blind.txt",
           "blindA/R5520_blindA.txt": "R5520_blindA.txt", "blindA/R5541_blindA.txt": "R5541_blindA.txt",
           "blindB/R5520_blindB.txt": "R5520_blindB.txt", "blindB/R5541_blindB.txt": "R5541_blindB.txt",
           "freeze/MANIFEST.sha256": "MANIFEST.sha256"}


# transfer_test.py was frozen with two absolute local paths to its corpus (lines 7-8). The shipped copy reads the
# corpus from test/corpus/ instead (see README.md, replay.py). Every other line is checked against this SHA-256 of the
# frozen file with lines 7-8 removed; the frozen file's own SHA-256 is the one in MANIFEST.sha256 (60193f14...8288).
MASKED = {"transfer_test.py": ((7, 8), "c6ed6103e6739e8d1aefa6a5542de065f70539e0b2be877620622131b2579057")}


def body_of_transcription(p):
    # compare the sign tokens of each manuscript line (header, clear text and part marks '|' differ)
    import re
    return [re.sub(r"[{][^}]*[}]", " ", l).split()[1:] for l in p.read_text().splitlines() if l.startswith("L")]


def main():
    bad = 0
    for man in ("MANIFEST.sha256", "MANIFEST_add1.sha256"):
        print("==", man)
        for line in (HERE / man).read_text().splitlines():
            h, name = line.split("  ", 1)
            base = Path(name).name
            if base in ALIAS:
                p = ALIAS[base]
                if p is None:
                    print("not shipped", name); continue
            else:
                rel = RENAMED.get(name.lstrip("./"), base)
                p = (HERE / rel).resolve()
            if not p.exists():
                print("MISSING", name); bad += 1; continue
            got = hashlib.sha256(p.read_bytes()).hexdigest()
            ok = got == h
            if not ok and base in MASKED:
                # the shipped copy differs from the frozen file only in the listed lines (local corpus paths)
                lines = p.read_bytes().split(b"\n")
                keep = [l for i, l in enumerate(lines, 1) if i not in MASKED[base][0]]
                if hashlib.sha256(b"\n".join(keep)).hexdigest() == MASKED[base][1]:
                    print("ok  ", name, "(frozen file sha256", h[:12] + "...; shipped copy differs only in lines",
                          ", ".join(map(str, MASKED[base][0])) + ", the corpus paths)")
                    continue
            bad += not ok
            print("ok  " if ok else "DIFF", name)
        tsr = HERE / man.replace(".sha256", ".tsr")
        out = subprocess.run(["openssl", "ts", "-reply", "-in", str(tsr), "-text"], capture_output=True, text=True).stdout
        print("   stamp:", [l.strip() for l in out.splitlines() if l.startswith("Time stamp")])
    for rec in ("R5520", "R5535", "R5537", "R5541"):
        a = [[x for x in l if x != "|"] for l in body_of_transcription(HERE / f"{rec}_settled.txt")]
        same = a == body_of_transcription(HERE.parent / f"transcription_{rec}.txt")
        bad += not same
        print(("ok  " if same else "DIFF") + f" transcription_{rec}.txt has the frozen settled lines")
    print("differences:", bad)


if __name__ == "__main__":
    main()
