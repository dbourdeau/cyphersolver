"""Decode aligned.txt word by word and count what the key gives. Writes literal2.txt and prints the counts.
    python -X utf8 check_aligned.py [--list]"""
import sys, unicodedata
from pathlib import Path
import decode as D
H = Path(__file__).resolve().parent
key = D.keys()
for kind, d in D.load(H / 'key-11296.tsv').items():
    key.setdefault(kind, {}).update(d)
CODE = {'#2': '[Papa]', '#4': '[Cristianissimo]', '#6': '[Inghilterra]', '#20': '[Svizzeri]'}
words, cur, lines = [], None, []
for line in (H / 'aligned.txt').read_text(encoding='utf-8').splitlines():
    if not line.strip() or line.startswith('#'):
        continue
    label, rest = line.split(' ', 1)
    out = []
    parts = [p.strip() for p in rest.split(' / ')]
    for i, p in enumerate(parts):
        cont = p.endswith('+'); p = p.rstrip('+ ').strip()
        toks = p.split(); em = None
        if any(t.startswith('=') for t in toks):
            k = next(i for i, t in enumerate(toks) if t.startswith('=')); em = ' '.join(toks[k:])[1:]; toks = toks[:k]
        vals = [CODE.get(t) or D.value(t, key) or '?' for t in toks]
        out.append(' '.join(vals))
        if cur: w = cur; cur = None
        else: w = dict(at=label, toks=[], vals=[], em=None)
        w['toks'] += toks; w['vals'] += vals; w['em'] = em or w['em']
        if cont: cur = w
        else: words.append(w)
    lines.append(label + ' ' + ' | '.join(out))
(H / 'literal2.txt').write_text('# Output of check_aligned.py: aligned.txt through key.tsv + key-hand.tsv + key-11296.tsv, no repair. "|" = word division. ? = no value.\n' + '\n'.join(lines) + '\n', encoding='utf-8')
PROP = {'T', 'F^e'}
n = dict(clean=0, b_by_sense=0, proposed_word_sign=0, emended=0, unread=0); tk = dict(n); lst = []
for w in words:
    if w['toks'] == ['Λ°']: continue            # a null, not a word
    v = ''.join(w['vals'])
    c = ('unread' if w['em'] == '?' or ('?' in v and not w['em']) else 'emended' if w['em'] else
         'proposed_word_sign' if PROP & set(w['toks']) else 'b_by_sense' if any(t.startswith('b^') for t in w['toks']) else 'clean')
    n[c] += 1; tk[c] += len(w['toks'])
    if c != 'clean': lst.append(f"{w['at']} {c}: {' '.join(w['toks'])} -> {v}" + (f" => {w['em']}" if w['em'] else ''))
W, T = sum(n.values()), sum(tk.values())
print('words', W, {k: f'{x} ({x/W:.1%})' for k, x in n.items()})
print('tokens', T, {k: f'{x} ({x/T:.1%})' for k, x in tk.items()})
if '--list' in sys.argv: print('\n'.join(lst))
