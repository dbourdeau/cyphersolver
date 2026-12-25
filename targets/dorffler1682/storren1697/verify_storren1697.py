#!/usr/bin/env python3
"""Deterministic replay and word-level audit for Resident Johan Henrik von Storren's
six enciphered dispatches from Warsaw to King Charles XII (May-October 1697,
Riksarkivet Diplomatica Polonica SE/RA/2115/I/21/107, R0003658).

Uses targets/dorffler1682/key.tsv and key_corrections.tsv byte-for-byte unchanged.
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
PARENT = HERE.parent


def load_key():
    key = {}
    for fn in ("key.tsv", "key_corrections.tsv"):
        for line in (PARENT / fn).read_text(encoding="utf-8").splitlines():
            if not line or line.startswith("#") or line.startswith("code\t"):
                continue
            parts = line.split("\t")
            if len(parts) >= 2 and parts[0].strip().isdigit():
                key[parts[0].strip()] = parts[1].strip()
    return key


def is_null(n: int) -> bool:
    return (1 <= n <= 13) or n == 155 or n >= 349


def decode_all(key):
    out_lines = []
    per_doc = {}
    tot = 0
    distinct = set()
    unmapped = []
    for raw in (HERE / "transcription_1697.txt").read_text(encoding="utf-8").splitlines():
        if not raw or raw.startswith("#"):
            continue
        lid, body = raw.split(":", 1)
        lid = lid.strip()
        doc = lid.split("_")[0]
        toks = re.findall(r"\{[^}]*\}|\d+", body)
        parts = []
        for tok in toks:
            if tok.startswith("{"):
                parts.append(" " + tok + " ")
            else:
                tot += 1
                distinct.add(tok)
                per_doc[doc] = per_doc.get(doc, 0) + 1
                n = int(tok)
                if is_null(n):
                    parts.append("·")
                elif tok in key:
                    parts.append(key[tok])
                else:
                    parts.append(f"[?{tok}]")
                    unmapped.append((lid, tok))
        s = re.sub(r" +", " ", "".join(parts)).strip()
        out_lines.append(f"{lid}: {s}")
    return out_lines, per_doc, tot, len(distinct), unmapped


# Strict word-level ledger: (doc, decoded_surface, reading_word, status, note)
WORD_LEDGER = [
    # D1 (25 May / 4 June 1697, 00030R-00031L)
    ("D1", "es", "es", "exact", ""),
    ("D1", "wird", "wird", "exact", "225=wir via key_corrections.tsv"),
    ("D1", "aber", "aber", "exact", ""),
    ("D1", "noch", "noch", "exact", ""),
    ("D1", "sehr", "sehr", "exact", ""),
    ("D1", "gezwfürsteifelt", "gezweifelt", "hole", "305(fürst) written as null inside gezweifelt"),
    ("D1", "ob", "ob", "exact", ""),
    ("D1", "es", "es", "exact", ""),
    ("D1", "rechter", "rechter", "exact", ""),
    ("D1", "ernst", "Ernst", "exact", ""),
    ("D1", "sey", "sey", "exact", ""),
    ("D1", "churfürst", "Churfürst", "exact", ""),
    ("D1", "von", "von", "exact", ""),
    ("D1", "beyern", "Beyern", "exact", ""),
    ("D1", "von", "von", "exact", ""),
    ("D1", "seiner", "seiner", "exact", ""),
    ("D1", "pretension", "Pretension", "exact", ""),
    ("D1", "noch", "noch", "exact", ""),
    ("D1", "nicht", "nicht", "exact", ""),
    ("D1", "desistiret", "desistiret", "exact", ""),
    ("D1", "von", "von", "exact", ""),
    ("D1", "der", "der", "exact", ""),
    ("D1", "königin", "Königin", "exact", ""),
    ("D1", "cron", "Cron-", "exact", ""),
    ("D1", "feldtherrn", "Feldtherrn", "exact", ""),
    ("D1", "appuyiret", "appuyiret", "exact", ""),
    ("D1", "zwey", "[?233]", "hole", "233=zwey in Dörffler key; Stockholm clerk glossed 'gemelte drey' (the said three)"),
    ("D1", "churfürsten", "Churfürsten", "exact", ""),
    ("D1", "von", "von", "exact", ""),
    ("D1", "brandenburg", "Brandenburg", "exact", ""),
    ("D1", "ambassadeur", "Ambassadeur", "exact", ""),
    ("D1", "sein", "sein", "exact", ""),
    ("D1", "herr", "Herr", "exact", ""),
    ("D1", "der", "der", "exact", ""),
    ("D1", "printz", "Printz", "exact", ""),
    ("D1", "conduitc", "Conduite", "slip1", "42(c) for 44(e)"),
    ("D1", "zernichtete", "zernichtete", "exact", ""),
    ("D1", "zu", "zu", "exact", ""),
    ("D1", "seinem", "seinem", "exact", ""),
    ("D1", "bsten", "besten", "hole", "e omitted/clipped at binding fold of 00031L"),
    ("D1", "gebauet", "gebauet", "exact", ""),
    # D2 (8 / 18 June 1697, 00037R, dated 00038L)
    ("D2", "die", "die", "exact", ""),
    ("D2", "beyde", "beyde", "exact", ""),
    ("D2", "feldtherrn", "Feldtherrn", "exact", ""),
    ("D2", "kesnen", "keinen", "slip1", "33(s) for 23(i)"),
    ("D2", "frantzöschhen", "frantzösischen", "hole", "ch-h-en spelling/slip"),
    ("D2", "könig", "König", "exact", ""),
    ("D2", "haben", "haben", "exact", ""),
    ("D2", "den", "den", "exact", ""),
    ("D2", "printz", "Printz", "exact", ""),
    ("D2", "von", "von", "exact", ""),
    ("D2", "neuburg", "Neuburg", "exact", ""),
    ("D2", "teutsche", "Teutsche", "exact", ""),
    ("D2", "der", "der", "exact", ""),
    ("D2", "cardinal", "Cardinal", "exact", ""),
    ("D2", "excipillet", "excipiret", "hole", "52(ll) for 58(r)"),
    ("D2", "vor", "vor", "exact", ""),
    ("D2", "dass", "das", "exact", ""),
    ("D2", "könig", "Königl.", "exact", ""),
    ("D2", "dess", "des", "hole", "158(dess) before e-haus (for Königliche Haus)"),
    ("D2", "ehaus", "Haus", "hole", "leading e from Königliche"),
    ("D2", "declalliret", "declariret", "hole", "52(ll) for 58(r)"),
    # D3 (15 / 25 June 1697 [writer wrote 1679], 00051L)
    ("D3", "gedachtes", "gedachtes", "exact", ""),
    ("D3", "scheiben", "Schreiben", "hole", "r omitted in ink"),
    ("D3", "supprimiret", "supprimiret", "exact", "60 partially at gutter"),
    ("D3", "werden", "werden", "exact", ""),
    ("D3", "cronmarschal", "Cronmarschal", "exact", ""),
    ("D3", "part", "Part", "exact", ""),
    ("D3", "dawo", "davon", "hole", "final n omitted (w=v)"),
    ("D3", "geben", "geben", "exact", ""),
    ("D3", "lassen", "lassen", "exact", ""),
    ("D3", "printzig", "printzig", "exact", ""),
    ("D3", "frantzösch", "frantzösch", "exact", "22 at gutter"),
    ("D3", "gehalxen", "gehalten", "slip1", "63(x) for 60(t)"),
    ("D3", "wirdt", "wirdt", "exact", ""),
    # D4 (3 / 13 August 1697, 00083L, dated 00084L — COMPLETELY BARE, zero glosses)
    ("D4", "bischoff", "Bischoff", "exact", ""),
    ("D4", "von", "von", "exact", ""),
    ("D4", "passau", "Passau", "exact", ""),
    ("D4", "kayserlichen", "Kayserlichen", "exact", ""),
    ("D4", "ambassadeur", "Ambassadeur", "exact", ""),
    # D5 (24 August / 3 September 1697, 00101R-00102L)
    ("D5", "des", "des", "exact", ""),
    ("D5", "churfürstlichen", "Churfürstlichen", "exact", ""),
    ("D5", "brandenburgischen", "Brandenburgischen", "exact", ""),
    ("D5", "hofes", "Hofes", "exact", ""),
    ("D5", "zu", "zu", "exact", ""),
    ("D5", "pohlen", "Pohlen", "exact", ""),
    ("D5", "er", "einer", "hole", "165(er) where Stockholm clerk glossed 165.112.35.44.28 as 'zur neuen'"),
    ("D5", "neuen", "neuen", "exact", ""),
    ("D5", "wahl", "Wahl", "exact", ""),
    ("D5", "margrafen", "Margrafen", "exact", ""),
    ("D5", "ton", "von", "slip1", "34(t) for 36(v/w) or 211(von)"),
    ("D5", "baden", "Baden", "exact", ""),
    ("D5", "das", "das", "exact", ""),
    ("D5", "konigeliche", "Königliche", "exact", "ko-ni-ge-lich-e"),
    ("D5", "hauss", "Haus", "exact", ""),
    ("D5", "printz", "Printz", "exact", ""),
    ("D5", "iacob", "Jacob", "exact", ""),
    ("D5", "printz", "Printz", "exact", ""),
    ("D5", "alexander", "Alexander", "exact", ""),
    ("D5", "portiret", "portiret", "exact", ""),
    ("D5", "gewehsen", "gewesen", "exact", ""),
    ("D5", "emictione", "electione", "hole", "108(mi) for 102(le)"),
    ("D5", "ires", "eines", "hole", "49.122.33 (i-re-s) for eines"),
    ("D5", "tertii", "tertii", "exact", ""),
    ("D5", "hof", "Hof", "exact", ""),
    ("D5", "churfursten", "Churfürsten", "exact", ""),
    ("D5", "von", "von", "exact", ""),
    ("D5", "sachsen", "Sachsen", "exact", ""),
    ("D5", "interesse", "Interesse", "exact", ""),
    ("D5", "zum", "zum", "exact", ""),
    ("D5", "hochsten", "höchsten", "exact", ""),
    ("D5", "ange", "ange[le]gen", "hole", "le omitted before 87.28 (ge-n)"),
    ("D5", "gen", "[le]gen", "hole", "continuation of ange[le]gen"),
    ("D5", "seyn", "seyn", "exact", ""),
    ("D5", "churbrandenburggischen", "Churbrandenburgischen", "exact", "doubled g from 261+88(gi)"),
    ("D5", "ministri", "Ministri", "exact", ""),
    ("D5", "assistance", "Assistance", "exact", ""),
    # D6 (8 / 18 October 1697, 00132L)
    ("D6", "der", "der", "exact", ""),
    ("D6", "qrintz", "Printz", "slip1", "31(q) for 30(p)"),
    ("D6", "zehen", "de", "hole", "241(zehen) written where gloss reads de"),
    ("D6", "conti", "Conti", "exact", ""),
    ("D6", "den", "den", "exact", ""),
    ("D6", "vorzug", "Vorzug", "exact", ""),
    ("D6", "gewinnen", "gewinnen", "exact", ""),
    ("D6", "sollte", "sollte", "exact", ""),
]


def main():
    key = load_key()
    out_lines, per_doc, tot, n_distinct, unmapped = decode_all(key)
    assert not unmapped, f"Unmapped groups: {unmapped}"

    # Verify concatenated stream per doc
    for doc in ("D1", "D2", "D3", "D4", "D5", "D6"):
        stream = "".join(
            re.sub(r"\{[^}]*\}", "", ln.split(":", 1)[1]).replace("·", "").replace(" ", "")
            for ln in out_lines
            if ln.startswith(doc + "_")
        )
        ledger = "".join(w[1] for w in WORD_LEDGER if w[0] == doc)
        if stream != ledger:
            for i, (a, b) in enumerate(zip(stream, ledger)):
                if a != b:
                    print(f"Mismatch in {doc} at {i}: stream={stream[max(0,i-10):i+20]!r} vs ledger={ledger[max(0,i-10):i+20]!r}", file=sys.stderr)
                    break
            print(f"Lengths {doc}: stream={len(stream)} ledger={len(ledger)}", file=sys.stderr)
            sys.exit(1)

    dec_path = HERE / "decryption_1697.txt"
    expected = "\n".join(out_lines) + "\n"
    if dec_path.exists():
        if dec_path.read_text(encoding="utf-8") != expected:
            print("FAIL: decryption_1697.txt mismatch", file=sys.stderr)
            sys.exit(1)
    else:
        dec_path.write_text(expected, encoding="utf-8")

    # Summary stats overall & per doc
    for doc in ("D1", "D2", "D3", "D4", "D5", "D6"):
        ws = [w for w in WORD_LEDGER if w[0] == doc]
        ex = sum(1 for w in ws if w[3] == "exact")
        s1 = sum(1 for w in ws if w[3] == "slip1")
        ho = sum(1 for w in ws if w[3] == "hole")
        print(f"  {doc}: {per_doc[doc]:3d} groups, {len(ws):2d} words: {ex} exact + {s1} slip1 = {ex+s1}/{len(ws)} ({100*(ex+s1)/len(ws):.1f}%), {ho} holes")
    n = len(WORD_LEDGER)
    ex = sum(1 for w in WORD_LEDGER if w[3] == "exact")
    s1 = sum(1 for w in WORD_LEDGER if w[3] == "slip1")
    ho = sum(1 for w in WORD_LEDGER if w[3] == "hole")
    print(f"verify_storren1697.py PASS: {tot} groups ({n_distinct} distinct, 0 unmapped); {n} cipher words: {ex} exact + {s1} slip1 = {ex+s1}/{n} ({100*(ex+s1)/n:.2f}%), {ho} strict holes.")


if __name__ == "__main__":
    main()
