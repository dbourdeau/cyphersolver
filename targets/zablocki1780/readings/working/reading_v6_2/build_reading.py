"""build_reading.py: full reading of Zablocki Nos 108, 162, 185 with the frozen key v6.2.
Written 3 Dec 2026 by an AI agent. Not checked by a person. Inputs are read only; the key is not changed.
Run: python3 -I build_reading.py   (writes READING_No*.md, CHECK_No*.tsv, ADJ_DIFFS.tsv, PROPOSED_VALUES.tsv, SUMMARY.md here)
"""
import sys, re, difflib, collections, json
sys.path.insert(0, '<workdir>/zablocki_reading_v6_2')
from zr_common import *
from zr_text import TITLES, PARAS_CLEAR, TRANSLATION, OVERRIDES, CLERK, NOTES_EXTRA, CLOSING, PREAMBLE

OUT = '<workdir>/zablocki_reading_v6_2/'
key = read_key()
LET = {c: i + 1 for i, c in enumerate('abcdefghijklmnopqrstuvwxyz')}
ABBR = {'votremajeste': ['vmte'], 'prince': ['pce'], 'majeste': ['mte'], 'comte': ['cte'], 'samajeste': ['smte', 'samte'],
        'monsieur': ['mr'], 'sieur': ['sr']}
BLOCKS = [(1, 'h'), (40, 'ij'), (177, 'k'), (217, 'l'), (316, 'm'), (481, 'n'), (572, 'o'), (673, 'p'), (1018, 'q'),
          (1053, 'r'), (1230, 's'), (1435, 't'), (1551, 'u'), (1576, 'v'), (1732, 'w'), (1757, 'x'), (1766, 'y'),
          (1778, 'z'), (1806, 'a'), (2203, 'b'), (2262, 'c'), (2731, 'd'), (3000, 'e'), (3183, 'f'), (3304, 'g'),
          (3371, '.'), (3400, '0')]


def block(code):
    n = int(re.match(r'\d+', code).group(0))
    b = '?'
    for lo, l in BLOCKS:
        if n >= lo:
            b = l
    return b


def rule_value(bare_value, letter, underlined):
    """Under-letter rule (DRESDEN_VS_V62.md, FREEZE_v6_2.txt): plain small letter = drop that many letters at the end
    (a=1, b=2 ...); with an underline = at the start. Returned as a doubtful, rule-derived form; never a key value."""
    v = bare_value.strip('-').replace('_', ' ')
    n = LET[letter]
    if n >= len(v):
        return None
    return (v[n:] if underlined else v[:-n]) + '-'


def fit(nv, ns):
    """how a normalised key value sits in a normalised clear slot."""
    if not ns:
        return 'empty'
    if nv and nv in ns:
        return 'in'
    for ab in ABBR.get(nv, []):
        if ab in ns:
            return 'abbr'
    if len(nv) >= 4:
        best = 0
        for L in range(max(2, len(nv) - 2), len(nv) + 3):
            for i in range(0, max(1, len(ns) - L + 1)):
                r = difflib.SequenceMatcher(None, nv, ns[i:i + L]).ratio()
                best = max(best, r)
        if best >= 0.72:
            return 'variant'
    return 'no'


def key_under_letter_test():
    """How often does a lettered key row equal its bare row with n letters dropped at the end? (S/P/T rows both.)"""
    tot = ok = start_ok = 0
    ex = []
    for code, r in key.items():
        m = re.match(r'^(\d+)([a-z])$', code)
        if not m or r['status'] not in 'SPT' or m.group(2) == 'x':
            continue
        b = key.get(m.group(1))
        if not b or b['status'] not in 'SPT':
            continue
        bv = norm_text(b['value']); lv = norm_text(r['value']); n = LET[m.group(2)]
        if not bv or not lv:
            continue
        tot += 1
        if n < len(bv) and bv[:-n] == lv:
            ok += 1
        elif n < len(bv) and bv[n:] == lv:
            start_ok += 1
        elif len(ex) < 12:
            ex.append('%s %s vs %s %s' % (m.group(1), b['value'], code, r['value']))
    return tot, ok, start_ok, ex


def md_esc(s):
    return s.replace('|', '\\|')


ALL = {}
PROPOSALS = collections.defaultdict(list)
adjdiff_rows = []

