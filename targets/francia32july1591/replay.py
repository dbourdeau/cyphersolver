"""Deterministically replay transcription.txt + key.tsv -> decryption.txt and words.tsv."""
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_key():
    key, grades = {}, {}
    for line in (HERE / "key.tsv").read_text().splitlines()[1:]:
        if not line.strip():
            continue
        code, val, kind, grade, _ctx = line.split("\t", 4)
        assert code not in key and grade in ("I", "M")
        key[code] = val
        grades[code] = grade
    return key, grades


def load_doc(prefix):
    tokens = []  # (line, code, in_gutter, in_corr)
    q_count = 0
    buf = ""
    b_gut = False
    b_cor = False
    for line in (HERE / "transcription.txt").read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        label, raw = line.split(None, 1)
        if not label.startswith(prefix):
            continue
        in_gut = False
        in_cor = False
        i = 0
        while i < len(raw):
            ch = raw[i]
            if ch == "[":
                in_gut = True
                i += 1
            elif ch == "]":
                in_gut = False
                i += 1
            elif ch == "(":
                in_cor = True
                i += 1
            elif ch == ")":
                in_cor = False
                i += 1
            elif ch == "{":
                assert buf == "", f"3-digit code split pair at {label}"
                j = raw.index("}", i)
                tokens.append((label, raw[i + 1 : j], in_gut, in_cor))
                i = j + 1
            elif ch == "q":
                assert buf == "", f"q split pair at {label}"
                q_count += 1
                i += 1
            else:
                buf += ch
                b_gut = b_gut or in_gut
                b_cor = b_cor or in_cor
                if len(buf) == 2:
                    tokens.append((label, buf, b_gut, b_cor))
                    buf = ""
                    b_gut = False
                    b_cor = False
                i += 1
    assert buf == "", f"Leftover digit at end of {prefix}: {buf}"
    return tokens, q_count


WORDS_184V = [
    ("in", 2, ""),
    ("Orleans", 7, "31 27 42 55 q 57 43 94"),
    ("seguono", 7, ""),
    ("le", 2, ""),
    ("disensioni", 10, "43 73 verified on 1:1 image"),
    ("ciuili", 6, ""),
    ("pericolose", 10, ""),
    ("di", 2, ""),
    ("qualche", 3, "13(qua)+42(l)+06(che)"),
    ("notabile", 8, ""),
    ("inconueniente", 13, "ending 43 25 58 on 184v C03"),
]

