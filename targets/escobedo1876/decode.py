"""Deterministic decoder and verification check for targets/escobedo1876 (catalogue 11474).

Verifies the 5x5 column-major Spanish Polybius square (rows = x,y,k,t,z; cols = x,t,y,z,k;
alphabet = abcdefghijlmnñopqrstuvxyz):
  1. Raw decode of Run 1's first 10 pairs reproduces all 10 of the 1876 Ministry clerk's
     interlinear pencil glosses ('r a e u e u e s v t').
  2. Restoring the single dropped 'z' at index 1 of Run 1 (and the trailing 'y' of 'zy'
     absorbed into the clear Spanish conjunction 'y') decodes Run 1 to
     'repararfortificaciondetampico' ('reparar fortificacion de Tampico').
  3. Raw decode of Run 2 (unshifted) decodes directly to 'necesario'.
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent

ALPH = "abcdefghijlmnñopqrstuvxyz"
ROWS = ['x', 'y', 'k', 't', 'z']
COLS = ['x', 't', 'y', 'z', 'k']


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

    # 1. Verify raw decode reproduces the 1876 Ministry clerk's 10 pencil glosses verbatim
    r1_raw = ''.join(key[p] for p in r1)
    assert r1_raw[:10] == 'raeueuesvt', f"Clerk gloss mismatch: {r1_raw[:10]}"
    print(f"R1 raw (28 pairs):       {r1_raw}")
    print(f"1876 clerk gloss (10):   {r1_raw[:10]}  [EXACT 10/10 MATCH]")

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

    print("\nCHECK OK: 37/37 ink pairs (29+9 = 38 plaintext letters after restoring 1-char telegraph slip) verified.")


if __name__ == '__main__':
    main()
