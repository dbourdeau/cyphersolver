# ogrodzki_convert.py v1 (5 Dec 2026). Reader files (packet TEMPLATE format) -> 2-of-N consensus by the rule of SCORING_PLAN.md s.7
# and PLAN_AMENDMENT_1 -> one transcription per page in the R4 input format of the frozen decoder
# /home/claude/bb_ogrodzki/r4/decode.py (sha256 8afae7c5...d6f2): 'LABEL group group ...', '#' lines skipped, 'CW' skipped.
# Usage: python3 -I ogrodzki_convert.py --outdir DIR --names Fable,Gemini,Astra READER1 READER2 READER3
# Writes DIR/COMBINED.txt, DIR/AGREE.tsv (per line), DIR/COLUMNS.tsv (per position), DIR/tx_s587R.txt, tx_s584.txt, tx_s582L.txt,
#   tx_s582R.txt, DIR/CONVERT_LOG.txt. Standard library only; deterministic.
#
# Parsing: lines before the first '=== PAGE' marker are header (ignored). The page is found by the image name in the marker
#   (s587R, s584, s582L, s582R). 'Lnn' (or 'Lnn:') and 'CW' lines are read; other lines ignored. Tokens space-separated;
#   {...} and [...] are single tokens; {del:...} dropped; {ins:...} placed inline; [...] (any [..]) = present but unreadable (no value).
# Group value (what must agree): figures + marks. A token is parsed as figures, then marks in any order: '½', '_x' (one letter), '^';
#   '?' anywhere = doubt (not part of the value); trailing , ; : . stripped. Canonical form = figures + '½' + '_x' + '^' (the order
#   decode.py's pattern expects). A mark is agreed only if 2 readers give the same figures AND the same marks. A token that is not
#   figures+marks (e.g. a word, 'σ8') keeps its text as its value; decode.py gives it class X (shown to the judge as ∅).
# Doubt: the stood group carries '?' only if every reader that gave the stood value marked it doubtful (s.7.2 'kept only where the
#   agreeing readers carry them'). decode.py does not change a value or class for '?'.
# Alignment (s.7.3, amendment 1(b)): lines matched by page + L-number. If every reader that has the line gives the same token count,
#   tokens are compared position by position. Otherwise each reader is aligned to the reader with the median count (sort by
#   (count, reader order), index (n-1)//2; ties = earlier reader in the --names order) by token edit distance, unit costs; backtrace
#   prefers substitution/match, then deletion, then insertion. Tokens that two or more non-reference readers place in the same gap
#   are aligned among themselves by the same procedure (recursive).
# Per position: present = readers with a token there (an unreadable [...] counts as present); absent = N - present (all N readers,
#   including a reader without the line).
#   present < 2 and absent >= 2 -> dropped (not in the transcription); present < 2 otherwise -> hole;
#   present >= 2 -> the value stands if at least 2 readers give it and no other value has as many; otherwise hole.
#   A hole is written '[...]' (decode.py: no pattern match -> class X, empty value -> make_packet.py shows ∅).
# Scored lines (SCORING_PLAN s.2): s587R L01-L18, s584 L02-L17, s582L L01-L27 (+CW, skipped by decode.py), s582R L01-L15.
#   Other lines are written to the tx file as '#' comments only. Lines left with no group are written as comments
#   (decode.py cannot take a label with no group).
# Labels as in R4: s587R01, s584L02, s582L01, s582R01; CW.
import sys, re, os, argparse, hashlib

PAGES = [('s587R', 's587R', range(1, 19)), ('s584', 's584L', range(2, 18)), ('s582L', 's582L', range(1, 28)), ('s582R', 's582R', range(1, 16))]

def tokenize(text):
    out, i, n = [], 0, len(text)
    while i < n:
        if text[i].isspace():
            i += 1; continue
        if text[i] in '{[':
            j = text.find('}' if text[i] == '{' else ']', i + 1)
            j = n - 1 if j < 0 else j
            k = j + 1
            while k < n and not text[k].isspace():
                k += 1
            out.append(text[i:k]); i = k
        else:
            j = i
            while j < n and not text[j].isspace():
                j += 1
            out.append(text[i:j]); i = j
    return out

def parse_token(tok):
    """-> (value, doubt) or (None, doubt) for unreadable."""
    t = tok.strip()
    if t.startswith('['):
        return (None, '?' in t[t.rfind(']'):])
    doubt = '?' in t
    t = t.replace('?', '').strip(',;:.')
    m = re.fullmatch(r'(\d+)((?:½|_[A-Za-z]|\^)*)', t)
    if not m:
        return (t, doubt)
    marks = m.group(2)
    half = '½' if '½' in marks else ''
    subs = re.findall(r'_([A-Za-z])', marks)
    dash = '^' if '^' in marks else ''
    if len(subs) > 1 or marks.count('½') > 1 or marks.count('^') > 1:
        return (t, doubt)  # odd mark set: keep raw text as the value
    sub = ('_' + subs[0].lower()) if subs else ''
    return (m.group(1) + half + sub + dash, doubt)

