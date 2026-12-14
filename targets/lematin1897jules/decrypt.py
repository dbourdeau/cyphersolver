"""Apply key.tsv to every <id>_decryption.txt cipher word and check the key output column.
Run: python decrypt.py   (prints one line per notice; exits 1 on any mismatch)"""
import pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
key = dict(l.split("\t") for l in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
bad = 0
for f in sorted(HERE.glob("*_decryption.txt")):
    n = 0
    for line in f.read_text(encoding="utf-8").splitlines()[1:]:
        w, out, reading, state = line.split("\t")
        got = "".join(key.get(c.lower(), c) for c in w.replace("(", "").replace(")", ""))
        n += 1
        if got != out:
            bad += 1; print("MISMATCH", f.name, w, got, out)
    print(f.name, n, "words")
sys.exit(1 if bad else 0)
