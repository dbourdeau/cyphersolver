"""Compares the proposed French texts with the numbers on the sheets and with ../count.py. Run from this folder: python check_texts.py

Every minute is taken as one string (clear words and the values of the numbers, in the order of ../../verification and, for 19 January,
../../transcription) and aligned letter by letter with Brice Dudout's text (../../reading) and with the proposed one. Then:
  1  every enciphered word is found in both texts;
  2  a word stands without a mark, or a person as [name], exactly where count.py counts it as read; {word}, a gap or #n everywhere else;
  3  read / all gives read_share, cipher_words and holes of ../texts_proposed.json;
  4  outside the enciphered words the two texts are the same, letter for letter (remarks in [ ] left out);
  5  the English has a mark for every place that is open in the French, and none of the numbers that are read.
Writes words.tsv: every enciphered word with its numbers, values, class, both texts and the reason of a change. Exit code 1 on a fault."""
import re, sys, json, pathlib, unicodedata, collections
H = pathlib.Path(__file__).resolve().parent; T18 = H.parent.parent
sys.dont_write_bytecode = True; sys.path.insert(0, str(H.parent))
import count as C, decode as d
KEY = {int(p[0]): p[1:3] for p in (l.split('\t') for l in (T18 / 'key.tsv').read_text(encoding='utf-8').splitlines()) if p[0].isdigit()}
SEC = {'express, January 1718': ('minutes', 0, 'minute-express'), '29 January 1718': ('minutes', 1, 'minute-29jan'),
       '4 January 1719': ('minute-1719', None, 'minute-4jan1719'), '19 January 1719': ('minute-19jan1719', None, 'minute-19jan1719')}
NAMES = {"l'Empereur": 723, 'Prince Electoral': 735, 'Prince Eugene': 761, 'comte Starhemberg': 764, "l'Imperatrice Amalie": 725,
         'V. A. S. E.': 776, 'comtesse Prunner': 784, 'le Pape': 722}
DOUBT = {('4 January 1719', '!67'): 'both copies have 6?; the second figure is blotted, one copy sees the shape of a 7',
         ('4 January 1719', '!372.550.228'): 'both copies have 55?, the last figure 0 or an open 8; 558 is ron in the table and gives no word',
         ('4 January 1719', '!372.550.23.282'): 'both copies have 2?2; the middle figure is written over and looks like an 8',
         ('4 January 1719', '!142.531.465'): 'both copies have these numbers', ('4 January 1719', '!230.507.603'): 'one copy has 23?, the other 230'}
UNIT = re.compile(r'#\d*\?*|‹[^›]*›|\[(?:' + '|'.join(map(re.escape, NAMES)) + r')\]|\[[^\]]*\]|\([^)]*\)|.', re.S)
def fold(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalpha())
    return s.replace('v', 'u').replace('j', 'i').replace('y', 'i')
def value(n):
    if n >= 722: return chr(0xE000 + n)
    v = KEY[n][0] if n in KEY else (d.T[n + 27] or [''])[0]
    return fold(re.split(r'[ /(\[]', v)[0]) or '·'
