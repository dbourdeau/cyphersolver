"""Builds the extended key, the decryptions, the reading and the counts from the alignment.
Usage: python3 -I -B build_letters.py TARGET_DIR key-frozen.tsv additions-4.tsv alignment.txt NEW_COPIES_DIR OUT_READING.md OUT_COUNTS.txt
The class of a word is computed: sure = all numbers A or B; probable = a C value; weak = a D value or a final ! ; open = ‹›."""
import collections, csv, glob, os, re, shutil, sys
T, KF, AD, AL, NC, OUT, CNT = sys.argv[1:]
SRC = 'sense and alphabetical order, whole letters of Wien 246: '
rows = list(csv.reader(open(KF, encoding='utf-8'), delimiter='\t'))
key = {r[0]: r for r in rows[1:]}
old = {g: r[:] for g, r in key.items()}
for n, v, g, b in list(csv.reader(open(AD, encoding='utf-8'), delimiter='\t'))[1:]:
    was = f' (before: {key[n][1]}, {key[n][2]})' if n in key else ''
    key[n] = [n, v, g, SRC + b + was]
for n, v, b in [('1198_1', 'se', 'one stroke'), ('1204_1', 'sig', 'one stroke'), ('1204_2', 'si', 'two strokes'), ('1281_1', 'ti', 'one stroke'),
                ('1325_1', 've', 'one stroke'), ('1995_1', 'pay', 'one stroke'), ('2025_1', 'per', 'one stroke'), ('2025_2', 'pe', 'two strokes'),
                ('953_2', 'pa', 'two strokes'), ('1208', 'sir', 'plai-sir (046)'), ('1208_1', 'si', 'one stroke'), ('884_1', 'no', 'one stroke'),
                ('930', 'our', 'sec-our-u (058)'), ('930_1', 'ou', 'one stroke'), ('1198', 'ses', '(043, 044, 058, 060)'), ('2052_3', 'pri', 'three strokes')]:
    was = f' (before: {old[n][1]}, {old[n][2]})' if n in old else ''
    key[n] = [n, v, 'C', SRC + b + was]
# weak values met again in a sentence that holds
for n, v, b in [('84', 'z', 'che-z, allie-z'), ('819', 'me', 'inf-or-mé, conf-i-r-mé'), ('1720', 'fort', '(042, 046, 055, 056)'), ('1214', 'son', 'per-son-ne, rai-son'),
                ('3026', 'la poste', '(048, 053)'), ('4252', 'être', 'peut être (058)'), ('105', 'adr', 'adr-ess-e (056)'), ('534', 'ess', 'adr-ess-e (056)'),
                ('1448', 'avant-hier', '(045, 056)'), ('57', 'f', 'au f-rère (046)'), ('54', 'c', 'dé-c-la-re-r, effe-c-tivement, s-c-u, No-c-ke-r'), ('18', 'c', 's-c-u (056)'), ('43', 'u', 's-c-u (056)'), ('532', 'es', 'tout-es, vacant-es'),
                ('1245', 'sur', '(043, 044)'), ('3089', 'tard', 'trop tard (046)'), ('441', 'dis', 'dis-ant (043)'), ('1409', 'ai', 'ai-n-si (043)'),
                ('4264', 'deux', '(056)'), ('O127', 'envoyé', 'envoyé de J.110 (047)')]:
    key[n] = [n, v, 'C', SRC + b + f' (before: {old[n][1]}, D)']


# the first hand writes 8 as a lying 8; older copies of Wien 215, 226, 227 took it for 00 or 01 (image 007 of Wien 226 seen again)
for g in ("700", "1005", "1201", "3002", "3012", "7500", "10005", "10015", "10100", "41000"):
    del key[g]
key["701"][3] = SRC + "inf-or-mé (042, 059); the t written above on Wien 226 image 007 belongs to 78, once misread as 701"
key["4188"] = ["4188", "il a été", "A", "written above the number, Wien 226 image 007 (once misread as 41000)"]
key["60"][3] = "underlined and without a word four times, Wien 245 image 253; the m on Wien 226 image 007 stands above 68, once misread as 60"

