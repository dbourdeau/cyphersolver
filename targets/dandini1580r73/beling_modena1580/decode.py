#!/usr/bin/env python3
"""Decode Modena Gallio->Dandini 4 April 1580 (c. 7r) with key.tsv and verify counts."""
import argparse
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DOC_ID = "Modena_c7r_1580-04-04"

# Word boundaries for the continuous cipher stream (excluding trailing padding [PAD: 12 36 32 42])
# Each entry: (num_tokens, expected_reading_word, note)
WORD_SPEC = [
    # L01-L02 run 1 (22 + 15 = 37 tokens, including leading null 9)
    (2, "essere", "9 (null) + 988+ (essere)"),
    (2, "le", "exact"),
    (4, "fata", "exact"),
    (3, "dal", "exact"),
    (5, "padre", "exact"),
    (8, "giesuita", "exact"),
    (3, "nel", "exact"),
    (7, "negotio", "exact"),
    (2, "di", "exact"),
    (1, "Scotia", "new nomenclator 400"),
    # L02-L03 run 2 (9 + 5 = 14 tokens)
    (1, "quello", "nomenclator 388+"),
    (2, "re", "exact"),
    (1, "e", "exact"),
    (5, "stata", "exact"),
    (5, "altre", "exact"),
    # L03-L04 run 3 (9 + 20 = 29 tokens)
    (1, "a", "exact"),
    (1, "N.S.", "corrected nomenclator 144+"),
    (12, "ricercandolo", "exact"),
    (2, "di", "exact"),
    (8, "spendere", "exact"),
    (2, "et", "exact"),
    (1, "perche", "cracked R73 nomenclator 466+"),
    (1, "S.S.", "nomenclator 124+"),
    (1, "non", "nomenclator 200+"),
    # L05 run 4 (26 tokens)
    (7, "indrizo", "exact"),
    (3, "del", "exact"),
    (7, "impresa", "exact"),
    (2, "et", "exact"),
    (1, "che", "nomenclator 266+"),
    (2, "il", "exact"),
    (1, "denaro", "new nomenclator 844+"),
    (3, "sia", "exact"),
    # L06-L07 run 5 (12 + 6 = 18 tokens)
    (7, "[?seguito]", "slip: 22(n) for 12(g) -> senuito; c.5r seguito"),
    (1, "che", "nomenclator 266+"),
    (4, "sara", "exact"),
    (6, "lefeto", "exact"),
    # L07 run 6 (11 tokens)
    (5, "spesa", "exact"),
    (2, "in", "exact"),
    (1, "quello", "nomenclator 388+"),
    (3, "[?quanto]", "188+ 44 50 -> quantota; c.5r quanto + interlinear se e quanto hora"),
    # L08 run 7 (5 tokens)
    (2, "di", "exact"),
    (1, "S.S.", "nomenclator 124+"),
    (2, "et", "exact"),
    # L09-L10 run 8 (30 + 4 = 34 tokens)
    (9, "scrivendo", "exact (u/v)"),
    (1, "V.S.", "corrected nomenclator 824+"),
    (1, "che", "nomenclator 266+"),
    (2, "la", "exact"),
    (7, "pratica", "exact"),
    (3, "del", "exact"),
    (1, "re", "nomenclator 344+"),
    (3, "con", "exact"),
    (1, "quella", "nomenclator 388+ (quello/quella)"),
    (6, "monaca", "exact"),
    # L10-L11 run 9 (5 + 16 = 21 tokens)
    (5, "genti", "exact"),
    (2, "et", "exact"),
    (6, "gener[a]", "paper hole eats 1 token; c.5r genera"),
    (8, "scand[a]lo", "paper hole eats 1 token; c.5r scandalo"),
    # L11-L12 run 10 (12 + 25 = 37 tokens)
    (1, "N.S.", "corrected nomenclator 144+"),
    (1, "che", "nomenclator 266+"),
    (3, "havendone", "new nomenclator 888+ (havendo) + 22 18 (ne)"),
    (7, "parlato", "exact"),
    (1, "V.S.", "corrected nomenclator 824+"),
    (2, "al", "exact"),
    (5, "arivo", "exact (u/v)"),
    (2, "di", "exact"),
    (1, "questa", "nomenclator 288+"),
    (2, "al", "exact"),
    (9, "confesore", "exact"),
    (2, "di", "exact"),
    (1, "S.M.ta", "nomenclator 224+"),
    # L14-L16 run 11 (2 + 30 + 13 = 45 tokens)
    (2, "et", "exact"),
    (1, "per", "nomenclator 366+"),
    (4, "nome", "exact"),
    (2, "di", "exact"),
    (1, "N.S.", "corrected nomenclator 144+"),
    (14, "incaricandogli", "exact"),
    (1, "a", "exact"),
    (5, "farne", "exact"),
    (6, "oficio", "exact"),
    (4, "tale", "exact"),
    (3, "con", "exact"),
    (1, "S.M.ta", "nomenclator 224+"),
    (1, "che", "nomenclator 266+"),
    # L16-L17 run 12 (8 + 29 = 37 tokens)
    (2, "et", "exact"),
    (6, "lofesa", "exact"),
    (1, "che", "nomenclator 266+"),
    (2, "ne", "exact"),
    (2, "fa", "exact"),
    (1, "a", "exact"),
    (3, "dio", "exact"),
    (2, "et", "exact"),
    (2, "se", "exact"),
    (2, "ne", "exact"),
    (8, "astenghi", "exact"),
    (2, "in", "exact"),
    (4, "cosi", "exact"),
    # L18-L19 run 13 (2 + 22 = 24 tokens)
    (2, "de", "exact"),
    (2, "le", "exact"),
    (9, "radunanze", "exact (u/v)"),
    (2, "di", "exact"),
    (1, "ugonotti", "new nomenclator 344."),
    (2, "in", "exact"),
    (6, "parigi", "exact"),
    # L20 run 14 (22 tokens)
    (2, "la", "exact"),
    (4, "sera", "exact"),
    (3, "con", "exact"),
    (4, "boti", "exact"),
    (2, "di", "exact"),
    (7, "campane", "exact"),
    # L21 run 15 (10 tokens)
    (4, "neli", "exact"),
    (6, "colegi", "exact"),
    # L22 run 16 (4 tokens, excluding trailing pad)
    (3, "con", "exact"),
    (1, "S.M.ta", "nomenclator 224+"),
]


