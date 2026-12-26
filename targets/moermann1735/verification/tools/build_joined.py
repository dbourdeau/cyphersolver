"""Computes the readings, tables of words, counts and decryptions of Wien 246 and 253 again from key.tsv, which it does not change.
Usage: python3 -I -B build_joined.py TARGET_DIR KEY.tsv ALIGNMENT_DIR OUT_DIR [old]
Same rules as build_letters.py and build_letters253.py: sure = all numbers A or B; probable = a C value; weak = a D value or a final !; open = ‹›.
A passage of the second code made of one number whose German word stands above it somewhere in these volumes counts as sure, as in
build245.py. One aligned group of numbers is one word, as in build245.py: e.32 notre Serme maitre counts once.
With "old" both rules are off, which gives back the counts of the two commits (e.32 = three words) from their keys and alignments. A page marked * has the words of the time: counted apart."""
import collections, csv, glob, os, re, sys, unicodedata
T, KEY, ALD, OUT = sys.argv[1:5]
OLD = 'old' in sys.argv
SEC = {} if OLD else {'678': 'Heyrath', '713': 'inclination', '714': 'instruction', '770': 'maitresse', '791': 'Minister', '814': 'negotiation', '886': 'Referat', 'a12': 'Trouppen'}
rows = list(csv.reader(open(KEY, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
key = {r[0]: r for r in rows[1:]}
VOL = {'246': ['1', '2', '3', '4'], '253': ['5', '6', '7', '8']}


def norm(t):
    t = ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if unicodedata.category(c) != 'Mn')
    return re.sub('[^a-z]+', '', t.replace('j', 'i').replace('y', 'i').replace('v', 'u').replace('w', 'u'))


def look(g, full=False):
    g = re.sub('^q', '', g.replace('.', ''))
    m = re.fullmatch(r'([A-Za-z]?\d+)(?:([=_])(\d))?', g)
    if not m:
        return ('(null)', 'B') if g in 'QO' else None
    n, s, c = m.groups()
    strip = lambda v: v if v.startswith('(') or (full and '(or ' in v) else re.sub(r' \(.*', '', v)
    for e in ((g, n + s) if s else ()):
        if e in key:
            return strip(key[e][1]), key[e][2]
    if n not in key:
        return '', ''
    v, gr = strip(key[n][1]), key[n][2]
    return (re.sub("^[^a-zA-Zéà]", "", v[int(c):]) if s == '=' and v[0] != '(' else v), gr


def numbers(copy):
    t = ''.join(l for l in open(copy, encoding='utf-8') if not l.startswith('#'))
    t = re.sub(r'\{[^}]*\}', ' ', t)
    t = re.sub(r'\[x:[^\]]*\]|\[x\]', ' ', t).replace('[ins:', ' ')
    t = re.sub(r'«[^»]*»', ' ', t).replace('[:*', ' ').replace(':]', ' ').replace(']', ' ')
    t = re.sub(r'\b([Jb])\. ?\s+(?=\d)', r'\1.', t)
    return [g for g in t.split() if (look(g) or ('',))[0][:5] != '(null']


def decrypt(copy):
    out, second = ['# Unedited output of key.tsv. {value} grade C, [value] grade D, <number> without value, * second code; nulls left out. "clear text"'], False
    text = re.sub(r'\[x:[^\]]*\]|\[x\]|(?<=\d)\{[^}]*\}', '', open(copy, encoding='utf-8').read())
    for l in re.sub(r'\b([Jb])\.\s+(?=\d)', r'\1.', text).splitlines():
        if l.startswith('#'):
            if re.match(r'# ([LR]\b|image \d)', l):
                out.append(l.strip())
            continue
        o = []
        for m in re.finditer(r'«[^»]*»|\S+', l.replace(':]', ' :] ')):
            t = m[0]
            if t[0] == '«':
                o.append('"' + t[1:-1] + '"')
            elif t == '[:*':
                second = True
            elif t == ':]':
                second = False
            else:
                t = re.sub(r'^\[ins:|\]$', '', t)
                if not t:
                    continue
                if second:
                    o.append(f'<*{t}>')
                    continue
                r = look(t, True)
                if r is None or r[0] == '':
                    o.append(f'<{re.sub("[=_].*", "", t.replace(".", ""))}>')
                elif not r[0].startswith('(null'):
                    o.append({'C': '{%s}', 'D': '[%s]'}.get(r[1], '%s') % r[0])
        if o:
            out.append(' '.join(o))
    return '\n'.join(out) + '\n'


def line(n, c):
    w = sum(c.values())
    return f'{n}: cipher words {w}, sure {c["sure"]}, probable {c["probable"]}, weak {c["weak"]}, open {c["open"]}; share sure {int(1000*c["sure"]/w)/1000}, with probable {int(1000*(c["sure"]+c["probable"])/w)/1000}'


os.makedirs(OUT, exist_ok=True)
os.makedirs(f'{OUT}/decryption', exist_ok=True)
for p in glob.glob(f'{T}/transcription/*.txt'):
    n = os.path.basename(p)
    if n not in ('wien245-image253.txt', 'wien245-letter8.txt', 'wien245-torring.txt'):
        open(f'{OUT}/decryption/{n}', 'w', encoding='utf-8').write(decrypt(p))
for vol, letters in VOL.items():
    seq = [g for n in letters for g in numbers(f'{T}/transcription/wien{vol}-letter{n}.txt')]
    used, md, stats, table, prev2 = [], [], collections.OrderedDict(), ['number(s)\tvalues\tword\tclass'], False
    for l in open(f'{ALD}/alignment-wien{vol}.txt', encoding='utf-8'):
        if l.startswith('#') or not l.strip():
            continue
        if l.startswith('@'):
            cur, title = [x.strip() for x in l[1:].split('|')]
            stats[cur], stats[cur + '*'] = collections.Counter(), collections.Counter()
            md += ['', '## ' + title, '']
            table.append('# ' + title)
            continue
        m = re.match(r'\|([^|]*)\| ?(.*)', l)
        page, rest = m.groups() if m else ('', l.strip())
        glossed = page.endswith('*')
        page = page.rstrip('*')
        st = stats[cur + ('*' if glossed else '')]
        out, second, known = [], False, False
        toks = list(re.finditer(r'«([^»]*)(?:»|$)|(\S+)', rest))
        for i, m in enumerate(toks):
            if m[1] is not None:
                out.append((0, m[1].strip()))
                continue
            t = m[2]
            if t == '[:*':
                second = True
                continue
            if t.startswith(':]'):
                second = False
                x = re.sub(r'\(.*?\)', '', t[2:]) if known else t[2:]
                if x:
                    out[-1] = (1, out[-1][1] + (' ' if x[0] == '(' else '') + x.replace('(', '(* ').replace(')', ')'))
                continue
            if second:
                gs = t.split('+')
                used += gs
                known = len(gs) == 1 and t.replace('.', '') in SEC and i and toks[i-1][0] == '[:*' and i + 1 < len(toks) and toks[i+1][0].startswith(':]')
                if known:
                    w = SEC[t.replace('.', '')]
                    out.append((1, '\\*' + w))
                    st['sure'] += 1
                    table.append(f'{t}\t{w}\t{w} (second code)\tsure' + ('*' if glossed else ''))
                    prev2 = False
                    continue
                if out and out[-1][1].startswith('‹\\*') and out[-1][1].endswith('›') and prev2 and toks[i-1][0] != '[:*':
                    out[-1] = (1, out[-1][1][:-1] + '.' + '.'.join(gs) + '›')
                else:
                    out.append((1, '‹\\*' + '.'.join(gs) + '›'))
                    st['open'] += 1
                table.append(f'{t}\t\t(second code)\topen')
                prev2 = True
                continue
            prev2 = False
            if not re.match(r'(?:[A-Za-z]\.)?\d', t) or ':' not in t:   # clear passage that began on the page before
                out.append((0, t.rstrip('»')))
                continue
            g, w = t.split(':', 1)
            gs = g.split('+')
            used += gs
            vals = [look(x) for x in gs]
            w = w.replace('~', ' ')
            core, bang, punct = re.fullmatch(r'(.*?)(!?)([.,;:?]*)', w).groups()
            if '‹›' in core:
                cl = 'open'
                real = [x for x, v in zip(gs, vals) if v[1] == '' or len(gs) > 1]
                core = core.replace('‹›', '‹' + '.'.join(re.sub('[=_].*', '', x) for x in (real if core == '‹›' else real[1:]) or gs) + '›')
            else:
                if not bang and not all(v and v[0] for v in vals):
                    sys.exit(f'no value: {t} {vals}')
                gr = {v[1] for v in vals}
                cl = 'weak' if bang or 'D' in gr or '' in gr else 'probable' if 'C' in gr else 'sure'
                br = {'weak': ('[', ']'), 'probable': ('{', '}'), 'sure': ('', '')}[cl]
                core = ' '.join(br[0] + x.replace('[', '(').replace(']', ')') + br[1] for x in core.split(' '))
            st[cl] += len(core.split(' ')) if OLD else 1
            table.append(f'{g}\t{" ".join((v or ("", ""))[0] or "?" for v in vals)}\t{w}\t{cl}' + ('*' if glossed else ''))
            if cl != 'open' and not bang and norm(''.join(v[0] for v in vals)) != norm(w):
                print('spelling', cur, page, g, [v[0] for v in vals], w, cl)
            out.append((1, core + punct))
        s, on = f'[{page}] ' if page else '', False
        for i, (c, w) in enumerate(out):
            s += (' ' if i else '') if c == on else ('** ' if on else (' ' if i else '') + '**')
            s, on = s + w, c
        md.append(s + ('**' if on else ''))
    nn = lambda q: [re.sub(r'^([A-Za-z])\.', r'\1', x) for x in q]
    a, b = nn(used), nn(seq)
    for i, (x, y) in enumerate(zip(a, b)):
        if x != y:
            sys.exit(f'{vol}: alignment differs at {i}: {a[i-4:i+5]} / {b[i-4:i+5]}')
    assert len(a) == len(b), (len(a), len(b), a[-3:], b[-3:])
    open(f'{OUT}/body-wien{vol}.md', 'w', encoding='utf-8').write('\n'.join(md) + '\n')
    open(f'{OUT}/alignment-wien{vol}.tsv', 'w', encoding='utf-8').write('\n'.join(table) + '\n')
    tot, totg = collections.Counter(), collections.Counter()
    for n, c in stats.items():
        (totg if n.endswith('*') else tot).update(c)
    L = [line(n, c) for n, c in list(stats.items()) + [('all', tot), ('all*', totg)] if sum(c.values())]
    open(f'{OUT}/counts-wien{vol}.txt', 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print(vol, 'numbers aligned', len(a), '\n' + '\n'.join(L))
