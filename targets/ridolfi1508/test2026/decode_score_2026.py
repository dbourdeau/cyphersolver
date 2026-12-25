#!/usr/bin/env python3
"""Decode the 2026 re-transcription of Ridolfi cc. 3r-4r with KEY_UNIFIED,
unchanged, and score it against permuted-key controls.

SCORING RULE — fixed in this file on 2026-12-22 BEFORE the decode was run
or seen (the transcription files were still being produced when this
script was written):

- Decode: each token -> its key value (first value in the TSV). A token
  written labelA/labelB (dual candidate) decodes with labelA and is
  counted as a dual. '[?]', '[shape:...]' and labels absent from the key
  decode to '?' and are counted as unvalued.
- Normalisation of the decoded stream: lowercase; v->u, j->i; drop every
  character that is not a-z or '?'. Doubled letters are NOT collapsed.
- Italian-likeness score S: greedy left-to-right longest-match scan of
  the decoded letter stream ( '?' breaks a match and is not counted in
  the denominator) against WORDS below (fixed list of common Florentine
  chancery words/formulae c. 1500, incl. the diction values of the key
  itself). S = matched letters / decoded letters (excluding '?').
- Also reported: vowel proportion; the full list of matched words of
  length >= 3 with counts.
- Control: 200 permuted keys — the key's 137 values shuffled among its
  137 labels, random.Random(20261222) — decoded and scored identically.
  Report control max and mean.
- Support bar (declared here, in advance): the real key 'supports a
  reading' only if S >= 0.35 AND S >= best control + 0.10. The final
  read/not-read verdict is qualitative and is made in the session
  report, on top of these numbers.
- Contradiction flags per line: (i) unvalued positions (above);
  (ii) 'q' in the decoded stream not followed by 'u'; (iii) runs of
  >= 4 consecutive consonants (consonants = bcdfglmn pqrstvz after
  normalisation; '?' breaks a run). Flags are reported, never repaired.

Usage: decode_score_2026.py TRANSCRIPTION.txt KEY.tsv OUTDIR
Transcription format: lines 'ID: tok tok ...' ( '#' starts a comment;
lines containing ' CLEAR:' are skipped and counted separately).
"""
import sys, re, json, random
from pathlib import Path
from collections import Counter

WORDS = """excellentia vostra vostro nostra nostro sempre anchora benche perche quando
quanto tanto assai nondimeno scripto lettere lettera oratore signoria magnifico
francia roma questa questo queste quello quella quelli essere facto detto
dicta parte tempo giorno modo casa bene male grande altro altra altri havere
avere sono fare che non per con del della delle degli dei nel nella allo alla
alle dal dalla et ad da di de la le li il lo uno una sia ha hanno ho mi ti si
ci vi ne se in a e o re etiam""".split()
WORDS.sort(key=len, reverse=True)

VOWELS = set("aeiou")
CONS = set("bcdfglmn pqrstvz".replace(" ", ""))

def load_key(p):
    k = {}
    for line in open(p, encoding="utf-8"):
        if line.startswith("#") or not line.strip():
            continue
        f = line.rstrip("\n").split("\t")
        k[f[0]] = f[1]
    return k

def norm(s):
    s = s.lower().replace("v", "u").replace("j", "i")
    return re.sub(r"[^a-z?]", "", s)

def scan_score(stream):
    """Greedy longest-match scan; returns (matched_letters, letters, hits)."""
    hits = Counter()
    matched = 0
    i = 0
    while i < len(stream):
        if stream[i] == "?":
            i += 1
            continue
        hit = None
        for w in WORDS:
            if stream.startswith(w, i):
                hit = w
                break
        if hit:
            hits[hit] += 1
            matched += len(hit)
            i += len(hit)
        else:
            i += 1
    letters = len(stream) - stream.count("?")
    return matched, letters, hits

