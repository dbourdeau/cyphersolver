"""count_reading.py (copy of finish_kirchmann1717_2026-12-18/scripts/count_reading.py; 20 Dec 2026 additions marked "added") -- count_reading.py KEY TRANSCRIPTION_DIR READING_TSV [GLOSS_TSV] [CHECKS_TSV] [--detail] [--no-doubt-rule]

The read-bar count in words, made by script (Claude Opus 5.5, finish_kirchmann1717, 18 Dec 2026).

READING_TSV columns: page, run, reading. The reading is the cipher of that run as French words (spelling as decoded:
accents and the u/v, i/j distinction are ignored in the comparison); <Name> = a name or term code, one word; a word
cut by clear syllables the copyist wrote inside it is written 'accommo-' at the end of one run and '-ment' at the
start of the next and counted once; '[?]' = a cipher word we cannot read (one word each); '[? n]' = n words.

For every word the script aligns its letters with the decode of the run's groups (key with its cancel rule, transcription
as given; for a doubtful group {a|b}, each option) and classes it:
  read        every letter is given by the key from the groups as transcribed;
  read-doubt  one doubtful group {a|b} of the word gives the letters with one of its options, the options differ in
              one digit and the word's other groups are read (the read bar's one-digit rule: where the image cannot
              tell the digit, the word counts as read either way);
  read-slip   one definite group is one digit off from the value the word needs, the word's other groups are read,
              and the group has been looked at on the image (CHECKS_TSV row page, run, group index, verdict 'slip' or
              'misread'); without that look it is a hole;
  read-gloss  the word is a hole by the key but its letters stand in an interlinear gloss of the time over the run
              (GLOSS_TSV, '?' in a gloss = any letter): read by the period decipherer, not by us;
  hole        anything else (a letter supplied or changed, an unread group, a code we cannot value, [?]).
Names count as read only when the key gives the code the name written in the reading (or a doubtful option does).
Prints per run and per page, and the totals: cipher words, holes, read share; and the share read by the key alone.
"""
import csv, sys, re, unicodedata
from pathlib import Path

def rows(p):
    return list(csv.DictReader((l for l in open(p, encoding='utf-8') if not l.startswith('#')), delimiter='\t'))

def load_key(p):
    plain, struck = {}, {}
    for line in open(p, encoding='utf-8'):
        if line.startswith('#') or line.startswith('number'): continue
        n, form, val = line.rstrip('\n').split('\t')[:3]
        (struck if form == 'struck' else plain)[int(n)] = val
    return plain, struck

def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')
    return ''.join(c for c in s if c.isalpha()).replace('j', 'i').replace('v', 'u')

def nname(s): return norm(s.strip('[]<>'))

def opts(t):
    if t.startswith('x{'): return ['x' + o for o in t[2:-1].split('|')]
    if t.startswith('{'): return t[1:-1].split('|')
    return [t]

def value(t, plain, struck):
    if t in ('?', 'x?') or t.startswith('~'): return None   # '~' option added 20 Dec 2026
    s = t.startswith('x')
    if not (t[1:] if s else t).isdigit(): return None   # added 20 Dec 2026 (kirchmann_fix): a partly read option such as ?6 has no value
    n = int(t[1:] if s else t)
    return (struck if s else plain).get(n)

def decode(toks, plain, struck):
    """-> list of (symbols, group index, options-values); a symbol is a letter or ('N', name)"""
    out = []
    for i, t in enumerate(toks):
        if t.startswith('~'): continue   # added 20 Dec 2026: a clerk's heavy deletion is dropped
        os_ = opts(t); s = all(o.startswith('x') for o in os_)
        vals = [value(o, plain, struck) for o in os_]
        if s and out: out.pop()
        v = vals[0] if len(os_) == 1 else None
        out.append((v, i, vals))
    return out

def syms(v):
    if v is None: return ['?']
    if v.startswith('['): return [('N', nname(v))]
    return list(norm(v)) or ['?']

def one_digit_variants(t, plain, struck):
    s = t.startswith('x'); d = t[1:] if s else t
    out = []
    if not d.isdigit(): return out
    for k in range(len(d)):
        for c in '0123456789':
            if c == d[k] or (k == 0 and c == '0'): continue
            n = int(d[:k] + c + d[k+1:]); v = (struck if s else plain).get(n)
            if v is not None: out.append(('x' if s else '') + str(n))
    return out

