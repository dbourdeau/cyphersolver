#!/usr/bin/env python3
"""dec_words.py CLE.tsv TRANSCRIPTION JOUR [R] : chaque *mot -> clair (D ou R) ; clair recopié ; ~mot entre ~ ; 'JOUR=x' en ligne '#@' change de jour."""
import sys, re, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from decode_1931 import load_key, units
keys = load_key(sys.argv[1]); day = sys.argv[3]; rev = len(sys.argv) > 4 and sys.argv[4] == 'R'
for line in open(sys.argv[2], encoding='utf-8'):
    if line.startswith('#@'):
        m = re.search(r'JOUR=(\w+)\s*(R|D)?', line); day = m.group(1); rev = (m.group(2) == 'R'); print(line.strip()); continue
    if line.startswith('#'): continue
    out = []
    for t in line.split():
        if t.startswith('*'):
            w = t[1:].lower(); d = ''.join(keys[day].get(u, '?') if u.isalpha() else u for u in units(w))
            out.append('<' + (d[::-1] if rev else d) + '>')
        else: out.append(t)
    print(' '.join(out))
