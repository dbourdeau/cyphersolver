"""Builds the key, the transcriptions, the decryptions, the reading and the counts for the letters of Wien 253 from the alignment.
Usage: python3 -I -B build_letters253.py TARGET_DIR key-frozen-9.tsv additions-9.tsv additions-10.tsv,additions-11.tsv alignment-wien253.txt COPIES_DIR
Class of a word: sure = all numbers A or B; probable = a C value; weak = a D value or a final ! ; open = ‹›.
A page marked * in the alignment has the words above the numbers at the time: its words are counted apart."""
import collections, csv, glob, os, re, sys, unicodedata
T, KF, A9, A10, AL, NC = sys.argv[1:]
read = lambda p: list(csv.reader(open(p, encoding='utf-8'), delimiter='\t'))
rows = read(KF)
key = {r[0]: r for r in rows[1:]}
old = {g: r[:] for g, r in key.items()}
PAGES = {'5': [('069', 'R'), ('070', ''), ('071', ''), ('072', 'R'), ('073', 'L')], '6': [('078', 'R'), ('079', ''), ('080', ''), ('081', ''), ('082', ''), ('083', ''), ('084', 'L')],
         '7': [('084', 'R'), ('085', ''), ('086', '')], '8': [('087', 'R'), ('088', '')]}
NAME = {'5': 'continuation, dated 11 January 1736, of the postscript to the letter of 7 January, images 069 right to 073 left', '6': 'postscript of 18 January 1736, images 078 right to 084 left',
        '7': 'first postscript of 21 January 1736, images 084 right to 086 right', '8': 'second postscript of 21 January 1736, images 087 right to 088 right'}


def norm(t):
    t = ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if unicodedata.category(c) != 'Mn')
    return re.sub('[^a-z]+', '', t.replace('j', 'i').replace('y', 'i').replace('v', 'u').replace('w', 'u'))


def was(n):
    return f' (before: {old[n][1]}, {old[n][2]})' if n in old else ''


def look(g, k):
    g = re.sub('^q', '', g.replace('.', ''))
    m = re.fullmatch(r'([A-Za-z]?\d+)(?:([=_])(\d))?', g)
    if not m:
        return ('(null)', 'B') if g in 'QO' else None
    n, s, c = m.groups()
    for e in ((g, n + s) if s else ()):
        if e in k:
            return k[e][1], k[e][2]
    if n not in k:
        return '', ''
    v, gr = k[n][1], k[n][2]
    return (re.sub("^[^a-zA-Zéà]", "", v[int(c):]) if s == '=' and v[0] != '(' else v), gr


def side(n, s):
    p = f'{T}/transcription/wien253-image081.txt' if n == '081' else f'{NC}/wien253-image{n}.txt'
    body = [l for l in open(p, encoding='utf-8') if not re.match(r'# (BayHStA|«clear|N=k)', l)]
    i = next((i for i, l in enumerate(body) if l.startswith('# R')), len(body))
    if s == 'R' and i == len(body):
        i = 0
    return f'# image {n}\n' + ''.join(body[i:] if s == 'R' else body[:i] if s == 'L' else body)


# grades raised to A where the word of the time stands above the number
raised = []
TIDY = {'a cause': 'à cause', 'repo': 'répo', 'l? c: Philippi': 'c. Philippi'}
for r in read(A9)[1:]:
    key[r[0]] = [r[0], TIDY.get(r[1], r[1]), 'A', 'written above the number, Wien 253 images 071, 082 to 084' + was(r[0])]
