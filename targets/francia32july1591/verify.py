"""Leak-free statistical validation, shuffle controls, and blind ciphertext-only recovery."""
import math
import random
import re
import statistics
import struct
import subprocess
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]

ALPHABET = "abcdefghiklmnopqrstuwxyz"
A = len(ALPHABET)
IDX = {c: i for i, c in enumerate(ALPHABET)}


def norm_it(s):
    s = s.lower().replace("v", "u").replace("j", "i")
    return "".join(c for c in s if c in IDX)


def load_key():
    key, kind_map = {}, {}
    for line in (HERE / "key.tsv").read_text().splitlines()[1:]:
        if not line.strip():
            continue
        code, val, kind, _grade, _ctx = line.split("\t", 4)
        key[code] = val
        kind_map[code] = kind
    return key, kind_map


def parse_doc_flags(prefix):
    toks = []  # (code, is_gutter_or_overwritten)
    buf = ""
    b_dmg = False
    for line in (HERE / "transcription.txt").read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        lbl, raw = line.split(None, 1)
        if not lbl.startswith(prefix):
            continue
        in_dmg = False
        i = 0
        while i < len(raw):
            ch = raw[i]
            if ch in "[(":
                in_dmg = True
                i += 1
            elif ch in "])":
                in_dmg = False
                i += 1
            elif ch == "{":
                j = raw.index("}", i)
                toks.append((raw[i + 1 : j], in_dmg))
                i = j + 1
            elif ch == "q":
                i += 1
            else:
                buf += ch
                b_dmg = b_dmg or in_dmg
                if len(buf) == 2:
                    toks.append((buf, b_dmg))
                    buf = ""
                    b_dmg = False
                i += 1
    assert buf == ""
    return toks


