# nap.py v1.1 (NAP-CMP-24; from NAP-CMP-23 nap.py v1.0: REC for R8090-R8107, BLIND_N1 parser, one-side-only pages left out): shared parsing, alignment and tokenising helpers. Structure only; the key is loaded only by S3/S2 callers.
import re, os, json, importlib.util, sys
LEAD = '/home/claude/lead'
PKG = LEAD + '/pkg/naples1745'
W = PKG + '/targets/naples1745/work'
N2 = LEAD + '/out/BLIND_N2/blind_figures_v1.0.txt'
N3 = LEAD + '/out/BLIND_N3/blind_figures_v1.0.txt'
N1 = LEAD + '/out/BLIND_N1/blind_figures_v1.0.txt'
KEYS = {'A1.0': PKG + '/PRIVATE_KEY/work/S2_01/K1_key/S2_01 key INTERNAL v1.0 22Dec2026.json',
        'A1.1': PKG + '/PRIVATE_KEY/work/S2_02/K2_key_v1.1_proposal/S2_02 key INTERNAL v1.1 PROPOSAL 22Dec2026.json',
        'BC1.0': PKG + '/PRIVATE_KEY/work/S2_BC/K2_key_frozen/S2_BC key INTERNAL v1.0 23Dec2026.json'}
KEY_SHA = {'A1.0': 'a7ba600eaad1ac05c276b688553e57a69d3748418cc727479d32ebd4a1cc3b21',
           'A1.1': '24779a62a8c19153f6cfc650dbfc018bcc48026f66f6f82a3fc2bf0d28251003',
           'BC1.0': '552b06a6750cbae644f78c5f16df4a795fa90e67471ac058988154cf868284e0'}
S01 = W + '/S2_01/T1_train_transcription/S2_01 training transcription v1.0 22Dec2026.txt'
# record -> (system, key, raw file or None, decoder file, frozen tokenised transcription, role)
def _r(stage, sub): return W + '/' + stage + '/' + sub
REC = {}
for r in ['R8090', 'R8091', 'R8092', 'R8107']:
    REC[r] = ('A', 'A1.1', _r('S2_04', 'T1_transcription/raw/%s.txt' % r), _r('S2_04', 'D1_decode/decode_v1.1.py'), _r('S2_04', 'T1_transcription/S2_04 transcription v1.0 23Dec2026.txt'), 'held-out')
for r in ['R8094', 'R8095', 'R8096', 'R8098', 'R8099', 'R8101', 'R8103', 'R8104', 'R8105']:
    REC[r] = ('A', 'A1.0', _r('S2_03b', 'T1_transcription/raw/%s.txt' % r), _r('S2_03b', 'D1_decode/decode_v1.0.py'), _r('S2_03b', 'T1_transcription/S2_03b transcription v1.0 23Dec2026.txt'), 'held-out')
for r in ['R8093', 'R8097', 'R8100', 'R8106']:
    REC[r] = ('BC', 'BC1.0', _r('S2_BC', 'T1_transcription/raw/%s.txt' % r), _r('S2_BC', 'D2_decode/decode_v1_0.py'), None, 'training')
ORDER = sorted(REC)

def pkey(p):  # file-name order of page names: P, P1, P2, P3
    return (len(p), p)

# ---------- our side ----------
def _pages_from_header(h, rec):
    m = re.search(r'IMG_%s_I\d+_(P\d?)((?:[^|\]]*))' % rec, h)
    if not m: return None, []
    lst = [m.group(1)] + re.findall(r'\b(P\d)\b', m.group(2))
    return m.group(1), lst

