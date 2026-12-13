#!/usr/bin/env python3
"""Align the frozen transcriptions with the second reading, cipher tokens only (Roman numerals and Arabic numbers).
Dashes, clear words and '?' marks are dropped before alignment; a '?' token in the second reading is listed.
Usage: python3 -I scripts/align_blind.py transcription_v65p216.txt heldout/transcription_v65p192.tsv second_reading.txt
(standard library only; page_A = p.216, page_B = p.192 in the second reading)"""
import sys, re, difflib
TOK = re.compile(r'^(?:[IVX]+|\d+)$')
def cipher_tokens(s):
    out, doubt = [], []
    s = re.sub(r'([IVX]+|\d+)[.,]\?', r'\1?', s)
    for t in re.split(r'[\s.,·]+', s):
        q = t.endswith('?'); t = t.rstrip('?')
        if TOK.match(t):
            out.append(t)
            if q: doubt.append(len(out))
    return out, doubt
def page(path, name):
    L = open(path, encoding='utf-8').read().split('\n'); i = L.index(name + ' passage 1'); return L[i + 2]
ours216 = ' '.join(l for l in open(sys.argv[1], encoding='utf-8') if not l.startswith('#'))
ours192 = ' '.join(l.split('\t')[1] for l in open(sys.argv[2], encoding='utf-8') if l.strip() and not l.startswith('#'))
for lab, ours, blind in [('p.216 (page_A, blind)', ours216, page(sys.argv[3], 'page_A')),
                         ('p.192 (page_B, NOT blind: the editors\' footnote with the reading is on the image)', ours192, page(sys.argv[3], 'page_B'))]:
    a, _ = cipher_tokens(ours); b, dq = cipher_tokens(blind)
    sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
    eq = sum(x.size for x in sm.get_matching_blocks())
    print(f'{lab}: frozen {len(a)} tokens, second reading {len(b)} tokens, agreeing {eq}')
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op != 'equal': print(f'  {op} frozen[{i1+1}:{i2}] {a[i1:i2]} -> second[{j1+1}:{j2}] {b[j1:j2]}')
    print(f'  tokens the second reader marked doubtful (position in its sequence): {dq}')
