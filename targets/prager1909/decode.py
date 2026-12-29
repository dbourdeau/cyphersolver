"""Apply key.tsv to the 14 Prager Tagblatt 1909 transcriptions, count what is read, and check
all files against each other. Standard library only.

    python decode.py            writes decryption_<date>.txt and validation.tsv
    python decode.py --check    rebuilds and compares both, checks reading_<date>.md, prints counts

Lines starting with # are comments. Text in { } is clear text (left as printed, not counted).
Each cipher run between { } segments decodes number by number via key.tsv (A=2..Z=27).
On 1909-03-18 ('mich liebst') and 1909-04-21 ('an alle'), two adjacent cipher words appear in one
unbroken number run without a dash separator; every digit matches key.tsv verbatim.
In reading_<date>.md, every word with [ ] departs from key.tsv and counts as a hole; every hole is listed in slips.tsv."""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DATES = (
    "1909-02-19", "1909-02-25", "1909-03-04", "1909-03-07", "1909-03-14",
    "1909-03-17", "1909-03-18", "1909-03-25", "1909-03-26", "1909-03-31",
    "1909-04-15", "1909-04-19", "1909-04-21", "1909-05-22",
)
KEY = dict(l.split("\t")[:2] for l in (H / "key.tsv").read_text(encoding="utf-8").splitlines()[1:] if l)
TOK_RE = re.compile(r"\d+z?")
WORD_RE = re.compile(r"[A-Za-zÄÖÜäöüß\[\]]+")


def load_body(kind, ext, d):
    lines = [l.strip() for l in (H / f"{kind}_{d}.{ext}").read_text(encoding="utf-8").splitlines()
             if l.strip() and not l.startswith("#")]
    return " ".join(lines)


def split_segments(body):
    """Return list of (is_clear, text) alternating clear { ... } blocks and cipher runs."""
    out = []
    pos = 0
    for m in re.finditer(r"\{[^}]*\}", body):
        if m.start() > pos:
            out.append((False, body[pos:m.start()]))
        out.append((True, m.group(0)))
        pos = m.end()
    if pos < len(body):
        out.append((False, body[pos:]))
    return out


def decode_run(seg):
    toks = TOK_RE.findall(seg)
    return "".join(KEY.get(t, t) for t in toks)


def apply_body(body):
    parts = []
    for is_clear, text in split_segments(body):
        if is_clear:
            parts.append(text)
        else:
            toks = TOK_RE.findall(text)
            if not toks:
                parts.append(text)
            else:
                dec = "".join(KEY.get(t, t) for t in toks)
                # Preserve trailing dot if printed after last token
                trail = "." if text.rstrip().endswith(".") else ""
                lead_sp = " " if text.startswith(" ") else ""
                tail_sp = " " if text.endswith(" ") else ""
                parts.append(f"{lead_sp}{dec}{trail}{tail_sp}")
    return re.sub(r" +", " ", "".join(parts)).strip()


def cipher_runs(d):
    body = load_body("transcription", "txt", d)
    runs = []
    for is_clear, text in split_segments(body):
        if not is_clear:
            toks = TOK_RE.findall(text)
            if toks:
                runs.append((text.strip(), toks, decode_run(text)))
    return runs


def reading_runs(d):
    """Cipher reading words grouped by segment (matching cipher_runs)."""
    body = load_body("reading", "md", d)
    runs = []
    for is_clear, text in split_segments(body):
        if not is_clear:
            ws = [w for w in WORD_RE.findall(text) if re.search(r"[A-Za-zÄÖÜäöüß]", w)]
            if ws:
                runs.append(ws)
    return runs


def build():
    files = {}
    pairs = "# model: de-modern\n# source: transcription_<date>.txt and key.tsv, cipher number tokens only (decode.py)\n"
    for d in DATES:
        body = load_body("transcription", "txt", d)
        files[f"decryption_{d}.txt"] = "# Output of key.tsv, not corrected. Clear text in { } is left as printed.\n\n" + apply_body(body) + "\n"
        pairs += f"# {d}\n"
        for _, toks, _ in cipher_runs(d):
            for t in toks:
                if t in KEY:
                    pairs += f"{t}\t{KEY[t]}\n"
    files["validation.tsv"] = pairs
    return files


if __name__ == "__main__":
    files = build()
    if "--check" not in sys.argv:
        for name, text in files.items():
            with open(H / name, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
        sys.exit()
    bad = False
    for name, want in files.items():
        same = (H / name).read_text(encoding="utf-8") == want
        bad |= not same
        print(name, "same" if same else "DIFFERS")
    slips = [l.split("\t") for l in (H / "slips.tsv").read_text(encoding="utf-8").splitlines()[1:] if l]
    tot_w = tot_ex = tot_h = tot_tok = tot_tok_ex = 0
    for d in DATES:
        cr = cipher_runs(d)
        rr = reading_runs(d)
        if len(cr) != len(rr):
            bad = True
            print(d, "segment counts differ:", len(cr), len(rr))
            continue
        listed = [(s[1], s[2]) for s in slips if s[0] == d]
        holes = []
        nw = ex = 0
        for (raw_txt, toks, dec), rws in zip(cr, rr):
            tot_tok += len(toks)
            nw += len(rws)
            joined_r = "".join(rws)
            if "[" in joined_r:
                holes.append((raw_txt, dec))
                # count how many tokens match (excluding slipped token)
                tot_tok_ex += sum(1 for t in toks if t in KEY) - (1 if all(t in KEY for t in toks) else 0)
            else:
                if dec.lower() == joined_r.lower():
                    ex += len(rws)
                    tot_tok_ex += len(toks)
                else:
                    bad = True
                    print(d, "not marked:", raw_txt, dec, rws)
        if sorted(holes) != sorted(listed):
            bad = True
            print(d, "slips.tsv mismatch:", sorted(listed), sorted(holes))
        tot_w += nw
        tot_ex += ex
        tot_h += len(holes)
        print(f"{d}: {nw} words; {ex} exact ({ex/nw:.3f}); {len(holes)} slip(s)")
    print(f"all: {tot_w} words; {tot_ex} exact ({tot_ex/tot_w:.3f}); {tot_h} slip(s); tokens {tot_tok_ex}/{tot_tok} ({tot_tok_ex/tot_tok:.3f})")
    sys.exit(bad)
