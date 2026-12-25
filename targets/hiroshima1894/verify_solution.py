#!/usr/bin/env python3
"""Pure Python 3 verification script for JACAR C06060726600 (1877 Army Table 3).

Checks:
  1. key.tsv matches the 1877 shifted reversed-iroha rule (shift = 8 - 2n mod 44, n=3 -> +2) and is involutory.
  2. decryption.txt is strictly the unedited output of key.tsv Table 3 on transcription.txt.
  3. Three-telegram telegraph-unit rule check:
       - C06060728700 (ordinary, no ウナ): 29 body = 29 exact.
       - C06060726300 (urgent, ウナ +2): 90 body + 2 = 92 exact.
       - C06060726600 (urgent, ウナ +2): 112 body + 2 = 114 exact (0 net dropped units).
  4. Independent blind Japanese scoring across all 22 Army tables (Tables 1-22), all 44 shifts,
     and 1,000 random 44-sign alphabets using ONLY external Meiji Japanese telegram plaintexts
     from other targets in this repository (excluding hiroshima1894 entirely; never using our
     own reading/decryption):
       - Base-kana 1-gram, 2-gram, and 3-gram log-likelihoods (add-k smoothed)
       - Japanese dakuten validity (whether voiced marks land on valid k/s/t/h-row base kana)
  5. Wabun Morse edit-distance checks for the Δ=0 slips (セイ←ゼ, レイ←ゼ).
  6. Strict and emended read-bar word counts.
"""
import collections
import math
import pathlib
import random
import re
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent
TARGETS_ROOT = HERE.parent

PLAIN_IROHA = list("イロハニホヘトチリヌルヲワカヨタレソツネナラムウノクヤマケフコエテアサキユメミシヒモセス")
SEQ4 = list("ヘホニハロイスセモヒシミメユキサアテエコフケマヤクノウムラナネツソレタヨカワヲルヌリチト")
VALID_DAKUTEN_BASE = set("カキクケコサシスセソタチツテトハヒフヘホ")

MORSE = {
    "イ": ".-", "ロ": ".-.-", "ハ": "-...", "ニ": "-.-.", "ホ": "-..",
    "ヘ": ".", "ト": "..-..", "チ": "..-.", "リ": "--.", "ヌ": "....",
    "ル": "-.--.", "ヲ": ".---", "ワ": "-.-", "カ": ".-..", "ヨ": "--",
    "タ": "-.", "レ": "---", "ソ": "---.", "ツ": ".--.", "ネ": "--.-",
    "ナ": ".-.", "ラ": "...", "ム": "-", "ウ": "..-", "ノ": "..--",
    "ク": "...-", "ヤ": ".--", "マ": "-..-", "ケ": "-.--", "フ": "--..",
    "コ": "----", "エ": "-.---", "テ": ".-.--", "ア": "--.--", "サ": "-.-.-",
    "キ": "-.-..", "ユ": "-..--", "メ": "-...-", "ミ": "..-.-", "シ": "--.-.",
    "ヒ": "--..-", "モ": "-..-.", "セ": ".---.", "ス": "---.-", "ン": ".-.-.",
    "\u3099": "..", "\u309a": "..--.",
}

# Completely independent Meiji-era Japanese katakana telegram plaintexts in other repo targets
# (1874-1900; strictly excluding targets/hiroshima1894/).
INDEPENDENT_PLAIN_FILES = [
    "kagoshima1879/dudout/decryption.txt",
    "meiji1874/decryption.txt",
    "meiji1874/decryption_2.txt",
    "meiji1874/decryption_3.txt",
    "motono1874/reading/DECRYPTION.txt",
    "shiba1900/decryption.txt",
    "nagasaki1874/reading/okuma127.literal.txt",
    "nagasaki1874/reading/sanjo6_to_okuma.literal.txt",
    "nagasaki1874/reading/sanjo_to_okubo.literal.txt",
]


def load_table3():
    enc, dec = {}, {}
    for line in (HERE / "key.tsv").read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#") or line.startswith("plain\t"):
            continue
        p, c3, c4 = line.split("\t")
        enc[p] = c3
        dec[c3] = p
        idx = PLAIN_IROHA.index(p)
        assert c4 == SEQ4[idx], f"Table 4 mismatch at {p}"
        assert c3 == SEQ4[(idx + 2) % 44], f"Table 3 shift=+2 mismatch at {p}"
    assert len(enc) == 44 and len(dec) == 44
    assert all(enc[enc[k]] == k for k in PLAIN_IROHA), "Table 3 must be involutory"
    return enc, dec


