"""Deterministic replay and validator adapter for memmingen1918_walter (cat 5457, HCPortal 926).

Usage:
    python3 targets/memmingen1918_walter/replay.py          # verify decryption.txt and counts
    python3 targets/memmingen1918_walter/replay.py --write  # regenerate decryption.txt
"""
import csv
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent
DOCS = ('memmingen1918_walter',)
DIVIDED = False
POLYPHONY = {}
SOURCES = {
    'key': ['key.tsv'],
    'transcription': ['transcription.txt'],
    'reading': ['reading_lines.tsv'],
}


def load_key():
    out = {}
    with (ROOT / 'key.tsv').open(encoding='utf-8') as f:
        for row in csv.DictReader(f, delimiter='\t'):
            out[row['code']] = row['plain']
    return out


def load_lines():
    out = []
    for raw in (ROOT / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        s = raw.strip()
        if not s or s.startswith('#'):
            continue
        out.append(s)
    return out


def decode_token(tok, key):
    # Preserve trailing punctuation
    m = re.match(r'^([A-Za-z0-9]+)([.,!?;:]*)$', tok)
    if not m:
        return tok
    body, punct = m.groups()
    res = []
    for ch in body:
        if ch in key:
            res.append(key[ch])
        elif ch.lower() in key and key[ch.lower()] == ch.lower():
            res.append(ch)
        else:
            res.append(ch)
    return ''.join(res) + punct


def mechanical():
    key = load_key()
    lines = load_lines()
    runs = []
    for line in lines:
        pairs = []
        for tok in line.split():
            pairs.append((tok, decode_token(tok, key)))
        runs.append(pairs)
    return [('memmingen1918_walter', runs)]


def reading():
    rows = list(csv.DictReader((ROOT / 'reading_lines.tsv').open(encoding='utf-8'), delimiter='\t'))
    text = ' '.join(r['reading'].replace('{', '').replace('}', '') for r in rows)
    return {'memmingen1918_walter': text}


def render_decryption():
    key = load_key()
    lines = load_lines()
    out = []
    for line in lines:
        out.append(' '.join(decode_token(tok, key) for tok in line.split()))
    return '\n'.join(out) + '\n'


def main():
    rendered = render_decryption()
    dec_path = ROOT / 'decryption.txt'
    if '--write' in sys.argv[1:]:
        dec_path.write_text(rendered, encoding='utf-8')
        print(f'wrote {dec_path.name} ({len(rendered.splitlines())} lines)')
        return 0
    if not dec_path.exists():
        print(f'MISSING {dec_path.name}', file=sys.stderr)
        return 1
    actual = dec_path.read_text(encoding='utf-8')
    if actual != rendered:
        print('MISMATCH between decryption.txt and mechanical replay', file=sys.stderr)
        return 1
    tokens = [tok for line in load_lines() for tok in line.split()]
    key = load_key()
    digit_keys = {k: v for k, v in key.items() if k.isdigit()}
    print(f'OK: {len(load_lines())} lines, {len(tokens)} cipher words, {len(digit_keys)} digit mappings, decryption.txt reproduces byte-for-byte')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
