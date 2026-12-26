"""Count the reading of 26 Dec 2026 with WAINUT's own method (scripts/check_marks.py, same marks, same headline as
scripts/corrections_2026-12-01.py), but with the key of 26 Dec 2026 and one more corrections layer.
Text = trans_final/ (WAINUT) + corrections_2026-12-01.tsv + corrections_2026-12-26.tsv. None of the older files is changed.
corrections_2026-12-26.tsv: page, word (0-based cipher word after the 1 Dec layer), pos, op, old, new, ...
  op sub: number(s) at pos -> new;  del: number cancelled by the clerk (dots or stroke);  ins: put new before pos;
  split: new word starts at pos;  join: join with the next cipher word;  drop: whole word cancelled by the clerk;
  add: a whole new cipher word before this one.
usage (from targets/barlow1807): python scripts/check_2026-12-26.py [--words]   exit 1 on an unmarked departure"""
import collections, importlib.util, re, sys
sys.path.insert(0, 'scripts')
from parse import words
KEY = {}
for l in open('key_2026-12-26.tsv', encoding='utf8'):
    if l[0] != '#' and not l.startswith('core'): c = l.rstrip('\n').split('\t'); KEY[c[0]] = c[1]
PAGES = ['%02d' % i for i in [15, 16, 17, 18, *range(1, 15), 19]]
CODE = re.compile(r'\d{4}$')
norm = lambda s: s.lower().replace('v', 'u').replace('j', 'i')
def core(t): return re.sub('[12]', '', t).lstrip('0') if set(t) - set('012') else ''
def is_code(t): return bool(CODE.match(t)) and core(t) not in KEY and core(t) != ''
def rows(f):
    for l in open(f, encoding='utf8'):
        if l[0] != '#' and not l.startswith('page\t') and l.strip(): yield l.rstrip('\n').split('\t')
def load(p, new=True):
    items = [[k, list(v) if k == 'C' else v] for k, v in words(open(f'trans_final/p{p}.txt', encoding='utf8').read())]
    cw = [i for i in items if i[0] == 'C']
    for c in sorted((c for c in rows('corrections_2026-12-01.tsv') if c[0] == p), key=lambda c: (int(c[1]), int(c[2])), reverse=True):
        v = cw[int(c[1])][1]; i = int(c[2])
        if c[3]: assert v[i] == c[3], c
        v[i:i + (1 if c[3] else 0)] = c[4].split(',')
    if not new: return items
    for c in sorted((c for c in rows('corrections_2026-12-26.tsv') if c[0] == p), key=lambda c: (int(c[1]), int(c[2])), reverse=True):
        it = cw[int(c[1])]; v = it[1]; i = int(c[2]); op, old, nw = c[3], c[4], c[5]
        at = next(n for n, x in enumerate(items) if x is it)
        if old: assert v[i:i + len(old.split(','))] == old.split(','), (c, v)
        if op == 'sub': v[i:i + len(old.split(','))] = nw.split(',')
        elif op == 'del': del v[i:i + len(old.split(','))]
        elif op == 'ins': v[i:i] = nw.split(',')
        elif op == 'split': items.insert(at + 1, ['C', v[i:]]); del v[i:]
        elif op == 'join':
            nxt = next(x for x in items[at + 1:] if x[0] == 'C'); v += nxt[1]; items.remove(nxt)
        elif op == 'drop': items.pop(at)
        elif op == 'add': items.insert(at, ['C', nw.split(',')])
        else: raise ValueError(c)
    return items
def decode(v): return ''.join('[' + t + ']' if is_code(t) else (KEY.get(core(t), '?') if core(t) else '') for t in v)
if __name__ == '__main__':
    T = collections.Counter(); fail = 0
    for p in PAGES:
        items = load(p); cw = [v for k, v in items if k == 'C']; P = collections.Counter(clear=sum(k == 'P' for k, _ in items))
        rd = open(f'reading_2026-12-26/r{p}.txt', encoding='utf8').read().split()
        if len(cw) != len(rd): print(p, 'LENGTH MISMATCH', len(cw), len(rd)); sys.exit(1)
        for i, (v, r) in enumerate(zip(cw, rd)):
            d = decode(v); P['numbers'] += len(v); P['nulls'] += sum(not core(t) for t in v)
            if d == '' : P['null groups'] += 1; assert r == '-', (p, i, v, r); continue
            if re.fullmatch(r'\[\d{4}\]', d): P['codes'] += 1; assert r == d, (p, i, d, r); continue
            P['cipher'] += 1
            if r.startswith('[?'): P['doubt'] += 1; print(f'p{p} w{i} doubtful {",".join(v)} {d} {r}') if '--words' in sys.argv else 0; continue
            base = re.sub(r'\{([a-z?]*)>[a-z]*\}', r'\1', r); base = re.sub(r'\[[a-z]+\]', '', base).replace('_', '')
            if norm(base) != norm(d): print(p, i, 'UNMARKED DEPARTURE', d, r); fail = 1; continue
            ch = len(re.findall(r'\{[a-z?]+>[a-z]+\}', r)); dr = len(re.findall(r'\{[a-z?]+>\}', r))
            P['changed' if ch else 'drops' if dr else 'clean'] += 1
            if (ch or dr) and '--words' in sys.argv: print(f'p{p} w{i} {"changed" if ch else "sign dropped"} {",".join(v)} {d} {r}')
        print(f"p{p}: clear {P['clear']}, cipher {P['cipher']}: clean {P['clean']}, sign dropped {P['drops']}, letter changed {P['changed']}, doubtful {P['doubt']}; codes {P['codes']}")
        T += P
    tot = T['clear'] + T['cipher']; head = T['clear'] + T['clean'] + T['drops']; c = T['cipher']
    print(f"numbers {T['numbers']}, of them null under the rule {T['nulls']}; words that are nulls only {T['null groups']}")
    print(f"TOTAL words {tot} (clear {T['clear']}, cipher {c}); headline, no letter changed: {head}/{tot} = {100*head/tot:.1f}%; "
          f"cipher words {T['clean']+T['drops']}/{c} = {100*(T['clean']+T['drops'])/c:.1f}% (clean {T['clean']}, sign dropped {T['drops']}); "
          f"letter changed {T['changed']}; doubtful {T['doubt']}; code groups {T['codes']}")
    sys.exit(fail)
