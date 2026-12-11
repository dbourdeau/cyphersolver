# combine.py v1 (5 Dec 2026). Generic 2-of-N combiner for reader files in the packet TEMPLATE format.
# Usage: python3 -I combine.py [--align lev|difflib] [--lines label|content] --out COMBINED.txt --tsv AGREE.tsv
#                              [--cols COLUMNS.tsv] READER1 READER2 READER3 ...
# Standard library only; deterministic (no randomness, no hashing order, no clock in the outputs).
#
# Reader file parsing
#   - every line before the first '=== PAGE <name> ===' marker is header and ignored;
#   - inside a page, only lines starting 'L<digits>' are read; the label is normalised to L%02d; other lines are ignored (counted);
#     a duplicated label in one page has its tokens appended (reported in the TSV note column);
#   - tokens are space-separated; '{...}' and '[...]' groups are single tokens even if they hold spaces;
#     {del:...} is dropped; {ins:...} has its contents tokenised and placed inline at that point;
#     '[...]' (and any other [..] group except '[clear line]') = unreadable = no vote; '[clear line]' is an ordinary value;
#     a trailing '?' marks a doubtful token: it counts as the bare value for agreement and alignment (reported);
#     leading/trailing punctuation , ; : . ! ( ) " is stripped from plain tokens (punctuation is not a token);
#     drawn-sign labels are normalised to S%02d (s1, S1, S01 -> S01); {sign: text} is normalised to {sign:<lowercased, single-spaced text>}.
# Alignment (within one matched line)
#   - readers whose line has at least one token take part; the reference is the reader with the median token count
#     (sort by (count, command-line order), take index (n-1)//2), so ties go to command-line order;
#   - each other reader is aligned to the reference: --align lev (default) = token Levenshtein, unit costs, backtrace prefers
#     match/substitution, then reference-only (deletion), then reader-only (insertion); --align difflib = difflib.SequenceMatcher
#     (autojunk off) opcodes, 'replace' blocks paired by position, the surplus as deletion/insertion;
#   - tokens a reader has between two reference positions (insertions) are collected per gap; if 2 or more readers inserted in the
#     same gap, those insertions are combined by the same procedure recursively; insertions by one reader only are single-reader columns.
# Line matching: --lines label (default) = by page + L label; --lines content = within a page, each reader's line list is aligned
#   to the reference reader's (median line count) by Levenshtein on lines with substitution cost 1 - difflib ratio of the token
#   lists and gap cost 0.4; unmatched lines are handled like token insertions; output labels are the reference's (gap lines get a/b...).
# Rule per column (RULES.md, 5 Dec 2026): a value stands where at least 2 readers give it ('X?' counts as X) and no other value has
#   as many votes; otherwise HOLE. A stood value is written bare (no '?'). Unreadable tokens and absent tokens are no vote.
#   Hole kind: 'HOLE' if any vote in the column was a cipher-like value (digits, S-label, {sign:...}) or there were no votes;
#   'HOLE-TEXT' if every vote was a plain-text value. (So a disputed code number can never be silently moved into clear text.)
import sys, re, difflib, argparse

PUNCT = ',;:.!()"'
CLEAR = '[clear line]'

def tokenize(text):
    out, i, n = [], 0, len(text)
    while i < n:
        c = text[i]
        if c.isspace():
            i += 1; continue
        if c in '{[':
            close = '}' if c == '{' else ']'
            j = text.find(close, i + 1)
            j = n - 1 if j < 0 else j
            k = j + 1
            while k < n and not text[k].isspace():  # glue a suffix such as '?' to the group
                k += 1
            out.append(text[i:k]); i = k
        else:
            j = i
            while j < n and not text[j].isspace():
                j += 1
            out.append(text[i:j]); i = j
    return out

def norm(tok):
    """Return (value, doubtful) or None for no-vote/dropped; ('INS', [toks]) handled by caller."""
    t = tok.strip()
    doubt = False
    while t.endswith('?') and len(t) > 1:
        doubt = True; t = t[:-1].rstrip()
    if t.startswith('{'):
        body = t[1:-1] if t.endswith('}') else t[1:]
        low = body.strip()
        if low.lower().startswith('sign:'):
            return ('{sign:' + ' '.join(low[5:].lower().split()) + '}', doubt)
        return ('{' + ' '.join(low.split()) + '}', doubt)
    if t.startswith('['):
        if ' '.join(t.lower().split()) == CLEAR:
            return (CLEAR, doubt)
        return None  # unreadable: no vote
    t = t.strip(PUNCT)
    while t.endswith('?') and len(t) > 1:
        doubt = True; t = t[:-1].strip(PUNCT)
    if not t or t == '?':
        return None
    m = re.fullmatch(r'[Ss](\d{1,2})', t)
    if m:
        t = 'S%02d' % int(m.group(1))
    return (t, doubt)

