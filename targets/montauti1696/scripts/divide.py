"""divide.py: the division of the run-on figures that the strict count finds, written out number by number, and the reading
printed in the cipher's own spelling.

For each letter: the digit stream of transcriptions/ (strict2.stream) is aligned with the cipher words of scripts/input/reader_words.md
(strict2.align's dynamic programme, here with its whole path kept). Every step of the path is one of:
  m     a number of the system whose key value gives the next letters of the reading
  dbl   a number repeating the letter just given (a doubled letter written twice)
  null  500 or 600, or 11 (h), which the count's spelling rule passes over
  s     a number of the system whose key value is NOT the reading's letter (the reader changed it: a not-given word)
  dd    a figure the division leaves over (not used by any number)
Output: decryption/letter_NN_numbers.tsv (one row per number: number, key value, step, word number, word) and, per word,
the published form: the key's letters where the count reads the word (so the reading is in the cipher's spelling),
the reader's word in [ ] where it does not, [n] for an open code.
usage: python3 scripts/divide.py [outdir]    (about two minutes; reads transcriptions/, key/key_v5.json and scripts/input/reader_words.md)
       python3 scripts/divide.py --check     writes nothing here; compares with decryption/, reading/ and COUNTS.json"""
import re, os, sys, csv, unicodedata, collections
sys.path.insert(0, os.path.dirname(__file__))
import strict as S, strict2 as T

LETTERS = S.LETTERS
LETTER_RE = re.compile(r"[^\W\d_]", re.U)


def path_align(clean, st, sharable=frozenset(), owner=None):
    n, m = len(clean), len(st); INF = 10 ** 9
    NUMS = [T.numbers_from(st, j) for j in range(m)]
    cost = {(0, 0): 0}; back = {}
    def relax(i, j, c, bk):
        if j > m or i > n: return
        if c < cost.get((i, j), INF): cost[(i, j)] = c; back[(i, j)] = bk
    for j in range(m + 1):
        for i in range(0, n + 1):
            c = cost.get((i, j), INF)
            if c >= INF: continue
            if i < n: relax(i + 1, j, c + 1 + 1e-6 * (n - i) / n, ('dc', i, j, None))   # ties: a letter left out late rather than early
            if i in sharable: relax(i + 1, j, c, ('shared', i, j, None))   # a double letter at a word join written once
            if i < n and j < m and clean[i].isdigit() and st[j][0] == 'd' and st[j][1] == clean[i] and not st[j][2]:
                relax(i + 1, j + 1, c, ('lit', i, j, clean[i]))             # a figure of a date written in figures
            if j < m:
                it = st[j]
                if it[0] == '|' or it[2]:
                    relax(i, j + 1, c, ('free', i, j, None))
                    if it[0] == '|': continue
                relax(i, j + 1, c + 1, ('dd', i, j, it[1]))
                for num, nj, pos in NUMS[j]:
                    for a_ in T.VALS[num]:
                        L = len(a_)
                        if a_ == '': relax(i, nj, c, ('null', i, j, num)); continue
                        if clean[i:i + L] == a_:
                            if owner and L > 1 and num not in SPACED and owner[i] != owner[i + L - 1]: continue   # a one-word code stays in one word
                            relax(i + L, nj, c, ('m', i, j, num))
                        elif L == 1 and i > 0 and clean[i - 1] == a_: relax(i, nj, c, ('dbl', i, j, num))
                    if i < n: relax(i + 1, nj, c + 1.001, ('s', i, j, num))   # at equal cost, a letter not given beats a changed number
        if j > 2:
            for i in range(0, n + 1): cost.pop((i, j - 2), None)
    if (n, m) not in back: raise SystemExit('no path')
    ops = []; js = []; i, j = n, m
    while (i, j) != (0, 0):
        op, pi, pj, info = back[(i, j)]
        ops.append((op, pi, i, info)); js.append(pj); i, j = pi, pj
    global LAST_J; LAST_J = js[::-1]
    return ops[::-1]


SPACED = {n for n in S.K if ' ' in str(S.K[n]) or any(' ' in str(f) for f in S.OTHERS.get(n, []))}   # codes of several words


def forms(n):
    v = S.K[n]; return [v] + S.OTHERS.get(n, []) + S.INFL.get(n, '').split()


