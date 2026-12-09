#!/usr/bin/env python3
"""Décodage mécanique par la clé GARV..1.1.4 f. 44r (gelée).
Usage : decode.py CLE.tsv TRANSCRIPTION.txt JOUR [D|R]
Les lignes '#' sont ignorées ; les segments [CLAIR: …] sont recopiés tels quels ;
le reste est chiffré : 'll' chiffré = une unité ; '?' -> '?'. Les tirets (groupes de 10) sont ignorés (flux continu).
En R : chaque mot chiffré (séparé par espaces/tirets) est renversé APRÈS décodage."""
import re, sys

def load_key(path):
    rows = [l.rstrip('\n').split('\t') for l in open(path, encoding='utf-8') if l.strip() and not l.startswith('#')]
    days = rows[0][1:]
    inv = {d: {} for d in days}
    for r in rows[1:]:
        for d, c in zip(days, r[1:]):
            inv[d][c] = r[0]
    return inv

def units(s):
    out, i = [], 0
    while i < len(s):
        if s[i:i+2] == 'll':
            out.append('ll'); i += 2
        else:
            out.append(s[i]); i += 1
    return out

def decode_cipher(s, table):
    return ''.join(table.get(u, '?') if u.isalpha() else u for u in units(s))

def main():
    key, tr, day = sys.argv[1], sys.argv[2], sys.argv[3]
    rev = len(sys.argv) > 4 and sys.argv[4] == 'R'
    table = load_key(key)[day]
    for line in open(tr, encoding='utf-8'):
        if line.startswith('#'):
            continue
        parts = re.split(r'(\[CLAIR:[^\]]*\])', line.rstrip('\n'))
        out = []
        for p in parts:
            if p.startswith('[CLAIR:'):
                out.append(p)
            elif p.strip():
                words = re.split(r'[\s]+', p.strip())
                dec = []
                for w in words:
                    flat = w.replace('-', '')
                    d = decode_cipher(flat, table)
                    dec.append(d[::-1] if rev else d)
                out.append(' '.join(dec))
        print(' '.join(out))

if __name__ == '__main__':
    main()