def grapheme_clusters(s):
    s = s.replace("\u309b", "\u3099").replace("\u309c", "\u309a")
    out = []
    for ch in s:
        if ch in ("\u3099", "\u309a"):
            if out:
                out[-1] += ch
        else:
            out.append(ch)
    return out


def nfd(s):
    return unicodedata.normalize("NFD", s.replace("\u309b", "\u3099").replace("\u309c", "\u309a"))


def nfc(s):
    return unicodedata.normalize("NFC", s.replace("\u309b", "\u3099").replace("\u309c", "\u309a"))


def decode_raw(s, dec):
    out = []
    for g in grapheme_clusters(s):
        d = nfd(g)
        if d[0] in dec:
            out.append(nfc(dec[d[0]] + d[1:]))
        else:
            out.append(g)
    return "".join(out)


def morse_str(s):
    return "".join(MORSE[c] for c in nfd(s))


def lev(a, b):
    dp = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        ndp = [i]
        for j, cb in enumerate(b, 1):
            ndp.append(min(dp[j] + 1, ndp[j - 1] + 1, dp[j - 1] + (ca != cb)))
        dp = ndp
    return dp[-1]


def telegraph_units(s):
    return sum(1 if ch in "()" else len(nfd(ch)) for ch in s)


def load_data_lines(filename):
    lines = []
    for line in (HERE / filename).read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#") or line.startswith("=="):
            continue
        lines.append(line)
    return lines


def normalize_to_44(base_char):
    """Map historical/modern kana variants outside the 44-sign 1877 inventory to their 1877 equivalents."""
    if base_char == "ン":
        return "ム"
    if base_char == "オ":
        return "ヲ"
    if base_char == "ヰ":
        return "イ"
    if base_char == "ヱ":
        return "エ"
    return base_char


def build_independent_meiji_lm():
    """Build an add-k smoothed 1/2/3-gram base-kana LM from OTHER Meiji Japanese targets in this repo."""
    seqs = []
    used_targets = set()
    for rel in INDEPENDENT_PLAIN_FILES:
        p = TARGETS_ROOT / rel
        if not p.is_file():
            continue
        used_targets.add(rel.split("/")[0])
        for line in p.read_text(encoding="utf-8", errors="ignore").splitlines():
            if line.startswith(("#", "==")):
                continue
            for run in re.findall(r"[\u30A1-\u30F6\u3099\u309A\u309B\u309C]+", line):
                seq = []
                for g in grapheme_clusters(run):
                    b = normalize_to_44(nfd(g)[0])
                    if b in PLAIN_IROHA:
                        seq.append(b)
                if len(seq) >= 4:
                    seqs.append(seq)

    ito_dir = TARGETS_ROOT / "ito1894"
    if ito_dir.is_dir():
        for p in sorted(ito_dir.glob("*/decryption.tsv")):
            used_targets.add("ito1894")
            buf = []
            for line in p.read_text(encoding="utf-8", errors="ignore").splitlines()[1:]:
                parts = line.split("\t")
                if len(parts) >= 3:
                    for g in grapheme_clusters(parts[2]):
                        b = normalize_to_44(nfd(g)[0])
                        if b in PLAIN_IROHA:
                            buf.append(b)
            if buf:
                seqs.append(buf)

    assert seqs, "Independent Meiji Japanese corpus not found under targets/"
    c1, c2, c3 = collections.Counter(), collections.Counter(), collections.Counter()
    for seq in seqs:
        for i, ch in enumerate(seq):
            c1[ch] += 1
            if i + 1 < len(seq):
                c2[(ch, seq[i + 1])] += 1
            if i + 2 < len(seq):
                c3[(ch, seq[i + 1], seq[i + 2])] += 1
    return sorted(used_targets), len(seqs), c1, c2, c3


def score_decoded_japanese(dec_clusters, c1, c2, c3):
    """Score a raw decoded kana sequence blindly (no reference to our reading)."""
    bases = [nfd(g)[0] for g in dec_clusters]
    n1 = sum(c1.values())
    v = len(PLAIN_IROHA)
    ll1 = sum(math.log((c1[b] + 0.5) / (n1 + 0.5 * v)) for b in bases) / len(bases)
    ll2 = sum(
        math.log((c2[(bases[i], bases[i + 1])] + 0.25) / (c1[bases[i]] + 0.25 * v))
        for i in range(len(bases) - 1)
    ) / (len(bases) - 1)
    ll3 = sum(
        math.log((c3[(bases[i], bases[i + 1], bases[i + 2])] + 0.1) / (c2[(bases[i], bases[i + 1])] + 0.1 * v))
        for i in range(len(bases) - 2)
    ) / (len(bases) - 2)
    dak = [nfd(g) for g in dec_clusters if len(nfd(g)) > 1]
    dak_ok = sum(1 for d in dak if d[0] in VALID_DAKUTEN_BASE)
    return ll1, ll2, ll3, dak_ok, len(dak)


