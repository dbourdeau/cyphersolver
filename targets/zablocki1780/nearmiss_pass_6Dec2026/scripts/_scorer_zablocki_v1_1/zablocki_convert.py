# zablocki_convert.py v1.1 (6 Dec 2026). Change from v1 (sha256 14cba0e4...1edb): the loose slip page of the template
# (image 102_ZbPop14_s411slip.jpg, piece 298slip) is recognised; v1 stopped on it before reading any reader file. Its page id is
# s411S (template 's411slip', or 's411S' in a reader marker) and its lines are labelled s411S01..., as in the 3 Dec frozen copy
# CIPHER_No298slip.txt. Nothing else changes.
# (v1 header follows) Reader files (packet TEMPLATE format) -> 2-of-N consensus by SCORING_PLAN.md s.6 and
# PLAN_AMENDMENT_1 -> one cipher copy per piece in the format of the frozen decoder
# /home/claude/cs_z/targets/zablocki1780/scripts/decode.py (sha256 3b1e42e9...cfe80) plus its LIST.tsv.
# Written from packet/README.txt, packet/TEMPLATE.txt (sha256 d20947df...8a2d), the plan and the decoder only.
# Usage: python3 -I zablocki_convert.py --template TEMPLATE.txt --outdir DIR --reader Fable=A.txt+B.txt --reader Gemini=G.txt --reader Astra=X.txt
#   Reader order on the command line = tie order (plan: Fable, Gemini, Astra). A reader given in parts (A+B) is one reader: its
#   page blocks are merged; a page found in two parts stops the run.
# Writes DIR/CIPHER_No<piece>.txt (39 pieces), DIR/LIST.tsv, DIR/COMBINED.txt, DIR/AGREE.tsv, DIR/COLUMNS.tsv, DIR/CONVERT_LOG.txt.
#
# Parsing: lines before the first '=== PAGE' marker are header. A page marker is matched to a template page by its scan id
#   (s315R ...) or image file name; a marker naming no template page stops the run. 'Lnn' (or 'Lnn:') and 'CW' lines are read;
#   other lines (piece headers, notes) are ignored. Tokens are space-separated; {...} and [...] are single tokens; {del:...} dropped;
#   {ins:...} placed inline; [...] (any [..]) = present, unreadable, no value.
# Group value (what must agree): the figures plus marks. A token is a group if, with '?' removed, it is figures with marks before
#   or after them in any order: '_x' (one letter under the group), '^' (straight stroke), '~' (wavy stroke). Value = figures +
#   '_x' + '^' + '~' (canonical). '?' anywhere = doubt, not part of the value. Trailing , ; : . are stripped. Any other token is
#   clear text (value = the text).
# Alignment (plan s.6.3, amendment 1(b)): lines matched by page + template line label. Equal token counts among the readers that
#   have the line: position by position. Otherwise each reader aligned to the reader with the median count (sort by (count, reader
#   order), index (n-1)//2) by token edit distance, unit costs; backtrace prefers match/substitution, deletion, insertion; tokens two
#   or more non-reference readers place in the same gap are aligned among themselves the same way.
# Per position: present = readers with a token there ([...] counts as present); absent = N - present (all N readers).
#   present < 2 and absent >= 2 -> dropped; present < 2 otherwise -> hole; present >= 2 -> the value stands if at least 2 readers
#   give it and no other value has as many votes; otherwise hole.
# Output (decoder format, as the 3 Dec copies): label '<scan><nn>' or '<scan>CW' (decode.py skips CW); groups written
#   '~' (wavy) and '^' (straight) as prefixes, then the figures, then '_x', then '?' if at least 2 of the agreeing readers carry '?'
#   (plan s.6.2); a cipher hole = 'HOLE?' (decode.py -> [?HOLE], counted as one hole); consecutive clear-text tokens -> one {...}
#   group (not scored); a hole where every vote was clear text -> '_' inside the {...} group.
# Only template lines are written as lines; a line a reader adds outside the template is written as a '#' comment (not decoded).
import sys, re, os, argparse, hashlib, collections

def tokenize(text):
    out, i, n = [], 0, len(text)
    while i < n:
        if text[i].isspace(): i += 1; continue
        if text[i] in '{[':
            j = text.find('}' if text[i] == '{' else ']', i + 1); j = n - 1 if j < 0 else j
            k = j + 1
            while k < n and not text[k].isspace(): k += 1
            out.append(text[i:k]); i = k
        else:
            j = i
            while j < n and not text[j].isspace(): j += 1
            out.append(text[i:j]); i = j
    return out

