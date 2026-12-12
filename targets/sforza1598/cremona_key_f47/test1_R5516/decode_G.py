"""Frozen decoder (PROTOCOL_T.md) for the letter ASMi cart. 1598 (DECODE R5516) with the settled Albertoni 97 f. 47 key (Johanne Bono de Mortario).
usage: python -I decode.py key_settled.tsv settled.txt   -> prints the decoded text (no scoring)."""
import sys, re, random

def load_key(path):
    """sign (tuple of tokens) -> value; first entry wins when a sign is listed twice."""
    key = {}
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or '\t' not in line: continue
        v, s = line.rstrip('\n').split('\t', 1)
        t = tuple(norm_tok(x) for x in s.split())
        if t and t not in key: key[t] = v
    return key

import re as _re
def norm_tok(t):
    """first choice, doubt marks dropped; no other equivalence."""
    if '|' in t: t = t.split('|')[0]
    t = t.rstrip('?')
    return t

def load_text(path):
    """settled transcription -> one token list (strips and lines in file order; clear text already removed)."""
    toks = []
    for line in open(path, encoding='utf-8'):
        if ':' not in line or line.startswith('#'): continue
        body = _re.sub(r'<clear>.*?</clear>', ' {clear-text} ', line.split(':', 1)[1])   # clear text ends a cipher run
        toks += [norm_tok(t) for t in body.split()]
    return [t for t in toks if t]

SEP = {'.', '|', '-'}
def _bare(t):
    # look-alike fallback fixed before decoding: drop dots and bars written after the base (+' -> +, h= -> h, 9// -> 9)
    return _re.sub(r"[\^~°'\",=/_]+$", '', t) if not t.startswith('{') else t
TAIL_ALT = None

def decode(toks, key, maxlen=3):
    """Greedy longest match from the left. Returns list of (kind, signs, value):
    kind V = value, N = null, S = separator dot/colon/dash not part of a sign, H = hole (sign not in key)."""
    res = []; i = 0
    while i < len(toks):
        hit = None
        # longest sign first; at each length an exact match before a look-alike tail match (fixed before decoding:
        # the key image cannot separate the small tail marks, so one tail token may be read as its look-alike;
        # such matches are flagged F, doubtful, for the strict count)
        for L in range(maxlen, 0, -1):
            s = tuple(toks[i:i+L])
            if len(s) < L: continue
            if s in key: hit = (s, key[s]); break
            for j, t in enumerate(s):
                alt = _bare(t)
                if alt != t:
                    s2 = s[:j] + (alt,) + s[j+1:]
                    if s2 in key: hit = (s, key[s2], 'F'); break
                if hit: break
            if hit: break
        if hit:
            s, v = hit[0], hit[1]; kind = 'N' if v == 'NULL' else ('F' if len(hit) > 2 else 'V')
            res.append((kind, s, v)); i += len(s)
        elif toks[i] in SEP: res.append(('S', (toks[i],), '')); i += 1
        else: res.append(('H', (toks[i],), '?')); i += 1
    return res

WORDS = None
def is_word_value(v):
    return v not in ('NULL', '') and (len(v) > 2 and not re.fullmatch(r'[a-z]{2}', v) and v not in ('et',)) and not re.fullmatch(r'[a-z]', v) and not re.fullmatch(r'[a-z]{2}', v)

def permuted(key, seed):
    """Null key: shuffle the values among all spelling signs (letters, syllables, double letters, et);
    word signs, names and nulls keep their values."""
    spell = [s for s, v in key.items() if re.fullmatch(r'[a-z]{1,2}', v)]
    vals = [key[s] for s in spell]; rnd = random.Random(seed); rnd.shuffle(vals)
    k2 = dict(key); k2.update(dict(zip(spell, vals))); return k2

def render(res):
    out = []
    for k, s, v in res:
        if k in 'VF': out.append((v if re.fullmatch(r'[a-z]{1,2}', v) else '[' + v + ']') + ('*' if k == 'F' else ''))
        elif k == 'H': out.append('<' + ' '.join(s) + '>')
        elif k == 'N': out.append('_')
    return ''.join(out)

if __name__ == '__main__':
    key = load_key(sys.argv[1]); toks = load_text(sys.argv[2])
    print(render(decode(toks, key)))
