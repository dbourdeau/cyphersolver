"""Builds the key, the reading, the decryptions, the table of words and the counts for the letters of Wien 245.
Usage: python3 -I -B build245.py key-9a.tsv additions-9.tsv alignment-wien245.txt COPIES_DIR IMAGE105 OUT_DIR
key-9a.tsv: the key of c24f0cad17f with the words written above the numbers (grade A). Every number of the copies is used once, in order.
Class of a word: sure = all numbers A or B; probable = a C value; weak = a D value or a final !; open = no value or no sense.
A word whose numbers all have a word written above them is a word of the time and is not counted."""
import collections, csv, os, re, sys, unicodedata
KA, AD, AL, CD, I105, OUT = sys.argv[1:]
rows = list(csv.reader(open(KA, encoding='utf-8'), delimiter='\t'))
key = {r[0]: r for r in rows[1:]}
for n, v, g, b in list(csv.reader(open(AD, encoding='utf-8'), delimiter='\t'))[1:]:
    was = f' (before: {key[n][1]}, {key[n][2]})' if n in key and key[n][1] != v else ''
    src = b if b.startswith(('written', 'rule')) else 'sense and alphabetical order, letters of Wien 245: ' + b
    key[n] = [n, v, g, src + was]


def order(g):
    m = re.search(r'\d+', g)
    return (not g[0].isdigit(), g[0].lower() if g[0].isalpha() else '', int(m[0]) if m else 0, g)


def look(g):
    g = g.replace('.', '')
    m = re.fullmatch(r'([A-Za-z]?\d+)(?:([=_])(\d))?', g)
    if not m:
        return ('(null)', 'B')
    n, s, c = m.groups()
    for e in ((g, n + s) if s else ()):
        if e in key:
            return re.sub(r' \(.*', '', key[e][1]), key[e][2]
    if n not in key:
        return '', ''
    v, gr = key[n][1], key[n][2]
    if v.startswith('(null'):
        return v, gr
    v = re.sub(r' \(.*', '', v)
    if s == '=':
        v = re.sub('^[^a-zA-Zé]', '', v[int(c):])
    elif s == '_' and gr != 'A':
        pass
    return v, gr


def norm(t):
    t = ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if unicodedata.category(c) != 'Mn')
    return re.sub('[^a-z]', '', t.replace('j', 'i').replace('y', 'i').replace('v', 'u'))


def items(text):
    """clear text, numbers (with the word above), passages of the second code, page marks"""
    out = []
    body = '\n'.join(l for l in text.splitlines() if not re.match(r'# (BayHStA|«clear|N=k)', l))
    body = re.sub(r'\[x:[^\]]*\]|\[x\]', ' ', body)
    body = re.sub(r'\b([a-zA-Z]{1,2})\.\s+(?=\d)', r'\1.', body)
    pat = r'(?m)^# ([LR][^\n]*)$|\[:\*(.*?):\]|«([^»]*)»|\[ins:|([^\s{}\[\]]+)(?:\{([^}]*)\})?|\]'
    for m in re.finditer(pat, body, flags=re.S):
        if m[1]:
            out.append(('P', m[1].strip()))
        elif m[2] is not None:
            t = re.sub(r'\s+', ' ', m[2]).strip()
            out.append(('S', re.sub(r'\[ins:|\]', '', t)))
        elif m[3] is not None:
            if m[3].strip():
                out.append(('T', m[3].strip()))
        elif m[4]:
            if not look(m[4])[0].startswith('(null'):
                out.append(('N', m[4], m[5]))
    return out


LET = [('0504', 'Letter of 4 May 1735 (images 101 right to 104, 107 to 112, without 105)', ['101', '102', '103', '104', '107', '108', '109', '110', '111', '112']),
       ('105', 'Image 105, part of the letter of 4 May 1735 (between 104 and 107)', ['105']),
       ('0704', 'Letter of 4 July 1735 (images 141 and 142)', ['141', '142']),
       ('0710', 'Letter of 10 July 1735 (images 143 right and 144 left)', ['143', '144']),
       ('0713', 'Letter of 13 July 1735 (images 149 right and 150 left)', ['149', '150']),
       ('0805', 'Letter of 5 August 1735 (images 153 right and 154 left)', ['153', '154']),
       ('0807', 'Letter of 7 August 1735 (images 155 right to 157 left)', ['155', '156', '157L']),
       ('0810', 'Short letter of 10 August 1735 (image 157 right)', ['157R'])]
copies = {}
for _, _, ims in LET:
    for i in ims:
        p = I105 if i == '105' else f'{CD}/wien245-image{i[:3]}.txt'
        t = open(p, encoding='utf-8').read()
        if i[:3] == '157':
            head = [l for l in t.splitlines() if re.match(r'# (BayHStA|«clear|N=k)', l)]
            a, b = re.split(r'(?m)^(?=# R )', t)
            t = a if i == '157L' else b
        copies[i] = t
words = {}
for l in open(AL, encoding='utf-8'):
    if l[0] == '@':
        cur = l[1:].strip()
        words[cur] = []
    elif l[0] != '#':
        words[cur] += l.split()