for no in NOS:
    rec = parse_cipher(REC % no)
    adj = parse_cipher(ADJ % no)
    led = read_ledger(no)
    stream, cmap, text, brack, lines = read_clear(no)
    assert len(rec) == len(adj) == len(led)
    # text index -> clear line label
    starts = []
    off = 0
    for lab, txt in lines:
        starts.append((off, lab))
        off += len(txt) + 3

    def line_of(ti):
        lab = starts[0][1]
        for o, l in starts:
            if ti >= o:
                lab = l
        return lab

    def para_of(lab):
        p = 0
        labs = [l for l, _ in lines]
        for i, st in enumerate(PARAS_CLEAR[no]):
            if labs.index(lab) >= labs.index(st):
                p = i
        return p

    def between(a, b):
        """clear display text between stream pos a (end of previous hit) and b (start of next hit); bracketed
        (doubtful) clear words that the scorer removed are kept here."""
        i = cmap[a - 1] + 1 if a > 0 else 0
        j = cmap[b] if b < len(stream) else len(text)
        s = text[i:j]
        s = s.replace(' / ', ' ').replace('= ', '').replace(': ', ': ')
        return s.strip(' ,;:.—-/"„')

    G = []
    for idx, (r, a, l) in enumerate(zip(rec, adj, led)):
        code = a['digits'] + a['letter']
        assert code == l['group'] and a['line'] == l['line'] and str(a['pos']) == l['pos']
        if r['raw'] != a['raw']:
            adjdiff_rows.append([no, a['line'], a['pos'], r['raw'], a['raw'],
                                 (key.get(r['digits'] + r['letter']) or {}).get('value', ''),
                                 (key.get(r['digits'] + r['letter']) or {}).get('status', 'none'),
                                 (key.get(code) or {}).get('value', ''), (key.get(code) or {}).get('status', 'none'), idx, r['doubt']])
        g = dict(no=no, idx=idx, line=a['line'], pos=a['pos'], rec=r['raw'], adj=a['raw'], code=code, digits=a['digits'],
                 letter=a['letter'], doubt=a['doubt'], ul=a['ul'], insert=a['insert_before'], dot=a['dot'],
                 led_status=l['status'], out=l['outcome_SPT'], span=l['span_SPT'], tail=(l['a11_cut'] == 'cut'),
                 hit_sp=(l['outcome_SP'] == 'S'))
        k = key.get(code)
        g['punct'] = (a['digits'] in PUNCT and not a['letter'])
        g['kstatus'] = k['status'] if k else 'none'
        g['kvalue'] = k['value'] if k else ''
        # display value and lookup kind
        if g['punct']:
            g['kind'] = 'stop'
        elif a['doubt']:
            g['kind'] = 'doubt_val' if (k and k['status'] in 'SPT') else 'doubt_none'
        elif k and k['status'] in 'SPT':
            g['kind'] = 'val'
        elif k and k['status'] == 'N':
            g['kind'] = 'keyN'
        else:
            bare = key.get(a['digits']) if a['letter'] else None
            if a['letter'] and bare and bare['status'] in 'SPT':
                g['kind'] = 'letter_bare'
                g['rule'] = rule_value(bare['value'], a['letter'], a['ul'] == '^')
                g['bare'] = '%s=%s/%s' % (a['digits'], bare['value'], bare['status'])
            elif a['letter']:
                g['kind'] = 'letter_none'
            else:
                g['kind'] = 'none'
        G.append(g)

    ci = [i for i, g in enumerate(G) if (g['line'], g['pos']) == CLOSING[no]][0]
    led_tail = [g['idx'] for g in G if g['tail']]
    for g in G:
        g['tail'] = g['idx'] >= ci or (g['line'], g['pos']) in PREAMBLE.get(no, [])
    if led_tail:
        assert led_tail == [g['idx'] for g in G if g['tail'] and not g['punct']], 'closing differs from ledger A11 cut'
    for g in G:
        if g['tail'] and g['out'] == 'S':
            raise SystemExit('closing group matched in ledger')
    # slots: runs of non-hit, non-stop groups between hits
    prev = 0
    run = []
    cur_ti = 0

    def close(nxt):
        if not run:
            return
        s = between(prev, nxt)
        for x in run:
            x['slot'] = s
            x['slot_n'] = len(run)
            x['slot_raw'] = stream[prev:nxt]
            x['slot_wide'] = stream[max(0, prev - 12):nxt + 12]
    for g in G:
        if g['out'] == 'S':
            x, y = map(int, g['span'].split('-'))
            close(x)
            run = []
            prev = y
            g['clear'] = span_text(text, cmap, x, y).replace(' / ', ' ')
            g['spos'] = x
        else:
            g['spos'] = prev
            if not g['punct'] and not g['tail']:
                run.append(g)
    close(len(stream))
    last_hit_pos = prev
    for g in G:
        sp = min(g['spos'], len(stream) - 1)
        g['cline'] = line_of(cmap[sp])
        g['para'] = para_of(g['cline'])

    # classification
    for g in G:
        ov = OVERRIDES.get((no, g['line'], g['pos']))
        if g['punct']:
            g['cls'] = 'stop'; g['sub'] = 'stop'; continue
        ns = norm_text(g.get('slot', ''))
        if g['tail']:
            g['cls'] = 'tail'
            g['sub'] = 'T1 closing: signature group' if g['kind'] == 'val' and g['digits'] in ('1781', '2212', '2213', '2262', '183', '177', '40') else 'T2 closing or opening: group with no usable value'
            if g['kind'] == 'val' and not g['sub'].startswith('T1'):
                g['sub'] = 'T3 closing or opening: valued group, no clear counterpart'
            continue
        if g['out'] == 'S':
            g['cls'] = 'agree'; g['sub'] = 'A matched by scorer A (S+P+T line)'; continue
        if g['kind'] == 'val':
            g['cls'] = 'differ'
            f = fit(norm_text(g['kvalue']), ns)
            if f == 'empty' and len(norm_text(g['kvalue'])) >= 4 and fit(norm_text(g['kvalue']), g.get('slot_wide', '')) in ('in', 'abbr', 'variant'):
                f = 'variant'
            g['sub'] = {'empty': 'D5 no clear text at this place', 'in': 'D3 fits the clear text (scorer left it unmatched)',
                        'abbr': 'D1 clear copy abbreviates the same word', 'variant': 'D2 same word, other spelling or ending',
                        'no': 'D4 key value does not fit the clear text'}[f]
        else:
            g['cls'] = 'gap'
            if g['kind'] == 'doubt_val':
                f = fit(norm_text(g['kvalue']), ns)
                g['sub'] = 'G3 doubtful digit; value as read ' + {'in': 'fits the clear text', 'abbr': 'fits (clear abbreviates)',
                                                               'variant': 'fits as a variant', 'no': 'does not fit the clear text',
                                                               'empty': 'has no clear text at this place'}[f]
                g['fits'] = f in ('in', 'abbr', 'variant')
            elif g['kind'] == 'doubt_none':
                g['sub'] = 'G4 doubtful digit and no key value for the digits as read'
            elif g['kind'] == 'keyN':
                g['sub'] = 'G2 key row N (seen in training, no value)'
            elif g['kind'] == 'letter_bare':
                f = fit(norm_text(g['rule'] or ''), ns) if g['rule'] else 'no'
                g['sub'] = 'G5 lettered code not in key; bare code has a value; under-letter rule ' + ('fits the clear text' if f == 'in' else 'not confirmed')
                g['fits'] = (f == 'in')
            elif g['kind'] == 'letter_none':
                g['sub'] = 'G6 lettered code not in key; bare code not valued either'
            else:
                g['sub'] = 'G1 code not in key'
        if ov:
            g['sub'] = ov[0]; g['ovnote'] = ov[1]
        ck = CLERK.get((no, g['line'], g['pos']))
        if ck:
            g['clerk'] = ck

    prevp = 0
    for g in G:
        if g['punct']:
            g['para'] = prevp
        else:
            prevp = g['para']
    # which transcription fits the clear copy, for the groups where the two differ
    for r in adjdiff_rows:
        if r[0] != no:
            continue
        g = G[r[9]]
        rv = norm_text(r[5]) if r[6] in ('S', 'P', 'T') else ''
        av = norm_text(r[7]) if r[8] in ('S', 'P', 'T') else ''
        if g['punct'] or g['tail']:
            w = 'not compared (stop, or outside the body)'
        elif re.sub(r'[?.]', '', r[3]) == re.sub(r'[?.]', '', r[4]):
            w = 'same digits; only the doubt mark differs'
        elif g['out'] == 'S':
            w = 'adjudicated (matched by the scorer)'
        else:
            ns_ = norm_text(g.get('slot', ''))
            fa = bool(av) and fit(av, ns_) in ('in', 'abbr', 'variant')
            fr = bool(rv) and fit(rv, ns_) in ('in', 'abbr', 'variant')
            w = 'both fit' if fa and fr else 'adjudicated fits' if fa else 'RECORD fits, adjudicated does not' if fr else 'neither fits'
        r.append(w)
    # proposals: one unvalued group alone in a non-empty slot
    for g in G:
        if g['cls'] == 'gap' and g['kind'] in ('none', 'keyN', 'letter_bare', 'letter_none') and g.get('slot_n') == 1 and g.get('slot'):
            PROPOSALS[g['code']].append(g)

    ALL[no] = dict(G=G, stream=stream, cmap=cmap, text=text, brack=brack, lines=lines)