def line_items(text):
    items = []
    def walk(raw):
        for t in raw:
            low = t.strip().lower()
            if low.startswith('{del:'):
                continue
            if low.startswith('{ins:'):
                body = t.strip()[5:]
                body = body[:body.rfind('}')] if '}' in body else body
                walk(tokenize(body)); continue
            if t.strip().startswith('{'):
                continue  # any other {...} note is not a group
            items.append(parse_token(t))
    walk(tokenize(text))
    return items

def page_of(marker):
    m = re.search(r's(587R|584|582L|582R)', marker)
    return 's' + m.group(1) if m else None

def parse_reader(path):
    pages, page = {}, None
    for line in open(path, encoding='utf-8-sig'):
        line = line.rstrip('\n').rstrip('\r')
        if re.match(r'\s*===\s*PAGE', line):
            page = page_of(line); pages.setdefault(page, {}); continue
        if page is None:
            continue
        m = re.match(r'\s*(L(\d+)|CW)\b[\s:.)\-]*(.*)$', line)
        if not m:
            continue
        lab = 'CW' if m.group(1) == 'CW' else 'L%02d' % int(m.group(2))
        pages[page].setdefault(lab, []).extend(line_items(m.group(3)))
    return pages

def lev_pairs(a, b):
    n, m = len(a), len(b)
    sub = lambda x, y: 0 if (x[0] is not None and x[0] == y[0]) else 1
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1): D[i][0] = i
    for j in range(1, m + 1): D[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i][j] = min(D[i-1][j-1] + sub(a[i-1], b[j-1]), D[i-1][j] + 1, D[i][j-1] + 1)
    pairs, i, j = [], n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0 and D[i][j] == D[i-1][j-1] + sub(a[i-1], b[j-1]):
            pairs.append((i-1, j-1)); i -= 1; j -= 1
        elif i > 0 and D[i][j] == D[i-1][j] + 1:
            pairs.append((i-1, None)); i -= 1
        else:
            pairs.append((None, j-1)); j -= 1
    return pairs[::-1]