def rawval(n, word):
    """the key's value for number n; a word code takes the form of those the key lists that the word uses"""
    if n in S.OPEN: return None
    if n in (500, 600): return ''
    v = S.K[n]
    if len(S.collapse(S.norm(v))) <= 1 and n not in S.INFL: return v.split('/')[0]
    w = S.collapse(S.norm(word))
    for f in sorted(forms(n), key=len, reverse=True):
        if S.collapse(S.norm(f)) and S.collapse(S.norm(f)) in w: return f
    return v.split('/')[0]


def fold(s):
    s = unicodedata.normalize('NFD', s.lower())
    return ''.join({'v': 'u', 'j': 'i'}.get(c, c) for c in s if c.isascii() and c.isalpha())


def mark_letters(word, mech):
    """the reader's word with every letter the key's letters (mech) do not give in [ ]; where the key gives a letter the word
    lacks, the next letter is bracketed too, so that every difference sits next to a mark"""
    import difflib
    pos = [i for i, c in enumerate(word) if fold(c)]
    fw = ''.join(fold(word[i]) for i in pos); fm = fold(mech)
    if not fw: return '[' + word + ']'
    sm = difflib.SequenceMatcher(None, fw, fm, autojunk=False)
    mark = [True] * len(fw)
    for a, b, n in sm.get_matching_blocks():
        for q in range(a, a + n): mark[q] = False
    for tag, a1, a2, b1, b2 in sm.get_opcodes():
        if tag == 'delete' or tag == 'equal': continue
        if tag == 'insert':                     # the key gives letters the word lacks: mark a neighbour
            mark[min(a1, len(fw) - 1)] = True
            if a1 > 0: mark[a1 - 1] = True
    if all(mark): return '[' + word + ']'
    out = ''; inb = False; mi = {p: q for q, p in enumerate(pos)}
    for i, c in enumerate(word):
        m = mark[mi[i]] if i in mi else inb
        if m and not inb: out += '['; inb = True
        if not m and inb: out += ']'; inb = False
        out += c
    return out + (']' if inb else '')


def core(tok):
    """split a token into (lead, core, tail): core runs from the first letter, [ or { to the last letter, ] or }"""
    m = re.match(r'^(.*?)([\[\{⸢]?[^\W\d_\[\]{}⸢⸣].*[^\W\d_\]}⸣]|[\[\{⸢]?[^\W\d_][\]}⸣]?|\{\d+\}|\[\d+\])(.*?)$', tok, re.S | re.U)
    return (m[1], m[2], m[3]) if m else ('', tok, '')


