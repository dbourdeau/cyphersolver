#!/usr/bin/env python3
"""verify_replay.py - Replay key_v2.tsv over all 6 spreads of lewenhaupt1707, verify frozen key_v1,
check word_ledger.tsv token-for-token, and run an external-lexicon matched-control test."""
import csv
import gzip
import json
import pathlib
import random
import re
import statistics
import sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent


def load_key(path: pathlib.Path) -> dict[str, str]:
    key = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        code, val = line.split("\t", 1)
        key[code.strip()] = val.strip()
    return key


def replay_file(key: dict[str, str], transcr: pathlib.Path) -> str:
    out = []
    for i, ln in enumerate(transcr.read_text(encoding="utf-8").splitlines(), 1):
        parts = []
        for t in ln.split():
            if t == "|":
                parts.append(" | ")
            elif t == "?":
                parts.append("[?]")
            elif t in key:
                v = key[t]
                if v == "":
                    parts.append("·")
                else:
                    parts.append(f" {v} " if int(t) >= 400 else v)
            else:
                parts.append(f" [{t}] ")
        out.append(f"L{i:02d}: " + "".join(parts).strip())
    return "\n".join(out) + "\n"


def lex_coverage(stream: str, lex: set[str], max_len: int = 16) -> float:
    n = len(stream)
    if n == 0:
        return 0.0
    covered = [False] * n
    for i in range(n):
        for L in range(min(max_len, n - i), 4, -1):
            if stream[i:i + L] in lex:
                for j in range(i, i + L):
                    covered[j] = True
                break
    return sum(covered) / n


def main() -> int:
    # 1. Verify frozen key_v1 intact
    k_top = (HERE / "key.tsv").read_text(encoding="utf-8")
    k_frozen = (HERE / "verification" / "key_v1.tsv").read_text(encoding="utf-8")
    if k_top != k_frozen:
        print("FAIL: key.tsv differs from verification/key_v1.tsv", file=sys.stderr)
        return 1

    # 2. Verify mechanical replay of key_v2.tsv over all 6 transcriptions
    key2 = load_key(HERE / "key_v2.tsv")
    docs = ("00182", "00183", "00184", "00185", "00186", "00187L")
    streams = {}
    for name in docs:
        tr = HERE / f"transcription_{name}.txt"
        got = replay_file(key2, tr)
        want = (HERE / f"decryption_{name}.txt").read_text(encoding="utf-8")
        if got != want:
            print(f"FAIL: decryption_{name}.txt differs from key_v2.tsv replay", file=sys.stderr)
            return 1
        streams[f"R0000913_{name}"] = [t for ln in tr.read_text(encoding="utf-8").splitlines() for t in ln.split() if t != "|"]
        print(f"OK {name}: exact mechanical replay match ({len(streams[f'R0000913_{name}'])} tokens)")

    # 3. Verify word_ledger.tsv token-for-token against all 6 transcriptions
    by_doc = {k: [] for k in streams}
    counts = {k: [0, 0] for k in streams}
    with (HERE / "word_ledger.tsv").open(encoding="utf-8") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            doc = r["doc"]
            grps = r["groups"].split()
            by_doc[doc].extend(grps)
            counts[doc][0] += 1
            if r["status"] != "read":
                counts[doc][1] += 1
            want_dec = "-".join(key2.get(g, f"[{g}]") if g != "?" else "[?]" for g in grps)
            if r["decoded_v2"] != want_dec:
                print(f"FAIL ledger decode mismatch {doc} {r['line']}: {r['decoded_v2']} != {want_dec}", file=sys.stderr)
                return 1
    for doc, want_toks in streams.items():
        if by_doc[doc] != want_toks:
            print(f"FAIL ledger token stream mismatch on {doc}", file=sys.stderr)
            return 1

    tot_w = sum(v[0] for v in counts.values())
    tot_h = sum(v[1] for v in counts.values())
    print(f"OK word_ledger.tsv: {tot_w - tot_h}/{tot_w} = {(tot_w - tot_h)/tot_w:.4f} ({tot_h} holes); {sum(len(v) for v in streams.values()):,} tokens aligned")

    # 4. External-lexicon matched-control permutation test (lang/lexicons/de.json.gz)
    lex_path = REPO / "lang" / "lexicons" / "de.json.gz"
    if lex_path.exists():
        raw_lex = json.loads(gzip.open(lex_path, "rt", encoding="utf-8").read())
        words = raw_lex if isinstance(raw_lex, list) else list(raw_lex.keys())
        lex = {re.sub(r"[^a-z]", "", w.lower()) for w in words}
        lex = {w for w in lex if 5 <= len(w) <= 16}

        def decode_clean(kmap: dict[str, str], toks: list[str]) -> str:
            out = []
            for t in toks:
                v = kmap.get(t, "").split("/")[0].lower()
                v = v.replace("ä", "a").replace("ö", "o").replace("ü", "u").replace("å", "a").replace("ß", "s")
                out.append(re.sub(r"[^a-z]", "", v))
            return "".join(out)

        all_toks = [t for d in docs for t in streams[f"R0000913_{d}"]]
        real_cov = lex_coverage(decode_clean(key2, all_toks), lex)
        codes = sorted(key2.keys())
        vals = [key2[c] for c in codes]
        rng = random.Random(20261229)
        nulls = []
        for _ in range(200):
            perm = vals[:]
            rng.shuffle(perm)
            km = dict(zip(codes, perm))
            nulls.append(lex_coverage(decode_clean(km, all_toks), lex))
        mu = statistics.mean(nulls)
        sd = statistics.stdev(nulls)
        z = (real_cov - mu) / sd if sd > 0 else 0.0
        exceed = sum(1 for x in nulls if x >= real_cov)
        print(f"OK external de.json.gz control: real={real_cov:.4f} vs null mean={mu:.4f} max={max(nulls):.4f} z={z:+.2f} exceed={exceed}/200")
        if exceed > 0 or real_cov < 0.35:
            print("FAIL external lexicon control", file=sys.stderr)
            return 1

    print(f"PASS: key.tsv == key_v1.tsv; key_v2.tsv ({len(key2)} entries) verified across all 6 spreads.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
