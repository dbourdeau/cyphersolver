"""Deterministic decoder and verification check for targets/sapien1908 (catalogue 11494).

Decodes both catalogue 11494 target telegrams sent by Comandante Miguel Sapien from Palomas
(16 July 1908, PDF p. 109) and La Ascension (18-20 July 1908, PDF p. 114) to Gen. Jose Maria
de la Vega in Chihuahua (AHSEDENA exp. XI/481.4/14710), plus the glossed 13 July 1908 key-evidence
telegram on PDF p. 100, verifying consistency across ciphertext.txt and texts/*.txt.
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent

EXPECTED_TARGET = [
    'creonoa',
    'contrabando',
    'armaspor',
    'porquela',
    'tenemo[125]oraqui',
    'lodepalomas',
    'notiene',
]

EXPECTED_P100 = [
    'tardesal',
    'tresparti',
]


def load_key():
    key = {}
    for ln in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
        parts = ln.split('\t')
        if len(parts) >= 2:
            key[parts[0].strip()] = parts[1].strip()
    return key


def extract_runs(path):
    lines = [ln for ln in path.read_text(encoding='utf-8').splitlines() if not ln.lstrip().startswith('#')]
    txt = '\n'.join(lines)
    return [m.group(1).split() for m in re.finditer(r'\[([0-9\s]+)\]', txt)]


def main():
    key = load_key()
    t1_runs = extract_runs(HERE / 'texts' / 'T1_transcription.txt')
    t2_runs = extract_runs(HERE / 'texts' / 'T2_transcription.txt')
    p100_runs = extract_runs(HERE / 'texts' / 'p100_key_evidence.txt')
    all_runs = t1_runs + t2_runs
    ct_runs = [ln.split() for ln in (HERE / 'ciphertext.txt').read_text(encoding='utf-8').splitlines() if ln.strip()]
    assert all_runs == ct_runs, "ciphertext.txt mismatch vs T1+T2 transcriptions"

    t1_toks = [t for r in t1_runs for t in r]
    t2_toks = [t for r in t2_runs for t in r]
    p100_toks = [t for r in p100_runs for t in r]
    total = len(t1_toks) + len(t2_toks)
    distinct = len(set(t1_toks) | set(t2_toks))

    decoded = []
    for i, r in enumerate(all_runs, 1):
        dec = ''.join(key.get(t, f'[{t}]') for t in r)
        decoded.append(dec)
        tag = f"T1 R{i}" if i <= len(t1_runs) else f"T2 R{i-len(t1_runs)}"
        print(f"{tag} ({len(r):2d}): {dec}")

    p100_dec = [''.join(key.get(t, f'[{t}]') for t in r) for r in p100_runs]
    for i, (r, d) in enumerate(zip(p100_runs, p100_dec), 1):
        print(f"p100 R{i} ({len(r):2d}): {d}")

    mapped = sum(1 for r in all_runs for t in r if t in key)
    print(f"\nTarget T1+T2: {len(all_runs)} runs, {total} groups (T1={len(t1_toks)}/{len(set(t1_toks))} dist, T2={len(t2_toks)}/{len(set(t2_toks))} dist), {distinct} distinct; mapped {mapped}/{total} ({mapped/total*100:.2f}%)")
    print(f"Key evidence p. 100: {len(p100_toks)} groups, {len(set(p100_toks))} distinct; key.tsv entries={len(key)}")
    assert decoded == EXPECTED_TARGET, f"Decoded mismatch:\n got: {decoded}\n exp: {EXPECTED_TARGET}"
    assert p100_dec == EXPECTED_P100, f"p. 100 mismatch:\n got: {p100_dec}\n exp: {EXPECTED_P100}"
    print("CHECK OK: all 7 target runs (64/65 exact Spanish letters; only 125 merged s+p unmapped) + p. 100 key evidence (17/17) verified.")


if __name__ == '__main__':
    main()