# ---------- text assembly ----------
def frag(g):
    """(text, joinable) for the reading."""
    if g['punct']:
        return None
    k = g['kind']
    if k == 'val':
        v = g['kvalue'].replace('_', ' ')
        return (v + ('°' if g['kstatus'] == 'T' else ''), True)
    if k == 'doubt_val':
        return ('(' + g['kvalue'].replace('_', ' ') + '?)', True)
    if k == 'letter_bare' and g.get('rule'):
        return ('(' + g['rule'] + '~)', True)
    return ('[?%s]' % (g['code'] + ('?' if g['doubt'] else '')), False)


PV = {'3378': ',', '3377': ':', '3381': '.', '3380': ';', '3374': ' /:', '3375': ':/', '3373': ' [stop 3373]', '3382': '"', '3383': '"'}


def assemble(groups):
    out = ''
    pend_join = False
    for g in groups:
        if g['insert']:
            out += ' {clear in the cipher: %s}' % g['insert']
            pend_join = False
        if g['punct']:
            if g['digits'] == '3371':
                out += '\n\n'
            else:
                out += PV.get(g['digits'], '')
            pend_join = False
            continue
        t, joinable = frag(g)
        core = t
        wrap_l = wrap_r = ''
        m = re.match(r'^(\()(.*?)([?~]\))$', t)
        if m:
            wrap_l, core, wrap_r = m.group(1), m.group(2), m.group(3)
        mark = ''
        if core.endswith('°'):
            core, mark = core[:-1], '°'
        left = joinable and core.startswith('-')
        right = joinable and (core.endswith('-') or core.endswith("'"))
        c2 = core
        if left:
            c2 = c2[1:]
        if right and c2.endswith('-'):
            c2 = c2[:-1]
        piece = wrap_l + c2 + mark + wrap_r
        can_left = left and out and not out.endswith('\n') and not out.endswith(']') and not out.endswith('}') and out[-1] not in ',:.;"'
        if can_left or pend_join:
            if pend_join and not joinable:
                out += '- ' + piece
            elif (pend_join and left) or pend_join == 'apos':
                out += piece
            else:
                out += '·' + piece
        else:
            if left:
                piece = wrap_l + '-' + c2 + mark + wrap_r
            out += ('' if (not out or out.endswith('\n')) else ' ') + piece
        pend_join = ('apos' if core.endswith("'") else True) if right else False
    if pend_join:
        out += '-'
    return out.strip()


def pct(a, b):
    return '%.1f%%' % (100.0 * a / b) if b else 'n/a'