def letter(no, files):
    st, toks = T.stream(files); ws = S.words_of(LETTERS, no)
    clean = ''; owner = []; sharable = set()
    for k, w in enumerate(ws):
        s = '#' if re.fullmatch(r'\{\d+\}', w) else (re.sub(r'\D', '', w) if re.fullmatch(r'\W*\d+\W*', w) else
                                                       S.norm(w.replace('[', '').replace(']', '')))   # a date in figures: literal
        first = True
        for ch in s:                              # double letters written once inside a word; at a word join see 'shared'
            if not first and ch == clean[-1] and ch != '#': continue
            if first and clean and ch == clean[-1] and ch != '#': sharable.add(len(clean))
            clean += ch; owner.append(k); first = False
    ops = path_align(clean, st, sharable, owner)
    # a 'dbl' step counts only right after a letter the key gives ('m' or 'dbl'); elsewhere it is a figure left over
    last = None
    for x, (op, i0, i1, info) in enumerate(ops):
        if op == 'dbl' and last not in ('m', 'dbl'):
            ops[x] = ('dd', i0, i1, str(info)) if info < 10 else ('dd', i0, i1, str(info))
        if ops[x][0] not in ('null', 'free'): last = ops[x][0]
    for x, (op, i0, i1, info) in enumerate(ops):     # an h (11) not followed by a letter the key gives is left over too
        if op == 'null' and info == 11:
            y = x + 1
            while y < len(ops) and ops[y][0] == 'free': y += 1
            if y >= len(ops) or ops[y][0] != 'm': ops[x] = ('dd', i0, i1, '11')
    units = []                                   # (number or stray digit, value, step, word index)
    perword = collections.defaultdict(list)
    last_w = 0
    for op, i0, i1, info in ops:
        if op in ('dc', 'free', 'shared'): continue
        if op == 'dbl': wi = owner[i0 - 1]
        elif op == 'dd' or op == 'null': wi = owner[min(i0, len(owner) - 1)] if owner else 0
        else: wi = owner[i0]
        if op == 'lit':
            units.append((info, info, op, wi)); perword[wi].append((int(info), info, op)); continue
        if op == 'dd':
            units.append((info + '?', None, op, wi)); perword[wi].append((int(info), None, op)); continue
        num = info
        if op == 'm' and num not in S.OPEN and num not in (500, 600):
            piece = clean[i0:i1]; wc = re.sub(r'[^\w ]', '', ws[wi].replace('⸢', '').replace('⸣', ''))
            val = next((f for f in sorted(forms(num), key=len, reverse=True) if S.collapse(S.norm(f)) == piece),
                       wc if S.collapse(S.norm(wc)) == piece else rawval(num, ws[wi]))
            if len(S.collapse(S.norm(S.K[num]))) <= 1 and num not in S.INFL: val = S.K[num].split('/')[0]
        else: val = rawval(num, ws[wi])
        units.append((str(num), val, op, wi)); perword[wi].append((num, val, op))
    # the count on this one division: a word is read when every letter of it comes from an 'm' step (or a 'dbl' step), no
    # step inside it is 's' or 'dd', and it is not an open code or a word marked doubtful (†)
    cov = [False] * len(clean); bad = collections.Counter(); multi = set(); inner = set(); shared_words = set()
    prev_i = None
    for op, i0, i1, info in ops:
        if op == 'shared': cov[i0] = cov[i0 - 1]; shared_words.add(owner[i0])
        if op == 'lit': cov[i0] = True
        if op == 'm':
            for q in range(i0, i1): cov[q] = True
            ow = {owner[q] for q in range(i0, i1)}
            if len(ow) > 1: multi |= ow
        elif op in ('s',):
            bad[owner[i0]] += 1
    global LAST_OPS, LAST_OWNER; LAST_OPS = ops; LAST_OWNER = owner
    s_words = {owner[i0] for op, i0, i1, info in ops if op == 's'}
    for x, (op, i0, i1, info) in enumerate(ops):
        if op != 'dd': continue
        if owner and owner[min(i0, len(owner) - 1)] in s_words: inner.add(x); continue
        if 0 < i0 < len(clean) and owner[i0 - 1] == owner[i0]: bad[owner[i0]] += 1; inner.add(x); continue
        y = x + 1                                  # a doubled letter after the stray figure: it sits inside the word before
        while y < len(ops) and ops[y][1] == i0 and ops[y][0] in ('dd', 'null', 'free', 'dbl'):
            if ops[y][0] == 'dbl': bad[owner[i0 - 1]] += 1; inner.add(x); break
            y += 1
    pstat = {}
    for k, w in enumerate(ws):
        idx = [q for q, o in enumerate(owner) if o == k]
        if re.fullmatch(r'\{\d+\}', w): pstat[k] = 'code'
        elif '†' in w: pstat[k] = 'dagger'
        elif '[' in w: pstat[k] = 'supplied'
        elif idx and all(cov[q] for q in idx) and not bad[k]: pstat[k] = 'read'
        else: pstat[k] = 'not_given'
    status = pstat
    pub = []
    for k, w in enumerate(ws):
        st_ = status.get(k, 'not_given')
        lead, c, tail = core(w)
        cc = c.replace('⸢', '').replace('⸣', '')
        dag = '†' if '†' in w else ''
        tail = tail.replace('†', '')
        if re.fullmatch(r'\{\d+\}', cc): out = '[' + cc[1:-1] + ']'
        elif bad[k] and st_ == 'dagger':
            out = '[' + cc.replace('[', '').replace(']', '') + ']'
        elif st_ in ('read', 'dagger') and k in multi: out = cc      # one number gives several words (Sua Maestà)
        elif st_ == 'dagger':                                         # doubtful: the key's letters, whatever they are
            mech = ''.join(v for n, v, op in perword[k] if v)
            out = ((mech[0].upper() + mech[1:]) if cc[:1].isupper() else mech) if mech else cc
        elif st_ in ('read', 'dagger'):
            mech = ''.join(v for n, v, op in perword[k] if v and op in ('m', 'dbl', 'null'))
            if any(op == 's' for n, v, op in perword[k]) or not mech:
                out = cc                     # read by the other counter's division: keep the reader's word
            elif fold(cc) == fold(mech): out = cc
            else: out = (mech[0].upper() + mech[1:]) if cc[:1].isupper() else mech
        elif st_ in ('supplied', 'not_given') and any(op == 's' and v and len(fold(v)) > 1 for n, v, op in perword[k]):
            # a figure that is a word code in the key (2 questo, 3 quello) stands inside a word where the reading needs a
            # letter: print the key's output, with that code's value set off by middle dots (ga·questo·one†), marked doubtful
            out = ''.join(('·' + v.replace(' ', '') + '·') if (op == 's' and v and len(fold(v)) > 1) else (v or '').replace(' ', '')
                          for n, v, op in perword[k] if v).replace('··', '·').strip('·') + '†'
        elif st_ == 'supplied':                     # letters outside [ ] must be the key's; else the whole word in [ ]
            mech = ''.join(v for n, v, op in perword[k] if v and op in ('m', 'dbl', 'null', 's'))
            outside = re.sub(r'\[.*?\]', '', cc)
            letters = [c for c in cc if c.isalpha()]
            if k in shared_words and k and fold(outside) == fold(letters[0] + mech) and not core(pub[k - 1])[1].startswith('['):
                pl, pc, pt = core(pub[k - 1])          # first letter written once at the join: elide the word before
                if not pt and pc and fold(pc[-1]) == fold(letters[0]): pub[k - 1] = pl + pc[:-1] + "'\x00"
                out = cc
            else:
                out = cc if fold(outside) == fold(mech) else '[' + cc.replace('[', '').replace(']', '') + ']'
        else: out = '[' + cc.replace('[', '').replace(']', '') + ']'
        if k in shared_words and st_ == 'read' and not out.startswith('['):
            # its first letter is the last letter of the word before, written once at the join: shown as an elision
            # (diligenz'e = diligenze e), the letter printed once; if the word before is not read, the letter is marked here
            got = ''.join(v for n, v, op in perword[k] if v and op in ('m', 'dbl', 'null'))
            letters = [c for c in cc if c.isalpha()]
            prev = pub[k - 1] if k else ''
            pl, pc, pt = core(prev)
            if k and not pc.startswith('[') and not pt and pc and fold(pc[-1]) == fold(letters[0]):
                pub[k - 1] = pl + pc[:-1] + "'\x00"
                out = letters[0] + got if not cc[:1].isupper() else letters[0].upper() + got
            elif k and not pc.startswith('['):         # the word before is a code or ends in punctuation: elide here
                out = "'" + got
            else:
                out = ('[' + letters[0] + ']' + got) if got else '[' + cc + ']'
        lead = lead.replace('⸢', '').replace('⸣', ''); tail = tail.replace('⸢', '').replace('⸣', '')
        if out.endswith(']'): tail = tail.lstrip(']')
        if out.startswith('['): lead = lead.rstrip('[')
        pub.append(lead + out + dag + tail)
    # a figure left over between words: an unread hole [..] after the word it follows
    for op, i0, i1, info in ops:
        if op == 'dd' and (op, i0, i1, info) and ops.index((op, i0, i1, info)) not in inner:
            if i0 == 0:
                if not pub[0].startswith('[..] '): pub[0] = '[..] ' + pub[0]
                continue
            k = owner[i0 - 1]
            if not pub[k].endswith(' [..]'): pub[k] = pub[k] + ' [..]'
    return units, pub, ws, status