def multi(seqs, readers):
    active = [r for r in readers if seqs.get(r)]
    if not active:
        return [], '-'
    if len(active) == 1:
        return [{active[0]: x} for x in seqs[active[0]]], active[0]
    if len({len(seqs[r]) for r in active}) == 1:
        L = len(seqs[active[0]])
        return [{r: seqs[r][k] for r in active} for k in range(L)], 'positional'
    ranked = sorted(active, key=lambda r: (len(seqs[r]), readers.index(r)))
    ref = ranked[(len(ranked) - 1) // 2]
    R = seqs[ref]
    cols = [{ref: x} for x in R]
    gaps = [dict() for _ in range(len(R) + 1)]
    for r in active:
        if r == ref:
            continue
        last = -1
        for i, j in lev_pairs(R, seqs[r]):
            if i is not None and j is not None:
                cols[i][r] = seqs[r][j]; last = i
            elif i is not None:
                last = i
            else:
                gaps[last + 1].setdefault(r, []).append(seqs[r][j])
    out = []
    for k in range(len(R) + 1):
        if gaps[k]:
            out += multi(gaps[k], readers)[0]
        if k < len(R):
            out.append(cols[k])
    return out, ref

def vote(col, readers):
    N = len(readers)
    present = sum(1 for r in readers if r in col)
    absent = N - present
    if present < 2:
        return ('DROP' if absent >= 2 else 'HOLE'), None
    counts, order = {}, []
    for r in readers:
        if r in col and col[r][0] is not None:
            v = col[r][0]
            if v not in counts:
                counts[v] = 0; order.append(v)
            counts[v] += 1
    if counts:
        best = max(counts.values()); tops = [v for v in order if counts[v] == best]
        if best >= 2 and len(tops) == 1:
            v = tops[0]
            alld = all(col[r][1] for r in readers if r in col and col[r][0] == v)
            return 'STOOD', v + ('?' if alld else '')
    return 'HOLE', None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--outdir', required=True)
    ap.add_argument('--names', required=True)
    ap.add_argument('readers', nargs='+')
    a = ap.parse_args()
    names = a.names.split(',')
    if len(names) != len(a.readers) or len(set(names)) != len(names) or len(names) < 2:
        sys.exit('STOP: need 2+ readers with unique names, one per file')
    data = {nm: parse_reader(p) for nm, p in zip(names, a.readers)}
    for nm in names:
        if None in data[nm]:
            sys.exit('STOP: reader %s has a page marker naming no known page' % nm)
    os.makedirs(a.outdir, exist_ok=True)
    comb = ['COMBINED ogrodzki1774 (ogrodzki_convert.py v1; 2-of-%d; readers in order: %s)' % (len(names), ', '.join(names)), '']
    agree = ['page\tline\tscored\treaders_with_line\tmode_or_ref\tpositions\tstood\tholes\tdropped\tstood_with_doubt\t' + '\t'.join('n_' + n for n in names)]
    ctsv = ['page\tline\tpos\tresult\t' + '\t'.join(names)]
    log = ['CONVERT_LOG ogrodzki_convert.py v1; readers in order: ' + ', '.join(names)]
    for nm, p in zip(names, a.readers):
        log.append('reader %s: %s sha256 %s' % (nm, p, hashlib.sha256(open(p, 'rb').read()).hexdigest()))
    log.append('page\tscored_lines_written\tgroups_written\tstood\tholes\tdropped\tunscored_lines\tfile\tsha256')
    for pg, prefix, scored in PAGES:
        comb.append('=== PAGE %s ===' % pg)
        tx = ['# tx_%s: 2-of-%d consensus (%s) by ogrodzki_convert.py v1; holes written [...]' % (pg, len(names), ', '.join(names))]
        labs = sorted({lab for nm in names for lab in data[nm].get(pg, {})}, key=lambda l: (l == 'CW', l))
        t = dict(lines=0, groups=0, stood=0, holes=0, drop=0, unscored=0)
        for lab in labs:
            seqs = {nm: data[nm][pg][lab] for nm in names if lab in data[nm].get(pg, {})}
            cols, mode = multi(seqs, names)
            res = []; st = ho = dr = dd = 0
            for k, col in enumerate(cols):
                kind, v = vote(col, names)
                cells = []
                for nm in names:
                    if nm not in col: cells.append('-')
                    elif col[nm][0] is None: cells.append('[...]')
                    else: cells.append(col[nm][0] + ('?' if col[nm][1] else ''))
                ctsv.append('%s\t%s\t%d\t%s\t%s' % (pg, lab, k + 1, v if kind == 'STOOD' else kind, '\t'.join(cells)))
                if kind == 'STOOD':
                    res.append(v); st += 1; dd += v.endswith('?')
                elif kind == 'HOLE':
                    res.append('[...]'); ho += 1
                else:
                    dr += 1
            is_scored = lab == 'CW' or (lab.startswith('L') and int(lab[1:]) in scored)
            comb.append((lab + ' ' + ' '.join(res)).rstrip())
            agree.append('%s\t%s\t%s\t%d\t%s\t%d\t%d\t%d\t%d\t%d\t%s' % (pg, lab, 'yes' if is_scored else 'no', len(seqs), mode, len(cols),
                         st, ho, dr, dd, '\t'.join(str(len(seqs[nm])) if nm in seqs else '-' for nm in names)))
            outlab = 'CW' if lab == 'CW' else prefix + lab[1:]
            if not is_scored:
                tx.append('# not scored (outside the plan\'s lines): %s %s' % (outlab, ' '.join(res))); t['unscored'] += 1
            elif not res:
                tx.append('# no group left: %s' % outlab)
            else:
                tx.append(outlab + ' ' + ' '.join(res))
                if lab != 'CW':
                    t['lines'] += 1; t['groups'] += len(res); t['stood'] += st; t['holes'] += ho
            if is_scored and lab != 'CW':
                t['drop'] += dr
        comb.append('')
        fn = os.path.join(a.outdir, 'tx_%s.txt' % pg)
        open(fn, 'w', encoding='utf-8').write('\n'.join(tx) + '\n')
        assert t['groups'] == t['stood'] + t['holes']
        log.append('%s\t%d\t%d\t%d\t%d\t%d\t%d\t%s\t%s' % (pg, t['lines'], t['groups'], t['stood'], t['holes'], t['drop'], t['unscored'],
                   os.path.basename(fn), hashlib.sha256(open(fn, 'rb').read()).hexdigest()))
    log.append('(groups, stood, holes and dropped count scored L-lines only; CW excluded as decode.py skips it)')
    for fn, body in [('COMBINED.txt', comb), ('AGREE.tsv', agree), ('COLUMNS.tsv', ctsv), ('CONVERT_LOG.txt', log)]:
        open(os.path.join(a.outdir, fn), 'w', encoding='utf-8').write('\n'.join(body) + '\n')
    print('\n'.join(log))

if __name__ == '__main__':
    main()