def decode_line(tokens, key):
    out = []
    unvalued = 0
    duals = 0
    for t in tokens:
        if t == "[?]" or t.startswith("[shape:") or t.startswith("["):
            out.append("?")
            unvalued += 1
            continue
        if "/" in t:
            duals += 1
            t = t.split("/")[0]
        if t in key:
            out.append(key[t])
        else:
            out.append("?")
            unvalued += 1
    return "".join(out), unvalued, duals

def flags_for(stream):
    fl = []
    for m in re.finditer(r"q(?!u)", stream):
        fl.append(("q-not-u", m.start()))
    run = 0
    for i, ch in enumerate(stream):
        if ch in CONS:
            run += 1
            if run == 4:
                fl.append(("consonant-run>=4", i - 3))
        else:
            run = 0
    return fl

def main():
    tr_path, key_path, outdir = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    outdir.mkdir(parents=True, exist_ok=True)
    key = load_key(key_path)
    lines = []
    clear_lines = 0
    for raw in open(tr_path, encoding="utf-8"):
        raw = raw.strip()
        if not raw or raw.startswith("#"):
            continue
        if "CLEAR:" in raw:
            clear_lines += 1
            continue
        lid, _, rest = raw.partition(":")
        toks = rest.split()
        lines.append((lid.strip(), toks))
    total_signs = sum(len(t) for _, t in lines)
    valued = 0
    per_line = []
    full_stream = ""
    all_hits = Counter()
    total_matched = total_letters = 0
    total_unvalued = total_duals = 0
    flag_lines = []
    for lid, toks in lines:
        dec, unv, duals = decode_line(toks, key)
        nstream = norm(dec)
        valued += len(toks) - unv
        total_unvalued += unv
        total_duals += duals
        m, letters, hits = scan_score(nstream)
        total_matched += m
        total_letters += letters
        all_hits.update(hits)
        fl = flags_for(nstream)
        if fl or unv:
            flag_lines.append({"line": lid, "unvalued": unv, "flags": fl,
                                "decoded": nstream})
        per_line.append({"line": lid, "signs": len(toks), "unvalued": unv,
                         "duals": duals, "decoded_raw": dec,
                         "decoded": nstream, "matched": m, "letters": letters})
        full_stream += nstream
    S = total_matched / total_letters if total_letters else 0.0
    vowels = sum(1 for c in full_stream if c in VOWELS)
    letters_all = len(full_stream) - full_stream.count("?")
    # controls
    labels = list(key)
    values = [key[l] for l in labels]
    rng = random.Random(20261222)
    ctl = []
    for _ in range(200):
        v = values[:]
        rng.shuffle(v)
        pk = dict(zip(labels, v))
        tm = tl = 0
        for _, toks in lines:
            dec, _, _ = decode_line(toks, pk)
            m, letters, _ = scan_score(norm(dec))
            tm += m
            tl += letters
        ctl.append(tm / tl if tl else 0.0)
    ctl.sort()
    result = {
        "lines": len(lines), "clear_lines_skipped": clear_lines,
        "signs": total_signs, "valued_signs": valued,
        "coverage": valued / total_signs if total_signs else 0,
        "unvalued": total_unvalued, "dual_candidates": total_duals,
        "score_S": S, "matched_letters": total_matched,
        "decoded_letters": total_letters,
        "vowel_proportion": vowels / letters_all if letters_all else 0,
        "control_max": ctl[-1], "control_mean": sum(ctl) / len(ctl),
        "control_p95": ctl[189],
        "bar_met": bool(S >= 0.35 and S >= ctl[-1] + 0.10),
        "word_hits_len>=3": {w: c for w, c in all_hits.most_common() if len(w) >= 3},
    }
    (outdir / "per_line.json").write_text(json.dumps(per_line, indent=1), encoding="utf-8")
    (outdir / "flags.json").write_text(json.dumps(flag_lines, indent=1), encoding="utf-8")
    (outdir / "summary.json").write_text(json.dumps(result, indent=1), encoding="utf-8")
    with open(outdir / "reading.txt", "w", encoding="utf-8") as f:
        for r in per_line:
            f.write(f"{r['line']}: {r['decoded']}\n")
    print(json.dumps(result, indent=1))

if __name__ == "__main__":
    main()
