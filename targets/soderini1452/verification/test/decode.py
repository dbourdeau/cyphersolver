"""Decoder for Gabbrielli key 12 (Soderini, 1451-53) applied to the slip R3788.
Transcription lines: 'Lnn ' then tokens; clear words in {braces}; signs as glyph names (k12/GLYPHS12.md).
usage: python -I decode.py key.tsv transcription.txt"""
import sys, re, random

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
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip(): continue
        body = re.sub(r'^(P\d)?L\d+\s*', '', line.strip())
        for m in re.finditer(r'\{[^}]*\}|\S+', body):
            t = m.group(0)
            yield ('C', t) if t.startswith('{') else ('S', t)

def decode_runs(path, letters, words, nulls):
    """Runs of (kind, value): L letter, W word sign, U unknown. Clear words end a run.
    Rules: marks above the line (^...) and single dots are ignored; name? is read as name;
    nulls dropped; NEW: signs, [?] and names not in the key are unknown."""
    runs, cur = [], []
    for k, t in tokens(path):
        if k == 'C':
            if cur: runs.append(cur); cur = []
            continue
        if t.startswith('^') or t == 'dot': continue
        n = t.rstrip('?')
        if n in nulls: continue
        if n in letters: cur.append(('L', letters[n]))
        elif n in words: cur.append(('W', words[n]))
        else: cur.append(('U', '<' + t + '>'))
    if cur: runs.append(cur)
    return runs

def text(runs):
    return '\n'.join(''.join(v if k == 'L' else ' [' + v + '] ' if k == 'W' else v for k, v in r) for r in runs)

def permuted(letters, words, seed):
    rnd = random.Random(seed)
    g = sorted(letters); v = [letters[x] for x in g]; rnd.shuffle(v)
    gw = sorted(words); vw = [words[x] for x in gw]; rnd.shuffle(vw)
    return dict(zip(g, v)), dict(zip(gw, vw))

if __name__ == '__main__':
    L, W, N = load_key(sys.argv[1])
    for p in sys.argv[2:]:
        print('==', p); print(text(decode_runs(p, L, W, N)))