def parse_reading(text):
    """-> list of words: (kind, symbols, raw, joinflags)"""
    words = []
    for m in re.finditer(r'<[^>]+>[a-z]*|\[\?(?: (\d+))?\]|\S+', text):
        w = m.group(0)
        if w.startswith('<'):   # added 20 Dec 2026: letters right after a name (<Ministre>s) belong to the same word
            nm, suf = w[:w.index('>') + 1], w[w.index('>') + 1:]
            words.append(('name', [('N', nname(nm))] + list(suf), w))
        elif w.startswith('[?'): words.extend([('hole', ['?'], '[?]')] * int(m.group(1) or 1))
        else: words.append(('word', [('?' if c == '?' else c) for c in ''.join(ch if ch == '?' else norm(ch) for ch in w)], w))
    return words

def align(a, b):
    """edit alignment of symbol lists a (decode) and b (reading): list of (i or None, j or None)"""
    n, m = len(a), len(b); D = [[0]*(m+1) for _ in range(n+1)]
    for i in range(n+1): D[i][0] = i
    for j in range(m+1): D[0][j] = j
    for i in range(1, n+1):
        for j in range(1, m+1):
            D[i][j] = min(D[i-1][j] + 1, D[i][j-1] + 1, D[i-1][j-1] + (0 if a[i-1] == b[j-1] else 1))
    i, j, path = n, m, []
    while i > 0 or j > 0:
        if i > 0 and j > 0 and D[i][j] == D[i-1][j-1] + (0 if a[i-1] == b[j-1] else 1): path.append((i-1, j-1)); i -= 1; j -= 1
        elif i > 0 and D[i][j] == D[i-1][j] + 1: path.append((i-1, None)); i -= 1
        else: path.append((None, j-1)); j -= 1
    return path[::-1]

def gloss_has(gl, letters):
    s = ''.join(letters)
    if len(s) < 3: return False
    for g in gl:
        for k in range(len(g) - len(s) + 1):
            if all(g[k+x] == '?' or g[k+x] == s[x] for x in range(len(s))): return True
    return False

NO_DOUBT = '--no-doubt-rule' in sys.argv   # added 20 Dec 2026 (kirchmann_fix)

