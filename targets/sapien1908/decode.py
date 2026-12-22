"""Deterministic decoder and verification check for targets/sapien1908 (catalogue 11494).

Decodes both part-cipher telegrams sent by Comandante Miguel Sapien from Palomas (16 July 1908,
PDF p. 109) and La Ascension (18-20 July 1908, PDF p. 114) to Gen. Jose Maria de la Vega in
Chihuahua (AHSEDENA exp. XI/481.4/14710), verifying consistency between ciphertext.txt and
texts/T{1,2}_transcription.txt.
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent

EXPECTED = [
    'creonoa',
    'contrabando',
    'armaspor',
    'porquela',
    'teneno[125]oraqui',
    'lodepalomas',
    'notiene',
]


def load_key():
    key = {}
    for ln in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        parts = ln.split('\t')
        if len(parts) >= 2:
            key[parts[0].strip()] = parts[1].strip()
    return key


def extract_runs(path):
    txt = path.read_text(encoding='utf-8')
    return [m.group(1).split() for m in re.finditer(r'\[([0-9\s]+)\]', txt)]


def main():
    key = load_key()
    t1_runs = extract_runs(HERE / 'texts' / 'T1_transcription.txt')
    t2_runs = extract_runs(HERE / 'texts' / 'T2_transcription.txt')
    all_runs = t1_runs + t2_runs
    ct_runs = [ln.split() for ln in (HERE / 'ciphertext.txt').read_text(encoding='utf-8').splitlines() if ln.strip()]
    assert all_runs == ct_runs, "ciphertext.txt mismatch vs T1+T2 transcriptions"

    total = sum(len(r) for r in all_runs)
    distinct = len({t for r in all_runs for t in r})
    decoded = []
    for i, r in enumerate(all_runs, 1):
        dec = ''.join(key.get(t, f'[{t}]') for t in r)
        decoded.append(dec)
        tag = f"T1 R{i}" if i <= len(t1_runs) else f"T2 R{i-len(t1_runs)}"
        print(f"{tag} ({len(r):2d}): {dec}")

    mapped = sum(1 for r in all_runs for t in r if t in key)
    print(f"\nTotal: {len(all_runs)} runs, {total} groups, {distinct} distinct; mapped {mapped}/{total} ({mapped/total*100:.2f}%)")
    assert decoded == EXPECTED, f"Decoded mismatch:\n got: {decoded}\n exp: {EXPECTED}"
    print("CHECK OK: all 7 runs (64/65 groups mapped; 125 is merged telegraph group for s+p in 'tenemos por').")


if __name__ == '__main__':
    main()