for p in sorted(glob.glob(f'{NC}/*.txt')):
    t = ''.join(l for l in open(p, encoding='utf-8') if not l.startswith('#'))
    t = re.sub(r'\[:\*.*?:\]|\[x:[^\]]*\]', ' ', t, flags=re.S)
    im = re.search(r'image(\d+)', p)[1]
    for g, w in re.findall(r'((?:[A-Za-z]\.)?\d+(?:[=_]\d)?)\{([^}]*)\}', t):
        g = g.replace('.', '')
        m = re.fullmatch(r'([A-Za-z]?\d+)(?:([=_])(\d))?', g)
        for e in (g, m[1] + (m[2] or '')) if m[2] else (m[1],):
            if e in old and key[e][2] != 'A' and norm(key[e][1]) == norm(w):
                key[e] = [e, key[e][1], 'A', f'written above the number, Wien 253 image {im}' + was(e)]
                raised.append(e)
for n, v, g, b in [r for f in A10.split(",") for r in read(f)[1:]]:
    if n in key and key[n][2] == 'A':
        sys.exit(f'{n} has grade A already: {key[n]}')
    key[n] = [n, v, g, 'sense and alphabetical order, letters of Wien 253: ' + b + was(n)]

order = []
for n, pp in PAGES.items():
    p = f'{T}/transcription/wien253-letter{n}.txt'
    open(p, 'w', encoding='utf-8').write(f"# BayHStA, Gesandtschaft Wien 253: {NAME[n]}; draft of the Bavarian envoy, French, numbers mixed with clear text\n# «clear text»; numbers without their dots; Q = looped sign; [x:...] cancelled; [ins:...] inserted; [:* ... :] = the writer's own brackets, second code; {{..}} = word above the number\n# N=k: k strokes under the first figure; N_k: k strokes under the last figure; # L, # R: left and right page\n" + ''.join(side(*x) for x in pp))
    order.append(p)


def numbers(copy):
    t = ''.join(l for l in open(copy, encoding='utf-8') if not l.startswith('#'))
    t = re.sub(r'\{[^}]*\}', ' ', t)
    t = re.sub(r'\[x:[^\]]*\]|\[x\]', ' ', t).replace('[ins:', ' ')
    t = re.sub(r'«[^»]*»', ' ', t).replace('[:*', ' ').replace(':]', ' ').replace(']', ' ')
    t = re.sub(r'\b([Jb])\. ?\s+(?=\d)', r'\1.', t)
    return [g for g in t.split() if (look(g, key) or ('',))[0][:5] != '(null']


def decrypt(copy, k):
    out, second = ['# Unedited output of key.tsv. {value} grade C, [value] grade D, <number> without value, * second code; nulls left out. "clear text"'], False
    text = re.sub(r'\[x:[^\]]*\]|\[x\]|(?<=\d)\{[^}]*\}', '', open(copy, encoding='utf-8').read())
    for l in re.sub(r'\b([Jb])\.\s+(?=\d)', r'\1.', text).splitlines():
        if l.startswith('#'):
            if re.match(r'# ([LR]\b|image \d)', l):
                out.append(l.strip())
            continue
        l = l.replace(':]', ' :] ')
        o = []
        for m in re.finditer(r'«[^»]*»|\S+', l):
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
                bare = t.replace('.', '')
                if second:
                    o.append(f'<*{t}>')
                    continue
                r = look(t, k)
                if r is None or r[0] == '':
                    o.append(f'<{re.sub("[=_].*", "", bare)}>')
                elif not r[0].startswith('(null'):
                    o.append({'C': '{%s}', 'D': '[%s]'}.get(r[1], '%s') % r[0])
        if o:
            out.append(' '.join(o))
    return '\n'.join(out) + '\n'