def parse_ours(rec):
    """-> list of events per page: [(page, [line, ...])], line = list of events ('d', sym, doubt) | ('c', text)"""
    sysn, key, raw, dec, tx, role = REC[rec]
    pages = []; cur = None; plist = []
    if raw:
        for ln in open(raw, encoding='utf-8'):
            ln = ln.rstrip('\n')
            if ln.startswith('['):
                if cur is None:
                    p, plist = _pages_from_header(ln, rec)
                else:
                    m = re.search(r'_(P\d?)\b', ln); n = re.search(r'page (\d+)', ln)
                    p = m.group(1) if m else plist[int(n.group(1)) - 1]
                cur = (p, []); pages.append(cur); continue
            if ln.startswith('#'):
                m = re.search(r'\b(P\d)\b', ln)
                if m: cur = (m.group(1), []); pages.append(cur)
                continue
            if not ln.strip(): continue
            ev = []
            for part in re.split(r'(\{[^}]*\})', ln):
                if part.startswith('{'): ev.append(('c', part)); continue
                for m in re.finditer(r'([\dx])(\?)?', part): ev.append(('d', m.group(1), bool(m.group(2))))
            cur[1].append(ev)
    else:  # S2_01 tokenised -> figures
        on = False
        for ln in open(tx, encoding='utf-8'):
            ln = ln.rstrip('\n')
            if ln.startswith('#') or not ln.strip(): continue
            if ln.startswith('['):
                on = ln[1:].split()[0] == rec
                if on:
                    m = re.search(r'_(P\d?)\b', ln); cur = (m.group(1), []); pages.append(cur)
                continue
            if not on: continue
            ev = []
            for part in re.split(r'(\{[^}]*\})', ln):
                if part.startswith('{'): ev.append(('c', part)); continue
                for t in part.split():
                    if t in ('|', '='): continue
                    if t == '/': ev.append(('d', '2', False)); continue
                    if t == '.': ev.append(('d', '6', False)); continue
                    if t == ':': ev.append(('d', '8', False)); continue
                    if t in ('?', '?/'):
                        ev += [('d', 'x', False), ('d', 'x', False)]
                        if t == '?/': ev.append(('d', '2', False))
                        continue
                    q = '?' in t; core = t
                    term = core.endswith('/'); core = core.rstrip('/')
                    core = core.replace('!', '')
                    ds = re.findall(r'\d\??', core)
                    for d in ds: ev.append(('d', d[0], d.endswith('?') or q))
                    if re.fullmatch(r'\d\?\?', t): ev.append(('d', 'x', False))  # '7??' = 7 then an unreadable figure
                    if term: ev.append(('d', '2', False))
            cur[1].append(ev)
    # merge pages of the same name (a header then a '#P..' line may repeat), keep first-seen order
    out = []
    for p, ls in pages:
        if out and out[-1][0] == p: out[-1][1].extend(ls)
        elif ls or not out: out.append((p, ls))
    return [x for x in out if x[1]]

# ---------- blind side ----------
NOTE_WORDS = re.compile(r'blot|stroke|struck|figure|flourish|paraph|written|mark|correction|ink|overwritten|\[|raised|margin|heavier|caret|braces', re.I)
FIG = re.compile(r'\[([0-9a])\|([0-9a])\]|x\[\?\]|([0-9a])\[\?\]|([0-9a])')
def _figs(part):
    ev = []
    for m in FIG.finditer(part):
        if m.group(1): ev.append(('d', m.group(1), True, {m.group(1), m.group(2)}))
        elif m.group(0) == 'x[?]': ev.append(('d', 'x', False, None))
        elif m.group(3): ev.append(('d', m.group(3), True, None))
        else: ev.append(('d', m.group(4), False, None))
    return ev

