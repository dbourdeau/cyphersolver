"""Writes transcription.txt, decryption.txt and the per-line blocks of the readings from pages.py and key.tsv."""
import re, os, unicodedata
from pages import DOCS
HERE = os.path.dirname(os.path.abspath(__file__))
ENC = dict(a='ħ', b='†', c='ɛ', d='⟜', e='ɔ', f='ʃ', g='♁', h='⊙', i='ƨ', j='ƨ', k='E', l='ɋ', m='♀', n='7', o='϶',
           p='ρ', q='∂', r='9', s='8', t='⊏', u='θ', v='θ', w='ꝏ', z='€')
TOK = re.compile(r'\{([^}]*)\}')

def key():
    rows = open(os.path.join(HERE, 'key.tsv'), encoding='utf-8').read().split('\n')[1:]
    k = {r.split('\t')[0]: r.split('\t')[1] for r in rows if r}
    return k

def units(signs):
    """Split a sign string into units; a combining mark stays with its sign."""
    out, i = [], 0
    while i < len(signs):
        u = signs[i]; i += 1
        while i < len(signs) and unicodedata.combining(signs[i]): u += signs[i]; i += 1
        out.append(u)
    return out

def parse(line):
    """-> list of ('c', word, signs, reading) and ('t', clear text)."""
    out, pos = [], 0
    for m in TOK.finditer(line):
        if m.start() > pos: out.append(('t', line[pos:m.start()]))
        parts = m.group(1).split('|')
        word = parts[0]
        signs = parts[1] if len(parts) > 1 else ''.join(ENC[c] for c in word.lower())
        reading = parts[2] if len(parts) > 2 else word
        out.append(('c', word, signs, reading))
        pos = m.end()
    if pos < len(line): out.append(('t', line[pos:]))
    return out

def build():
    K = key()
    tr, de, rd, counts = [], [], {}, {}
    for doc, title, lines in DOCS:
        tr.append(f'# {doc}: {title}')
        de.append(f'# {doc}')
        rd[doc] = []
        nw = holes = 0
        for lab, line in lines:
            toks = parse(line)
            t_out, d_out, r_out = [], [], []
            for t in toks:
                if t[0] == 't':
                    s = t[1]
                    if s.strip():
                        t_out.append('[' + s.strip() + ']'); d_out.append('[' + s.strip() + ']')
                    r_out.append(s)
                else:
                    _, word, signs, reading = t
                    us = units(signs)
                    t_out.append(' '.join(us) if False else ''.join(us))
                    d_out.append(''.join(K.get(u, u if u in ':.,' else '?') for u in us))
                    r_out.append('⟦' + reading + '⟧')
                    nw += 1
                    if '[..]' in reading or '[?' in reading or re.search(r'\[[a-z]+\]', reading): holes += 1
            tr.append(f'{doc}.{lab}: ' + ' '.join(t_out))
            de.append(f'{doc}.{lab}: ' + ' '.join(d_out))
            txt = ''.join(r_out)
            txt = re.sub(r'⟧(\s*[,.]?\s*)⟦', lambda m: m.group(1) if m.group(1).strip() else ' ', txt)  # join adjacent cipher words
            rd[doc].append((lab, re.sub(r'\s+', ' ', txt).strip()))
        counts[doc] = (nw, holes)
    open(os.path.join(HERE, 'transcription.txt'), 'w', encoding='utf-8').write(
        '# Bülbeck cipher, Kassel UB 4° Ms. chem. 60[8,1 and 60[8,2 (catalogue 11859). One line per written line or marginal run.\n'
        '# Cipher signs are given in the key\'s normalised shapes (key.tsv); clear text in [brackets], as far as it was copied.\n'
        '# , and . are the writer\'s own word dividers where he wrote them. ꝏ is the w (two u-circles on one bar).\n' + '\n'.join(tr) + '\n')
    open(os.path.join(HERE, 'decryption.txt'), 'w', encoding='utf-8').write(
        '# Unedited output of key.tsv on transcription.txt, sign by sign (ꝏ = w; 7̄ = nn; 4 = ? where its value is not settled).\n'
        '# Clear text passes unchanged in [brackets].\n' + '\n'.join(de) + '\n')
    return rd, counts

if __name__ == '__main__':
    import sys
    rd, counts = build()
    tw = th = 0
    for d, (n, h) in counts.items():
        tw += n; th += h
        print(f'{d}: {n} cipher words, {h} holes, read {1 - h / n:.3f}')
    print(f'all: {tw} words, {th} holes, read {1 - th / tw:.3f}')
    for d, ls in rd.items():
        for lab, t in ls: print(d, lab, '|', t)
