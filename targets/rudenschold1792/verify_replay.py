#!/usr/bin/env python3
"""Deterministic replay and verification script for targets/rudenschold1792.

Applies key_full.tsv strictly token-by-token to transcription/adjudicated_no97.txt,
writes decryption_no97.txt (or verifies it matches with --check), and checks the
frozen holdout manifest (verification/MANIFEST_v1.sha256).
"""
import argparse, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent.parent


def load_key(path):
    key = {}
    for line in path.read_text(encoding='utf-8').splitlines():
        line = line.strip()
        if not line or line.startswith('#') or line.startswith('code\t'):
            continue
        parts = line.split('\t')
        code, val = parts[0].strip(), parts[1].strip()
        assert code not in key, f'Duplicate code {code}'
        key[code] = val
    return key


def decode_lines(trans_path, key):
    out = [
        '# Mechanical token-by-token decryption of Magdalena Rudenschold to G. M. Armfelt, 21 Dec 1792 (N:o 97)',
        '# Source: transcription/adjudicated_no97.txt decoded strictly with key_full.tsv (348 codes).',
        '# Clear text from the manuscript is enclosed in {braces}; open codes remain [code].',
    ]
    total = decoded = 0
    open_codes = {}
    for raw in trans_path.read_text(encoding='utf-8').splitlines():
        if not raw.strip() or raw.startswith('#'):
            continue
        parts = raw.split()
        lbl, toks = parts[0], parts[1:]
        row = []
        for tok in toks:
            if re.fullmatch(r'\d{3,4}', tok):
                total += 1
                if tok in key:
                    decoded += 1
                    row.append(key[tok])
                else:
                    row.append(f'[{tok}]')
                    open_codes[tok] = open_codes.get(tok, 0) + 1
            else:
                row.append('{' + tok + '}')
        out.append(f'{lbl:8s} ' + ' '.join(row))
    return '\n'.join(out) + '\n', total, decoded, open_codes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--write', action='store_true', help='Write decryption_no97.txt')
    args = ap.parse_args()

    key = load_key(HERE / 'key_full.tsv')
    dec_text, total, decoded, open_codes = decode_lines(HERE / 'transcription' / 'adjudicated_no97.txt', key)
    dec_path = HERE / 'decryption_no97.txt'
    if args.write:
        dec_path.write_text(dec_text, encoding='utf-8', newline='\n')
    else:
        existing = dec_path.read_text(encoding='utf-8') if dec_path.exists() else ''
        if existing != dec_text:
            sys.exit('FAIL: decryption_no97.txt does not match deterministic replay (run with --write)')

    # Also verify frozen MANIFEST_v1.sha256
    sys.path.insert(0, str(ROOT / 'tools' / 'holdout'))
    import freeze
    if not freeze.verify(str(HERE / 'verification' / 'MANIFEST_v1.sha256'), quiet=True):
        sys.exit('FAIL: verification/MANIFEST_v1.sha256 check failed')

    pct = 100.0 * decoded / total if total else 0.0
    print(f'OK: key_full.tsv ({len(key)} codes), adjudicated_no97.txt ({total} code groups), '
          f'decoded {decoded}/{total} ({pct:.2f}%), open codes: {sorted(open_codes.items())}')
    print('OK: verification/MANIFEST_v1.sha256 intact.')


if __name__ == '__main__':
    main()