def parse_blind_file(path, kind):
    """-> {rec: [(page, [(lineno, events, n_declared)])]} ; events ('d', sym, doubt, opts) | ('c', text)"""
    R = {}; rec = None; page = None
    for ln in open(path, encoding='utf-8'):
        ln = ln.rstrip('\n')
        m = re.match(r'=== (R\d{4})', ln)
        if m: rec = m.group(1); R[rec] = []; page = None; continue
        if rec is None: continue
        if kind == 'N2':
            m = re.match(r'-- page (P\d?)', ln)
            if m: page = m.group(1); R[rec].append((page, [])); continue
            m = re.match(r'(\d+): (.*?)\s*<n=(\d+)>\s*(.*)$', ln)
            if not m: continue
            body, n, tail = m.group(2), int(m.group(3)), m.group(4)
            lineno = m.group(1)
        else:
            m = re.match(r'--- (P\d?)\b', ln)
            if m: page = m.group(1); R[rec].append((page, [])); continue
            if ln.startswith('--- ') or ln.startswith('NOTES') or ln.startswith('HIGH-ZOOM') or ln.startswith('SUMMARY'):
                if ln.startswith('HIGH-ZOOM') or ln.startswith('SUMMARY'): rec = None
                continue
            m = re.match(r'L(\d+) (.*?)\s*\[n=(\d+)\]\s*$', ln)
            if not m: continue
            body, n, lineno = m.group(2), int(m.group(3)), m.group(1)
            if page is None: page = 'P'; R[rec].append((page, []))
        body = re.sub(r'\([^)]*\)', ' ', body) if kind == 'N3' else body
        parts = re.split(r'(\{[^}]*\})', body)
        ev = []
        # index of last part holding a figure
        lastfig = max([i for i, p in enumerate(parts) if not p.startswith('{') and _figs(p)] or [-1])
        for i, part in enumerate(parts):
            if part.startswith('{'):
                if kind == 'N2' and i > lastfig and NOTE_WORDS.search(part): continue  # trailing note, not clear text
                if NOTE_WORDS.search(part) and kind == 'N2': continue                   # interior note
                ev.append(('c', part)); continue
            ev += _figs(part)
        R[rec][-1][1].append((lineno, ev, n))
    return R

def parse_blind_n1(path):
    """BLIND_N1 -> {rec: [(page, [(lineno, events, n_declared)])]}; pages with no figure line are kept empty (dropped later)"""
    R = {}; rec = None
    for ln in open(path, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if ln.startswith('RE-READ AT HIGHER ZOOM'): break
        m = re.match(r'=== (R\d{4}).*?IMG_R\d{4}_I\d+_(P\d?)\b', ln)
        if m:
            rec = m.group(1); R.setdefault(rec, []).append((m.group(2), [])); continue
        if rec is None: continue
        m = re.match(r'L(\d+) \[(\d+)\] (.*)$', ln)
        if not m: continue
        lineno, n, body = m.group(1), int(m.group(2)), m.group(3)
        body = re.sub(r'\([^)]*\)', ' ', body)
        ev = []
        for part in re.split(r'(\{[^}]*\})', body):
            if part.startswith('{'): ev.append(('c', part)); continue
            ev += _figs(part)
        R[rec][-1][1].append((lineno, ev, n))
    return R

def load_blind():
    return parse_blind_n1(N1)

# ---------- flatten ----------
def flat_ours(pages):
    F = []
    for p, ls in pages:
        for li, ev in enumerate(ls, 1):
            k = 0
            for e in ev:
                if e[0] == 'd': k += 1; F.append(dict(sym=e[1], doubt=e[2], opts=None, page=p, line=li, pos=k))
    return F
def flat_blind(pages):
    F = []
    for p, ls in pages:
        for lineno, ev, n in ls:
            k = 0
            for e in ev:
                if e[0] == 'd': k += 1; F.append(dict(sym=e[1], doubt=e[2], opts=e[3], page=p, line=int(lineno), pos=k))
    return F

# ---------- alignment ----------
def cost(o, b):
    if b['opts'] is not None:
        if o['sym'] in b['opts']: return 0.0
        if o['sym'] == 'x': return 0.5
        return 1.0
    if o['sym'] == b['sym']: return 0.0 if o['sym'] != 'x' else 0.5
    if 'x' in (o['sym'], b['sym']): return 0.5
    if b['sym'] == 'a' and o['sym'] == '2': return 0.5
    return 1.0
def align(A, B):
    n, m = len(A), len(B)
    INF = 1e18
    D = [[0.0] * (m + 1) for _ in range(n + 1)]
    P = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1): D[i][0] = i; P[i][0] = 1
    for j in range(1, m + 1): D[0][j] = j; P[0][j] = 2
    for i in range(1, n + 1):
        Di, Dp, Pi, a = D[i], D[i - 1], P[i], A[i - 1]
        for j in range(1, m + 1):
            s = Dp[j - 1] + cost(a, B[j - 1]); u = Dp[j] + 1; l = Di[j - 1] + 1
            if s <= u and s <= l: Di[j] = s; Pi[j] = 0
            elif u <= l: Di[j] = u; Pi[j] = 1
            else: Di[j] = l; Pi[j] = 2
    i, j = n, m; out = []
    while i > 0 or j > 0:
        p = P[i][j]
        if i > 0 and j > 0 and p == 0: out.append((i - 1, j - 1)); i -= 1; j -= 1
        elif i > 0 and (j == 0 or p == 1): out.append((i - 1, None)); i -= 1
        else: out.append((None, j - 1)); j -= 1
    return out[::-1], D[n][m]