WORDS_190R = [
    ("la", 2, ""), ("speranza", 8, ""), ("del", 3, ""), ("aiuto", 5, "31(o)"),
    ("degl", 4, ""), ("homini", 6, "73(i)"), ("tarda", 5, ""),
    ("ueramente", 9, "C02 gutter [2]7"), ("molto", 5, ""), ("et", 1, ""),
    ("in", 2, ""), ("tanto", 5, "57(a)"), ("qui", 1, "18=qui"), ("si", 2, ""),
    ("patisce", 7, ""), ("asai", 4, ""), ("et", 1, ""),
    ("corono", 6, "C03 gutter [3]1"), ("li", 2, ""), ("disordini", 9, "14, 43 62"),
    ("et", 1, ""), ("le", 2, ""), ("confusioni", 10, "39=f"), ("altre", 5, ""),
    ("uolte", 5, "C04 gutter [53]7"), ("scrite", 6, "14 25 58"), ("et", 1, ""),
    ("fra", 3, "39=f"), ("gl", 2, ""), ("altri", 5, "33=a"), ("sono", 4, ""),
    ("molti", 5, "42=l"), ("giorni", 6, ""), ("che", 1, ""), ("la", 2, ""),
    ("soldatesca", 10, "C05 gutter [31]"), ("dela", 4, ""), ("guarnigione", 11, "37"),
    ("non", 1, ""), ("ha", 2, ""), ("un", 2, ""), ("soldo", 5, ""),
    ("di", 2, "C06 gutter [14]"), ("tratenimento", 12, "verified 1:1"), ("et", 1, ""),
    ("con", 3, "36 31 43"), ("gran", 4, ""), ("dificolta", 9, "39=f"),
    ("se", 2, ""), ("li", 2, ""), ("prouede", 7, "C07 gutter [31]"), ("del", 3, ""),
    ("pane", 4, "28 33 43 37"), ("non", 1, ""), ("uiene", 5, ""),
    ("lauiso", 6, "42 33 52 73 94 31"), ("dela", 4, ""),
    ("acetatione", 10, "C08 gutter [31]"), ("dela", 4, ""), ("cedola", 6, ""),
    ("di", 2, "38 14"), ("Anuersa", 7, ""), ("per", 3, ""), ("potere", 6, "25 37"),
    ("ricuperare", 10, "C09 gutter [7]"), ("il", 2, ""), ("residuo", 7, "27 37"),
    ("deli", 4, "38 55"), ("quindeci", 6, "18(qui)+43+38+55+36+14"),
    ("mila", 4, ""), ("scudi", 5, ""), ("et", 1, ""), ("che", 1, "06"),
    ("e", 1, "37"), ("pegio", 5, "C10 gutter [93]"), ("per", 3, "28 37 27"),
    ("relatione", 9, "92 55 42 33 25 q 73 31 43 37"), ("di", 2, ""),
    ("Duportes", 8, "name as in the cipher, also C21"), ("presupone", 9, "verified 1:1"),
    ("et", 1, ""), ("me", 2, "24 37"), ("lo", 2, "C11 gutter [42]"),
    ("scriue", 6, ""), ("Umena", 5, ""), ("che", 1, ""), ("io", 2, ""),
    ("habia", 5, "44 33 q 34 62 54"), ("di", 2, "38 73"), ("costa", 5, "36 31"),
    ("lordine", 7, ""), ("di", 2, "C12 gutter [14]"), ("sesanta", 7, ""),
    ("mila", 4, "24 62 42 33"), ("scudi", 5, ""), ("in", 2, "62 43"),
    ("tuto", 4, ""), ("per", 3, "28 58 27"), ("la", 2, ""),
    ("souentione", 10, "C13 gutter [14]3"), ("per", 1, "05=per"),
    ("quatro", 4, "13(qua)+25+27+31"), ("mesi", 4, ""), ("di", 2, ""),
    ("la", 2, "02 57"), ("guarnigione", 11, "43 37"), ("di", 2, ""), ("cui", 3, ""),
    ("fa", 2, "39 33"), ("gran", 4, ""), ("capitale", 8, "C14 gutter [36]"),
    ("et", 1, ""), ("io", 2, ""), ("che", 1, "06"), ("non", 1, ""), ("ho", 2, ""),
    ("altre", 5, "33 42 25 27 55"), ("letere", 6, "42 58 25 37 27 q 58"),
    ("di", 2, ""), ("lei", 3, ""), ("che", 1, ""), ("deli", 4, "38 55 42 14"),
    ("uintidue", 8, "C15 gutter [1] + overwritten (43)"), ("di", 2, ""),
    ("genaro", 6, "93 37 43 57 27 31"), ("non", 1, ""), ("ho", 2, ""),
    ("che", 1, ""), ("risponderli", 11, "31"), ("saluo", 5, ""), ("intendo", 7, ""),
    ("che", 1, ""), ("sono", 4, "94 31 43 87"), ("stati", 5, ""),
    ("interceti", 9, ""), ("in", 2, ""), ("pochi", 5, "28 31 36 44 14"),
    ("giorni", 6, "C17 gutter [312]7"), ("tre", 3, ""),
    ("mesagieri", 9, "verified 1:1"), ("di", 2, ""), ("Lione", 5, "42 62 31 43 37"),
    ("con", 3, "36 31 43"), ("li", 2, ""), ("quali", 3, "13(qua)+42+73"),
    ("forse", 5, "C18 gutter [55]"), ("mi", 2, ""), ("ueniuano", 8, "33 43 87"),
    ("letere", 6, "27 58"), ("ma", 2, "24 57"), ("che", 1, ""), ("in", 2, ""),
    ("tanto", 5, ""), ("non", 1, ""), ("ho", 2, ""),
    ("ordine", 6, "C19 gutter [55]"), ("alcuno", 6, ""),
    ("intorno", 7, "14 43 25 31 27 43 31"), ("a", 1, ""), ("cio", 3, ""),
    ("et", 1, ""), ("si", 2, "94 14"), ("agiunge", 7, "verified 1:1"),
    ("a", 1, "54"), ("le", 2, "42 55"), ("nostre", 6, "37"),
    ("pene", 4, "C20 gutter [43]37"), ("che", 1, ""), ("per", 1, "05=per"),
    ("quale", 3, "13(qua)+42+55"), ("si", 2, ""), ("sia", 3, ""), ("strada", 6, ""),
    ("neanco", 6, "36 31"), ("potimo", 6, ""), ("penetrare", 9, "verified 1:1"),
    ("da", 2, ""), ("auiso", 5, "33 16 14 94 31"), ("di", 2, ""),
    ("Duportes", 8, "name as in the cipher, also C10"), ("in", 2, "14 43"),
    ("poi", 3, "28 31 14"), ("che", 1, ""), ("progreso", 8, ""),
    ("faciano", 7, "39 54 36 q 73 54 43 31"), ("le", 2, ""),
    ("forze", 5, "C22 gutter 8[72]7"), ("di", 2, ""),
    ("[S.S.]", 1, "hapax nomenclator 20"), ("che", 1, ""),
    ("conduce", 7, "36 31 43 38 52 36 58"), ("il", 2, ""),
    ("signor", 6, "72 73 93 43 31 27"), ("duca", 4, ""), ("di", 2, ""),
    ("Montemarciano", 13, "C23 gutter 4[33]1"), ("a", 1, ""), ("la", 2, "02 33"),
    ("uolta", 5, ""), ("et", 1, ""), ("di", 2, ""), ("Fiandra", 7, "verified 1:1"),
    ("non", 1, ""), ("ho", 2, ""), ("letere", 6, ""), ("del", 3, ""),
    ("[Duca di Parma]", 1, "hapax 3-digit nomenclator {106}"), ("piu", 3, ""),
    ("fresche", 7, "C24 gutter 2[3]7"), ("che", 1, ""), ("deli", 4, "38 55 42 14"),
    ("uenticinque", 9, "hapax syllable 15=que"), ("aprile", 6, ""), ("et", 1, ""),
    ("per", 1, "05=per"), ("quele", 2, "hapax code 19=quel"), ("che", 1, ""),
    ("scriue", 6, ""), ("a", 1, "54"), ("Umena", 5, "C25 gutter 2[4]"),
    ("pare", 4, "28 57 27 55"), ("che", 1, ""), ("i", 1, ""),
    ("garbugli", 8, "93 54 92 34 16 q 93 42 14"), ("di", 2, ""),
    ("Frigia", 6, "39 92 62 93 14 33 (Friesland)"),
    ("siano", 5, "94 q 73 57 43 31"), ("per", 1, "05=per"),
    ("dificoltarli", 12, "C26 gutter 2[2]5"), ("o", 1, ""),
    ("procrastinarli", 14, "verified 1:1"), ("almeno", 6, "57 42 24 37 43 31"),
    ("la", 2, ""), ("uenuta", 6, ""), ("in", 2, ""),
    ("Francia", 7, "C27 gutter 7[57]"), ("cose", 4, ""), ("che", 1, ""),
    ("per", 1, "05=per"), ("conseguenza", 11, "verified 1:1"),
    ("crescono", 8, "36 92 37 94 36 31 43 87"), ("al", 2, ""),
    ("nostro", 6, "43 31 q 72 25 27 31"), ("patimento", 9, "C28 gutter 3[32]5"),
    ("presente", 8, ""), ("i", 1, ""), ("sospeti", 7, ""), ("et", 1, ""),
    ("il", 2, ""), ("timore", 6, "25 73 24 31 27 37"), ("del", 3, "38 55 42"),
    ("auenire", 7, "C29 gutter 4[37]3"), ("et", 1, ""), ("fano", 4, "39 57 43 31"),
    ("stare", 5, ""), ("gl", 2, ""), ("animi", 5, "33 q 43 14 24 62"),
    ("molto", 5, ""), ("titubanti", 9, "25 14 q 25 16 34 57 43 25 14"),
]