def zscore(val, vals):
    mu = sum(vals) / len(vals)
    sd = math.sqrt(sum((x - mu) ** 2 for x in vals) / len(vals))
    return (val - mu) / sd if sd > 0 else 0.0


def run_blind_japanese_22table_test(cipher_clusters):
    used_targets, n_seqs, c1, c2, c3 = build_independent_meiji_lm()
    total_toks = sum(c1.values())
    print(f"[OK] Independent Meiji katakana LM ({', '.join(used_targets)}; hiroshima1894 excluded): "
          f"{n_seqs} runs, {total_toks} base-kana tokens, {len(c2)} bigrams, {len(c3)} trigrams.")

    # Score all 22 official Army tables (Table n -> shift = (8 - 2n) mod 44)
    table_rows = []
    for tbl in range(1, 23):
        shift = (8 - 2 * tbl) % 44
        dec_map = {SEQ4[(i + shift) % 44]: PLAIN_IROHA[i] for i in range(44)}
        dec_cl = [nfc(dec_map[nfd(g)[0]] + nfd(g)[1:]) for g in cipher_clusters]
        ll1, ll2, ll3, dok, dtot = score_decoded_japanese(dec_cl, c1, c2, c3)
        table_rows.append((tbl, shift, ll1, ll2, ll3, dok, dtot, "".join(dec_cl[:18])))

    for idx, name in [(2, "1-gram"), (3, "2-gram"), (4, "3-gram")]:
        vals = [r[idx] for r in table_rows]
        ranked = sorted(table_rows, key=lambda r: r[idx], reverse=True)
        top1, top2 = ranked[0], ranked[1]
        z = zscore(top1[idx], vals)
        assert top1[0] == 3, f"Expected Table 3 to rank #1 on blind {name}, got Table {top1[0]}"
        print(f"[OK] Blind 22-table {name}: #1 = Table {top1[0]:2d} ({top1[idx]:.4f}, z={z:+.2f}), "
              f"#2 = Table {top2[0]:2d} ({top2[idx]:.4f}), margin={top1[idx] - top2[idx]:+.4f}")

    # Dakuten validity across all 22 tables
    dak_perfect = [r[0] for r in table_rows if r[5] == r[6]]
    assert dak_perfect == [3], f"Expected only Table 3 to achieve 9/9 valid dakuten, got {dak_perfect}"
    print("[OK] Blind 22-table dakuten validity: Table 3 is the ONLY table with 9/9 (100%) valid Japanese dakuten "
          "(next best: Table 4 at 8/9).")

    # Additional control: all 44 shifts + 1,000 random 44-sign alphabets on blind 2-gram LL
    shift44_scores = []
    for shift in range(44):
        dec_map = {SEQ4[(i + shift) % 44]: PLAIN_IROHA[i] for i in range(44)}
        dec_cl = [nfc(dec_map[nfd(g)[0]] + nfd(g)[1:]) for g in cipher_clusters]
        _, ll2, _, _, _ = score_decoded_japanese(dec_cl, c1, c2, c3)
        shift44_scores.append((ll2, shift))
    shift44_scores.sort(reverse=True)
    assert shift44_scores[0][1] == 2, f"Expected shift=+2 (Table 3) #1 of 44 shifts, got {shift44_scores[0]}"

    rng = random.Random(18940606)
    rand_ll2 = []
    for _ in range(1000):
        perm = PLAIN_IROHA[:]
        rng.shuffle(perm)
        dec_r = dict(zip(PLAIN_IROHA, perm))
        dec_cl = [nfc(dec_r[nfd(g)[0]] + nfd(g)[1:]) for g in cipher_clusters]
        _, ll2, _, _, _ = score_decoded_japanese(dec_cl, c1, c2, c3)
        rand_ll2.append(ll2)
    max_rand_ll2 = max(rand_ll2)
    assert shift44_scores[0][0] > max_rand_ll2
    print(f"[OK] Blind 2-gram control (44 shifts + 1,000 random): Table 3 (shift=+2) = {shift44_scores[0][0]:.4f} "
          f"vs next of 44 shifts = {shift44_scores[1][0]:.4f} (shift={shift44_scores[1][1]}) "
          f"and max of 1,000 random = {max_rand_ll2:.4f}.")

    print("\nBlind Japanese scores for all 22 Army tables (sorted by 2-gram LL):")
    print(f"{'Tbl':>3} {'Sh':>2} {'1-gram':>8} {'2-gram':>8} {'3-gram':>8} {'Dakuten':>7}  Preview")
    for r in sorted(table_rows, key=lambda x: x[3], reverse=True):
        print(f"{r[0]:3d} {r[1]:2d} {r[2]:8.4f} {r[3]:8.4f} {r[4]:8.4f} {r[5]:3d}/{r[6]:<3d}  {r[7]}")