def sheet(name):
    """the minute as [(letter, number of the enciphered word or -1)], and its enciphered words"""
    out, gs = [], []
    def add(g):
        if not g.strip('.'): return
        f = C.FIX.get((name, g)); gs.append(g)
        for n in re.findall(r'\d+', f[1] if f and f[0] == 'read' else g): out.extend((c, len(gs) - 1) for c in value(int(n)))
    raw = (T18 / C.FILES[name]).read_text(encoding='utf-8')
    if not name.startswith('19'):
        for part in re.split(r'(\[[?!]?[\d.?]+\])', re.sub(r'(?m)^#.*$|# \d+[LR]', '', raw)):
            m = re.fullmatch(r'\[([?!]?[\d.?]+)\]', part)
            if m: add(m[1])
            else: out.extend((c, -1) for c in fold(part))
        return out, gs
    words, buf, cur = iter(raw.split()), 0, None
    for l in (T18 / 'transcription/minute-19jan1719.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'\d+[LR]\.\d+: (.*)', l)
        for t in re.findall(r'\{[^}]*\}|[\d?]+', re.sub(r'\[barre:[^\]]*\]', ' ', m[1].split(' # ')[0])) if m else ():
            if t[0] == '{': out.extend((c, -1) for c in fold(t)); continue
            cur = cur if buf else next(words); buf += 1
            if buf == len(cur.split('.')): add(cur); buf = 0
    return out, gs
def units(t):
    """a text as [(letter, start, end)]; #n, ‹n› and [name] keep the number they stand for; other [ ] are remarks"""
    out = []
    for m in UNIT.finditer(t):
        s, a, e = m[0], m.start(), m.end()
        if s[0] == '#': out.append((chr(0xE000 + int(re.sub(r'\D', '', s) if '?' not in s else 722)), a, e))
        elif s == '‹77?›': out.append((chr(0xE000 + 776), a, e))
        elif s[0] == '‹': out += [(c, a, e) for n in re.findall(r'\d+', s) for c in value(int(n))]
        elif s[1:-1] in NAMES and s[0] == '[': out.append((chr(0xE000 + NAMES[s[1:-1]]), a, e))
        elif s[0] == '[' and len(s) > 1: continue
        elif s[0] == '(' and len(s) > 1: out += [(c, a + 1 + x, a + 1 + y) for c, x, y in units(s[1:-1])]
        else: out += [(c, a, e) for c in fold(s)]
    return out
def nw(a, b, W=260):
    n, m, INF = len(a), len(b), 10 ** 6; prev = {j: j for j in range(min(m, W) + 1)}; tb = [dict.fromkeys(prev, 'L')]
    for i in range(1, n + 1):
        c0 = i * m // n; cur, t = {}, {}
        for j in range(max(0, c0 - W), min(m, c0 + W) + 1):
            best, k = prev.get(j, INF) + 1, 'U'
            if j:
                x = prev.get(j - 1, INF) + (0 if a[i - 1] == b[j - 1] else 1.6); y = cur.get(j - 1, INF) + 1
                if x <= best: best, k = x, 'D'
                if y < best: best, k = y, 'L'
            cur[j] = best; t[j] = k
        prev = cur; tb.append(t)
    i, j, out = n, m, [None] * n
    while i or j:
        k = tb[i].get(j, 'L') if i else 'L'
        if k == 'D': i -= 1; j -= 1; out[i] = j
        elif k == 'U': i -= 1
        else: j -= 1
    return out
def section(path, k):
    t = path.read_text(encoding='utf-8'); hs = [m.start() for m in re.finditer(r'(?m)^## Minute', t)] + [len(t)] if k is not None else [0, len(t)]
    i = t.index('### image', hs[k or 0]); t = re.sub(r'\[(end of a struck passage:[^\]]*)\]', r'(\1)', t[i:hs[(k or 0) + 1]] + ' ' * 0)
    imgs = [(m.start(), m[1]) for m in re.finditer(r'#(?:## image)? (\d+[LR])$', t, re.M)]
    t = re.sub(r'(?m)#(?:## image)? \d+[LR]$|^\*Count:.*$', lambda m: ' ' * len(m[0]), t)
    return t, imgs
def place(name, path, k):
    """{enciphered word: (text of the word with its mark, image)} and the clear letters of the text"""
    t, imgs = section(path, k); a, gs = sheet(name); b = units(t); al = nw([x[0] for x in a], [x[0] for x in b]); span, used = {}, set()
    for (c, g), j in zip(a, al):
        if g >= 0 and j is not None: s = span.setdefault(g, [b[j][1], b[j][2]]); s[0] = min(s[0], b[j][1]); s[1] = max(s[1], b[j][2])
    out = {}
    for s, e in span.values(): used |= set(range(s, e))
    for g, (s, e) in span.items():
        op = t.rfind('{', 0, e); marked = op >= 0 and '}' not in t[op:max(s, op + 1)]
        if marked: s, e = min(s, op), t.find('}', s) + 1
        while not marked and t[s] not in '#‹[' and e < len(t) and t[e].isalpha() and e not in used: e += 1
        note = re.match(r' \[(?:last number )?written[^\]]*\]', t[e:])
        out[g] = (t[s:e] + (note[0] if note else ''), [n for p, n in imgs if p <= s][-1])
    return out, ''.join(c for c, s, e in b if s not in used), gs
def opened(w): return w[0] in '‹#' or '{' in w
def why(name, g, k, old, new):
    if old == new: return ''
    if new == '‹371.692›': return 'gap put back: the numbers give m + vn, no word; count.py holds it open'
    if new[0] == '[' : return 'person named by a ' + ('gloss of 1718' if k == 'name, gloss' else 'clear document') + ' (../names.tsv)'
    a = 'word filled in: ' if old[0] in '‹#' else 'mark { } taken off: '
    if '?206' in g: return a + '206 is e in the glosses and in the table; it closes the clear word inquiet'
    if k == 'table': return a + ('glossed in the key of 1721 (670 + 27)' if g == '670' else 'given by the table of 1707')
    return a + 'all its numbers are glossed (../../key.tsv, A or B); ' + DOUBT.get((name, g), 'one copy of the numbers was doubtful or had another')
if __name__ == '__main__':
    bad = []; prop = {e['doc']: e for e in json.loads((H.parent / 'texts_proposed.json').read_text(encoding='utf-8'))['torring1718']}
    rows = ['minute\timage\tnumbers\tvalues: glossed key 1718 / table in The Hague (number + 27) / glossed key 1721 (number + 27)\tclass\tBrice Dudout\tproposed\treason']
    for name, (f, k, doc) in SEC.items():
        old, c0, gs = place(name, T18 / f'reading/{f}_fr.md', k); new, c1, _ = place(name, H / f'{f}_fr.md', k); c = collections.Counter()
        for i, g in enumerate(gs):
            cl, v, _n = C.classify(name, g)
            if i not in new: bad.append(f'{name}: {g} not found'); continue
            o, im = old.get(i, ('(remark)', '')); w = new[i][0]; read = cl in ('gloss', 'table', 'name, gloss', 'name, document')
            if opened(w) == read: bad.append(f'{name}: {g} {cl} but the text has {w}')
            y = why(name, g, cl, o, w); c['read' if read else 'open'] += 1
            c['same' if not y else 'named' if y.startswith('person') else 'filled' if y.startswith('word') else 'unmarked' if y.startswith('mark') else 'gap back'] += 1
            rows.append('\t'.join((name, new[i][1], g, v, cl, o, w, y)))
        n = len(gs); e = prop[doc]; share = round(c['read'] / n, 3)
        if (share, n, c['open']) != (e['read_share'], e['cipher_words'], e['holes']): bad.append(f'{name}: {share} {n} {c["open"]} against {e}')
        if c0 != c1: bad.append(f'{name}: the clear words differ')
        en = (H / f'{f}_en.md').read_text(encoding='utf-8'); hs = [m.start() for m in re.finditer(r'(?m)^## Minute', en)] + [len(en)] if k is not None else [en.index('\n\n', en.index('Made from')), len(en)]
        en = en[hs[k or 0]:hs[(k or 0) + 1]]
        want = collections.Counter(re.findall(r'\d{3}', ' '.join(w for w, _ in new.values() if w[0] == '#' or w[1:2] == '#' or re.fullmatch(r'‹7\d\d›', w)))); have = collections.Counter(re.findall(r'[#‹](\d{3})\b(?!\.)', en))
        have = collections.Counter({x: y for x, y in have.items() if int(x) >= 722})
        if set(want) - {'561'} != set(have) - {'561'}: bad.append(f'{name}: persons in the English {dict(have)}, in the French {dict(want)}')
        ow = sum((w[0] == '‹' or '{' in w) and '#' not in w and not re.fullmatch(r'‹7\d\d›', w) for w, _ in new.values()); oe = len(re.findall(r'\{(?!#)[^}]*\}|‹(?!7\d\d›)[^›]*›', en))
        if ow != oe: bad.append(f'{name}: {ow} open words in the French, {oe} marks in the English')
        print(f"{name}: read {c['read']} of {n} = {share}, open {c['open']}; filled in {c['filled']}, mark taken off {c['unmarked']}, persons named {c['named']}, gap put back {c['gap back']}, unchanged {c['same']}")
    (H / 'words.tsv').write_text('\n'.join(rows) + '\n', encoding='utf-8')
    print('\n'.join(bad) or 'texts, numbers, count.py and texts_proposed.json agree'); sys.exit(bool(bad))