md, table, stats, bad = [], ['number(s)\tvalues\tword\tclass'], collections.OrderedDict(), []
# second code: numbers with the German word written above them at the time (images 110, 111, 253, 256, 257)
SEC = {'678': 'Heyrath', '713': 'inclination', '791': 'Minister', '886': 'Referat', 'a12': 'Trouppen', '814': 'negotiation'}
MARK = {'sure': '%s', 'time': '%s', 'probable': '{%s}', 'weak': '[%s]'}
for lid, title, ims in LET:
    st = stats[lid] = collections.Counter()
    md += ['', '## ' + title, '']
    table.append('# ' + title)
    for im in ims:
        its, w, out, side = items(copies[im]), iter(words[im]), [], ''
        k = 0

        def flush():
            global out
            if out:
                txt = ''
                for c, s in out:
                    txt += s if s.startswith('-') and txt else (' ' if txt else '') + s
                    if c:
                        pass
                md.append(f'[{im[:3]}{side}] ' + txt + '\n')
                out = []
        run = []
        while k < len(its):
            it = its[k]
            if it[0] == 'P':
                flush()
                side = {'L': ' left', 'R': ' right', 'L margin': ' left, margin', 'L column': ' left'}.get(re.sub(r' \(.*', '', it[1]), ' ' + it[1])
                k += 1
                continue
            if it[0] == 'T':
                out.append((0, it[1]))
                k += 1
                continue
            t = next(w, None)
            if t is None:
                sys.exit(f'{im}: words missing at {its[k:k+6]}')
            n = 1
            m = re.search(r'/(\d)', t)
            if m:
                n, t = int(m[1]), t.replace(m[0], '')
            if it[0] == 'S':
                if t[0] != '*':
                    sys.exit(f'{im}: second code {it[1]} against {t}; next {its[k:k+4]}')
                known = SEC.get(re.sub(r'[.]|\{.*?\}| P$', '', it[1]))
                if known:
                    c = 'time' if '{' in it[1] else 'sure'
                    st[c] += 1
                    table.append(f'[{it[1]}]\t{known}\t{known} (second code)\t' + ('word of the time' if c == 'time' else c))
                    out.append((1, '**\\*' + known + t[1:] + '**'))
                    k += 1
                    continue
                st['open'] += 1
                table.append(f'[{it[1]}]\t\t(second code)\topen')
                out.append((1, '**‹\\*' + it[1].replace('«', '').replace('»', '') + '›' + t[1:] + '**'))
                k += 1
                continue
            g = its[k:k + n]
            if t[0] == '*' or any(x[0] != 'N' for x in g) or len(g) < n:
                sys.exit(f'{im}: {t}/{n} against {g}')
            k += n
            fix = '!' in t
            t = t.replace('!', '')
            core = re.sub(r'[,;:.]+$', '', t)
            tail = t[len(core):]
            core = core.replace('_', ' ')
            vals = [look(x[1]) for x in g]
            if core == '?':
                c, s = 'open', '‹' + '.'.join(re.sub('[=_].*', '', x[1]) for x in g) + '›'
            else:
                grades = {v[1] for v in vals}
                c = 'time' if all(x[2] is not None for x in g) else 'weak' if fix or 'D' in grades or '' in grades else 'probable' if 'C' in grades else 'sure'
                s = MARK[c] % core
                if norm(''.join(v[0] for v in vals)) != norm(core):
                    bad.append(f'{im}: {core} [{c}] <- ' + ' '.join(f'{x[1]}={v[0]}{v[1]}' for x, v in zip(g, vals)))
            st[c] += 1
            table.append('+'.join(x[1] for x in g) + '\t' + ' '.join(v[0] or '?' for v in vals) + '\t' + ('‹›' if c == 'open' else core) + '\t' + ('word of the time' if c == 'time' else c))
            out.append((1, '**' + s + tail + '**'))
        flush()
        if next(w, None):
            sys.exit(f'{im}: words left')
text = '\n'.join(md)
text = re.sub(r'[;,]\*\* ([;,])', r'**\1', text)
text = re.sub(r'\*\* \*\*', ' ', text)
text = re.sub(r"' (?=[\w{\[])", "'", text).replace(' -e V.E.', 'e V.E.').replace('[V.E].', '[V.E.]').replace('--', '').replace('- ', '')
os.makedirs(OUT, exist_ok=True)
w = lambda n, s: open(f'{OUT}/{n}', 'w', encoding='utf-8').write(s)
w('body.md', text + '\n')
w('alignment-wien245.tsv', '\n'.join(table) + '\n')
with open(f'{OUT}/key.tsv', 'w', encoding='utf-8') as f:
    f.write('\t'.join(rows[0]) + '\n')
    for g in sorted(key, key=order):
        f.write('\t'.join(key[g]) + '\n')
res, tot = [], collections.Counter()
for n, s in list(stats.items()) + [('all', None)]:
    s = tot if s is None else s
    if n != 'all':
        tot.update(s)
    N = s['sure'] + s['probable'] + s['weak'] + s['open']
    res.append(f"{n}: cipher words {N}, sure {s['sure']}, probable {s['probable']}, weak {s['weak']}, open {s['open']}; share sure {int(1000*s['sure']/N)/1000}, with probable {int(1000*(s['sure']+s['probable'])/N)/1000}; words of the time, not counted, {s['time']}")
w('COUNTS-9.txt', '\n'.join(res) + '\n')
print('\n'.join(res))
print('spelling of the values and of the word differ:')
print('\n'.join(bad))
