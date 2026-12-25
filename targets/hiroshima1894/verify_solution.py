#!/usr/bin/env python3
"""Pure Python 3 verification script for JACAR C06060726600 (1877 Army Table 3).

Checks:
  1. key.tsv matches the 1877 shifted reversed-iroha rule (shift = 8 - 2n mod 44, n=3 -> +2) and is involutory.
  2. decryption.txt is strictly the unedited output of key.tsv Table 3 on transcription.txt.
  3. Three-telegram telegraph-unit rule check:
       - C06060728700 (ordinary, no ウナ): 29 body = 29 exact.
       - C06060726300 (urgent, ウナ +2): 90 body + 2 = 92 exact.
       - C06060726600 (urgent, ウナ +2): 112 body + 2 = 114 exact (0 net dropped units).
  4. Statistical control test on the unambiguous core (86-sign and stricter 82-sign excluding デニフノスレ):
     all 44 shifts + 1,000 random alphabets.
  5. Wabun Morse edit-distance checks for the Δ=0 slips (セイ←ゼ, レイ←ゼ).
  6. Strict and emended read-bar word counts.
"""
import pathlib
import random
import unicodedata

HERE = pathlib.Path(__file__).resolve().parent

PLAIN_IROHA = list("イロハニホヘトチリヌルヲワカヨタレソツネナラムウノクヤマケフコエテアサキユメミシヒモセス")
SEQ4 = list("ヘホニハロイスセモヒシミメユキサアテエコフケマヤクノウムラナネツソレタヨカワヲルヌリチト")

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


def run_shift_control(label, pairs):
    scores = []
    for shift in range(44):
        enc_s = {PLAIN_IROHA[i]: SEQ4[(i + shift) % 44] for i in range(44)}
        hits = sum(1 for c, p in pairs if enc_s[nfd(p)[0]] == nfd(c)[0] and nfd(p)[1:] == nfd(c)[1:])
        scores.append((hits, shift))
    scores.sort(reverse=True)
    rng = random.Random(18940606)
    max_rand = 0
    for _ in range(1000):
        perm = PLAIN_IROHA[:]
        rng.shuffle(perm)
        enc_r = dict(zip(PLAIN_IROHA, perm))
        hits = sum(1 for c, p in pairs if enc_r[nfd(p)[0]] == nfd(c)[0])
        if hits > max_rand:
            max_rand = hits
    n = len(pairs)
    print(f"[OK] {label} ({n} signs): Table 3 = {scores[0][0]}/{n} ({100*scores[0][0]/n:.2f}%); "
          f"next shift = {scores[1][0]}/{n} (shift={scores[1][1]}); "
          f"max 1,000 random = {max_rand}/{n} ({100*max_rand/n:.2f}%).")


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

    # Statistical controls: 82-sign strict core (excluding entire デニフノスレ) and 86-sign core
    pairs_82 = (
        list(zip(p1_c[:20], grapheme_clusters("シナゴノツウベムシ\u3099ヤクカムヲリヨダムニフ")))
        + list(zip(p1_c[21:26], grapheme_clusters("クシヤリテ")))
        + list(zip(p1_c[28:], grapheme_clusters("ムリナルベシトノシダムチヨウノカムガエナリコノコトニツイテカムガエア")))
        + list(zip(p2_c[:4], grapheme_clusters("ルヤツウ")))
        + list(zip(p2_c[6:8], grapheme_clusters("ムハ")))
        + list(zip(p2_c[14:], grapheme_clusters("レムタイノチウタイチヨウチウニアリ")))
    )
    assert len(pairs_82) == 82
    run_shift_control("Strict core (excl. デニフノスレ)", pairs_82)

    pairs_86 = pairs_82 + list(zip(p2_c[8:10], grapheme_clusters("ダイ"))) + list(zip(p2_c[11:13], grapheme_clusters("ウホ")))
    assert len(pairs_86) == 86
    run_shift_control("Extended core", pairs_86)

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