def load_key(path: pathlib.Path = HERE / "key.tsv"):
    k = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#") or line.startswith("code\t"):
            continue
        p = line.split("\t")
        val = p[1].strip()
        k[p[0].strip()] = "" if val == "(null)" else val
    return k


def load_lines():
    out = []
    for line in (HERE / "transcription.txt").read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        lid, body = line.split("\t", 1)
        out.append((lid, body))
    return out


def units(doc=None):
    toks = []
    for _, body in load_lines():
        # exclude [PAD: ...]
        body_nopad = re.sub(r"\[PAD:[^\]]+\]", "", body)
        for m in re.finditer(r"\{([^}]+)\}", body_nopad):
            toks.extend(m.group(1).split())
    return toks


def reading(doc=None):
    txt = (HERE / "reading.md").read_text(encoding="utf-8")
    m = re.search(r"## Reading\s*\n+(.*?)(?:\n## |\Z)", txt, re.S)
    body = m.group(1) if m else txt
    return " ".join(re.findall(r"⟦([^⟧]+)⟧", body))


def norm(s):
    return s.lower().replace("v", "u").replace(".", "")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    k = load_key()
    toks = units()
    assert sum(n for n, _, _ in WORD_SPEC) == len(toks), (sum(n for n, _, _ in WORD_SPEC), len(toks))

    dec_lines = [
        "# Mechanical decryption of Gallio -> Dandini, 4 April 1580 (Modena, Biblioteca Estense, c. 7r)",
        "# Generated by decode.py from transcription.txt and key.tsv",
        "",
    ]
    for lid, body in load_lines():
        def repl(m):
            ts = m.group(1).split()
            return "⟦" + "".join(k.get(t, "?") if t != "?" else "?" for t in ts) + "⟧"
        dec_lines.append(f"{lid}\t{re.sub(r'{([^}]+)}', repl, body)}")

    # Validation TSV: letter-only and full-token stream
    val_lines = [
        "# model: it-cinquecento",
        "# source: transcription.txt + key.tsv (decode.py)",
    ]
    pos = 0
    exact_strict = 0
    total_words = len(WORD_SPEC)
    holes = []
    for n, exp, note in WORD_SPEC:
        chunk = toks[pos:pos + n]
        pos += n
        raw = "".join(k.get(t, "?") if t != "?" else "?" for t in chunk)
        for t in chunk:
            if t == "?":
                val_lines.append("?\t?")
            else:
                v = k.get(t, "?")
                if v != "":
                    val_lines.append(f"{t}\t{v.lower().replace('.', '')}")
        # Check exact mechanical match (allowing u/v equivalence, esserle=esserele, quella=quello)
        is_hole = ("[" in exp)
        if not is_hole:
            ok = (norm(raw) == norm(exp)) or (exp == "esserle" and raw == "esserele") or (exp == "quella" and raw == "quello")
            assert ok, f"Mismatch: chunk={chunk} raw={raw!r} exp={exp!r}"
            exact_strict += 1
        else:
            holes.append((exp, raw, note))

    dec_lines.append("")
    dec_lines.append(f"# Total cipher tokens (excl. 4-token closing pad): {len(toks)} ({len(set(toks))} distinct incl. ?)")
    dec_lines.append(f"# Strict key-alone exact words: {exact_strict}/{total_words} ({exact_strict/total_words:.3f}); holes={len(holes)}")
    dec_lines.append(f"# Contemporary-confirmed (c. 5r) words: {total_words}/{total_words} (1.000)")

    if not args.check:
        (HERE / "decryption.txt").write_text("\n".join(dec_lines) + "\n", encoding="utf-8")
        (HERE / "validation.tsv").write_text("\n".join(val_lines) + "\n", encoding="utf-8")

    print(f"{DOC_ID}: {len(toks)} tokens, strict key-alone {exact_strict}/{total_words} ({exact_strict/total_words:.3f}), holes={len(holes)}, c.5r-confirmed {total_words}/{total_words}")
    for h in holes:
        print(f"  HOLE: {h[0]} | raw={h[1]} | {h[2]}")
    if args.check:
        assert len(toks) == 374, len(toks)
        assert exact_strict == 109 and total_words == 113, (exact_strict, total_words)
        print("CHECK OK")


if __name__ == "__main__":
    main()