def published_text(no, pub):
    """the letter's cipher passages, each rewritten word by word in the spelling the key gives"""
    txt = open(LETTERS).read()
    sec = [s for s in re.split(r'\n## ', txt) if s.startswith(f'{no}. ')][0]
    it = sec.replace('⸢', '').replace('⸣', '')
    k = [0]
    def rep(m):
        sp = re.sub(r'\{(\d+):[^}]*\}', r' {\1} ', m[1].replace('⸢', '').replace('⸣', ''))
        toks = sp.split(); out = []
        for t in toks:
            if re.search(r'[^\W_]|[\[{]', t): out.append(pub[k[0]]); k[0] += 1
            else: out.append(t)
        out = ' '.join(out).replace('\x00 ', '')
        return '‹' + out + '›'
    it = re.sub(r'‹(.*?)›', rep, it, flags=re.S)
    assert k[0] == len(pub), (no, k[0], len(pub))
    return it


def check(out, rows):
    """compare a run with the folder: the divided numbers, the cipher passages of the readings and the counts"""
    import json, filecmp
    counts = json.load(open(os.path.join(S.HERE, 'COUNTS.json'))); bad = []
    spans = lambda f: re.findall(r'‹(.*?)›', re.sub(r'^#.*\n', '', open(f).read(), flags=re.M), re.S)
    for no, W, loose, read, *_ in rows:
        name = f'letter_{no:02d}'
        if not filecmp.cmp(f'{out}/{name}_numbers.tsv', os.path.join(S.HERE, 'decryption', f'{name}_numbers.tsv'), shallow=False): bad.append(f'{name} numbers')
        if [' '.join(x.split()) for x in spans(f'{out}/{name}_it.txt')] != [' '.join(x.split()) for x in spans(os.path.join(S.HERE, 'reading', f'{name}.md'))]: bad.append(f'{name} reading')
        if (counts[name]['cipher_words'], counts[name]['read']) != (W, read): bad.append(f'{name} counts')
    print(f'{len(rows)} letters, {sum(r[3] for r in rows)} of {sum(r[1] for r in rows)} words read;', 'differs: ' + ', '.join(bad) if bad else 'numbers, readings and counts as filed')
    return bool(bad)