def expand(raw_tokens):
    """Apply {del:}/{ins:}; return list of items: (value, doubtful) or None (unreadable)."""
    items = []
    for tok in raw_tokens:
        s = tok.strip()
        low = s.lower()
        if low.startswith('{del:'):
            continue
        if low.startswith('{ins:'):
            body = s[5:]
            body = body[:body.rfind('}')] if '}' in body else body
            items.extend(expand(tokenize(body)))
            continue
        items.append(norm(s))
    return items

def is_cipher(v):
    return bool(re.fullmatch(r'\d+', v) or re.fullmatch(r'S\d\d', v) or v.startswith('{sign:'))

def parse_reader(path):
    pages, order, notes, ignored = {}, [], {}, 0
    page = None
    for line in open(path, encoding='utf-8-sig'):
        line = line.rstrip('\n').rstrip('\r')
        m = re.match(r'\s*===\s*PAGE\s+(\S+)\s*===', line)
        if m:
            page = m.group(1)
            if page not in pages:
                pages[page] = {}; order.append(page)
            continue
        if page is None:
            continue
        m = re.match(r'\s*L(\d+)\b[\s:.)\-]*(.*)$', line)
        if not m:
            if line.strip():
                ignored += 1
            continue
        lab = 'L%02d' % int(m.group(1))
        toks = expand(tokenize(m.group(2)))
        if lab in pages[page]:
            pages[page][lab] += toks
            notes.setdefault((page, lab), []).append('dup label appended')
        else:
            pages[page][lab] = toks
    return pages, order, notes, ignored

def val(item):
    return None if item is None else item[0]

# ---------- pairwise alignment ----------
def lev_pairs(a, b, sub, gap):
    n, m = len(a), len(b)
    D = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1): D[i][0] = i * gap
    for j in range(1, m + 1): D[0][j] = j * gap
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i][j] = min(D[i-1][j-1] + sub(a[i-1], b[j-1]), D[i-1][j] + gap, D[i][j-1] + gap)
    pairs, i, j = [], n, m
    eps = 1e-9
    while i > 0 or j > 0:
        if i > 0 and j > 0 and abs(D[i][j] - (D[i-1][j-1] + sub(a[i-1], b[j-1]))) < eps:
            pairs.append((i-1, j-1)); i -= 1; j -= 1
        elif i > 0 and abs(D[i][j] - (D[i-1][j] + gap)) < eps:
            pairs.append((i-1, None)); i -= 1
        else:
            pairs.append((None, j-1)); j -= 1
    pairs.reverse()
    return pairs

def difflib_pairs(a, b, key):
    ka, kb = [key(x) for x in a], [key(x) for x in b]
    sm = difflib.SequenceMatcher(None, ka, kb, autojunk=False)
    pairs = []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal' or op == 'replace':
            k = min(i2 - i1, j2 - j1)
            for d in range(k): pairs.append((i1 + d, j1 + d))
            for i in range(i1 + k, i2): pairs.append((i, None))
            for j in range(j1 + k, j2): pairs.append((None, j))
        elif op == 'delete':
            for i in range(i1, i2): pairs.append((i, None))
        else:
            for j in range(j1, j2): pairs.append((None, j))
    return pairs

def tok_key(item):
    return '\x00UNREAD' if item is None else item[0]

def tok_sub(x, y):
    if x is None or y is None:
        return 1.0
    return 0.0 if x[0] == y[0] else 1.0

def make_tok_aligner(mode):
    if mode == 'difflib':
        return lambda a, b: difflib_pairs(a, b, tok_key)
    return lambda a, b: lev_pairs(a, b, tok_sub, 1.0)