GROUP = re.compile(r'((?:_[A-Za-z]|\^|~)*)(\d+)((?:_[A-Za-z]|\^|~)*)')

def parse_token(tok):
    t = tok.strip()
    if t.startswith('['): return ('U', None, False)
    doubt = '?' in t
    t = t.replace('?', '').strip(',;:.')
    m = GROUP.fullmatch(t)
    if m:
        marks = m.group(1) + m.group(3)
        subs = re.findall(r'_([A-Za-z])', marks)
        if len(subs) <= 1 and marks.count('^') <= 1 and marks.count('~') <= 1:
            v = m.group(2) + (('_' + subs[0].lower()) if subs else '') + ('^' if '^' in marks else '') + ('~' if '~' in marks else '')
            return ('G', v, doubt)
    if not t: return ('U', None, doubt)
    return ('T', t, doubt)

def line_items(text):
    items = []
    def walk(raw):
        for t in raw:
            low = t.strip().lower()
            if low.startswith('{del:'): continue
            if low.startswith('{ins:'):
                body = t.strip()[5:]; body = body[:body.rfind('}')] if '}' in body else body
                walk(tokenize(body)); continue
            if t.strip().startswith('{'):
                items.append(('T', t.strip().strip('{}').strip() or '_', '?' in t)); continue
            items.append(parse_token(t))
    walk(tokenize(text))
    return items

def page_id(text):
    """Template page id from a marker or image name: s315R, s316L ...; the loose slip s411slip (or s411S) -> s411S."""
    m = re.search(r'(s\d+)(slip|S(?![a-z])|[LR])', text)
    if not m: return None
    return m.group(1) + ('S' if m.group(2) in ('slip', 'S') else m.group(2))

def load_template(path):
    pages = collections.OrderedDict(); piece = None; page = None
    for l in open(path, encoding='utf-8'):
        m = re.match(r'#+\s*PIECE\s+(\S+)\s*#+', l)
        if m: piece = m.group(1); continue
        m = re.match(r'===\s*PAGE:\s*image\s+(\S+)', l)
        if m:
            page = page_id(m.group(1)); pages[page] = dict(piece=piece, image=m.group(1), lines=[]); continue
        m = re.match(r'(L\d+|CW)\s*$', l)
        if m and page: pages[page]['lines'].append(m.group(1) if m.group(1) == 'CW' else 'L%02d' % int(m.group(1)[1:]))
    return pages

def parse_reader(paths, tpages):
    pages = {}
    for p in paths:
        page = None; seen = set()
        for line in open(p, encoding='utf-8-sig'):
            line = line.rstrip('\n').rstrip('\r')
            if re.match(r'\s*===\s*PAGE', line, re.I):
                page = page_id(line)
                if page is None or page not in tpages: sys.exit('STOP: %s: marker names no template page: %s' % (p, line.strip()))
                if page in pages and page not in seen: sys.exit('STOP: page %s appears in two parts of one reader' % page)
                seen.add(page); pages.setdefault(page, {}); continue
            if page is None: continue
            m = re.match(r'\s*(L(\d+)|CW)\b[\s:.)\-]*(.*)$', line)
            if not m: continue
            lab = 'CW' if m.group(1) == 'CW' else 'L%02d' % int(m.group(2))
            pages[page].setdefault(lab, []).extend(line_items(m.group(3)))
    return pages

def same(x, y): return x[0] != 'U' and y[0] != 'U' and x[1] == y[1]

