"""From transcription.txt, key.tsv and alignment.txt: decryption.txt (key applied, nothing edited), reading.md, validation.tsv, counts.
   python build.py            checks that alignment.txt holds exactly the signs of transcription.txt, then writes the files."""
import re, os, sys, collections
sys.stdout.reconfigure(encoding='utf8')
H = os.path.dirname(os.path.abspath(__file__)); P = lambda f: os.path.join(H, f)
def load_key():
    K = {}
    for l in open(P('key.tsv'), encoding='utf8'):
        if l.startswith('#') or not l.strip(): continue
        s, a, b, g, d = l.rstrip('\n').split('\t'); K[s] = (a, b.split(), g)
    return K
def lines():
    return [l.split() for l in open(P('transcription.txt'), encoding='utf8').read().replace('{', '').replace('}', '').splitlines() if l.strip()]
def words():
    out = []
    for l in open(P('alignment.txt'), encoding='utf8'):
        if l[0] in '#.\n': continue
        a, en = l.rstrip('\n').split('\t'); guess = a.startswith('?'); out.append(([('', t[1]) if t[0] == '+' else tuple(t.split(':')) for t in a.lstrip('? ').split()], en, guess))
    return out
def sentences():
    """word numbers at which a sentence ends (lines '.' in alignment.txt; the page has no such mark)"""
    n, E = 0, []
    for l in open(P('alignment.txt'), encoding='utf8'):
        if l[0] == '.': E.append(n)
        elif l[0] not in '#\n': n += 1
    return E + [n]
def mark(w, guess, K):
    """the word with every letter the key's main value does not give in [ ]; letters of signs that occur once are bracketed too"""
    s = ''
    for c, x in w:
        ok = c and K[c][0] == x and K[c][2] != 'one place' and not guess
        s += x if ok else f'[{x}]'
    return s.replace('][', '')
def kind(w, guess, K):
    if guess: return 'guess'
    if any(not c for c, x in w): return 'letter supplied'
    if any(x != K[c][0] and x not in K[c][1] for c, x in w): return 'sign corrected'
    if any(K[c][2] == 'one place' for c, x in w): return 'sign that occurs once'
    if any(x != K[c][0] for c, x in w): return 'second letter chosen'
    return 'sure'
if __name__ == '__main__':
    K, W, L = load_key(), words(), lines()
    a = [c for w, _, _ in W for c, x in w if c]; b = [c for l in L for c in l if c != '/']
    assert a == b, next((i, a[i-3:i+4], b[i-3:i+4]) for i in range(min(len(a), len(b))) if a[i] != b[i]) if a != b else ''
    with open(P('decryption.txt'), 'w', encoding='utf8', newline='\n') as f:
        f.write('# The key (key.tsv, main letters only) applied to transcription.txt sign by sign, nothing edited. / = the divider on the page.\n')
        for l in L: f.write(''.join('/' if c == '/' else K[c][0] for c in l).replace('/', ' / ').strip() + '\n')
    n = collections.Counter(kind(w, g, K) for w, _, g in W)
    st = collections.Counter('supplied' if not c else 'main letter' if x == K[c][0] else 'second letter' if x in K[c][1] else 'corrected' for w, _, _ in W for c, x in w)
    with open(P('validation.tsv'), 'w', encoding='utf8', newline='\n') as f:
        f.write('# model: ar-mamluk\n# source: alignment.txt (build.py); letters supplied where the page has no sign are left out; [ ] = not the main letter of key.tsv\n')
        for w, _, g in W:
            for c, x in w:
                if c: f.write(f'{c}\t{x}\n' if x == K[c][0] else f'{c}\t[{x}]\n')
    print('signs', len(b), 'types', len(set(b)), dict(st)); print('words', len(W), dict(n), '| holes', len(W) - n['sure'])
    ks = collections.defaultdict(list)
    for w, en, g in W: ks[kind(w, g, K)].append(''.join(x for _, x in w))
    for k, v in ks.items(): print(k, len(v), ' '.join(v))
    M = [mark(w, g, K) for w, _, g in W]; a = 0; S = []
    for e in sentences(): S.append(' '.join(M[a:e]) + '.'); a = e
    head = open(P('reading_head.md'), encoding='utf8').read()
    open(P('reading.md'), 'w', encoding='utf8', newline='\n').write(head + '\n<!-- text -->\n' + '\n\n'.join(S) + '\n<!-- /text -->\n')
    print('\n'.join(S))
    if '--reveal' in sys.argv:
        import json
        T = []   # letters supplied where the page has no sign are left out (the caption says so); w marks the first sign of a word
        for w, en, g in W:
            first = 1
            for c, x in w:
                if not c: continue
                t = {'g': c, 'p': x, 'cls': 'unc' if g or K[c][2] == 'one place' or x != K[c][0] else ''}
                if first: t['w'] = 1; first = 0
                T.append(t)
            T.append({'g': '', 'p': ' ', 'cls': 'plain'})
        R = json.load(open(P('reveal_head.json'), encoding='utf8')); R['tokens'] = T[:-1]
        out = os.path.join(H, '..', '..', 'docs', 'reveal', 'arabe2698.json')
        json.dump(R, open(out, 'w', encoding='utf8', newline='\n'), ensure_ascii=False)
