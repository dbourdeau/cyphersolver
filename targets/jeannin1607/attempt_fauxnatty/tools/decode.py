"""Apply a key table to sign transcriptions, unedited.

    python tools/decode.py KEY[,KEY2] TRANSCRIPTION [ref-prefix]
Transcription rows: "reference | sign sign ...". {clear text} is passed through in braces.
"""
import pathlib, re, sys


def load(paths):
    key = {}
    for p in paths:
        for line in pathlib.Path(p).read_text(encoding="utf-8").splitlines():
            if line.startswith("#") or not line.strip() or line.startswith("label\t"):
                continue
            f = line.split("\t")
            key[f[0].rstrip("*")] = f[1].split("|")[0]            # a second value after | is used by count.py only
    return key


def rows(path):
    for line in pathlib.Path(path).read_text(encoding="utf-8").splitlines():
        if " | " in line and not line.startswith("#"):
            ref, body = line.split(" | ", 1)
            yield ref.strip(), re.findall(r"\{[^}]*\}|\[[^\]]*\]\??|\S+", body)


def values(tokens, key):
    """key value of every token, in order. Clear text -> None. Cancel marks: venus annuls the sign before it,
    circleBar ... fourR annuls everything between them; annulled signs and the marks themselves give ''."""
    out, last = [], "[?rep]"
    for t in tokens:
        lab = t.rstrip("?") if not t.startswith("[") else t
        if t.startswith("{"):
            out.append(None)
            continue
        if lab == "venus":
            j = len(out) - 1
            while j >= 0 and out[j] == "":
                j -= 1
            if j >= 0 and out[j] is not None:
                out[j] = ""
            out.append("")
            continue
        if lab == "circleBar":
            out.append("<<"); continue
        if lab == "fourR":
            j = len(out) - 1
            while j >= 0 and out[j] != "<<":
                j -= 1
            if j >= 0:
                out[j:] = [""] * (len(out) - j)
            out.append("" if j >= 0 else "[fourR]"); continue
        v = last if lab in ("loopCross", "mR") else key.get(lab, f"[{lab}]")
        out.append(v)
        if v:
            last = v
    return ["[circleBar]" if v == "<<" else v for v in out]


if __name__ == "__main__":
    key = load(sys.argv[1].split(","))
    pre = sys.argv[3] if len(sys.argv) > 3 else ""
    rr = list(rows(sys.argv[2]))
    flat = values([t for _, toks in rr for t in toks], key)
    i = 0
    for ref, toks in rr:
        v = flat[i:i + len(toks)]
        i += len(toks)
        if ref.startswith(pre):
            print(ref, "|", " ".join(t if x is None else x for t, x in zip(toks, v) if x != ""))