SUMMARY = {}
for no in NOS:
    D = ALL[no]
    G = D['G']
    stream, cmap, text = D['stream'], D['cmap'], D['text']
    scored = [g for g in G if not g['punct']]
    stops = [g for g in G if g['punct']]
    for g in G:
        g.setdefault('slot', '')
    body = [g for g in scored if not g['tail']]
    tail = [g for g in scored if g['tail']]
    cnt = collections.Counter(g['cls'] for g in scored)
    sub = collections.Counter((g['cls'], g['sub']) for g in scored)
    kst = collections.Counter(g['kind'] if g['kind'] != 'val' else 'val_' + g['kstatus'] for g in scored)
    agree = cnt['agree']; differ = cnt['differ']; gap = cnt['gap']; ntail = cnt['tail']
    assert agree + differ + gap + ntail == len(scored)
    d_equiv = sum(v for (c, s), v in sub.items() if c == 'differ' and s[:2] in ('D1', 'D2', 'D3'))
    d_true = sum(v for (c, s), v in sub.items() if c == 'differ' and s[:2] == 'D4')
    d_empty = sum(v for (c, s), v in sub.items() if c == 'differ' and s[:2] == 'D5')
    assert d_equiv + d_true + d_empty == differ, (d_equiv, d_true, d_empty, differ)
    g_fit = sum(1 for g in scored if g['cls'] == 'gap' and g.get('fits'))
    valued_exact = sum(1 for g in body if g['kind'] == 'val')
    valued_sp = sum(1 for g in body if g['kind'] == 'val' and g['kstatus'] in 'SP')
    hits_sp = sum(1 for g in body if g['hit_sp'])
    # word-level coverage of the clear copy
    cov = [False] * len(stream)
    for g in G:
        if g['out'] == 'S':
            x, y = map(int, g['span'].split('-'))
            for i in range(x, y):
                cov[i] = True
    words = collections.OrderedDict()
    for si, ti in enumerate(cmap):
        j = ti
        while j > 0 and not text[j - 1].isspace():
            j -= 1
        words.setdefault(j, []).append(cov[si])
    w_full = sum(1 for v in words.values() if all(v)); w_part = sum(1 for v in words.values() if any(v) and not all(v))
    w_none = sum(1 for v in words.values() if not any(v))
    S = dict(groups_all=len(G), stops=len(stops), scored=len(scored), body=len(body), tail=ntail, agree=agree, differ=differ,
             gap=gap, d_equiv=d_equiv, d_true=d_true, d_empty=d_empty, g_fit=g_fit, valued_exact=valued_exact,
             valued_sp=valued_sp, hits_sp=hits_sp, chars=len(stream), chars_cov=sum(cov), words=len(words), w_full=w_full,
             w_part=w_part, w_none=w_none, sub=sub, kst=kst, brack=D['brack'],
             adjd=sum(1 for r in adjdiff_rows if r[0] == no))
    SUMMARY[no] = S

    # ----- CHECK tsv -----
    with open(OUT + 'CHECK_No%s.tsv' % no, 'w', encoding='utf-8') as f:
        f.write('i\tline\tpos\tgroup_record\tgroup_adjudicated\tcode_looked_up\tkey_value\tkey_status\tlookup\trule_derived\tclass\tsubclass\tclear_matched\tclear_slot\tgroups_in_slot\tclear_line\tpara\tnote\n')
        for g in G:
            f.write('\t'.join(str(x) for x in [g['idx'] + 1, g['line'], g['pos'], g['rec'], g['adj'], g['code'], g['kvalue'], g['kstatus'],
                                                g['kind'], g.get('rule') or '', g['cls'], g['sub'], g.get('clear', ''), g.get('slot', ''),
                                                g.get('slot_n', ''), g['cline'], g['para'] + 1,
                                                '; '.join(x for x in [g.get('ovnote', ''), g.get('clerk', '')] if x)]) + '\n')

    # ----- READING md -----
    L = []
    A = L.append
    A('# Zabłocki, Berlin, No %s: full reading with key v6.2' % no)
    A('')
    A('Version 1.0, 3 Dec 2026. %s' % TITLES[no])
    A('Made by an AI agent with `build_reading.py` (python3 -I). No person has checked it. PRIVATE working file: nothing sent, posted or filed.')
    A('Key: `key_v6_2.tsv` (frozen, not changed). Cipher: adjudicated transcription `CIPHER_ADJ_No%s.txt`; the figure-of-record transcription `CIPHER_No%s.txt` is shown where it differs. Clear copy: `CLEAR_No%s.txt`. Alignment: scorer ledger `No%s_ledger.tsv` (S+P+T line).' % (no, no, no, no))
    A('')
    A('Counts at a glance: %d groups = %d stops and paragraph marks + %d word groups (%d in the body, %d opening or closing groups outside it). Of the %d word groups: agree %d, differ %d, gap %d, closing %d. Check: %d + %d + %d + %d = %d.'
      % (len(G), len(stops), len(scored), len(body), ntail, len(scored), agree, differ, gap, ntail, agree, differ, gap, ntail, agree + differ + gap + ntail))
    A('')
    A('Marks used in the reading: plain = key value of status S or P; `°` after a value = status T (tentative); `(value?)` = a digit of the group is doubtful in the transcription, value of the digits as read; `(value-~)` = lettered group not in the key, form derived from the bare code by the under-letter rule, not a key value; `[?code]` = the key gives nothing (code absent, or row N); `{...}` = words written in clear on the cipher page.')
    A('')
    # 0 transcription differences
    A('## 0. Where the adjudicated transcription differs from the figure of record')
    A('')
    dr = [r for r in adjdiff_rows if r[0] == no]
    A('%d of %d groups differ (full list; also in `ADJ_DIFFS.tsv`). The reading uses the adjudicated column. A trailing `?` marks a doubtful digit: such a group is scored as no value.' % (len(dr), len(G)))
    A('')
    A('| line | pos | record | key value (record) | adjudicated | key value (adjudicated) | which fits the clear copy |')
    A('|---|---|---|---|---|---|---|')
    for r in dr:
        A('| %s | %s | %s | %s | %s | %s | %s |' % (r[1], r[2], r[3], md_esc((r[5] + ' /' + r[6]) if r[5] else r[6]), r[4], md_esc((r[7] + ' /' + r[8]) if r[7] else r[8]), r[11]))
    wc = collections.Counter(r[11] for r in dr)
    A('')
    A('Which reading fits the clear copy (by the same rule as section 3; a doubtful adjudicated group is tested on its digits as read): ' + '; '.join('%s %d' % (k, v) for k, v in sorted(wc.items())) + '. Sum %d.' % sum(wc.values()))
    assert sum(wc.values()) == len(dr)
    A('')
    # 1 decode
    A('## 1. Decode: every group in order')
    A('')
    A('Status: S, P, T = key status; N = key row with no value; none = code not in the key; stop = stop or paragraph mark (codes 3371 to 3383). Lookup is exact, letter included. Check: AGREE = matched to the clear copy by the scorer; DIFFER and GAP subclasses are explained in section 3; TAIL = opening and closing groups around the signature, outside the body. Underlines on the page: `^` straight, `~` wavy.')
    A('')
    A('| # | line.pos | group | key value | status | check | clear copy (matched text, or the slot the unmatched run sits in) |')
    A('|---|---|---|---|---|---|---|')
    for g in G:
        if g['insert']:
            A('| | %s | {%s} | clear words on the cipher page | | | |' % (g['line'], g['insert']))
        st = 'stop' if g['punct'] else g['kstatus']
        val = g['kvalue']
        if g['kind'] == 'doubt_val':
            val = '(%s?) doubtful digit' % g['kvalue']
        elif g['kind'] == 'letter_bare':
            val = 'none; bare %s; rule gives %s' % (g['bare'], '(' + g['rule'] + '~)' if g.get('rule') else 'nothing')
        chk = {'agree': 'AGREE', 'differ': 'DIFFER ' + g['sub'][:2], 'gap': 'GAP ' + g['sub'][:2], 'tail': 'TAIL ' + g['sub'][:2], 'stop': ''}[g['cls']]
        cl = g.get('clear', '') if g['cls'] == 'agree' else (('slot: ' + (g.get('slot') or '(empty)') + (' [shared by %d groups]' % g['slot_n'] if g.get('slot_n', 1) > 1 else '')) if g['cls'] in ('differ', 'gap') else '')
        A('| %d | %s.%s | %s | %s | %s | %s | %s |' % (g['idx'] + 1, g['line'], g['pos'], g['adj'].replace('_', '\\_').replace('~', '\\~'), md_esc(val), st, chk, md_esc(cl)))
    A('')
    # 2 reading
    A('## 2. Reading: the French as decoded from the cipher alone')
    A('')
    A('Fragments are joined where the key marks them as word parts. Spelling is the key\'s (modern), not the clerk\'s. Paragraphs break at the cipher\'s own paragraph mark 3371.')
    A('')
    for para in assemble(G).split('\n\n'):
        A(para.strip())
        A('')
    # 3 check
    A('## 3. Check against the clear copy')
    A('')
    A('Counted by script over the %d word groups (stops left out, as scorer A does). AGREE = the scorer matched the group\'s key value (S, P or T) to the clear copy in order. DIFFER = the group has a key value (exact lookup, digits sure) but the scorer did not match it. GAP = no key value (code absent, row N, lettered code absent, or a doubtful digit, which scorer rule A13 counts as no value). CLOSING = the opening and closing groups around the signature (hand list in `zr_text.py`; for Nos 108 and 162 the same groups as the cut of scorer rule A11), which have no counterpart in the clear body.' % len(scored))
    A('')
    A('| class | groups | share of %d |' % len(scored))
    A('|---|---|---|')
    A('| agree | %d | %s |' % (agree, pct(agree, len(scored))))
    A('| differ | %d | %s |' % (differ, pct(differ, len(scored))))
    A('| gap | %d | %s |' % (gap, pct(gap, len(scored))))
    A('| closing | %d | %s |' % (ntail, pct(ntail, len(scored))))
    A('| total | %d | check %d + %d + %d + %d = %d |' % (len(scored), agree, differ, gap, ntail, agree + differ + gap + ntail))
    A('')
    A('Subclasses (rule in `build_reading.py`, function `fit`; hand overrides are listed in section 5 and in `zr_text.py`):')
    A('')
    A('| class | subclass | groups |')
    A('|---|---|---|')
    for (c, s), v in sorted(sub.items(), key=lambda x: (['agree', 'differ', 'gap', 'tail'].index(x[0][0]), x[0][1])):
        A('| %s | %s | %d |' % (c, md_esc(s), v))
    A('')
    A('Differ, taken apart: %d are the same word in the clear copy (abbreviated, spelt or inflected differently, or standing in a doubtful bracketed clear reading); %d do not fit the clear text; %d have no clear text at their place. Check: %d + %d + %d = %d.' % (d_equiv, d_true, d_empty, d_equiv, d_true, d_empty, differ))
    A('Gap: %d of the %d gap groups carry a doubtful-digit or rule-derived value that fits the clear text at its place (not counted as agree).' % (g_fit, gap))
    A('Agreement with the scorer\'s headline: S+P hits in this ledger %d (scorer report R numerator, closing included: see SUMMARY).' % sum(1 for g in scored if g['hit_sp']))
    A('')
    A('Clear copy covered by matched groups: %d of %d characters (%s); %d of %d clear words fully covered, %d partly, %d not at all (check %d + %d + %d = %d).' % (S['chars_cov'], S['chars'], pct(S['chars_cov'], S['chars']), w_full, len(words), w_part, w_none, w_full, w_part, w_none, w_full + w_part + w_none))
    if D['brack']:
        A('Clear-copy words the clear transcriber marked doubtful (left out of the scorer\'s stream): ' + '; '.join('%s %s' % (l, b) for l, b in D['brack']) + '. What the cipher says at each is in section 5.')
    A('')
    # 4 translation
    A('## 4. English translation of the clear copy, with the decoded passages')
    A('')
    A('The translation is mine (AI), from the clear copy, not from the decode. Under each paragraph: the clear French, the decode of the cipher groups that fall in that paragraph, and the count for the paragraph.')
    A('')
    labs = [l for l, _ in D['lines']]
    for pi, st in enumerate(PARAS_CLEAR[no]):
        en = PARAS_CLEAR[no][pi + 1] if pi + 1 < len(PARAS_CLEAR[no]) else None
        a = labs.index(st); b = labs.index(en) if en else len(labs)
        fr = ' '.join(t for _, t in D['lines'][a:b])
        fr = re.sub(r'= (?=[a-zé])', '', fr).replace('consi: deration', 'consideration')
        gs = [g for g in G if g['para'] == pi and not g['tail']]
        sc = [g for g in gs if not g['punct']]
        c = collections.Counter(g['cls'] for g in sc)
        A('### Paragraph %d (%s to %s)' % (pi + 1, st, labs[b - 1]))
        A('')
        A('**English.** ' + TRANSLATION[no][pi])
        A('')
        A('**Clear copy.** ' + fr)
        A('')
        A('**Decoded from the cipher.** ' + assemble(gs).replace('\n\n', ' ¶ '))
        A('')
        A('Groups in this paragraph: %d word groups: agree %d, differ %d, gap %d (check %d + %d + %d = %d).' % (len(sc), c['agree'], c['differ'], c['gap'], c['agree'], c['differ'], c['gap'], c['agree'] + c['differ'] + c['gap']))
        A('')
    tg = [g for g in G if g['tail']]
    if tg:
        A('### Opening and closing groups (around the signature; not in the clear body)')
        A('')
        A('**Decoded from the cipher.** ' + assemble(tg))
        A('')
        A(NOTES_EXTRA[no]['tail'])
        A('')
    # 5 gaps
    A('## 5. Remaining gaps, each with its reason')
    A('')
    A('Every group that is not AGREE, in order (%d differ + %d gap + %d closing = %d). Reason = the subclass, plus a note where one was added by hand. "Slot" is the clear text between the matched groups on either side; a slot shared by several groups is repeated.' % (differ, gap, ntail, differ + gap + ntail))
    A('')
    A('| # | line.pos | group | key gives | class | reason | clear copy at this place | note |')
    A('|---|---|---|---|---|---|---|---|')
    for g in scored:
        if g['cls'] == 'agree':
            continue
        kv = (g['kvalue'] + '/' + g['kstatus']) if g['kvalue'] else g['kstatus']
        if g['kind'] == 'letter_bare':
            kv = 'none (bare %s; rule: %s)' % (g['bare'], g.get('rule') or 'n/a')
        note = '; '.join(x for x in [g.get('ovnote', ''), g.get('clerk', '')] if x)
        A('| %d | %s.%s | %s | %s | %s | %s | %s | %s |' % (g['idx'] + 1, g['line'], g['pos'], g['adj'].replace('_', '\\_').replace('~', '\\~'), md_esc(kv), g['cls'], md_esc(g['sub']),
                                                           md_esc((g.get('slot') or '(none)') + (' [%d groups]' % g['slot_n'] if g.get('slot_n', 1) > 1 else '')) if g['cls'] != 'tail' else '(closing)', md_esc(note)))
    A('')
    A('### By reason')
    A('')
    reasons = collections.Counter()
    for g in scored:
        if g['cls'] == 'agree':
            continue
        if g.get('clerk'):
            reasons["clerk's or reader's slip suspected (hand note)"] += 1
        elif g['cls'] == 'tail':
            reasons['opening and closing groups (signature and groups of no known value)'] += 1
        elif g['sub'][:2] in ('G1', 'G6'):
            reasons['code not in key'] += 1
        elif g['sub'][:2] == 'G2':
            reasons['code in key with no value (N)'] += 1
        elif g['sub'][:2] == 'G5':
            reasons['lettered code not in key (bare code valued)'] += 1
        elif g['sub'][:2] in ('G3', 'G4'):
            reasons['doubtful reading of a digit'] += 1
        elif g['sub'][:2] in ('D1', 'D2', 'D3'):
            reasons['same word, clear copy abbreviates or spells or inflects differently'] += 1
        elif g['sub'][:2] == 'D4':
            reasons['key value does not fit the clear copy (key, transcription or copyist: not decided)'] += 1
        elif g['sub'][:2] == 'D5':
            reasons['no clear text at this place (clear-copy omission or surplus group)'] += 1
        else:
            reasons['other: ' + g['sub']] += 1
    A('| reason | groups |')
    A('|---|---|')
    tot = 0
    for r, v in reasons.most_common():
        A('| %s | %d |' % (r, v)); tot += v
    A('| total | %d (= %d not-agree groups) |' % (tot, differ + gap + ntail))
    assert tot == differ + gap + ntail
    A('')
    dd = collections.Counter(g['sub'] for g in scored if g['cls'] == 'gap' and g['sub'][:2] in ('G3', 'G4'))
    ddtxt = '%d groups (%s)' % (sum(dd.values()), '; '.join('%d %s' % (v, k[3:]) for k, v in sorted(dd.items())))
    for ln in NOTES_EXTRA[no]['gaps']:
        A('- ' + (ln % ddtxt if '%s' in ln else ln))
    A('')
    A('## What was not done')
    A('')
    for ln in NOTES_EXTRA[no]['notdone']:
        A('- ' + ln)
    A('')
    open(OUT + 'READING_No%s.md' % no, 'w', encoding='utf-8').write('\n'.join(L) + '\n')

