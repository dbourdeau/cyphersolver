"""Deterministic replay and check for targets/cervantes1885 (DLI.2.333.1, Cervantes two-digit key).

Replays all eight dot-joined two-digit cipher runs of DLI.2.333.1 against key_cervantes_2digit.tsv,
verifies that ciphertext.txt matches the eight runs in texts/DLI.2.333.1.txt, and reports both
total coverage (110/110 = 100.0%) and the subset of positions independently attested in the
translated sibling DLI.2.285.1 (59/110 = 53.6%).
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent

EXPECTED = [
    'danalgunaprueba',
    'aprehendasele',
    'leaestacapital',
    'informado',
    'esactitud',
    'haymeritos',
    'aprehenderal',
    'efectuarloconladebidareserva',
]


def load_key():
    key = {}
    for line in (HERE / 'key_cervantes_2digit.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        parts = line.split('\t')
        if len(parts) >= 4:
            key[parts[0].strip()] = (parts[1].strip(), parts[2].strip(), parts[3])
    return key


def runs():
    txt = (HERE / 'texts' / 'DLI.2.333.1.txt').read_text(encoding='utf-8')
    return [g.split('.') for g in re.findall(r'\d+(?:\.\d+){3,}', txt)]


def main():
    key = load_key()
    rs = runs()
    ct_lines = [ln.split() for ln in (HERE / 'ciphertext.txt').read_text(encoding='utf-8').splitlines() if ln.strip()]
    assert rs == ct_lines, f"ciphertext.txt mismatch vs texts/DLI.2.333.1.txt"

    total = sum(len(r) for r in rs)
    high = {c for c, (p, conf, ev) in key.items() if conf == 'high'}
    seeded = {c for c in high if '2.285.1' in key[c][2]}

    decoded = []
    for i, r in enumerate(rs, 1):
        dec = ''.join(key[t][0] if t in key else '?' for t in r)
        decoded.append(dec)
        print(f"R{i} ({len(r):2d}): {'.'.join(r)} -> {dec}")

    n_mapped = sum(1 for r in rs for t in r if t in key)
    n_high = sum(1 for r in rs for t in r if t in high)
    n_seed = sum(1 for r in rs for t in r if t in seeded)
    print(f"\nDLI.2.333.1: {len(rs)} runs, {total} two-digit groups, {len({t for r in rs for t in r})} distinct")
    print(f"positions mapped: {n_mapped}/{total} ({n_mapped/total*100:.1f}%)")
    print(f"positions graded high: {n_high}/{total} ({n_high/total*100:.1f}%)")
    print(f"positions independently attested in DLI.2.285.1: {n_seed}/{total} ({n_seed/total*100:.1f}%)")
    assert decoded == EXPECTED, f"Decoded mismatch:\n got: {decoded}\n exp: {EXPECTED}"
    print("runs read as words: 8 of 8 (100.0% — all 21 cipher words)")


if __name__ == '__main__':
    main()