if __name__ == '__main__':
    import tempfile
    chk = '--check' in sys.argv
    if len(sys.argv) < 2: sys.exit(__doc__)
    out = tempfile.mkdtemp() if chk else sys.argv[1]
    os.makedirs(out, exist_ok=True)
    txt = open(LETTERS).read(); rows = []
    for no, fol in S.LETTER_FOLIOS.items():
        files = [os.path.join(S.TRANS, f + '.txt') for f in fol]
        if not all(os.path.exists(x) for x in files) or f'\n## {no}. ' not in txt: continue
        units, pub, ws, status = letter(no, files)
        with open(f'{out}/letter_{no:02d}_numbers.tsv', 'w') as fo:
            fo.write('# number (a figure the division leaves over ends in ?)\tkey value\tstep\tword_no\tword\n')
            for u, v, op, wi in units: fo.write(f'{u}\t{"" if v is None else v}\t{op}\t{wi}\t{ws[wi]}\n')
        it = published_text(no, pub)
        open(f'{out}/letter_{no:02d}_it.txt', 'w').write(it.strip() + '\n')
        c = collections.Counter(status.values()); W = len(ws)
        loose = W - c['code'] - c['dagger']
        rows.append((no, W, loose, c['read'], c['code'], c['dagger'], c['supplied'], c['not_given']))
        print(no, W, f'loose {100*loose/W:.1f}', f'division {100*c["read"]/W:.1f}', dict(c), flush=True)
    with open(f'{out}/COUNTS_division.tsv', 'w') as fo:
        fo.write('letter\tcipher_words\tloose_read\tloose_share\tread_on_division\tshare\topen_codes\tdoubtful\tsupplied\tnot_given\n')
        T = [0] * 7
        for r in rows:
            fo.write(f'{r[0]}\t{r[1]}\t{r[2]}\t{100*r[2]/r[1]:.1f}\t{r[3]}\t{100*r[3]/r[1]:.1f}\t' + '\t'.join(map(str, r[4:])) + '\n')
            T = [a + b for a, b in zip(T, r[1:])]
        fo.write(f'all\t{T[0]}\t{T[1]}\t{100*T[1]/T[0]:.1f}\t{T[2]}\t{100*T[2]/T[0]:.1f}\t' + '\t'.join(map(str, T[3:])) + '\n')
    if chk: sys.exit(check(out, rows))