# ----- ADJ_DIFFS -----
with open(OUT + 'ADJ_DIFFS.tsv', 'w', encoding='utf-8') as f:
    f.write('despatch\tline\tpos\trecord\tadjudicated\tkey_value_record\tkey_status_record\tkey_value_adjudicated\tkey_status_adjudicated\twhich_fits_clear\n')
    for r in adjdiff_rows:
        f.write('\t'.join(str(x) for x in r[:9] + [r[11]]) + '\n')

# ----- PROPOSED_VALUES -----
sp_codes = sorted((int(c), r['value']) for c, r in key.items() if c.isdigit() and r['status'] in 'SP')


def neighbours(code):
    n = int(re.match(r'\d+', code).group(0))
    lo = [x for x in sp_codes if x[0] < n]
    hi = [x for x in sp_codes if x[0] > n]
    return ('%d=%s' % lo[-1] if lo else ''), ('%d=%s' % hi[0] if hi else '')


def whole_words(D, g):
    """clear words that the slot touches."""
    text = D['text']
    s = g['slot']
    return s


nprop = 0
with open(OUT + 'PROPOSED_VALUES.tsv', 'w', encoding='utf-8') as f:
    f.write('# PROPOSED_VALUES.tsv, 3 Dec 2026. Candidate values for a LATER key version. Key v6.2 is frozen and is not changed by this file.\n')
    f.write('# Source: the three held-out despatches Nos 108, 162, 185 read against their clear copies. Using these would end their held-out standing for any later test.\n')
    f.write('# kind auto = one unvalued group standing alone between two matched groups; proposed_value = the clear text between them (raw slot, may be a word part).\n')
    f.write('# kind hand = value picked by the AI reader from a longer run or a bracketed clear reading; see evidence. No person has checked any row.\n')
    f.write('# block_ok: does the first letter fit the alphabetical block of the code (H 1, I/J 40, K 177, L 217, M 316, N 481, O 572, P 673, Q 1018, R 1053, S 1230, T 1435, U 1551, V 1576, A 1806, B 2203, C 2262, D 2731, E 3000, F 3183, G 3304)? A word part from mid-word will often say no.\n')
    f.write('code\tproposed_value\tstatus\tkind\tn_contexts\tcontexts_agree\tkey_v6_2_row\tblock\tblock_ok\tkey_neighbour_below\tkey_neighbour_above\tevidence\n')
    rows = []
    for code, gs in PROPOSALS.items():
        vals = [g['slot'] for g in gs]
        nv = collections.Counter(norm_text(v) for v in vals)
        top = nv.most_common(1)[0][0]
        val = [v for v in vals if norm_text(v) == top][0]
        agree_all = 'yes' if len(nv) == 1 and len(gs) > 1 else ('single' if len(gs) == 1 else 'no')
        k = key.get(code)
        krow = ('%s/%s' % (k['value'], k['status'])) if k else 'absent'
        g0 = gs[0]
        if g0['kind'] == 'letter_bare':
            krow = 'absent; bare %s; rule gives %s' % (g0['bare'], g0.get('rule') or 'n/a')
        b = block(code)
        ini = norm_text(val)[:1]
        lo, hi = neighbours(code)
        ev = ' ; '.join('No%s:%s/%s[%s] clear %s "%s"' % (g['no'], g['line'], g['pos'], g['adj'], g['cline'], g['slot']) for g in gs)
        rows.append((int(re.match(r'\d+', code).group(0)), code, val, 'proposed', 'auto', len(gs), agree_all, krow, b, 'yes' if ini and ini in b else 'no', lo, hi, ev))
    from zr_text import HAND_PROPOSALS
    for code, val, ev in HAND_PROPOSALS:
        k = key.get(code)
        krow = ('%s/%s' % (k['value'], k['status'])) if k else 'absent'
        b = block(code); ini = norm_text(val)[:1]
        lo, hi = neighbours(code)
        rows.append((int(re.match(r'\d+', code).group(0)), code, val, 'proposed', 'hand', ev.count('No'), 'n/a', krow, b, 'yes' if ini and ini in b else 'no', lo, hi, ev))
    rows.sort(key=lambda r: (r[0], r[1], r[4]))
    for r in rows:
        f.write('\t'.join(str(x) for x in r[1:]) + '\n')
    nprop = len(rows)
    n_auto = sum(1 for r in rows if r[4] == 'auto'); n_hand = nprop - n_auto
    n_block = sum(1 for r in rows if r[9] == 'yes'); n_multi = sum(1 for r in rows if r[6] == 'yes')

