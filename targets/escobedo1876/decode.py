"""Deterministic decoder and verification check for targets/escobedo1876 (catalogue 11474).

Verifies the 5x5 column-major Spanish Polybius square (rows = x,y,k,b,z; cols = x,b,y,z,k;
alphabet = abcdefghijlmnñopqrstuvxyz; key table previously published by Roberto Narváez,
Historia Mexicana 65:2, 2015, pp. 866-869, for Escobedo's telegram of 17 March 1876):
  1. Raw decode of Run 1's pairs 1-8 and 10 reproduces all 9 of the 1876 Ministry clerk's
     interlinear pencil glosses ('r a e u e u e s', no gloss over 'yk', then 't').
  2. Restoring the single dropped 'z' at index 1 of Run 1 (and the trailing 'y' of 'zy'
     absorbed into the clear Spanish conjunction 'y') decodes Run 1 to
     'repararfortificaciondetampico' ('reparar fortificacion de Tampico').
  3. Raw decode of Run 2 (unshifted) decodes directly to 'necesario'.
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent

ALPH = "abcdefghijlmnñopqrstuvxyz"
ROWS = ['x', 'y', 'k', 'b', 'z']
COLS = ['x', 'b', 'y', 'z', 'k']


def load_key():
    key = {}
    for ln in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        parts = ln.split('\t')
        if len(parts) >= 2:
            key[parts[0].strip()] = parts[1].strip()
    return key


def build_square():
    sq = {}
    for i, ch in enumerate(ALPH):
        r, c = i % 5, i // 5
        sq[ROWS[r] + COLS[c]] = ch
    return sq


def main():
    key = load_key()
    sq = build_square()
    assert key == sq, "key.tsv does not match the 5x5 Polybius square definition"

    ct_runs = [ln.split() for ln in (HERE / 'ciphertext.txt').read_text(encoding='utf-8').splitlines() if ln.strip()]
    txt = (HERE / 'texts' / 'T1_transcription.txt').read_text(encoding='utf-8')
    tr_runs = [m.group(1).split() for m in re.finditer(r'\[([a-z\s]+)\]', txt)]
    assert ct_runs == tr_runs, "ciphertext.txt mismatch vs texts/T1_transcription.txt"
    r1, r2 = ct_runs

    # 1. Verify raw decode reproduces the 1876 Ministry clerk's 9 pencil glosses verbatim
    #    (pairs 1-8 -> 'raeueues', pair 9 'yk' has no pencil gloss, pair 10 'zz' -> 't')
    r1_raw = ''.join(key[p] for p in r1)
    glossed_9 = r1_raw[:8] + r1_raw[9]
    assert glossed_9 == 'raeueuest', f"Clerk gloss mismatch: {glossed_9}"
    print(f"R1 raw (28 pairs):       {r1_raw}")
    print(f"1876 clerk gloss (9):    {r1_raw[:8]} _ {r1_raw[9]}  [EXACT 9/9 MATCH; no gloss over pair 9 'yk']")

    # 2. Restore the single dropped 'z' after index 0 + trailing 'y' merged with 'y por creerlo'
    stream = ''.join(r1)
    restored_stream = stream[0] + 'z' + stream[1:] + 'y'
    r1_restored_pairs = [restored_stream[i:i+2] for i in range(0, len(restored_stream), 2)]
    r1_dec = ''.join(key[p] for p in r1_restored_pairs)
    assert r1_dec == 'repararfortificaciondetampico', f"Unexpected R1 decode: {r1_dec}"
    print(f"R1 restored (29 pairs):  {r1_dec}  (reparar fortificacion de Tampico)")

    # 3. Raw decode of Run 2 (unshifted)
    r2_dec = ''.join(key[p] for p in r2)
    assert r2_dec == 'necesario', f"Unexpected R2 decode: {r2_dec}"
    print(f"R2 raw (9 pairs):        {r2_dec}")

    print("\nCHECK OK: 37/37 ink pairs (5 cipher words, 2 with restored letters: reparar, Tampico) verified.")


if __name__ == '__main__':
    main()
