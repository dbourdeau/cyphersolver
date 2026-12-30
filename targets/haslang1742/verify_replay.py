#!/usr/bin/env python3
"""Deterministic mechanical replay and external-lexicon permutation control for targets/haslang1742 (#12911)."""
import gzip
import json
import math
import pathlib
import random
import re
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent


def load_key(path):
    key = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("code\t"):
            continue
        parts = line.split("\t")
        key[parts[0].strip()] = parts[1].strip()
    return key


def decode_token(tok, key):
    if tok.endswith("___"):
        base = key.get(tok[:-3])
        return base[:-3] if base and len(base) > 3 else None
    if tok.endswith("__"):
        base = key.get(tok[:-2])
        return base[:-2] if base and len(base) > 2 else None
    if tok.endswith("_"):
        base = key.get(tok[:-1])
        return base[:-1] if base and len(base) > 1 else None
    if tok.startswith("_"):
        base = key.get(tok[1:])
        return base[1:] if base and len(base) > 1 else None
    return key.get(tok)


def norm(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode("ascii").lower()
    return re.sub(r"[^a-z]", "", s)


def main():
    key = load_key(HERE / "key_haslang_1742.tsv")
    lines = (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines()
    out_lines = []
    all_toks = []
    tot = dec = unk = 0
    for line in lines:
        if not line.startswith("L"):
            continue
        lid, body = line.split(":", 1)
        toks = body.strip().split()
        vals = []
        for t in toks:
            tot += 1
            all_toks.append(t)
            v = decode_token(t, key)
            if v is not None:
                dec += 1
                vals.append(v)
            else:
                unk += 1
                vals.append(f"[{t}]")
        out_lines.append(f"{lid}: " + " ".join(vals))

    print(f"Mechanical replay: {dec}/{tot} ({100*dec/tot:.2f}%) decoded, {unk} residual")
    for l in out_lines:
        print(" ", l)

    dec_path = HERE / "decryption.txt"
    expected = "\n".join(out_lines) + "\n"
    actual = "\n".join(l for l in dec_path.read_text(encoding="utf-8").splitlines() if l.startswith("L")) + "\n"
    assert actual == expected, f"decryption.txt mismatch!\nExpected:\n{expected}\nActual:\n{actual}"
    print("OK: decryption.txt matches mechanical replay byte-for-byte.")

    # Verify word_ledger.tsv counts
    ledger_rows = [l.split("\t") for l in (HERE / "word_ledger.tsv").read_text(encoding="utf-8").splitlines()[1:] if l.strip()]
    read_words = sum(1 for r in ledger_rows if r[4] == "read")
    holes = sum(1 for r in ledger_rows if r[4] == "hole")
    print(f"Word ledger: {read_words}/{len(ledger_rows)} ({100*read_words/len(ledger_rows):.2f}%) read, {holes} holes")

    # External French lexicon permutation control (1,000 shuffles of code -> value assignments)
    lex_path = ROOT / "lang" / "lexicons" / "fr.json.gz"
    if lex_path.exists():
        with gzip.open(lex_path, "rt", encoding="utf-8") as f:
            lex_raw = json.load(f)
        if isinstance(lex_raw, dict):
            lex = {norm(w) for w in lex_raw.keys() if norm(w)}
        else:
            lex = {norm(w) for w in lex_raw if norm(w)}
        # Word-group boundaries from word_ledger.tsv
        groups = [r[1].split() for r in ledger_rows]

        def score_key(kmap):
            hits = 0
            checked = 0
            for grp in groups:
                parts = [decode_token(t, kmap) for t in grp]
                if any(p is None for p in parts):
                    continue
                # Split multi-word code values (e.g., "le Roy") and apostrophes into tokens
                joined = "".join(parts)
                subwords = [norm(w) for w in re.split(r"[\s']+", joined) if norm(w)]
                for w in subwords:
                    checked += 1
                    if w in lex:
                        hits += 1
            return hits / checked if checked else 0.0

        obs = score_key(key)
        rng = random.Random(1742)
        keys_list = sorted(key.keys())
        vals_list = [key[k] for k in keys_list]
        null_scores = []
        for _ in range(1000):
            shuf = vals_list[:]
            rng.shuffle(shuf)
            kmap = dict(zip(keys_list, shuf))
            null_scores.append(score_key(kmap))
        mean = sum(null_scores) / len(null_scores)
        sd = math.sqrt(sum((x - mean) ** 2 for x in null_scores) / len(null_scores))
        z = (obs - mean) / sd if sd > 0 else 0.0
        ge = sum(1 for x in null_scores if x >= obs)
        p_emp = (ge + 1) / (len(null_scores) + 1)
        print(f"External French lexicon control (1,000 shuffles): obs={obs:.4f}, null={mean:.4f}+/-{sd:.4f}, max={max(null_scores):.4f}, z={z:+.2f}, ge={ge}/1000, p={p_emp:.5f}")


if __name__ == "__main__":
    main()