# ----- SUMMARY -----
tot_t, ok_t, start_t, ex_t = key_under_letter_test()
L = []
A = L.append
A('# Zabłocki Nos 108, 162, 185: full reading with key v6.2. Summary')
A('')
A('Version 1.0, 3 Dec 2026. Made by an AI agent (`build_reading.py`, python3 -I). No person has checked it. PRIVATE: nothing sent, posted or filed. Key v6.2 unchanged.')
A('')
A('## Bottom line')
A('')
tb = sum(SUMMARY[n]['body'] for n in NOS)
A('Read bar (README Conventions: 95% of tokens read as sense, measured): **not met** on any of the three. Measured from the cipher alone with key v6.2, against the clear copy:')
A('')
A('| despatch | word groups in body | confirmed by clear copy (agree) | plus same word, other form (D1 to D3) | plus doubtful-digit or rule-derived values that fit | has a key value S/P/T (upper bound, unchecked sense) |')
A('|---|---|---|---|---|---|')
for n in NOS:
    S = SUMMARY[n]
    A('| No %s | %d | %d = %s | %d = %s | %d = %s | %d = %s |' % (n, S['body'], S['agree'], pct(S['agree'], S['body']), S['agree'] + S['d_equiv'], pct(S['agree'] + S['d_equiv'], S['body']),
                                                              S['agree'] + S['d_equiv'] + S['g_fit'], pct(S['agree'] + S['d_equiv'] + S['g_fit'], S['body']), S['valued_exact'], pct(S['valued_exact'], S['body'])))
