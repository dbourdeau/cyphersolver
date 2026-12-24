#!/usr/bin/env python3
"""Write transcription_/decryption_ files for 00184, 00186, 00187L in the folder's own format ("|" = clear words)."""
import pathlib, sys
H = pathlib.Path(__file__).resolve().parent; R = H.parent; sys.path.insert(0, str(R)); sys.dont_write_bytecode = True
from verify_replay import load_key, replay_file
def lines(name, pages):
    cur = None; out = []
    for l in (H / name).read_text(encoding="utf-8").splitlines():
        if l.startswith("@"): cur = l[1:]; continue
        if not l.strip() or l[0] in "#(" or cur not in pages: continue
        t = []
        for x in l.split():
            x = x.strip('"')
            if x.isdigit(): t.append(x)
            elif x[0] == "'" and t[-1:] != ["|"]: t.append("|")
        if any(x.isdigit() for x in t): out.append(" ".join(t))
    return out
key = load_key(R / "key.tsv")
for n, f, p in (("00184", "blind_transcription.txt", ("184L", "184R")), ("00186", "blind_transcription.txt", ("186L",)),
                ("00187L", "transcription_ps_00187L.txt", (None,))):
    t = R / f"transcription_{n}.txt"; t.write_text("\n".join(lines(f, p)) + "\n", encoding="utf-8", newline="\n")
    (R / f"decryption_{n}.txt").write_text(replay_file(key, t), encoding="utf-8", newline="\n")