seq = [g for p in order for g in numbers(p)]
used, md, stats, table = [], [], collections.OrderedDict(), ['number(s)\tvalues\tword\tclass']
for l in open(AL, encoding='utf-8'):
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
    out, second = [], False
    for m in re.finditer(r'«([^»]*)(?:»|$)|(\S+)', rest):
        if m[1] is not None:
            out.append((0, m[1].strip()))
            continue
        t = m[2]
        if t == '[:*':
            second = True
            continue
        if t.startswith(':]'):
            second = False
            if t[2:]:
                out[-1] = (1, out[-1][1] + (' ' if t[2] == '(' else '') + t[2:].replace('(', '(* ').replace(')', ')'))
            continue
        if second:
            gs = t.split('+')
            used += gs
            if out and out[-1][1].startswith('‹\\*') and out[-1][1].endswith('›') and prev2:
                out[-1] = (1, out[-1][1][:-1] + '.' + '.'.join(gs) + '›')
            else:
                out.append((1, '‹\\*' + '.'.join(gs) + '›'))
                st['open'] += 1
            table.append(f'{t}\t\t(second code)\topen')
            prev2 = True
            continue
        prev2 = False
        if not re.match(r'(?:[A-Za-z]\.)?\d', t):   # clear passage that began on the page before
            out.append((0, t.rstrip('»')))
            continue
        g, w = t.split(':', 1)
        gs = g.split('+')
        used += gs
        vals = [look(x, key) for x in gs]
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
        st[cl] += len(core.split(' '))
        table.append(f'{g}\t{" ".join((v or ("", ""))[0] or "?" for v in vals)}\t{w}\t{cl}' + ('*' if glossed else ''))
        joined = norm(''.join((v or ('', ''))[0] for v in vals))
        if cl != 'open' and not bang and joined != norm(w):
            print('spelling', cur, page, g, [v[0] for v in vals], w)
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
        sys.exit(f'alignment differs at {i}: {a[i-4:i+5]} / {b[i-4:i+5]}')
assert len(a) == len(b), (len(a), len(b), a[-3:], b[-3:])
OUT = f'{T}/reading/letters-wien253.md'
head = open(os.path.join(os.path.dirname(AL), 'letters-wien253.head'), encoding='utf-8').read()
open(OUT, 'w', encoding='utf-8').write(head + '\n'.join(md) + '\n')
open(f'{T}/verification/alignment-wien253.tsv', 'w', encoding='utf-8').write('\n'.join(table) + '\n')
lines, tot, totg = [], collections.Counter(), collections.Counter()
for n, c in stats.items():
    (totg if n.endswith('*') else tot).update(c)
for n, c in list(stats.items()) + [('all', tot), ('all*', totg)]:
    w = sum(c.values())
    if w:
        lines.append(f'{n}: cipher words {w}, sure {c["sure"]}, probable {c["probable"]}, weak {c["weak"]}, open {c["open"]}; share sure {int(1000*c["sure"]/w)/1000}, with probable {int(1000*(c["sure"]+c["probable"])/w)/1000}')
open(f'{T}/verification/COUNTS-9.txt', 'w', encoding='utf-8').write('# * = pages with the words of the time above the numbers, not counted in the share\n' + '\n'.join(lines) + '\n')
print('\n'.join(lines), '\nnumbers aligned', len(a))
for p in order:
    q = numbers(p)
    print(os.path.basename(p), 'tokens', len(re.findall(r'\S+', ' '.join(q))), 'distinct', len({re.sub('[=_].*', '', x) for x in q}))


def order_key(r):
    m = re.match(r'([A-Za-z]*)(\d*)(.*)', r[0])
    return (m[1] != '', m[1], int(m[2] or 0), m[3])


rs = sorted(key.values(), key=order_key)
open(f'{T}/key.tsv', 'w', encoding='utf-8').write('\n'.join('\t'.join(r) for r in [rows[0]] + rs) + '\n')
print('key', len(rs), collections.Counter(r[2] for r in rs), 'new', len(set(key) - set(old)), 'raised to A', len(set(raised)), 'changed value', [(g, old[g][1], key[g][1]) for g in old if old[g][1] != key[g][1]])
for p in glob.glob(f'{T}/transcription/*.txt'):
    n = os.path.basename(p)
    if n != 'wien245-image253.txt':
        open(f'{T}/decryption/{n}', 'w', encoding='utf-8').write(decrypt(p, key))
