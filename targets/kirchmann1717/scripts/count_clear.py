"""count_clear.py KEY TRANSCRIPTION_DIR CLEAR_FILE PAGE[:excluded,runs] ... [--detail]

Word count for a cipher text whose plain text of the time survives (an office decipherment or the writer's clear minute).
Claude Opus 5.5, finish_kirchmann1717, 18 Dec 2026.

The decode (key with its cancel rule; names and unread groups break it into segments) is aligned with the clear text
(letters only, accents off, j->i, v->u) by difflib, as in verify.py's ground-truth test; blocks of 3+ letters count.
Each run's cipher words are the words of the clear text between the first and last clear letter its decode matches
(widened to whole words); a name code that the key gives is one more word. A clear word is
  key    when every one of its letters is matched by the decode (the key gives it as transcribed);
  clear  when it lies inside the run's span but the decode does not give all its letters (read from the period text);
A run whose decode matches nothing in the clear has holes only: its size in words is its decoded letters / 5
(rounded up; an estimate). Name codes: read by the key when the key gives them (the clear is not compared).
Prints cipher words, read by key, read through the period text, holes.
"""
import csv, difflib, math, re, sys, unicodedata
from pathlib import Path

def rows(p): return list(csv.DictReader((l for l in open(p, encoding='utf-8') if not l.startswith('#')), delimiter='\t'))
def load_key(p):
    plain, struck = {}, {}
    for line in open(p, encoding='utf-8'):
        if line.startswith('#') or line.startswith('number'): continue
        n, form, val = line.rstrip('\n').split('\t')[:3]
        (struck if form == 'struck' else plain)[int(n)] = val
    return plain, struck
def decode_tokens(toks, plain, struck):
    out = []
    for t in toks:
        if t.startswith('{') or t.startswith('x{'):
            os_ = t.lstrip('x').strip('{}').split('|')
            if (t.startswith('x') or all(o.startswith('x') for o in os_)) and out: out.pop()
            out.append('?'); continue
        s = t.startswith('x'); n = int(t[1:] if s else t)
        if s:
            if out: out.pop()
            out.append(struck.get(n, '?'))
        else: out.append(plain.get(n, '?'))
    return out
def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
    return ''.join(c for c in s if c.isalpha()).replace('j', 'i').replace('v', 'u')

def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    key, tdir, cfile = a[:3]; specs = a[3:]
    plain, struck = load_key(key)
    raw = ' '.join(l.rstrip('\n') for l in open(cfile, encoding='utf-8') if not l.startswith('#'))
    words = [(m.start(), m.end(), norm(m.group(0))) for m in re.finditer(r"[^\s'’.,;:!?()\-]+", raw)]
    words = [w for w in words if w[2]]
    clear = ''; owner = []
    for wi, (s, e, w) in enumerate(words): clear += w; owner += [wi] * len(w)
    runs = []
    for sp in specs:
        page, _, ex = sp.partition(':'); ex = set(ex.split(',')) if ex else set()
        fp = Path(tdir) / f'{page}_final.tsv'
        if not fp.exists(): fp = Path(tdir) / f'{page}_settled.tsv'
        for r in rows(fp):
            if r['run_no'] in ex: continue
            runs.append((page, r['run_no'], decode_tokens(r['numbers'].split(), plain, struck)))
    dec = ''; src = []; names = 0; unread_names = 0
    for k, (page, rn, items) in enumerate(runs):
        for v in items:
            if v.startswith('['): names += 1; dec += '|'; src.append(-1); continue
            if v == '?': dec += '|'; src.append(-1); continue
            for c in norm(v): dec += c; src.append(k)
        dec += '|'; src.append(-1)
    sm = difflib.SequenceMatcher(a=dec, b=clear, autojunk=False)
    matched = {}   # clear pos -> run
    for b in sm.get_matching_blocks():
        if b.size < 3: continue
        for x in range(b.size):
            if src[b.a + x] >= 0: matched[b.b + x] = src[b.a + x]
    tot = keyw = clw = holes = 0; detail = []; used = set()   # a clear word cut by clear syllables is counted once
    for k, (page, rn, items) in enumerate(runs):
        pos = sorted(p for p, r in matched.items() if r == k)
        letters = sum(len(norm(v)) for v in items if not v.startswith('[') and v != '?')
        nm = sum(1 for v in items if v.startswith('['))
        tot += nm; keyw += nm
        if not pos:
            h = math.ceil(letters / 5) if letters else (1 if '?' in items else 0)
            tot += h; holes += h; detail.append(f'{page} {rn}: no match, {h} hole words (estimate), {nm} names'); continue
        w0, w1 = owner[pos[0]], owner[pos[-1]]
        kk = cc = 0
        for wi in range(w0, w1 + 1):
            if wi in used: continue
            used.add(wi)
            s = sum(len(words[x][2]) for x in range(wi)); e = s + len(words[wi][2])
            if all(p in matched and matched[p] == k for p in range(s, e)): kk += 1
            else: cc += 1
        tot += kk + cc; keyw += kk; clw += cc
        detail.append(f'{page} {rn}: {kk + cc} words ({kk} by key, {cc} through the period text) + {nm} names; clear "{" ".join(words[x][2] for x in range(w0, w1 + 1))[:90]}"')
    if '--detail' in sys.argv: print('\n'.join(detail))
    print(f'cipher words {tot}: read by key {keyw} ({keyw/tot:.3f}), read through the period text {clw}, holes {holes}; '
          f'read share {(keyw + clw)/tot:.3f} (key alone {keyw/tot:.3f})')

if __name__ == '__main__':
    main()