def replay():
    key, grades = load_key()
    all_rows = []
    dec_lines = [
        "# Unedited mechanical decryption of transcription.txt using key.tsv",
        "# Gutter-restored tokens are enclosed in [...]; Grade-M hapax codes in {...}",
    ]
    for name, prefix, header, wlist in [
        ("R5618-184v", "184v_", "# R5618 f. 184v · https://de-crypt.org/decrypt-web/RecordsView/5618", WORDS_184V),
        ("R5620-190r", "190r_", "# R5620 f. 190r · https://de-crypt.org/decrypt-web/RecordsView/5620", WORDS_190R),
    ]:
        toks, q_cnt = load_doc(prefix)
        dec_lines.append(header)
        by_line = {}
        for lbl, c, g, cor in toks:
            v = key[c]
            tok_s = ("{" + c + ":" + v + "}") if grades[c] == "M" else ("[" + v + "]" if (g or cor) else v)
            by_line.setdefault(lbl, []).append(tok_s)
        for lbl, items in by_line.items():
            dec_lines.append(f"{lbl}  {' '.join(items)}")

        pos = 0
        counts = Counter()
        gcounts = Counter()
        for w, cnt, note in wlist:
            sub = toks[pos : pos + cnt]
            pos += cnt
            decoded = "".join(key[c] for _, c, _, _ in sub)
            assert decoded.lower() == w.lower(), f"{name} mismatch at {w}: {decoded}"
            has_m = any(grades[c] == "M" for _, c, _, _ in sub)
            has_gut = any(g or cor for _, _, g, cor in sub)
            st = "hole_hapax" if has_m else ("hole_gutter" if has_gut else "sure")
            marked = "".join(
                (key[c] if (key[c].startswith("[") and key[c].endswith("]")) else f"[{key[c]}]")
                if (grades[c] == "M" or g or cor)
                else key[c]
                for _, c, g, cor in sub
            ).replace("][", "")
            counts[st] += 1
            gcounts[st] += cnt
            all_rows.append((name, sub[0][0], " ".join(c for _, c, _, _ in sub), decoded, marked, w, st, note))
        assert pos == len(toks), f"{name}: word sum {pos} != {len(toks)}"
        tot_w, tot_g = len(wlist), len(toks)
        strict_w, strict_g = counts["sure"], gcounts["sure"]
        ed_w, ed_g = counts["sure"] + counts["hole_gutter"], gcounts["sure"] + gcounts["hole_gutter"]
        print(
            f"{name}: {strict_w}/{tot_w} ({100*strict_w/tot_w:.2f}%) strict sure words, "
            f"{strict_g}/{tot_g} ({100*strict_g/tot_g:.2f}%) groups; "
            f"editorial (incl. gutter): {ed_w}/{tot_w} ({100*ed_w/tot_w:.2f}%); "
            f"holes={counts['hole_gutter']} gutter + {counts['hole_hapax']} hapax; q_nulls={q_cnt}"
        )

    (HERE / "decryption.txt").write_text("\n".join(dec_lines) + "\n")
    ledger = ["doc\tline\tgroups\tdecoded\tmarked_reading\tword\tstatus\tnote"]
    ledger.extend("\t".join(r) for r in all_rows)
    (HERE / "words.tsv").write_text("\n".join(ledger) + "\n")


# Adapter for docs/_replay.py (maintainers, 1 January 2027)
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "key.tsv", "transcription": "transcription.txt", "reading": "reading.md"}


def mechanical():
    key, _grades = load_key()
    out = []
    for label, prefix, wlist in (("R5618-184v", "184v_", WORDS_184V), ("R5620-190r", "190r_", WORDS_190R)):
        toks, _ = load_doc(prefix)
        words, pos = [], 0
        for _w, cnt, _note in wlist:
            words.append([(c, key[c]) for _, c, _, _ in toks[pos:pos + cnt]])
            pos += cnt
        out.append((label, words))
    return out


def reading():
    text = (HERE / "reading.md").read_text(encoding="utf-8")
    out = {}
    for label, head in (("R5618-184v", "## R5618"), ("R5620-190r", "## R5620")):
        part = text.split(head, 1)[1].split("### Italian", 1)[1].split("### English", 1)[0]
        out[label] = part.split("*(Cleartext", 1)[0]
    return out


if __name__ == "__main__":
    replay()
