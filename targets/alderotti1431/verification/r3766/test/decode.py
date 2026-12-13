"""Decoder for the 1430 Alderotti cipher (Gabbrielli key 8). Transcription lines: 'Lnn ' then tokens;
clear text in {braces}; cipher signs as glyph names (GLYPHS.md). usage: python -I decode.py key.tsv transcription.txt"""
import sys, re, random

ALIAS = {'crossdots': 'crossdots4', 'hashdots': 'crossdots4'}   # unsettled dotted crosses -> R (fixed rule, PROTOCOL.md)

def load_key(path):
    letters, words, nulls = {}, {}, set()
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or line.startswith('value\t') or not line.strip(): continue
        v, g = line.rstrip('\n').split('\t')[:2]
        if not g: continue
        if v == 'NULL': nulls.add(g)
        elif len(v) == 1: letters[g] = v.lower()
        else: words[g] = v.lower()
    return letters, words, nulls

def tokens(path):
    """Yield tokens over the whole letter in order: ('C', text) for clear, ('S', name) for a sign."""
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        body = re.sub(r'^L\d+\s*', '', line.strip())
        for m in re.finditer(r'\{[^}]*\}|\S+', body):
            t = m.group(0)
            if t.startswith('{'): yield ('C', t)
            else: yield ('S', t)

def norm_name(t):
    t = t.rstrip('?')
    return ALIAS.get(t, t)

def decode_runs(path, letters, words, nulls):
    """List of runs; each run a list of (kind, value): kind L letter, W word, U unknown. Runs break at clear text."""
    runs, cur = [], []
    for k, t in tokens(path):
        if k == 'C' or t.startswith('['):
            if t.startswith('[') :  # illegible sign: unknown, breaks the run
                cur.append(('U', t))
            if k == 'C' and cur: runs.append(cur); cur = []
            continue
        if t.startswith("^") or t in ("|", "NEW:dot", "NEW:comma"): continue   # marks above the line, gap marks, single dots and commas ignored (R3766)
        n = norm_name(t)
        if n in nulls: continue
        if n in letters: cur.append(('L', letters[n]))
        elif n in words: cur.append(('W', words[n]))
        else: cur.append(('U', '<' + t + '>'))
    if cur: runs.append(cur)
    return runs

def text(runs):
    out = []
    for r in runs:
        out.append(''.join(v if k == 'L' else ' ' + v + ' ' if k == 'W' else v for k, v in r))
    return '\n'.join(out)

def permuted(letters, words, seed):
    """Shuffled key: the letter values shuffled among the letter signs, the word values among the word signs."""
    rnd = random.Random(seed)
    g = sorted(letters); v = [letters[x] for x in g]; rnd.shuffle(v)
    gw = sorted(words); vw = [words[x] for x in gw]; rnd.shuffle(vw)
    return dict(zip(g, v)), dict(zip(gw, vw))

if __name__ == '__main__':
    L, W, N = load_key(sys.argv[1])
    for p in sys.argv[2:]:
        print('==', p); print(text(decode_runs(p, L, W, N)))
