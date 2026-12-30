"""Apply key.tsv to transcription.txt for columbus1916/quiroga_1916-01-21 (N1987), write decryption.txt / reading.md / validation.tsv, and check counts.

Usage:
    python decode.py           writes decryption.txt, reading.md, and validation.tsv
    python decode.py --check   verifies outputs, words.tsv, key structure, and prints counts
"""
import csv, pathlib, re, sys, unicodedata

H = pathlib.Path(__file__).resolve().parent
DOC = "317_1 p. 119"
ALPH = "abcdefghijklmnopqrstuvwxyz"


def text(name):
    return (H / name).read_text(encoding="utf-8")


def rows(name):
    return list(csv.DictReader([l for l in text(name).splitlines() if l[:1] != "#"], delimiter="\t"))


def key():
    return {r["cipher"]: r["plain"] for r in rows("key.tsv")}


def verify_key_rule(K):
    assert len(K) == 100, "Expected 100 mapped codes (rows 1-4 of columbus1916 T2), got %d" % len(K)
    for i in range(26):
        c1 = "%02d" % (i + 1)
        c2 = "%02d" % (i + 27)
        c3 = "%02d" % (i + 53)
        assert K[c1] == ALPH[(12 + i) % 26], (c1, K[c1])
        assert K[c2] == ALPH[(8 + i) % 26], (c2, K[c2])
        assert K[c3] == ALPH[(20 + i) % 26], (c3, K[c3])
    for i in range(22):
        n = 79 + i
        c4 = "00" if n == 100 else "%02d" % n
        assert K[c4] == ALPH[(10 + i) % 26], (c4, K[c4])


def body():
    parts = re.split(r"^@(.+)$", text("transcription.txt"), flags=re.M)[1:]
    return "\n".join(l for l in dict(zip(parts[0::2], parts[1::2]))[DOC].strip("\n").split("\n") if l[:1] != "#")


def segments():
    s = body().replace("\n", " ")
    s = re.sub(r"\}\s*\{", " ", s)
    return [(p[:1] == "{", p[1:-1] if p[:1] == "{" else p) for p in re.split(r"(\{[^}]*\})", s) if p.strip()]


def units():
    return [u for c, p in segments() if not c for u in p.split()]


def fold(s):
    return "".join(c for c in unicodedata.normalize("NFD", s.lower()) if "a" <= c <= "z")


def words():
    return rows("words.tsv")


def out(nums, K):
    return "".join(fold(K.get(u, "?")) or "?" for u in nums.split())


def make_decryption(K):
    parts = []
    for c, p in segments():
        if c:
            parts.append("{" + p + "}")
        else:
            parts.append("".join(fold(K.get(u, "?")) or "?" for u in p.split()))
    return (
        "# Mechanical output of key.tsv (columbus1916 T2 disk: rows M, I, U, K) on transcription.txt (317_1 p. 119), unedited. { } = in clear on the sheet.\n"
        + " ".join(parts)
        + "\n"
    )


def make_reading():
    W = words()
    cipher_str = " ".join(w["reading"] for w in W)
    return (
        "# Lt. Col. A. López Manzano (H. Veracruz) to Lt. Col. A. Quiroga (La Antigua), 21 January 1916\n\n"
        "Source: AHSEDENA, Fondo Operaciones Militares, exp. XI/481.5/317 t. 1, PDF p. 119 (stamped 114, penciled 106).\n"
        "Clear Spanish on the typed sheet is in roman; deciphered text is in **bold**.\n\n"
        "H. Veracruz á 21 de Enero de 1916.\n\n"
        "C. Tte.-Cnel. A. Quiroga, Jefe de Estado Mayor, La Antigua.\n\n"
        "Sus telegramas de hoy. Mañana se manda lo que pide V.E.; esta tarde debió salir Cnel. Sánchez. **"
        + cipher_str
        + "** Gral. Palacios. Hasta la fecha sin novedad.\n\n"
        "Atentamente lo saludo.\n\n"
        "El Tte. Cnel. Jefe de E.M., A. López Manzano.\n"
    )


def make_validation(K):
    lines = [
        "# model: es-modern",
        "# source: words.tsv (23 mapped tokens across 317_1 p. 119 under columbus1916 T2 disk M, I, U, K)",
        "# note: generated mechanically by decode.py from key.tsv and words.tsv",
    ]
    for w in words():
        for u in w["cipher"].split():
            if u in K:
                lines.append("%s\t%s" % (u, fold(K[u])))
            else:
                lines.append("%s\t?" % u)
    return "\n".join(lines) + "\n"


def main():
    check = "--check" in sys.argv
    K = key()
    verify_key_rule(K)
    if not check:
        (H / "decryption.txt").write_text(make_decryption(K), encoding="utf-8")
        (H / "reading.md").write_text(make_reading(), encoding="utf-8")
        (H / "validation.tsv").write_text(make_validation(K), encoding="utf-8")
        print("Wrote decryption.txt, reading.md, and validation.tsv")
    else:
        assert text("decryption.txt") == make_decryption(K), "decryption.txt differs"
        assert text("reading.md") == make_reading(), "reading.md differs"
        assert text("validation.tsv") == make_validation(K), "validation.tsv differs"
        W = words()
        us = units()
        assert [u for w in W for u in w["cipher"].split()] == us, "words.tsv mismatch"
        for w in W:
            o, r = out(w["cipher"], K), w["reading"]
            if w["status"] == "read":
                assert o == fold(r) and "[" not in r, (w, o)
            else:
                assert w["status"] == "hole" and "[" in r, (w, o)
        n_tot = len(W)
        n_read = sum(1 for w in W if w["status"] == "read")
        n_hole = sum(1 for w in W if w["status"] == "hole")
        n_map = sum(1 for u in us if u in K)
        print("columbus1916/quiroga_1916-01-21 (%s): %d groups (%d mapped = %.1f%%); %d/%d cipher words read (%.1f%%), %d holes." % (
            DOC, len(us), n_map, 100.0 * n_map / len(us), n_read, n_tot, 100.0 * n_read / n_tot, n_hole
        ))


if __name__ == "__main__":
    main()