def lev_pairs(a, b):
    n, m = len(a), len(b)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1): D[i][0] = i
    for j in range(1, m + 1): D[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            D[i][j] = min(D[i-1][j-1] + (0 if same(a[i-1], b[j-1]) else 1), D[i-1][j] + 1, D[i][j-1] + 1)
    pairs, i, j = [], n, m
    while i > 0 or j > 0:
        if i > 0 and j > 0 and D[i][j] == D[i-1][j-1] + (0 if same(a[i-1], b[j-1]) else 1):
            pairs.append((i-1, j-1)); i -= 1; j -= 1
        elif i > 0 and D[i][j] == D[i-1][j] + 1:
            pairs.append((i-1, None)); i -= 1
        else:
            pairs.append((None, j-1)); j -= 1
    return pairs[::-1]

def multi(seqs, readers):
    active = [r for r in readers if seqs.get(r)]
    if not active: return [], '-'
    if len(active) == 1: return [{active[0]: x} for x in seqs[active[0]]], active[0]
    if len({len(seqs[r]) for r in active}) == 1:
        return [{r: seqs[r][k] for r in active} for k in range(len(seqs[active[0]]))], 'positional'
    ranked = sorted(active, key=lambda r: (len(seqs[r]), readers.index(r)))
    ref = ranked[(len(ranked) - 1) // 2]; R = seqs[ref]
    cols = [{ref: x} for x in R]; gaps = [dict() for _ in range(len(R) + 1)]
    for r in active:
        if r == ref: continue
        last = -1
        for i, j in lev_pairs(R, seqs[r]):
            if i is not None and j is not None: cols[i][r] = seqs[r][j]; last = i
            elif i is not None: last = i
            else: gaps[last + 1].setdefault(r, []).append(seqs[r][j])
    out = []
    for k in range(len(R) + 1):
        if gaps[k]: out += multi(gaps[k], readers)[0]
        if k < len(R): out.append(cols[k])
    return out, ref

def vote(col, readers):
    present = sum(1 for r in readers if r in col)
    if present < 2:
        return ('DROP', None, None) if len(readers) - present >= 2 else ('HOLE', None, 'G' if any(col[r][0] == 'G' for r in col) else ('T' if col and all(col[r][0] == 'T' for r in col) else 'G'))
    counts, order = {}, []
    for r in readers:
        if r in col and col[r][0] != 'U':
            k = (col[r][0], col[r][1])
            if k not in counts: counts[k] = 0; order.append(k)
            counts[k] += 1
    if counts:
        best = max(counts.values()); tops = [k for k in order if counts[k] == best]
        if best >= 2 and len(tops) == 1:
            k = tops[0]
            nd = sum(1 for r in readers if r in col and col[r][0] == k[0] and col[r][1] == k[1] and col[r][2])
            return ('STOOD', k, nd >= 2)
    kinds = {k[0] for k in counts}
    return ('HOLE', None, 'T' if kinds == {'T'} else 'G')

def render_group(v, doubt):
    m = re.fullmatch(r'(\d+)(_[a-z])?(\^)?(~)?', v)
    return (('~' if m.group(4) else '') + ('^' if m.group(3) else '') + m.group(1) + (m.group(2) or '') + ('?' if doubt else ''))

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--template', required=True); ap.add_argument('--outdir', required=True)
    ap.add_argument('--reader', action='append', required=True)
    a = ap.parse_args()
    names, files = [], {}
    for spec in a.reader:
        nm, _, ps = spec.partition('='); names.append(nm); files[nm] = ps.split('+')
    if len(set(names)) != len(names) or len(names) < 2: sys.exit('STOP: need 2+ readers with unique names')
    tp = load_template(a.template)
    data = {nm: parse_reader(files[nm], tp) for nm in names}
    os.makedirs(a.outdir, exist_ok=True)
    comb = ['COMBINED zablocki1792 (zablocki_convert.py v1.1; 2-of-%d; readers in order: %s)' % (len(names), ', '.join(names)), '']
    agree = ['piece\tpage\tline\treaders_with_line\tmode_or_ref\tpositions\tstood_groups\tstood_text\tholes\tholes_text\tdropped\tstood_with_doubt\t' + '\t'.join('n_' + n for n in names)]
    ctsv = ['piece\tpage\tline\tpos\tresult\t' + '\t'.join(names)]
    pieces = collections.OrderedDict()
    tot = collections.Counter(); per = collections.defaultdict(collections.Counter)
    for pg, info in tp.items():
        pc = info['piece']; rows = pieces.setdefault(pc, [])
        comb.append('=== PAGE %s (piece %s) ===' % (pg, pc))
        rlabs = {lab for nm in names for lab in data[nm].get(pg, {})}
        extra = sorted(rlabs - set(info['lines']))
        for lab in info['lines'] + extra:
            seqs = {nm: data[nm][pg][lab] for nm in names if lab in data[nm].get(pg, {})}
            cols, mode = multi(seqs, names)
            parts, clear = [], []
            c = collections.Counter()
            def flush():
                if clear: parts.append('{' + ' '.join(x.replace('{', '').replace('}', '') for x in clear) + '}'); clear.clear()
            for k, col in enumerate(cols):
                kind, val, extra_ = vote(col, names)
                cells = []
                for nm in names:
                    if nm not in col: cells.append('-')
                    elif col[nm][0] == 'U': cells.append('[...]')
                    else: cells.append(col[nm][1] + ('?' if col[nm][2] else ''))
                if kind == 'STOOD' and val[0] == 'G':
                    flush(); parts.append(render_group(val[1], extra_)); c['sg'] += 1; c['dd'] += extra_; res = parts[-1]
                elif kind == 'STOOD':
                    clear.append(val[1]); c['st'] += 1; res = '{' + val[1] + '}'
                elif kind == 'HOLE' and extra_ == 'T':
                    clear.append('_'); c['ht'] += 1; res = 'HOLE-TEXT'
                elif kind == 'HOLE':
                    flush(); parts.append('HOLE?'); c['h'] += 1; res = 'HOLE?'
                else:
                    c['dr'] += 1; res = 'DROP'
                ctsv.append('%s\t%s\t%s\t%d\t%s\t%s' % (pc, pg, lab, k + 1, res, '\t'.join(cells)))
            flush()
            outlab = pg + ('CW' if lab == 'CW' else lab[1:])
            comb.append((lab + ' ' + ' '.join(parts)).rstrip())
            if lab in info['lines']:
                rows.append((outlab + ' ' + ' '.join(parts)).rstrip())
                if lab != 'CW':
                    for k_ in ('sg', 'st', 'h', 'ht', 'dr', 'dd'): per[pc][k_] += c[k_]; tot[k_] += c[k_]
            else:
                rows.append('# not in the template (not decoded): %s %s' % (outlab, ' '.join(parts))); per[pc]['extra'] += 1; tot['extra'] += 1
            agree.append('%s\t%s\t%s\t%d\t%s\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%s' % (pc, pg, lab, len(seqs), mode, len(cols), c['sg'], c['st'], c['h'], c['ht'], c['dr'], c['dd'],
                         '\t'.join(str(len(seqs[nm])) if nm in seqs else '-' for nm in names)))
        comb.append('')
    lst = ['no\tfile']
    log = ['CONVERT_LOG zablocki_convert.py v1.1; readers in order: ' + ', '.join(names), 'template sha256 ' + hashlib.sha256(open(a.template, 'rb').read()).hexdigest()]
    for nm in names:
        for p in files[nm]: log.append('reader %s: %s sha256 %s' % (nm, p, hashlib.sha256(open(p, 'rb').read()).hexdigest()))
    log.append('piece\tgroups_stood\tholes\tclear_tokens_stood\tclear_holes\tdropped\tstood_with_doubt\textra_lines\tfile\tsha256   (template L-lines only; CW excluded as decode.py skips it)')
    for pc, rows in pieces.items():
        fn = os.path.join(a.outdir, 'CIPHER_No%s.txt' % pc)
        hdr = ['# No %s: 2-of-%d consensus of %s (zablocki_convert.py v1.1). Conventions: _a letter under group; ^ straight; ~ wavy; ? doubtful (kept where 2 agreeing readers carry it); HOLE? = readers did not agree (decodes [?HOLE]); {..} clear words; <scan>CW catchword.' % (pc, len(names), ', '.join(names))]
        open(fn, 'w', encoding='utf-8').write('\n'.join(hdr + rows) + '\n')
        lst.append('%s\t%s' % (pc, os.path.abspath(fn)))
        q = per[pc]
        log.append('%s\t%d\t%d\t%d\t%d\t%d\t%d\t%d\t%s\t%s' % (pc, q['sg'], q['h'], q['st'], q['ht'], q['dr'], q['dd'], q['extra'], os.path.basename(fn), hashlib.sha256(open(fn, 'rb').read()).hexdigest()))
    log.append('TOTAL\t%d\t%d\t%d\t%d\t%d\t%d\t%d' % (tot['sg'], tot['h'], tot['st'], tot['ht'], tot['dr'], tot['dd'], tot['extra']))
    for fn, body in [('LIST.tsv', lst), ('COMBINED.txt', comb), ('AGREE.tsv', agree), ('COLUMNS.tsv', ctsv), ('CONVERT_LOG.txt', log)]:
        open(os.path.join(a.outdir, fn), 'w', encoding='utf-8').write('\n'.join(body) + '\n')
    print('\n'.join(log[-3:]))

if __name__ == '__main__':
    main()