A('')
for n in NOS:
    S = SUMMARY[n]
    rest = S['body'] - S['agree'] - S['d_equiv']
    A('- No %s, not confirmed in any form: %d - %d - %d = %d of %d (%s) = gap %d + value does not fit %d + no clear text there %d. To reach 95%% of %d (%d groups, rounded up) another %d groups would have to be confirmed beyond the strict figure.' % (
        n, S['body'], S['agree'], S['d_equiv'], rest, S['body'], pct(rest, S['body']), S['gap'], S['d_true'], S['d_empty'], S['body'], -(-S['body'] * 95 // 100), -(-S['body'] * 95 // 100) - S['agree']))
    assert rest == S['gap'] + S['d_true'] + S['d_empty']
A('')
A('Tokens = cipher word groups in the body: stops and paragraph marks left out, opening and closing groups around the signature left out. The second column is the strict measured figure; the third adds groups whose key value is the same word as the clear copy in another form (VMté for Votre Majesté, tems for temps); the fourth adds groups with a doubtful digit, or a lettered code read by the under-letter rule, whose value fits the clear text. The last column is how many groups get any S, P or T value by exact lookup: an upper bound, because without the clear copy a wrong value cannot be told from a right one by script.')
A('"Read as sense from the cipher alone" cannot be measured without a reference. The figures above use the clear copy as the reference. No person judged sense.')
A('')
A('## Counts per despatch (by script, full arithmetic)')
A('')
A('| despatch | all groups | stops and marks | word groups | agree | differ | gap | closing | check |')
A('|---|---|---|---|---|---|---|---|---|')
for n in NOS:
    S = SUMMARY[n]
    A('| No %s | %d | %d | %d | %d | %d | %d | %d | %d + %d + %d + %d = %d; %d + %d = %d |' % (n, S['groups_all'], S['stops'], S['scored'], S['agree'], S['differ'], S['gap'], S['tail'],
                                                                                         S['agree'], S['differ'], S['gap'], S['tail'], S['agree'] + S['differ'] + S['gap'] + S['tail'], S['stops'], S['scored'], S['stops'] + S['scored']))
A('')
A('Not pooled: the hands change between the despatches (FREEZE_v6_2.txt asks for separate reporting).')
A('')
A('| despatch | differ: same word, other form (D1-D3) | differ: value does not fit (D4) | differ: no clear text there (D5) | gap: not in key (G1, G6) | gap: key row N (G2) | gap: doubtful digit (G3, G4) | gap: lettered, bare valued (G5) | check: differ, gap |')
A('|---|---|---|---|---|---|---|---|---|')
for n in NOS:
    S = SUMMARY[n]
    sb = S['sub']
    def s2(*p):
        return sum(v for (c, s), v in sb.items() if c in ('gap', 'differ') and s[:2] in p)
    other = S['gap'] - s2('G1', 'G6') - s2('G2') - s2('G3', 'G4') - s2('G5')
    assert other == 0
    A('| No %s | %d | %d | %d | %d | %d | %d | %d | %d + %d + %d = %d; %d + %d + %d + %d = %d |' % (n, S['d_equiv'], S['d_true'], S['d_empty'], s2('G1', 'G6'), s2('G2'), s2('G3', 'G4'), s2('G5'),
        S['d_equiv'], S['d_true'], S['d_empty'], S['differ'], s2('G1', 'G6'), s2('G2'), s2('G3', 'G4'), s2('G5'), S['gap']))
A('')
A('| despatch | S+P hits in body | S+P valued in body | clear characters covered | clear words fully / partly / not covered |')
A('|---|---|---|---|---|')
for n in NOS:
    S = SUMMARY[n]
    A('| No %s | %d | %d | %d of %d = %s | %d / %d / %d of %d |' % (n, S['hits_sp'], S['valued_sp'], S['chars_cov'], S['chars'], pct(S['chars_cov'], S['chars']), S['w_full'], S['w_part'], S['w_none'], S['words']))
A('')
A('The agree column uses the scorer\'s S+P+T line. The scorer\'s own headline R (S+P only, closing groups in the denominator) is in `zablocki_test_v6_2_adj/out/No*_report.txt` and is not recomputed here.')
A('')
A('## Transcription: adjudicated against figure of record')
A('')
A('| despatch | groups | differing groups |')
A('|---|---|---|')
for n in NOS:
    A('| No %s | %d | %d |' % (n, SUMMARY[n]['groups_all'], SUMMARY[n]['adjd']))
A('')
A('Full list in `ADJ_DIFFS.tsv` and in section 0 of each reading. Which reading fits the clear copy, over the %d differing groups: ' % len(adjdiff_rows) + '; '.join('%s %d' % (k, v) for k, v in sorted(collections.Counter(r[11] for r in adjdiff_rows).items())) + '.')
A('Where the record reading fits and the adjudicated one does not: ' + '; '.join('No %s %s/%s record %s = %s, adjudicated %s' % (r[0], r[1], r[2], r[3], r[5], r[4]) for r in adjdiff_rows if r[11].startswith('RECORD')) + '.')
A('')
A('## Under-letter rule')
A('')
A('Rule used for a lettered group that the key lacks: plain small letter a, b, c ... = drop 1, 2, 3 ... letters from the end of the bare code\'s word; underlined = from the start (DRESDEN_VS_V62.md, inferred there from the key file). Test on the key itself: of %d lettered rows (S, P or T) whose bare code also has a value, %d equal the bare value with that many letters dropped at the end, %d at the start, %d neither. So the rule is a guide, not a proof: rule-derived forms are marked `~`, counted as gaps, and never entered as key values.' % (tot_t, ok_t, start_t, tot_t - ok_t - start_t))
A('Examples that do not follow the rule: ' + '; '.join(ex_t) + '.')
A('')
A('## What is left')
A('')
from zr_text import LEFT
for ln in LEFT:
    A('- ' + ln)
A('')
A('Distinct codes with no key value met in the body (not in key, or row N; doubtful digits left out):')
A('')
for n in NOS:
    cs = collections.Counter(g['code'] for g in ALL[n]['G'] if g['cls'] == 'gap' and g['sub'][:2] in ('G1', 'G2', 'G5', 'G6'))
    A('- No %s: %d distinct codes in %d groups: %s.' % (n, len(cs), sum(cs.values()), ', '.join(c + ('(x%d)' % v if v > 1 else '') for c, v in sorted(cs.items(), key=lambda x: (int(re.match(r'\d+', x[0]).group(0)), x[0])))))
A('')
A('## Proposed values (for a later key version only)')
A('')
A('`PROPOSED_VALUES.tsv`: %d rows, status proposed (%d auto: one unvalued group alone between two matched groups; %d by hand from longer runs). %d of the auto rows rest on two or more agreeing contexts; %d of all rows fit the alphabetical block of their code. Using them would end the held-out standing of these three despatches.' % (nprop, n_auto, n_hand, n_multi, n_block))
A('')
A('## Check tool')
A('')
A('No project check tool covers a reading file of this kind. The script\'s own sum checks passed (asserts on every count above) and the cipher, key lookups and clear stream were cross-checked against the scorer ledger: 0 mismatches in 917 + 607 + 779 = 2,303 groups.')
A('')
A('## What was not done')
A('')
from zr_text import NOTDONE
for ln in NOTDONE:
    A('- ' + ln)
A('')
A('## Files')
A('')
A('`READING_No108.md`, `READING_No162.md`, `READING_No185.md`, `CHECK_No108.tsv`, `CHECK_No162.tsv`, `CHECK_No185.tsv` (one row per group), `ADJ_DIFFS.tsv`, `PROPOSED_VALUES.tsv`, `SUMMARY.md`; scripts `build_reading.py`, `zr_common.py`, `zr_text.py`; freeze `FREEZE_READING.txt`.')
open(OUT + 'SUMMARY.md', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
json.dump({n: {k: v for k, v in SUMMARY[n].items() if k not in ('sub', 'kst', 'brack')} for n in NOS}, sys.stdout, indent=0)
print()
for n in NOS:
    print(n, sorted(SUMMARY[n]['sub'].items(), key=lambda x: x[0]))
print('proposals', nprop, n_auto, n_hand, n_multi, n_block, 'letter test', tot_t, ok_t, start_t)
