"""Deterministic decoder and verification check for targets/corona1871 (catalogue 11475).

Decodes all three part-cipher telegrams sent by Gen. Ramon Corona to the Minister of War
(Dec 1871 - Jan 1872, AHSEDENA exp. 10846 pp. 31-32, 36 and exp. 9288 p. 22) using key.tsv,
and verifies consistency between ciphertext.txt and texts/T{1,2,3}_transcription.txt.
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent

EXPECTED = [
    'aesiliara[80]',
    'seiscientos[143]',
    'esteno',
    '[184]',
    '[193]',
    'personalmentemarcho',
    'fortificar[173]',
    'ausiliara[80]',
    'mil[143]',
    'cuerpostres',
    'once',
    '[142]',
    'rifles',
    'adarmes',
    'templar',
    'mueyes',
    'soldar',
    'cibre',
    'disparar',
    'isauta',
    '[184]medicenhoy[80]',
    'eoentranaquidispersos[62]ochoacontramachaa[184]guerrasufriomuchadispersiin',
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
    all_runs = []
    tags = []
    for tname in ('T1', 'T2', 'T3'):
        rs = extract_runs(HERE / 'texts' / f'{tname}_transcription.txt')
        for j, r in enumerate(rs, 1):
            all_runs.append(r)
            tags.append(f'{tname} R{j:02d}')
    ct_runs = [ln.split() for ln in (HERE / 'ciphertext.txt').read_text(encoding='utf-8').splitlines() if ln.strip()]
    assert all_runs == ct_runs, f"ciphertext.txt ({len(ct_runs)}) != transcriptions ({len(all_runs)})"

    total = sum(len(r) for r in all_runs)
    mapped = sum(1 for r in all_runs for t in r if t in key)
    distinct = len({t for r in all_runs for t in r})
    decoded = []
    for tag, r in zip(tags, all_runs):
        dec = ''.join(key.get(t, f'[{t}]') for t in r)
        decoded.append(dec)
        print(f"{tag} ({len(r):2d}): {dec}")

    print(f"\nTotal: {len(all_runs)} runs, {total} groups, {distinct} distinct; letter-key mapped {mapped}/{total} ({mapped/total*100:.2f}%)")
    assert decoded == EXPECTED, f"Decoded mismatch:\n got: {decoded}\n exp: {EXPECTED}"
    print("CHECK OK: all 22 runs (204/216 letter groups mapped; 12 tokens are 7 open nomenclator codewords).")


if __name__ == '__main__':
    main()