# five numbers seen again on the images of Wien 215, 226, 227, after the copies of targets/moermann1733
del key["629"]
SEEN = "seen again on the image: "
key["303"] = ["303", "che", "C", SEEN + "che-z b.34, Wien 246 image 043 (one stroke) and Wien 227 image 010 (no stroke), where 84 z had been missed (before: chez, B)"]
key["623"] = ["623", "gag", "A", "written above the number, Wien 215 image 158 (once misread as 629)"]
key["1140"] = ["1140", "roi", "C", SEEN + "Wien 227 image 010, l'en-d-roi-t, and order, rod 1138 < roi < rom 1141; on 011 it stands for ro in p-ro-cur-er (before: ri, D)"]
key["1340"] = ["1340", "visi", "C", SEEN + "Wien 226 image 024, des visi-te-s, last figure blotted, and order, before un 1343; the voi above the number belongs to 1346 (before: voi, A)"]
key["1346"] = ["1346", "voi", "A", "written above the number, Wien 215 image 158 (once misread as 1340); voy in en-voy-er (before: voy, B)"]


def look(g, k):
    g = g.replace('.', '')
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
    return (re.sub("^[^a-zA-Zé]", "", v[int(c):]) if s == '=' and v[0] != '(' else v), gr


def decrypt(copy, k):
    out, second = ['# Unedited output of key.tsv. {value} grade C, [value] grade D, <number> without value, * second code; nulls left out. "clear text"'], False
    text = re.sub(r'\[x:[^\]]*\]|\[x\]', '', open(copy, encoding='utf-8').read())
    for l in re.sub(r'\b([Jb])\.\s+(?=\d)', r'\1.', text).splitlines():
        if l.startswith('#'):
            if re.match(r'# ([LR]\b|image \d)', l):
                out.append(l.strip())
            continue
        l = re.sub(r'\[x:[^\]]*\]|\[x\]', '', l).replace(':]', ' :] ')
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
                bare = re.sub(r'[.]', '', t)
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


# numbers in page order, nulls out, to check that the alignment uses every number once
def numbers(copy):
    t = ''.join(l for l in open(copy, encoding='utf-8') if not l.startswith('#'))
    t = re.sub(r'\[x:[^\]]*\]|\[x\]', ' ', t).replace('[ins:', ' ')
    t = re.sub(r'«[^»]*»', ' ', t).replace('[:*', ' ').replace(':]', ' ').replace(']', ' ')
    t = re.sub(r'\b([Jb])\. ?\s+(?=\d)', r'\1.', t)
    return [g for g in t.split() if (look(g, key) or ('',))[0][:5] != '(null']


def page(n, side=None):
    p = f"{T}/transcription/wien246-image{n}.txt" if n in ("045", "057") else f"{NC}/wien246-image{n}.txt"
    body = [l for l in open(p, encoding="utf-8") if not re.match(r"# (BayHStA|«clear|N=k)", l)]
    i = next(i for i, l in enumerate(body) if l.startswith("# R"))
    return f"# image {n}\n" + "".join(body if side is None else body[:i] if side == "L" else body[i:])


LET = {"1": (["042", "043", "044", "045", "046", "047"], ("048", "L")), "2": ([], ("048", "R")), "3": (["053", "054"], None), "4": (["055", "056", "057", "058", "059", "060"], None)}
NAME = {"1": "letter of 9 November 1735, images 042 to 048 left", "2": "short letter of 9 November 1735, image 048 right", "3": "short letter of 12 November 1735 with a postscript, images 053 and 054", "4": "postscript of 12 November 1735 and its own postscript, images 055 to 060"}
order = []
for n, (pp, last) in LET.items():
    p = f"{T}/transcription/wien246-letter{n}.txt"
    open(p, "w", encoding="utf-8").write(f"# BayHStA, Gesandtschaft Wien 246: {NAME[n]}; draft of the Bavarian envoy, French, numbers mixed with clear text\n# «clear text»; numbers without their dots; Q = looped sign; [x:...] cancelled; [ins:...] inserted; [:* ... :] = the writer's own brackets, second code\n# N=k: k strokes under the first figure; N_k: k strokes under the last figure; # L, # R: left and right page\n" + "".join(page(x) for x in pp) + (page(*last) if last else ""))
    order.append(p)