def classify(o, b):
    if o is None: return 'ONLY_BLIND'
    if b is None: return 'ONLY_OURS'
    if o['sym'] == 'x' or b['sym'] == 'x': return 'UNREAD'
    if b['opts'] is not None: return 'AGREE_AB' if o['sym'] in b['opts'] else 'DIFFER'
    if o['sym'] == b['sym']: return 'AGREE'
    if b['sym'] == 'a' and o['sym'] == '2': return 'A_SIGN'
    return 'DIFFER'

def doubled_runs(cols, A, B):
    """mark ONLY_<side> runs >=3 whose figures repeat the run just before or after on that side -> set of col idx"""
    marks = {}
    k = 0
    while k < len(cols):
        c = cols[k]['cls']
        if c in ('ONLY_OURS', 'ONLY_BLIND'):
            e = k
            while e + 1 < len(cols) and cols[e + 1]['cls'] == c: e += 1
            L = e - k + 1
            if L >= 3:
                side, S = ('o', A) if c == 'ONLY_OURS' else ('b', B)
                idx = [cols[t][side] for t in range(k, e + 1)]
                run = [S[t]['sym'] for t in idx]
                a0, a1 = idx[0], idx[-1]
                before = [x['sym'] for x in S[max(0, a0 - L):a0]]
                after = [x['sym'] for x in S[a1 + 1:a1 + 1 + L]]
                if run == before or run == after:
                    for t in range(k, e + 1): marks[t] = side
            k = e + 1
        else: k += 1
    return marks

def units_for(rec, ours_pages, blind_pages):
    """-> (list of (label, oursFlat, blindFlat), mode, left_out) ; v1.1: pages with figures on one side only are left out and reported"""
    ours_pages = [(p, ls) for p, ls in ours_pages if any(e[0] == 'd' for ev in ls for e in ev)]
    bl = [(p, ls) for p, ls in blind_pages if any(e[0] == 'd' for _, ev, _ in ls for e in ev)]
    left = ['%s %s: blind only, %d figures' % (rec, p, sum(1 for _, ev, _ in ls for e in ev if e[0] == 'd')) for p, ls in bl if p not in {q for q, _ in ours_pages}]
    left += ['%s %s: blind page with no figures' % (rec, p) for p, ls in blind_pages if (p, ls) not in bl]
    left += ['%s %s: ours only, %d figures' % (rec, p, len(flat_ours([(p, ls)]))) for p, ls in ours_pages if p not in {q for q, _ in bl}]
    common = {p for p, _ in ours_pages} & {p for p, _ in bl}
    ours_pages = [(p, ls) for p, ls in ours_pages if p in common]; blind_pages = [(p, ls) for p, ls in bl if p in common]
    op = sorted({p for p, _ in ours_pages}, key=pkey); bp = sorted({p for p, _ in blind_pages}, key=pkey)
    if op == bp and len(op) == len(ours_pages) and len(bp) == len(blind_pages):
        do = dict(ours_pages); db = dict(blind_pages)
        return [(p, flat_ours([(p, do[p])]), flat_blind([(p, db[p])])) for p in op], 'per page', left
    return [('whole', flat_ours(ours_pages), flat_blind(blind_pages))], 'whole record (pages ours %s, blind %s)' % (','.join(p for p, _ in ours_pages), ','.join(p for p, _ in blind_pages)), left