def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; detail = '--detail' in sys.argv
    key, tdir, rfile = a[:3]; gfile = a[3] if len(a) > 3 and a[3] != '-' else None; cfile = a[4] if len(a) > 4 else None
    plain, struck = load_key(key)
    glosses = {}
    if gfile:
        for g in rows(gfile):
            if g['kind'] != 'letter': continue
            t = ''.join(c if c == '?' else c for c in g['text'])
            t = ''.join('?' if c == '?' else norm(c) for c in t)
            for r in g['runs'].split(','): glosses.setdefault((g['page'], r.strip()), []).append(t)
    checks = {}
    if cfile:
        for c in rows(cfile): checks[(c['page'], c['run'], c['group'])] = (c['verdict'], c.get('value', '').strip())
    trans = {}
    R = rows(rfile); pages = []
    for r in R:
        if r['page'] not in trans:
            fp = Path(tdir) / f"{r['page']}_d.tsv"   # added 20 Dec 2026 (kirchmann_final): a place settled after the rule-c freeze (scripts/apply_d.py) comes first
            if not fp.exists(): fp = Path(tdir) / f"{r['page']}_c.tsv"   # added 20 Dec 2026 (kirchmann_fix): the rule-c files come first
            if not fp.exists(): fp = Path(tdir) / f"{r['page']}_final.tsv"
            if not fp.exists(): fp = Path(tdir) / f"{r['page']}_settled.tsv"
            trans[r['page']] = {x['run_no']: x['numbers'].split() for x in rows(fp)}
            pages.append(r['page'])
    tot = {'words': 0, 'read': 0, 'read-doubt': 0, 'read-slip': 0, 'read-gloss': 0, 'hole': 0}
    per_page = {p: dict.fromkeys(tot, 0) for p in pages}
    pending_join = False; need_look = []
    for r in R:
        page, run = r['page'], r['run']; toks = trans[page][run]
        dec = decode(toks, plain, struck)
        dsym, dsrc = [], []
        for v, gi, vals in dec:
            for s in syms(v): dsym.append(s); dsrc.append(gi)
        words = parse_reading(r['reading'])
        rsym, rsrc = [], []
        for wi, (k, ss, raw) in enumerate(words):
            for s in ss: rsym.append(s); rsrc.append(wi)
        path = align(dsym, rsym)
        def problems(toks2):
            dec2 = decode(toks2, plain, struck); ds, dg = [], []
            for v, gi, vals in dec2:
                for sy in syms(v): ds.append(sy); dg.append(gi)
            pth = align(ds, rsym); bd = {}; near = {}
            for i, j in pth:
                if i is not None and j is not None: near.setdefault(rsrc[j], set()).add(dg[i])
                if i is not None and j is not None and ds[i] == rsym[j]: continue
                w = rsrc[j] if j is not None else None
                if w is None:
                    nb = [rsrc[jj] for ii, jj in pth if jj is not None and ii is not None and abs(ii - i) <= 1]
                    if not nb: continue
                    bd.setdefault(nb[0], set()).add(('extra', dg[i])); continue
                if i is None: bd.setdefault(w, set()).add(('supplied', None)); continue
                bd.setdefault(w, set()).add(('sub', dg[i]))
            return bd, near
        bad, near = problems(toks)
        line = []
        for wi, (k, ss, raw) in enumerate(words):
            join_cont = raw.startswith('-') and pending_join
            lead_frag = raw.startswith('-') and not pending_join and wi == 0   # added 20 Dec 2026: end of a word begun in clear text or on the page before; not counted
            pending_join = raw.endswith('-')
            if k == 'hole': cls = 'hole'
            elif wi not in bad: cls = 'read'
            else:
                cls = 'hole'
                cand = set(g for kk, g in bad[wi] if g is not None) | near.get(wi, set())
                cand |= {g + d for g in list(cand) for d in (-1, 1) if 0 <= g + d < len(toks)}
                if len(ss) > 1 or k == 'name':
                    for gi in sorted(cand):
                        t = toks[gi]; os_ = opts(t); ck = checks.get((page, run, str(gi)))
                        alts = []
                        if len(os_) > 1 and NO_DOUBT: pass   # added 20 Dec 2026 (kirchmann_fix): under --no-doubt-rule an unsettled disputed group gives no letter, not even through a one-digit check
                        elif len(os_) > 1:
                            def onedig(o, q): return o.startswith('x') == q.startswith('x') and len(o) == len(q) and sum(x != y for x, y in zip(o, q)) == 1
                            for o in os_:
                                ok1 = all(onedig(o, q) for q in os_ if q != o)
                                alts.append((o, 'read-doubt' if ok1 else ('read-slip' if ck and ck[0] in ('slip', 'misread') and (not ck[1] or ck[1] == o) else None)))
                        else:
                            if ck and ck[1]: alts.append((ck[1], 'read-slip'))
                            for v in one_digit_variants(t, plain, struck):
                                alts.append((v, 'read-slip' if ck and ck[0] in ('slip', 'misread') else 'LOOK'))
                        for a2, kind2 in alts:
                            t2 = list(toks); t2[gi] = a2
                            bd2, _ = problems(t2)
                            if wi not in bd2 and all(len(bd2[w2]) <= len(bad.get(w2, set())) for w2 in bd2 if w2 != wi):
                                if kind2 == 'LOOK': need_look.append((page, run, gi, t, raw, a2)); continue
                                if kind2: cls = kind2; break
                        if cls != 'hole': break
                if cls == 'hole' and k == 'word' and gloss_has(glosses.get((page, run), []), [c for c in ss if c != '?']) and '?' not in ss: cls = 'read-gloss'
            if lead_frag:
                line.append(f'{raw}(fragment, {cls})'); last_cls = cls; continue
            if join_cont:   # second half of a cut word: fold into the first half
                if cls == 'hole' and last_cls != 'hole': per_page[page][last_cls] -= 1; per_page[page]['hole'] += 1; tot[last_cls] -= 1; tot['hole'] += 1
                line.append(f'{raw}({cls})'); continue
            last_cls = cls
            tot['words'] += 1; tot[cls] += 1; per_page[page]['words'] += 1; per_page[page][cls] += 1
            line.append(raw if cls == 'read' else f'{raw}({cls})')
            if cls == 'hole' and '--why' in sys.argv and wi in bad:
                print('  WHY', page, run, raw, sorted((k2, g, toks[g] if g is not None else '') for k2, g in bad[wi]), file=sys.stderr)
        if detail: print(f'{page}\t{run}\t' + ' '.join(line))
    for p in pages:
        d = per_page[p]; h = d['hole']
        print(f"{p}: {d['words']} cipher words, {h} holes, read {d['words']-h} ({(d['words']-h)/max(1,d['words']):.3f}); "
              f"of them by key alone {d['read']}, doubt-rule {d['read-doubt']}, slip-rule {d['read-slip']}, period gloss {d['read-gloss']}")
    h = tot['hole']
    print(f"TOTAL: {tot['words']} cipher words, {h} holes, read {tot['words']-h} = {(tot['words']-h)/max(1,tot['words']):.4f}; "
          f"by key alone {tot['read']}, doubt-rule {tot['read-doubt']}, slip-rule {tot['read-slip']}, period gloss {tot['read-gloss']}")
    if need_look:
        print('GROUPS TO LOOK AT (one digit from the value the word needs):')
        for x in need_look: print('  LOOK\t' + '\t'.join(map(str, x)))

if __name__ == '__main__':
    main()