seq = [g for p in order for g in numbers(p)]
used, md, stats, table, cur = [], [], collections.OrderedDict(), ['number(s)\tvalues\tword\tclass'], None
for l in open(AL, encoding='utf-8'):
    if l.startswith('#') or not l.strip():
        continue
    if l.startswith('@'):
        cur, title = [x.strip() for x in l[1:].split('|')]
        stats[cur] = collections.Counter()
        md += ['', '## ' + title, '']
        table.append('# ' + title)
        continue
    page, rest = re.match(r'\|([^|]*)\| ?(.*)', l).groups()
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
                out[-1] = (1, out[-1][1] + t[2:])
            continue
        if second:
            gs = t.split('+')
            used += gs
            out.append((1, '‹\\*' + '.'.join(gs) + '›'))
            stats[cur]['open'] += 1
            table.append(f'{t}\t\t(second code)\topen')
            continue
        if ':' not in t:   # end of a clear passage that began on the page before
            out.append((0, t))
            continue
        g, w = t.split(':', 1)
        gs = g.split('+')
        used += gs
        vals = [look(x, key) for x in gs]
        w = w.replace('~', ' ')
        mm = re.fullmatch(r'(.*?)(!?)([.,;:]*)', w)
        core, bang, punct = mm.groups()
        if '‹›' in core:
            cl = 'open'
            real = [x for x, v in zip(gs, vals) if v[1] == '' or len(gs) > 1]
            show = '.'.join(re.sub('[=_].*', '', x) for x in (real if core == '‹›' else real[1:]) or gs)
            core = core.replace('‹›', '‹' + show + '›')
        else:
            assert bang or all(v and v[0] for v in vals), (t, vals)
            gr = {v[1] for v in vals}
            cl = 'weak' if bang or 'D' in gr or '' in gr else 'probable' if 'C' in gr else 'sure'
            br = {'weak': ('[', ']'), 'probable': ('{', '}'), 'sure': ('', '')}[cl]
            core = ' '.join(br[0] + x.replace('[', '(').replace(']', ')') + br[1] for x in core.split(' '))
        stats[cur][cl] += len(core.split(' '))
        table.append(f'{g}\t{" ".join((v or ("", ""))[0] or "?" for v in vals)}\t{w}\t{cl}')
        out.append((1, core + punct))
    s, on = f'[{page}] ', False
    for i, (c, w) in enumerate(out):
        s += (' ' if i else '') if c == on else ('** ' if on else (' ' if i else '') + '**')
        s, on = s + w, c
    md.append(s + ('**' if on else ''))
norm = lambda q: [x.replace('J.', 'J').replace('b.', 'b') for x in q]
a, b = norm(used), norm(seq)
for i, (x, y) in enumerate(zip(a, b)):
    if x != y:
        sys.exit(f'alignment differs at {i}: {a[i-4:i+4]} / {b[i-4:i+4]}')
assert len(a) == len(b), (len(a), len(b), a[-3:], b[-3:])
head = open(OUT + '.head', encoding='utf-8').read() if os.path.exists(OUT + '.head') else ''
open(OUT, 'w', encoding='utf-8').write(head + '\n'.join(md) + '\n')
open(f'{T}/verification/alignment-wien246.tsv', 'w', encoding='utf-8').write('\n'.join(table) + '\n')
lines, tot = [], collections.Counter()
for n, c in list(stats.items()) + [('all', None)]:
    if c is None:
        c = tot
    else:
        tot.update(c)
    w = sum(c.values())
    lines.append(f'{n}: cipher words {w}, sure {c["sure"]}, probable {c["probable"]}, weak {c["weak"]}, open {c["open"]}; share sure {int(1000*c["sure"]/w)/1000}, with probable {int(1000*(c["sure"]+c["probable"])/w)/1000}')
open(CNT, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
print('\n'.join(lines), '\nnumbers aligned', len(a))
def order_key(r):
    m = re.match(r'([A-Za-z]*)(\d*)(.*)', r[0])
    return (m[1] != '', m[1], int(m[2] or 0), m[3])
rs = sorted(key.values(), key=order_key)
open(f'{T}/key.tsv', 'w', encoding='utf-8').write('\n'.join('\t'.join(r) for r in [rows[0]] + rs) + '\n')
print('key', len(rs), collections.Counter(r[2] for r in rs), 'new', len(set(key) - set(old)), 'changed value', [g for g in old if g in key and old[g][1] != key[g][1]])
for p in glob.glob(f'{T}/transcription/*.txt'):
    n = os.path.basename(p)
    if n == 'wien245-image253.txt':
        continue
    open(f'{T}/decryption/{n}', 'w', encoding='utf-8').write(decrypt(p, key))
