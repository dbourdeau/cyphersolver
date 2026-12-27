"""Apply key.tsv to transcription.txt and write decryption.txt. Nothing is corrected. Standard library only.
Plain French in small letters, cipher in CAPITALS, nulls left out. After reproduce.py by Andrew Sabo (issue #4397, MIT)."""
import pathlib, re
D = pathlib.Path(__file__).resolve().parent
K = {r.split("\t")[0]: r.split("\t")[1] for r in (D / "key.tsv").read_text(encoding="utf8").splitlines()[1:]}
out, n = [], 0
for l in (D / "transcription.txt").read_text(encoding="utf8").splitlines():
    if l.startswith("#"): continue
    a, body = l.split("\t"); s = ""
    for t in re.findall(r'"[^"]*"|S\d\d', body):
        if t[0] == '"': s += " " + t.strip('"') + " "
        else:
            n += 1; s += K[t].upper().replace("-", "")
    out.append(a + "\t" + " ".join(s.split()))
(D / "decryption.txt").write_text("# Output of the key, not corrected.\n" + "\n".join(out) + "\n", encoding="utf8", newline="\n")
print(n, "signs"); print("\n".join(out))
