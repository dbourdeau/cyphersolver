"""Builds the marked reading and counts its words from the transcriptions, the key and texts/words.txt.
words.txt gives the words in order. A plain word is SURE only if the groups that follow decode to exactly its letters
(case ignored, i = j; a codebook entry 'word,suffix' may stand with or without its suffix; '@' = a name or number entry),
with no group marked '?' in the transcription and no key entry whose glyph is doubtful (DOUBT). Otherwise the script stops:
the word must then be written {word}:n (probable, n groups) or <letters>:n (unresolved, n groups).
Usage: count_words.py            (run in the target folder; writes texts/reading_marked.txt, prints the counts)"""
import os, re, sys, importlib.util
H = os.path.dirname(os.path.abspath(__file__))
def load(n, p):
    s = importlib.util.spec_from_file_location(n, os.path.join(H, p)); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
d4 = load('d4', 'frozen/decode4.py'); d6 = load('d6', 'decode6.py')
DOUBT = {4033, 4526, 4143, 4580}
raw = {}
for f in ('frozen/key.tsv', 'key_corrections.tsv'):
    for l in open(os.path.join(H, f), encoding='utf-8'):
        p = l.rstrip('\n').split('\t')
        if p[0].isdigit(): raw[int(p[0])] = p[1]
def forms(t):
    um = '~' in t; c, mods = d4.parse(t.replace('~', '')); k = d4.kind(c); v = raw[c]
    if k in ('name', 'num'): return k, ['@'], v.split(',')[0].rstrip('?')
    if k != 'syl': return k, [''], v
    q = [x.strip().rstrip('?') for x in v.split(',')]; out = []
    for b in [q[0]] + [q[0] + x for x in q[1:]]:
        w = d4.apply(b, mods); w = (d6.umlaut(w) if um else w).lower().replace('j', 'i')
        if w not in out: out.append(w)
    return k, out, out[0]
PAGES = [('p. 22', 'p22', None), ('p. 23', 'p23', None), ('p. 24', 'p24_p25_p27', '# p. 24'), ('p. 25', 'p24_p25_p27', '# p. 25'), ('p. 26', 'p26', None), ('p. 27', 'p24_p25_p27', '# p. 27')]
def stream():
    S = []
    for name, f, head in PAGES:
        on = head is None
        for l in open(os.path.join(H, 'transcriptions/transcription_%s.txt' % f), encoding='utf-8'):
            if l.startswith('# p. 2') and head: on = l.startswith(head)
            if l.startswith('#') or not on: continue
            for t in l.split():
                k, fo, show = forms(t); c = d4.parse(t.replace('~', ''))[0]
                if c == 4592: S.pop(); continue
                if k == 'null': continue
                S.append((name, t, k, fo, show, '?' in t or c in DOUBT))
    return S
def match(S, i, w):
    """number of groups that spell w exactly from i, or 0"""
    if not w: return 0
    def go(j, rest):
        if not rest: return j
        if j >= len(S) or S[j][2] == 'punct': return 0
        for f in S[j][3]:
            if f and rest.startswith(f):
                r = go(j + 1, rest[len(f):])
                if r: return r
        return 0
    return go(i, w)
def main():
    S = stream(); i = 0; cnt = {}; out = []; page = None
    for w in ' '.join(l for l in open(os.path.join(H, 'texts/words.txt'), encoding='utf-8') if not l.startswith('#')).split():
        while i < len(S) and S[i][2] == 'punct': out.append(S[i][4]); i += 1
        m = re.match(r'^([{<])(.+)[}>]:(\d+)$', w); ctx = ' '.join('%s=%s' % (x[1], x[4]) for x in S[i:i + 8])
        if i >= len(S): sys.exit('words left over at ' + w)
        if S[i][0] != page: page = S[i][0]; out.append('\n\n[%s]\n' % page)
        if m:
            n = int(m.group(3)); st = 'probable' if m.group(1) == '{' else 'unresolved'
            word = ('{%s}' if st == 'probable' else '‹%s›') % m.group(2).replace('_', ' ')
        else:
            e = match(S, i, w.lower().replace('j', 'i').replace('_', ' '))
            if not e: sys.exit('NOT EXACT: %s | %s' % (w, ctx))
            n = e - i
            if any(x[5] for x in S[i:e]): sys.exit('DOUBTFUL GROUP in %s | %s' % (w, ctx))
            st = 'sure'; word = w.replace('_', ' ')
        names = [x[4] for x in S[i:i + n] if x[3] == ['@']]
        for x in names: word = word.replace('@', '[%s]' % x, 1)
        cnt.setdefault(page, {}).setdefault(st, 0); cnt[page][st] += 1; out.append(word); i += n
    while i < len(S) and S[i][2] == 'punct': out.append(S[i][4]); i += 1
    if i != len(S): sys.exit('groups left over: ' + ' '.join('%s=%s' % (x[1], x[4]) for x in S[i:i + 12]))
    txt = re.sub(r' ([.,;])', r'\1', ' '.join(out)).replace(' \n', '\n').replace('\n ', '\n').strip()
    open(os.path.join(H, 'texts/reading_marked.txt'), 'w', encoding='utf-8').write('# Written by count_words.py. {x} probable, ‹x› unresolved, [x] name or number entry; spelling of the code kept.\n' + txt + '\n')
    tot = {}
    for p, c in cnt.items():
        print(p, sum(c.values()), c)
        for k, v in c.items(): tot[k] = tot.get(k, 0) + v
    n = sum(tot.values()); print('total', n, tot, {k: round(100 * v / n, 1) for k, v in tot.items()}, 'groups', len(S))
if __name__ == '__main__': main()