def main():
    key, kind_map = load_key()
    tok190_f = parse_doc_flags("190r_")
    tok184_f = parse_doc_flags("184v_")
    tok190 = [c for c, _ in tok190_f]
    tok184 = [c for c, _ in tok184_f]

    # Build leak-free independent order-4 Italian LM (R18_reading.md excluded for synthetic control)
    corpus_parts = []
    for p in sorted((REPO / "targets/morosini1588/texts").glob("*_reading.md")):
        if p.name == "R18_reading.md":
            continue
        txt = p.read_text()
        if "## Reading\n" in txt:
            prose = txt.split("## Reading\n")[1].split("\n##")[0]
            corpus_parts.append(norm_it(re.sub(r"\[.*?\]", "", prose)))
    for p in sorted((REPO / "targets/sega1590/francia32/decifrato").glob("*.md")):
        corpus_parts.append(norm_it(p.read_text()))
    corpus = "".join(corpus_parts)

    c4 = Counter(corpus[i : i + 4] for i in range(len(corpus) - 3))
    c3 = Counter(corpus[i : i + 3] for i in range(len(corpus) - 2))
    c2 = Counter(corpus[i : i + 2] for i in range(len(corpus) - 1))
    c1 = Counter(corpus)

    def score_lm(text):
        s = norm_it(text)
        if len(s) < 4:
            return -99.0, 0
        tot = sum(math.log((c4[s[i : i + 4]] + 0.05) / (c3[s[i : i + 3]] + 0.05 * A)) for i in range(len(s) - 3))
        return tot / (len(s) - 3), len(s)

    def decode_text(toks, kmap):
        return "".join(kmap.get(t, "") for t in toks if not kmap.get(t, "").startswith("["))

    s190, n190 = score_lm(decode_text(tok190, key))
    s184, n184 = score_lm(decode_text(tok184, key))
    ref_it = "dipiudiquantoscrissidellaccidentedilouiersmioccorrepuredisoggiungerechenellimpitodiquellingressoessendosisaluatemoltepersonenellachiesacurata"
    s_ref, n_ref = score_lm(ref_it)

    rng = random.Random(881)
    counts = Counter(tok190 + tok184)
    codes = [c for c in counts if not key[c].startswith("[")]
    vals = [key[c] for c in codes]
    shuf190, shuf184 = [], []
    for _ in range(2000):
        sv = vals[:]
        rng.shuffle(sv)
        sk = dict(zip(codes, sv))
        shuf190.append(score_lm(decode_text(tok190, sk))[0])
        shuf184.append(score_lm(decode_text(tok184, sk))[0])

    m190, sd190 = statistics.mean(shuf190), statistics.stdev(shuf190)
    m184, sd184 = statistics.mean(shuf184), statistics.stdev(shuf184)
    print(f"Leak-free 16c Papal Italian Order-4 LM ({len(corpus):,} chars; R18_reading.md excluded)")
    print(f"  Reference 184v cleartext: {s_ref:.4f} ({n_ref} chars)")
    print(f"  R5620 (190r) decoded    : {s190:.4f} ({n190} chars) | shuffle N=2000 z = +{(s190-m190)/sd190:.2f} sigma")
    print(f"  R5618 (184v) transfer   : {s184:.4f} ({n184} chars) | shuffle N=2000 z = +{(s184-m184)/sd184:.2f} sigma")

    # Build binary table and run C++17 blind solver in temp dir
    total_c1 = len(corpus)
    table = []
    for a in range(A):
        ca = ALPHABET[a]
        for b in range(A):
            cab = ca + ALPHABET[b]
            for c in range(A):
                cabc = cab + ALPHABET[c]
                n3 = c3[cabc]
                n2 = c2[cab[1:] + ALPHABET[c]]
                for d in range(A):
                    cd = ALPHABET[d]
                    p1 = (c1[cd] + 1.0) / (total_c1 + A)
                    p2 = (c2[ALPHABET[c] + cd] + 0.5 * p1) / (c1[ALPHABET[c]] + 0.5)
                    p3 = (c3[cab[1:] + ALPHABET[c] + cd] + 0.5 * p2) / (n2 + 0.5)
                    p4 = (c4[cabc + cd] + 0.3 * p3) / (n3 + 0.3)
                    table.append(math.log(p4))

    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp)
        (work / "model.bin").write_bytes(struct.pack(f"<{len(table)}f", *table))
        subprocess.run(["g++", "-O3", "-std=c++17", str(HERE / "blind_verify.cpp"), "-o", str(work / "blind_verify")], check=True)

        def run_blind(toks_or_none, cutoff=4, seed=881, restarts=20, steps=40000):
            valid = [t for t in toks_or_none if t is not None]
            keys = [c for c, n in Counter(valid).most_common() if n >= cutoff]
            ids = {c: i for i, c in enumerate(keys)}
            seq = [ids.get(t, -1) if t is not None else -1 for t in toks_or_none]
            payload = f"{len(seq)} {len(keys)}\n" + " ".join(map(str, seq)) + "\n"
            out = subprocess.check_output(
                [str(work / "blind_verify"), str(seed), str(restarts), str(steps)],
                cwd=work, input=payload, text=True,
            ).strip()
            sc, letters = out.split()
            return float(sc), dict(zip(keys, letters))

        # 1. Unobstructed-only blind recovery (all gutter/overwritten tokens masked)
        masked190 = [None if dmg else c for c, dmg in tok190_f]
        _, rec_m = run_blind(masked190)
        ev190 = [(c, key[c]) for c, dmg in tok190_f if not dmg and kind_map[c] == "letter" and c in rec_m]
        ev184 = [(c, key[c]) for c in tok184 if kind_map[c] == "letter" and c in rec_m]
        ok190 = sum(1 for c, v in ev190 if rec_m[c] == v)
        ok184 = sum(1 for c, v in ev184 if rec_m[c] == v)
        print(f"Blind recovery (unobstructed 190r only, gutter masked): {ok190}/{len(ev190)} ({100*ok190/len(ev190):.2f}%), held-out 184v transfer: {ok184}/{len(ev184)} ({100*ok184/len(ev184):.2f}%)")

        # 2. Leak-free matched synthetic control (Morosini R18 excluded from LM)
        r18 = (REPO / "targets/morosini1588/texts/R18_reading.md").read_text()
        plain = norm_it(re.sub(r"\[.*?\]", "", r18.split("## Reading\n")[1].split("\n##")[0]))
        enc = defaultdict(list)
        for c, v in key.items():
            if kind_map[c] in ("letter", "word", "syllable", "word/syll") and not v.startswith("["):
                enc[v].append(c)
        rng2 = random.Random(881)
        units = []
        p = plain
        while p and len(units) < 1144:
            m = next((p[:n] for n in (4, 3, 2, 1) if p[:n] in enc), None)
            if m is None:
                p = p[1:]
                continue
            units.append((rng2.choice(enc[m]), m))
            p = p[len(m) :]
        _, rec_syn = run_blind([c for c, _ in units[:1074]])
        s190_ev = [(c, v) for c, v in units[:1074] if len(v) == 1 and c in rec_syn]
        s184_ev = [(c, v) for c, v in units[1074:1144] if len(v) == 1 and c in rec_syn]
        print(
            f"Leak-free synthetic control (Morosini R18): "
            f"190r {sum(rec_syn[c]==v for c,v in s190_ev)}/{len(s190_ev)} ({100*sum(rec_syn[c]==v for c,v in s190_ev)/len(s190_ev):.2f}%), "
            f"184v transfer {sum(rec_syn[c]==v for c,v in s184_ev)}/{len(s184_ev)} ({100*sum(rec_syn[c]==v for c,v in s184_ev)/len(s184_ev):.2f}%)"
        )


if __name__ == "__main__":
    main()
