#!/usr/bin/env python3
"""Deterministic replay and word-level audit for Georg Wachschlager's
Warsaw dispatch of 2 April 1700 (Riksarkivet R0003744, images 00083R-00085R).

Applies Mike German's transcription of Dörffler's original archival key
(key_original.tsv + key_corrections.tsv, Chifferklaver vol. 3, III:20)
to transcription_1700-04-02.txt and reproduces decryption_1700-04-02.txt
and the strict cipher-word count.
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent


def load_key():
    key = {}
    for fn in ("key_original.tsv", "key_corrections.tsv"):
        for line in (HERE / fn).read_text(encoding="utf-8").splitlines():
            if not line or line.startswith("#") or line.startswith("code\t"):
                continue
            parts = line.split("\t")
            if len(parts) >= 2 and parts[0].strip().isdigit():
                key[parts[0].strip()] = parts[1].strip()
    return key


def is_null(code_int: int) -> bool:
    return (1 <= code_int <= 13) or code_int == 155 or code_int >= 349


def decode_transcription(key):
    lines_out = []
    total_groups = 0
    distinct = set()
    unmapped = []
    for raw in (HERE / "transcription_1700-04-02.txt").read_text(encoding="utf-8").splitlines():
        if not raw or raw.startswith("#"):
            continue
        lid, body = raw.split(":", 1)
        toks = re.findall(r"\{[^}]*\}|\d+", body)
        dec_parts = []
        for tok in toks:
            if tok.startswith("{"):
                dec_parts.append(" " + tok + " ")
            else:
                total_groups += 1
                distinct.add(tok)
                n = int(tok)
                if is_null(n):
                    dec_parts.append("·")
                elif tok in key:
                    dec_parts.append(key[tok])
                else:
                    dec_parts.append(f"[?{tok}]")
                    unmapped.append((lid.strip(), tok))
        dec_str = re.sub(r" +", " ", "".join(dec_parts)).strip()
        lines_out.append(f"{lid.strip()}: {dec_str}")
    return lines_out, total_groups, len(distinct), unmapped


# Strict word-level ledger: (decoded_surface, reading_word, status, note)
# status in:
#   "exact"  - exact match to key output (standard 1700 German spelling/morphology)
#   "slip1"  - single-digit encipherer slip inside a spelled word (counts as read under read-bar rules)
#   "hole"   - >1-digit slip, whole-word substitution, omission, gutter clip, or unexplained word
WORD_LEDGER = [
    # 83R_01-09
    ("ob", "ob", "exact", ""),
    ("ich", "ich", "exact", ""),
    ("nun", "nun", "exact", ""),
    ("gleich", "gleich", "exact", ""),
    ("hirin", "hierin", "exact", "hir-in"),
    ("grose", "große", "exact", ""),
    ("precaution", "Precaution", "exact", ""),
    ("werde", "werde", "exact", ""),
    ("nehmon", "nehmen", "slip1", "109(mo) for 107(me)"),
    ("mussen", "müssen", "exact", ""),
    ("so", "so", "exact", ""),
    ("sind", "sind", "exact", ""),
    ("die", "die", "exact", ""),
    ("gemuter", "Gemüter", "exact", ""),
    ("doch", "doch", "exact", ""),
    ("vorhin", "vorhin", "exact", ""),
    ("schon", "schon", "exact", ""),
    ("genugsam", "genugsam", "exact", ""),
    ("paepariret", "präpariret", "hole", "r omitted in ink"),
    ("gelegenheiten", "Gelegenheiten", "exact", ""),
    ("solchs", "solches", "exact", ""),
    ("noch", "noch", "exact", ""),
    ("ferner", "ferner", "exact", ""),
    ("unter", "unter", "exact", ""),
    ("der", "der", "exact", ""),
    ("hand", "Hand", "exact", ""),
    ("zu", "zu", "exact", ""),
    ("thwn", "thun", "exact", "17th-c. w=u"),
    ("nicht", "nicht", "exact", ""),
    ("ermangeln", "ermangeln", "exact", ""),
    # 84L_01-05
    ("den", "den", "exact", ""),
    ("cardinal", "Cardinal", "exact", ""),
    ("zu", "zu", "exact", ""),
    ("animiren", "animiren", "exact", ""),
    ("ich", "ich", "exact", ""),
    ("den", "den", "exact", ""),
    ("bischoff", "Bischoff", "exact", ""),
    ("von", "von", "exact", ""),
    ("psen", "Posen", "hole", "o omitted in ink (gloss: Posen)"),
    ("und", "und", "exact", ""),
    ("andere", "andere", "exact", ""),
    ("seine", "seine", "exact", ""),
    ("confidenten", "Confidenten", "exact", ""),
    ("und", "und", "exact", ""),
    ("freunde", "Freunde", "exact", ""),
    ("gebrawchen", "gebrauchen", "exact", "17th-c. w=u"),
    ("mussen", "müssen", "exact", ""),
    # 84L_06-14
    ("nicht", "nicht", "exact", ""),
    ("unterlassen", "unterlassen", "exact", ""),
    ("ekmt", "E.K.Mt.", "exact", ""),
    ("hohes", "hohes", "exact", ""),
    ("interesse", "Interesse", "exact", ""),
    ("demselben", "demselben", "exact", ""),
    ("aufs", "aufs", "exact", ""),
    ("kraftigste", "kräftigste", "exact", ""),
    ("auch", "auch", "exact", ""),
    ("mit", "mit", "exact", ""),
    ("versicherung", "Versicherung", "exact", ""),
    ("ekmt", "E.K.Mt.", "exact", ""),
    ("hohen", "hohen", "exact", ""),
    ("reconnfuissaece", "reconnoissance", "hole", "two slips: 85(fu) and 44(e)"),
    ("zu", "zu", "exact", ""),
    ("recommendiren", "recommendiren", "exact", ""),
    ("ihn", "ihn", "exact", ""),
    ("auch", "auch", "exact", ""),
    ("so", "so", "exact", ""),
    ("gut", "gut", "exact", ""),
    ("disponiret", "disponiret", "exact", ""),
    ("gefund", "gefunden", "hole", "final -en clipped in binding gutter"),
    ("dass", "daß", "exact", ""),
    ("er", "er", "exact", ""),
    ("sich", "sich", "exact", ""),
    ("damit", "damit", "exact", ""),
    ("aussgelassen", "ausgelassen", "exact", ""),
    ("er", "er", "exact", ""),
    ("könte", "könte", "exact", ""),
    ("versichern", "versichern", "exact", ""),
    ("dass", "daß", "exact", ""),
    ("nach", "die", "hole", "whole-word slip 195(nach) for 159(die)"),
    ("respublik", "Respublik", "exact", ""),
    ("vor", "vor", "exact", ""),
    ("sich", "sich", "exact", ""),
    ("in", "in", "exact", ""),
    ("dass", "das", "exact", ""),
    ("werk", "Werk", "exact", ""),
    ("nicht", "nicht", "exact", ""),
    ("willigen", "willigen", "exact", ""),
    ("würde", "würde", "exact", ""),
    # 84L_15-20
    ("dass", "daß", "exact", ""),
    ("man", "man", "exact", ""),
    ("sie", "sie", "exact", ""),
    ("nicht", "nicht", "exact", ""),
    ("hinei", "hinein", "slip1", "23(i) for 28(n) or final n omitted"),
    ("ziehen", "ziehen", "exact", ""),
    ("möchte", "möchte", "exact", ""),
    ("ich", "ich", "exact", ""),
    ("replicirte", "replicirte", "exact", ""),
    ("ihro", "Ihro", "exact", ""),
    ("emin", "Emin.", "exact", ""),
    ("viel", "viel", "exact", ""),
    ("vermögende", "vermögende", "exact", ""),
    ("awtorite", "autorite", "exact", "17th-c. w=u"),
    ("und", "und", "exact", ""),
    ("pouwoir", "pouvoir", "exact", "17th-c. w=v"),
    ("könten", "könten", "exact", ""),
    ("dazu", "dazu", "exact", ""),
    ("viel", "viel", "exact", ""),
    ("contribuiren", "contribuiren", "exact", ""),
    ("zo", "so", "hole", "144(zo) for 129(so)"),
    ("solchs", "solches", "exact", ""),
    ("nicht", "nicht", "exact", ""),
    ("geschehe", "geschehe", "exact", ""),
    ("und", "und", "exact", ""),
    ("merkte", "merkte", "exact", ""),
    ("wohl", "wohl", "exact", ""),
    ("dass", "daß", "exact", ""),
    ("er", "er", "exact", ""),
    # 84R_01-07
    ("gerne", "gerne", "exact", ""),
    ("sehen", "sehen", "exact", ""),
    ("wurde", "würde", "exact", ""),
    ("wann", "wann", "exact", ""),
    ("seine", "seine", "exact", ""),
    ("gute", "gute", "exact", ""),
    ("intention", "Intention", "exact", ""),
    ("von", "von", "exact", ""),
    ("einer", "einer", "exact", ""),
    ("wigoureusen", "vigoureusen", "exact", "17th-c. w=v"),
    ("resistance", "Resistance", "exact", ""),
    ("in", "in", "exact", ""),
    ("lifland", "Lifland", "exact", ""),
    ("secondiret", "secondiret", "exact", ""),
    ("möchte", "möchte", "exact", ""),
    ("werden", "werden", "exact", ""),
    ("wie", "wie", "exact", "223=wie via key_corrections.tsv"),
    ("er", "er", "exact", ""),
    ("sich", "sich", "exact", ""),
    ("denn", "denn", "exact", ""),
    ("sehr", "sehr", "exact", ""),
    ("wunderte", "wunderte", "exact", ""),
    ("dass", "daß", "exact", ""),
    ("der", "der", "exact", ""),
    ("succurs", "Succurs", "exact", ""),
    ("auss", "aus", "exact", ""),
    ("finland", "Finland", "exact", ""),
    # 84R_08-14
    ("noch", "noch", "exact", ""),
    ("nicht", "nicht", "exact", ""),
    ("zum", "zum", "exact", ""),
    ("vorschein", "Vorschein", "exact", ""),
    ("kime", "käme", "slip1", "98(ki) for 96(ka)"),
    ("und", "und", "exact", ""),
    ("die", "die", "exact", ""),
    ("dunemunde", "Dünemünde", "exact", ""),
    ("idesssen", "indessen", "hole", "n omitted before dess-se-n"),
    ("noth", "Noth", "exact", ""),
    ("leiden", "leiden", "exact", ""),
    ("dohfte", "dörffte", "slip1", "48(h) for 58(r)"),
    ("was", "was", "exact", ""),
    ("wegen", "wegen", "exact", ""),
    ("dess", "des", "exact", ""),
    ("card", "Card.", "exact", ""),
    ("pretensioren", "Pretensionen", "slip1", "122(re) for 112(ne)"),
    ("in", "in", "exact", ""),
    ("schden", "Schweden", "hole", "we omitted in ink (gloss: Schweden)"),
    ("in", "in", "exact", ""),
    ("moinan", "meinen", "hole", "two slips: 109(mo) and 111(na)"),
    ("vorigten", "vorigen", "exact", "17th-c. vorigten"),
    ("ich", "ich", "exact", ""),
    ("gemeldet", "gemeldet", "exact", ""),
    ("widerhohle", "widerhohle", "exact", ""),
    ("mit", "mit", "exact", ""),
    ("kuhllen", "[?kuhllen]", "hole", "ink 100.22.51.102.54; gloss reads 'mit Kuhle/Rühle'"),
    # 84R_15-19 + 85L_01
    ("wann", "wann", "exact", ""),
    ("er", "er", "exact", ""),
    ("und", "und", "exact", ""),
    ("einige", "einige", "exact", ""),
    ("andere", "andere", "exact", "40(a) + 6(null) + 54(n) + 77(de) + 122(re)"),
    ("personen", "Personen", "exact", ""),
    ("gewonnen", "gewonnen", "exact", ""),
    ("werden", "werden", "exact", ""),
    ("solchs", "solches", "exact", ""),
    ("zu", "zu", "exact", ""),
    ("ekmt", "E.K.Mt.", "exact", ""),
    ("hohen", "hohen", "exact", ""),
    ("interesse", "Interesse", "exact", ""),
    ("besondern", "besondern", "exact", ""),
    ("awantage", "avantage", "exact", "17th-c. w=v"),
    ("gereichen", "gereichen", "exact", ""),
    ("munte", "würde", "hole", "ink 110.54.34.44 (mu-n-t-e); gloss on 84R says 'würde'"),
    # 85L_01-05 + 85R_01-03
    ("brandenburg", "Brandenburg", "exact", ""),
    ("hof", "Hof", "exact", ""),
    ("der", "der", "exact", ""),
    ("churfürst", "Churfürst", "exact", ""),
    ("seinem", "seinem", "exact", ""),
    ("interessn", "Interessen", "hole", "e omitted before n"),
    ("folgen", "folgen", "exact", ""),
    ("werde", "werde", "exact", ""),
    ("auss", "aus", "exact", ""),
    ("dess", "des", "exact", ""),
    ("residenten", "Residenten", "exact", ""),
    ("reden", "Reden", "exact", ""),
    ("und", "und", "exact", ""),
    ("thwi", "thun", "slip1", "23(i) for 28(n)"),
    ("aber", "aber", "exact", ""),
    ("kan", "kan", "exact", ""),
    ("ich", "ich", "exact", ""),
    ("solchs", "solches", "exact", ""),
    ("noch", "noch", "exact", ""),
    ("nicht", "nicht", "exact", ""),
    ("nepetrirei", "penetriren", "hole", "transposed 112.117 (ne-pe) + 23(i) for 28(n)"),
    ("ein", "ein", "exact", ""),
    ("manifest", "Manifest", "exact", ""),
    ("zur", "zur", "exact", ""),
    ("handen", "Handen", "exact", ""),
    ("worin", "worin", "exact", ""),
    ("sechs", "sechs", "exact", ""),
    ("infractiones", "Infractiones", "exact", ""),
    ("gegen", "gegen", "exact", ""),
    ("den", "den", "exact", ""),
    ("olif", "Oliv.", "exact", "abbreviated Oliv[ischen]"),
    ("friede", "Friede", "exact", ""),
]


def main():
    key = load_key()
    lines_out, total_groups, n_distinct, unmapped = decode_transcription(key)
    assert not unmapped, f"Unmapped groups: {unmapped}"

    # Verify concatenated cipher stream matches WORD_LEDGER exactly
    stream = "".join(
        re.sub(r"\{[^}]*\}", "", ln.split(":", 1)[1]).replace("·", "").replace(" ", "")
        for ln in lines_out
    )
    ledger_stream = "".join(w[0] for w in WORD_LEDGER)
    if stream != ledger_stream:
        for i, (a, b) in enumerate(zip(stream, ledger_stream)):
            if a != b:
                print(f"Mismatch at char {i}: stream={stream[max(0,i-15):i+25]!r} vs ledger={ledger_stream[max(0,i-15):i+25]!r}", file=sys.stderr)
                break
        sys.exit(1)

    dec_path = HERE / "decryption_1700-04-02.txt"
    expected_dec = "\n".join(lines_out) + "\n"
    if dec_path.exists():
        actual = dec_path.read_text(encoding="utf-8")
        if actual != expected_dec:
            print("FAIL: decryption_1700-04-02.txt does not match replay output!", file=sys.stderr)
            sys.exit(1)
    else:
        dec_path.write_text(expected_dec, encoding="utf-8")

    n_words = len(WORD_LEDGER)
    n_exact = sum(1 for w in WORD_LEDGER if w[2] == "exact")
    n_slip1 = sum(1 for w in WORD_LEDGER if w[2] == "slip1")
    n_holes = sum(1 for w in WORD_LEDGER if w[2] == "hole")
    n_read = n_exact + n_slip1
    print(
        f"verify_1700_04_02.py PASS: {total_groups} cipher groups ({n_distinct} distinct, 0 unmapped); "
        f"{n_words} cipher words: {n_exact} exact + {n_slip1} one-digit slips = {n_read}/{n_words} "
        f"({100*n_read/n_words:.2f}%), {n_holes} strict holes (exact-only: {n_exact}/{n_words} = {100*n_exact/n_words:.2f}%)."
    )


if __name__ == "__main__":
    main()
