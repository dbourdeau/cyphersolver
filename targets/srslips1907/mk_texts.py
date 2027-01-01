#!/usr/bin/env python3
"""Writes key_output.txt (the unedited output of key.tsv) and reading.md (decryption.txt with every word marked that
the key does not give, from words.py). Run after any change to the key, the transcription or decryption.txt."""
import re, pathlib, collections
import words as W
D = pathlib.Path(__file__).resolve().parent
out = ['# key.tsv applied to transcription.txt, sign by sign, nothing edited. image | key output. The first value of a two-way sign is given.',
       '# Clear passages are in ( ), figures as written. ? = no value.']
for l in open(D / 'transcription.txt', encoding='utf8'):
    if not l[0].isdigit(): continue
    im, c, _ = l.rstrip('\n').split('|')
    parts = re.split(r'(\(c [^)]*\))', c); s = ''
    for p in parts:
        if p.startswith('(c '): s += '(' + p[3:]; continue
        s += re.sub(r"[А-Яа-яіNZγβζω',]+", lambda m: 'о' if m[0] == 'О' else W.literal(m[0]) + (',' if m[0].endswith(',') else ''), p)
    out.append(im + ' | ' + s)
(D / 'key_output.txt').write_text('\n'.join(out) + '\n', encoding='utf8', newline='\n')

st = collections.defaultdict(list)
for im, w, lit, r, s in W.rows(): st[im].append((r, s))
L = ['# Reading of the slips, image by image', '',
     '`[x]` = the key gives something else here: a letter is supplied, left out or changed. `[?x]` = probable, mostly a surname. `[?]` = not read.',
     'None of the three counts as read. The clear answer mark *о* is in italics; other clear passages (images 93, 108, 137) are in translation.md. Figures are as written; they are enciphered too (1=7, 2=9, 3=5, 0=6; `figures.tsv`).',
     'The hard sign is not written in the cipher. The reading is `decryption.txt`; the marks come from `words.py`.', '']
im = None; q = []
for l in open(D / 'decryption.txt', encoding='utf8'):
    l = l.rstrip('\n'); m = re.match(r'== image (\d+)', l)
    if m: im = m[1]; q = list(st[im]); L += ['', '**Image %s**' % im, '']; continue
    if not im or not l.strip() or l.startswith(('EN:', '#')): continue
    def f(m):
        if m[0] == '[?]': q.pop(0); return '[?]'
        ws = re.findall(r'[а-яё]+(?:-[а-яё]+)*', m[0]); res = []
        for w in ws:
            r, s = q.pop(0); assert r in (w, '[?]'), (im, w, r)
            res.append({'read': w, 'clear': '*%s*' % w, 'probable': '[?%s]' % w, 'differs': '[%s]' % w, 'unread': '[?]'}[s])
        return ' '.join(res)
    L.append(re.sub(r'\{[^}]*\}|\[\?\]|[а-яё]+(?:-[а-яё]+)*', f, l) + '  ')
(D / 'reading.md').write_text('\n'.join(L) + '\n', encoding='utf8', newline='\n')