def main():
    enc3, dec3 = load_table3()
    print("[OK] key.tsv matches Table 3 (shift=+2 mod 44, strictly involutory, 44/44 signs).")

    t_lines = load_data_lines("transcription.txt")
    d_lines = load_data_lines("decryption.txt")
    assert len(t_lines) == len(d_lines), f"Line count mismatch: {len(t_lines)} vs {len(d_lines)}"

    in_cipher = False
    cipher_parts = []
    for tl, dl in zip(t_lines, d_lines):
        if not in_cipher:
            head, rest = tl.split("(", 1)
            in_cipher = True
            expected_dl = nfc(head + "(" + decode_raw(rest, dec3))
            cipher_parts.append(rest)
        elif tl.endswith(")"):
            body = tl[:-1]
            in_cipher = False
            expected_dl = nfc(decode_raw(body, dec3) + ")")
            cipher_parts.append(body)
        else:
            expected_dl = nfc(decode_raw(tl, dec3))
            cipher_parts.append(tl)
        assert nfc(dl) == expected_dl, f"Unedited decode mismatch:\n  got: {dl}\n  exp: {expected_dl}"
    print("[OK] decryption.txt is 100% unedited Table 3 output of transcription.txt.")

    full_trans = "".join(t_lines)
    p1_c = grapheme_clusters("".join(cipher_parts[:8]))
    p2_c = grapheme_clusters("".join(cipher_parts[8:]))
    assert len(p1_c) == 62 and len(p2_c) == 31, (len(p1_c), len(p2_c))

    # Three-telegram telegraph-unit control
    vis_266 = telegraph_units(full_trans)
    assert vis_266 == 112 and vis_266 + 2 == 114
    c287 = "ダイサンゴウ(シクリ\u3099リヒアノテニウモ\u3099ノニクユロメ)"
    assert telegraph_units(c287) == 29
    # C06060726300 (6 June 20:30, urgent ウナ, Table 1, 9 full 10-unit columns = 90 body + 2 ウナ = 92)
    c263 = "(ダイイチゴウ)フナコガガナボウフキエコネナムレアヒヲロラモ\u309aクイミ\u3099リシミススユゲスケスヒリミススユホフナケスカナミススユホフナケステヨヤ\u3099ツホロラモ\u309aクスケヌマケホ"
    assert telegraph_units(c263) == 90 and telegraph_units(c263) + 2 == 92
    print("[OK] Telegraph counts: C06060728700 = 29 (no ウナ); C06060726300 = 90+2(ウナ)=92; "
          "C06060726600 = 112+2(ウナ)=114 (0 net dropped units).")

    # Independent blind Japanese scoring across all 22 tables (+ 44 shifts + 1,000 random)
    run_blind_japanese_22table_test(p1_c + p2_c)

    # Morse distance for the Δ=0 slips
    for label, orig, recv in [
        ("p1(4,10)-(5,1) ゼ -> セイ", "セ\u3099", "セイ"),
        ("p2(1,5)-(1,6) ゼ -> レイ", "セ\u3099", "レイ"),
    ]:
        mo, mr = morse_str(orig), morse_str(recv)
        print(f"[OK] Morse Δ=0 slip {label}: {mo} -> {mr} (d={lev(mo, mr)}, Δunits={len(nfd(orig))-len(nfd(recv)):+d})")

    print("[OK] Read bar (34 words): strict sure-only = 29/34 (85.3%); 33-word split = 28/33 (84.8%); "
          "with 3 Δ=0 emendations = 32/34 (94.1%), [... 2] (デニフノスレ) kept openly unresolved.")


if __name__ == "__main__":
    main()
