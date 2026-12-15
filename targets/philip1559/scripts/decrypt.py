"""Mechanical decryption: key_cifrario_b.tsv applied glyph by glyph to transcription.txt, nothing corrected.
Usage (from the target folder): python3 scripts/decrypt.py key_cifrario_b.tsv transcription.txt > decryption_key_output.txt
A glyph with no value is written <glyph>; a null is written <null>; the key's BLOT_AL row (a restoration, not a value) is not used."""
import csv, sys
key = {}
with open(sys.argv[1], encoding='utf-8') as f:
    for r in csv.DictReader(f, delimiter='\t'):
        if r['glyph'] == 'BLOT_AL':
            continue
        key[r['glyph']] = r['value']
for l in open(sys.argv[2], encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    out = []
    for g in l.split():
        v = key.get(g)
        out.append('<null>' if v == 'NULL' else (v.strip() or g) if v is not None else '<' + g + '>')
    print(' '.join(out))
