"""Apply key.tsv (A=1..Z=26, 25=y=ij) to transcription.txt and count what is read.
Python standard library only.

    python3 targets/rotterdam1891/decode.py           writes decryption.txt
    python3 targets/rotterdam1891/decode.py --check   verifies decryption.txt and compares reading.md
"""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l.strip())


def decode_line(line: str) -> str:
    out = []
    pos = 0
    for m in re.finditer(r"\{[^}]*\}|\d+", line):
        if m.start() > pos:
            out.append(line[pos : m.start()])
        tok = m.group(0)
        if tok.startswith("{"):
            out.append(tok)
        else:
            out.append(KEY.get(tok, "?"))
        pos = m.end()
    if pos < len(line):
        out.append(line[pos:])
    return "".join(out)


def extract_cipher_nums(lines: list) -> list:
    nums = []
    for ln in lines:
        cleaned = re.sub(r"\{[^}]*\}", "", ln)
        nums.extend(re.findall(r"\d+", cleaned))
    return nums


def texts(name: str, mark: str) -> dict:
    d, k = {}, None
    for l in (H / name).read_text(encoding="utf-8").splitlines():
        if l.startswith(mark):
            k = l[len(mark) :].strip()
            d[k] = []
        elif k and l.strip() and not l.startswith("#"):
            d[k].append(l.strip())
    return d


def norm(w: str) -> str:
    return re.sub(r"[^a-z]", "", w.lower())


if __name__ == "__main__":
    T = texts("transcription.txt", "@ ")
    out = "# Output of the key (A=1..Z=26, 25=y=ij), not corrected.\n" + "".join(
        f"\n@ {k}\n" + "\n".join(decode_line(l) for l in v) + "\n" for k, v in T.items()
    )
    f = H / "decryption.txt"
    if "--check" not in sys.argv:
        with open(f, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(out)
        sys.exit(0)

    bad = f.read_text(encoding="utf-8") != out
    print("decryption.txt", "DIFFERS" if bad else "same")
    R = texts("reading.md", "## ")
    total_w = total_h = total_tok = total_tok_exact = 0
    for k, v in T.items():
        nums = extract_cipher_nums(v)
        mech_stream = "".join(KEY[n] for n in nums)
        r_words = [w for w in " ".join(R[k]).split() if norm(w)]
        # Verify letter-stream alignment word by word
        pos = 0
        holes = 0
        tok_exact = 0
        for rw in r_words:
            rn = norm(rw)
            chunk = mech_stream[pos : pos + len(rn)]
            pos += len(rn)
            if "[" in rw:
                holes += 1
                tok_exact += sum(1 for a, b in zip(chunk, rn) if a == b)
            else:
                if chunk != rn:
                    bad = True
                    print(k, "unmarked mismatch:", chunk, "!=", rn)
                else:
                    tok_exact += len(rn)
        if pos != len(mech_stream):
            bad = True
            print(k, "length mismatch:", pos, "!=", len(mech_stream))
        total_w += len(r_words)
        total_h += holes
        total_tok += len(nums)
        total_tok_exact += tok_exact
        print(f"{k}: {len(r_words)} words, {holes} holes, {(len(r_words) - holes) / len(r_words):.4f} ({tok_exact}/{len(nums)} tokens = {tok_exact / len(nums):.4f})")
    print(f"all: {total_w} words, {total_h} holes, {(total_w - total_h) / total_w:.4f}")
    sys.exit(bad)