# ---------- multi-reader column building ----------
def multi(seqs, readers, aligner):
    """seqs: dict reader -> list of items. Returns list of columns (dict reader -> item, plus '_ref')."""
    active = [r for r in readers if seqs.get(r)]
    if not active:
        return []
    if len(active) == 1:
        r = active[0]
        return [{'_ref': r, r: x} for x in seqs[r]]
    ranked = sorted(active, key=lambda r: (len(seqs[r]), readers.index(r)))
    ref = ranked[(len(ranked) - 1) // 2]
    R = seqs[ref]
    cols = [{'_ref': ref, ref: x} for x in R]
    gaps = [dict() for _ in range(len(R) + 1)]
    for r in active:
        if r == ref:
            continue
        last = -1
        for i, j in aligner(R, seqs[r]):
            if i is not None and j is not None:
                cols[i][r] = seqs[r][j]; last = i
            elif i is not None:
                last = i
            else:
                gaps[last + 1].setdefault(r, []).append(seqs[r][j])
    out = []
    for k in range(len(R) + 1):
        if gaps[k]:
            out += multi(gaps[k], readers, aligner)
        if k < len(R):
            out.append(cols[k])
    return out

def vote(col, readers):
    counts, order, doubts = {}, [], 0
    for r in readers:
        if r not in col:
            continue
        it = col[r]
        if it is None:
            continue
        v, d = it
        doubts += d
        if v not in counts:
            counts[v] = 0; order.append(v)
        counts[v] += 1
    if not counts:
        return 'HOLE', counts, doubts
    best = max(counts.values())
    tops = [v for v in order if counts[v] == best]
    if best >= 2 and len(tops) == 1:
        return tops[0], counts, doubts
    if any(is_cipher(v) for v in counts):
        return 'HOLE', counts, doubts
    return 'HOLE-TEXT', counts, doubts

# ---------- line matching ----------
def line_sim_cost(a, b):
    ka, kb = [tok_key(x) for x in a[1]], [tok_key(x) for x in b[1]]
    if not ka and not kb:
        return 0.0
    return 1.0 - difflib.SequenceMatcher(None, ka, kb, autojunk=False).ratio()

def multi_lines(seqs, readers):
    """seqs: reader -> list of (label, items). Returns list of (label, {reader: items})."""
    active = [r for r in readers if seqs.get(r)]
    if not active:
        return []
    if len(active) == 1:
        r = active[0]
        return [(lab, {r: it}) for lab, it in seqs[r]]
    ranked = sorted(active, key=lambda r: (len(seqs[r]), readers.index(r)))
    ref = ranked[(len(ranked) - 1) // 2]
    R = seqs[ref]
    cols = [(lab, {ref: it}) for lab, it in R]
    gaps = [dict() for _ in range(len(R) + 1)]
    for r in active:
        if r == ref:
            continue
        last = -1
        for i, j in lev_pairs(R, seqs[r], line_sim_cost, 0.4):
            if i is not None and j is not None:
                cols[i][1][r] = seqs[r][j][1]; last = i
            elif i is not None:
                last = i
            else:
                gaps[last + 1].setdefault(r, []).append(seqs[r][j])
    out = []
    for k in range(len(R) + 1):
        if gaps[k]:
            sub = multi_lines(gaps[k], readers)
            base = R[k - 1][0] if k > 0 else 'L00'
            for n, (lab, d) in enumerate(sub):
                out.append((base + chr(ord('a') + n % 26) * (1 + n // 26), d))
        if k < len(R):
            out.append(cols[k])
    return out

def labsort(lab):
    m = re.match(r'L(\d+)(.*)', lab)
    return (int(m.group(1)), m.group(2)) if m else (10**6, lab)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--align', choices=['lev', 'difflib'], default='lev')
    ap.add_argument('--lines', choices=['label', 'content'], default='label')
    ap.add_argument('--out', required=True)
    ap.add_argument('--tsv', required=True)
    ap.add_argument('--cols')
    ap.add_argument('--names', help='comma-separated reader names (default: file names)')
    ap.add_argument('readers', nargs='+')
    a = ap.parse_args()
    if len(a.readers) < 2:
        sys.exit('need at least 2 readers')
    names = a.names.split(',') if a.names else [p.rsplit('/', 1)[-1] for p in a.readers]
    if len(set(names)) != len(names) or len(names) != len(a.readers):
        sys.exit('reader names must be unique, one per file')
    aligner = make_tok_aligner(a.align)
    data, porder, allnotes, ign = {}, [], {}, {}
    for nm, p in zip(names, a.readers):
        pages, order, notes, ignored = parse_reader(p)
        data[nm] = pages; ign[nm] = ignored
        for (pg, lab), v in notes.items():
            allnotes.setdefault((pg, lab), []).append('%s: %s' % (nm, '; '.join(v)))
        for pg in order:
            if pg not in porder:
                porder.append(pg)
    out = ['COMBINED (combine.py v1; rule: 2-of-%d agreement, else HOLE; align=%s; lines=%s)' % (len(names), a.align, a.lines),
           'Readers (command-line order): ' + ', '.join(names), '']
    tsv = ['page\tline\treaders_with_line\treaders_voting\tref\tcolumns\tstood\tholes\tholes_text\tstood_with_doubt\tunanimous\t'
           + '\t'.join('n_' + n for n in names) + '\tnote']
    ctsv = ['page\tline\tcol\tresult\tvotes\t' + '\t'.join(names)]
    tot = dict(columns=0, stood=0, holes=0, holes_text=0, doubt=0, unan=0)
    for pg in porder:
        out.append('=== PAGE %s ===' % pg)
        if a.lines == 'label':
            labs = sorted({lab for nm in names for lab in data[nm].get(pg, {})}, key=labsort)
            linecols = [(lab, {nm: data[nm][pg][lab] for nm in names if lab in data[nm].get(pg, {})}) for lab in labs]
        else:
            seqs = {nm: [(lab, data[nm][pg][lab]) for lab in sorted(data[nm].get(pg, {}), key=labsort)] for nm in names}
            linecols = multi_lines(seqs, names)
        for lab, lines in linecols:
            cols = multi({nm: lines[nm] for nm in lines}, names, aligner)
            res, st, ho, ht, dd, un = [], 0, 0, 0, 0, 0
            for ci, col in enumerate(cols):
                v, counts, doubts = vote(col, names)
                res.append(v)
                if v == 'HOLE': ho += 1
                elif v == 'HOLE-TEXT': ht += 1
                else:
                    st += 1
                    if any(col.get(nm) is not None and col[nm][0] == v and col[nm][1] for nm in names if nm in col):
                        dd += 1
                    if counts.get(v, 0) == len(names): un += 1
                cells = []
                for nm in names:
                    if nm not in col: cells.append('-')
                    elif col[nm] is None: cells.append('[...]')
                    else: cells.append(col[nm][0] + ('?' if col[nm][1] else ''))
                ctsv.append('%s\t%s\t%d\t%s\t%s\t%s' % (pg, lab, ci + 1, v, ' '.join('%s=%d' % kv for kv in counts.items()), '\t'.join(cells)))
            out.append((lab + ' ' + ' '.join(res)).rstrip())
            ref = cols[0]['_ref'] if cols else '-'
            note = '; '.join(allnotes.get((pg, lab), []))
            tsv.append('%s\t%s\t%d\t%d\t%s\t%d\t%d\t%d\t%d\t%d\t%d\t%s\t%s' % (
                pg, lab, len(lines), sum(1 for nm in lines if lines[nm]), ref, len(cols), st, ho, ht, dd, un,
                '\t'.join(str(len(lines[nm])) if nm in lines else '-' for nm in names), note))
            for k, x in zip(['columns', 'stood', 'holes', 'holes_text', 'doubt', 'unan'], [len(cols), st, ho, ht, dd, un]):
                tot[k] += x
        out.append('')
    tsv.append('TOTAL\t\t\t\t\t%d\t%d\t%d\t%d\t%d\t%d\t%s\tignored non-L lines in pages: %s' % (
        tot['columns'], tot['stood'], tot['holes'], tot['holes_text'], tot['doubt'], tot['unan'],
        '\t'.join('' for _ in names), ', '.join('%s=%d' % (n, ign[n]) for n in names)))
    assert tot['columns'] == tot['stood'] + tot['holes'] + tot['holes_text']
    open(a.out, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    open(a.tsv, 'w', encoding='utf-8').write('\n'.join(tsv) + '\n')
    if a.cols:
        open(a.cols, 'w', encoding='utf-8').write('\n'.join(ctsv) + '\n')
    print('columns %d = stood %d + holes %d + holes_text %d ; stood with a doubt mark %d ; unanimous %d' % (
        tot['columns'], tot['stood'], tot['holes'], tot['holes_text'], tot['doubt'], tot['unan']))

if __name__ == '__main__':
    main()
