"""Strict word count of a word-divided reading (reading_fr.md style), with words resting on given groups marked as holes.

Words: whitespace-separated items of the cipher-run paragraphs (after the first '## ' heading that names a cipher run;
paragraph labels like **1. (f. 138r.6)** removed). A word is a hole if it contains '[' or '{', or is followed by '(?)'
('(?)' and '(p)' are not words; '(p)' marks a word resting on a value graded probable), or if its letters align with a token of a group listed in --holes (probable values).
Alignment: the reading's letters are matched to the letters of validation.tsv (one row per cipher token: group, value)
with difflib; a word rests on a token when any of its letters is matched to that token's letters.

Usage: python3 -I count_words.py reading_fr.md validation.tsv [--holes 170,213,...] [--supplied] [--list]
--supplied: also a hole when any of the word's letters is matched to no token (letters supplied by the reader)."""
import sys, re, difflib, unicodedata

def norm_letters(s):
    s = unicodedata.normalize('NFKD', s.lower())
    return ''.join(c for c in s if 'a' <= c <= 'z')

def words_of(path):
    txt = open(path, encoding='utf-8').read().split('\n')
    out, on = [], False
    for l in txt:
        if l.startswith('## '):
            on = 'cipher run' in l.lower() or 'run' in l.lower()
            continue
        if not on or l.startswith('#') or not l.strip():
            continue
        l = re.sub(r'\*\*[^*]*\*\*', ' ', l)
        out.extend(l.split())
    ws = []
    for w in out:
        if w in ('(?)', '(p)'):
            if ws:
                ws[-1][1] = True
            continue
        ws.append([w, False])
    return ws

def main():
    a = sys.argv
    ws = words_of(a[1])
    holes_g = set(a[a.index('--holes') + 1].split(',')) if '--holes' in a else set()
    toks = []
    for l in open(a[2], encoding='utf-8'):
        if l.startswith('#') or not l.strip():
            continue
        g, v = l.rstrip('\n').split('\t')[:2]
        toks.append((g, v))
    # token letter stream
    tstream, towner = [], []
    for k, (g, v) in enumerate(toks):
        if v in ('?', '-'):
            continue
        for c in norm_letters(v):
            tstream.append(c); towner.append(k)
    # reading letter stream (unread [n] contribute nothing)
    rstream, rowner = [], []
    for i, (w, q) in enumerate(ws):
        for c in norm_letters(re.sub(r'\[\d+[x\d]*\]', '', w)):
            rstream.append(c); rowner.append(i)
    sm = difflib.SequenceMatcher(None, ''.join(rstream), ''.join(tstream), autojunk=False)
    wtok = [set() for _ in ws]
    wunm = [0] * len(ws)
    hit = [False] * len(rstream)
    matched = 0
    for blk in sm.get_matching_blocks():
        for d in range(blk.size):
            wtok[rowner[blk.a + d]].add(towner[blk.b + d]); matched += 1; hit[blk.a + d] = True
    for j, h in enumerate(hit):
        if not h:
            wunm[rowner[j]] += 1
    total = len(ws); holes = 0; listing = []
    for i, (w, q) in enumerate(ws):
        why = []
        if '[' in w or '{' in w:
            why.append('bracket')
        if q:
            why.append('doubt')
        if '--supplied' in a and wunm[i]:
            why.append(f'supplied:{wunm[i]}')
        hg = sorted({toks[k][0] for k in wtok[i]} & holes_g)
        if hg:
            why.append('probable:' + ','.join(hg))
        if why:
            holes += 1; listing.append(f'{i}\t{w}\t{";".join(why)}')
    print(f'words\t{total}\tholes\t{holes}\tread\t{total-holes}\tshare\t{(total-holes)/total:.4f}')
    print(f'# letters matched {matched} of reading {len(rstream)}, tokens {len(tstream)}', file=sys.stderr)
    if '--mark' in a:
        # write a copy of the reading with ' (p)' after every word resting on a --holes group (not already marked)
        flag = set()
        for i, (w, q) in enumerate(ws):
            if sorted({toks[k][0] for k in wtok[i]} & holes_g) and not q and '(p)' not in w:
                flag.add(i)
        outp = a[a.index('--mark') + 1]
        lines = open(a[1], encoding='utf-8').read().split('\n')
        res, on, idx = [], False, 0
        for l in lines:
            if l.startswith('## '):
                on = 'cipher run' in l.lower() or 'run' in l.lower(); res.append(l); continue
            if not on or l.startswith('#') or not l.strip():
                res.append(l); continue
            parts = re.split(r'(\*\*[^*]*\*\*|\s+)', l)
            o = []
            for part in parts:
                if not part or part.isspace() or part.startswith('**'):
                    o.append(part); continue
                if part == '(?)':
                    o.append(part); continue
                if idx in flag:
                    part = part + ' (p)'
                o.append(part); idx += 1
            res.append(''.join(o))
        open(outp, 'w', encoding='utf-8').write('\n'.join(res))
    if '--list' in a:
        print('\n'.join(listing))

if __name__ == '__main__':
    main()
