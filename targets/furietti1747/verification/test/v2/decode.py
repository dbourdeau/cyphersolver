"""Decode a transcription of an Add MS 20681 letter with the settled key (frozen rules, PROTOCOL.md).
usage: python -I decode.py key_settled.tsv transcription.txt [--key-perm SEED]  -> prints tokens per run"""
import csv, re, sys, random

def load_key(path):
    pairs, codes, punct = {}, {}, {}
    for r in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'):
        c, w, st = r['code'], r['plaintext'], r['status']
        if st == 'unread' or not c.isdigit(): continue
        if r['section'] == 'strip': pairs[c] = (w.lower(), st)
        elif r['section'] in ('code', 'right'):
            if c not in codes: codes[c] = (w, st)     # first entry wins on a duplicate (5086 Qualche/Bisogno: see PROTOCOL)
        elif r['section'] == 'header' and w != 'NULL': punct[c] = w
    return pairs, codes, punct

def runs(path):
    """Split a transcription into cipher runs: lists of digit strings; clear words in [..] end a run."""
    text = []
    for line in open(path, encoding='utf-8'):
        if line.startswith('# page'): text.append(' | '); continue
        text.append(line.rstrip('\n') + ' ')
    t = ''.join(text)
    t = re.sub(r'\{[^}]*\}', '', t)              # struck-out signs dropped
    t = re.sub(r'\(\?[^)]*\)', '', t)            # first reading of a doubt kept
    out, cur = [], []
    for tok in re.split(r'(\[[^\]]*\]|\|)', t):
        if tok.startswith('[') or tok == '|':
            if cur: out.append(''.join(cur)); cur = []
            if tok.startswith('['): out.append(tok)
            continue
        s = tok.replace('#', '4')
        s = re.sub(r'[^0-9?]', '', s)
        cur.append(s)
    if cur: out.append(''.join(cur))
    return [r for r in out if r]

def parse(s):
    """Tokenise one digit run: 4d4 punctuation, 4 / 44 nulls, 5xxx code words, other digits in pairs."""
    toks, i = [], 0
    while i < len(s):
        ch = s[i]
        if ch == '4':
            if i + 2 < len(s) and s[i+2] == '4' and s[i+1] not in '45':
                toks.append(('P', s[i:i+3])); i += 3
            elif i + 1 < len(s) and s[i+1] == '4':
                toks.append(('N', '44')); i += 2
            else:
                toks.append(('N', '4')); i += 1
        elif ch == '5':
            toks.append(('C', s[i:i+4])); i += 4
        else:
            toks.append(('D', s[i:i+2])); i += 2
    return toks

def decode_run(s, pairs, codes, punct):
    out = []
    for kind, g in parse(s):
        if kind == 'N': continue
        if kind == 'P': out.append(('P', g, punct.get(g, '?punct')))
        elif kind == 'C': out.append(('C', g, codes[g][0] if g in codes else f'<{g}>'))
        else: out.append(('D', g, pairs[g][0] if g in pairs else f'<{g}>'))
    return out

def permuted(pairs, codes, seed):
    rng = random.Random(seed)
    pk = sorted(pairs); pv = [pairs[k] for k in pk]; rng.shuffle(pv)
    ck = sorted(codes); cv = [codes[k] for k in ck]; rng.shuffle(cv)
    return dict(zip(pk, pv)), dict(zip(ck, cv))

if __name__ == '__main__':
    pairs, codes, punct = load_key(sys.argv[1])
    if '--key-perm' in sys.argv:
        pairs, codes = permuted(pairs, codes, int(sys.argv[sys.argv.index('--key-perm') + 1]))
    for r in runs(sys.argv[2]):
        if r.startswith('['): print(r); continue
        print(' '.join(p if k != 'C' else '{' + p + '}' for k, g, p in decode_run(r, pairs, codes, punct)))
