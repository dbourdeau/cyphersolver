"""The key sheet (key.tsv) applied to the groups as on the forms (transcription.txt).

python3 replay.py                          checks that the result is groups.tsv and decryption.txt, group by group
python docs/_replay.py lizaso1937b         the repository's key replay, which uses mechanical() and reading() below

Rules of the key sheet (AHE legajo 271-03, images 00266-00268):
  0xxxx   letters. The figures after each 0 are joined across groups and cut in threes: block, row, column of the letter
          table. The row gives the first letter, the column the second; 0 = no letter. A word that ends inside a group is
          filled up with 0; the next word starts on the next group (ours, seen in T219, T225 and T229).
  PPPNN   PPP a place or person page (or that number + 300 or + 600), NN 45-99: the name.
          PPP one of nine grammar pages, NN 02-96: person and tense, participle, gerund, plural, stop, EUZKADI.
          Any other: page and entry of the dictionary. Its ink page numbers were not photographed: not read.
"""
import csv, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'decryption.txt'}
# T227, group 27: 02557 on the sheet has one figure too many. Our repair drops its first 2; it is never counted.
REPAIR = {('T227', 27): '0557'}


def path(name):
    return os.path.join(HERE, name)


FIRST, SECOND, NAMES, PAGES, GRAMMAR = {}, {}, {}, set(), {}
for r in csv.DictReader(open(path('key.tsv'), encoding='utf-8'), delimiter='\t'):
    if r['kind'] in ('first letter', 'second letter'):
        blocks, n = r['code'].split(':')
        for b in blocks:
            (FIRST if r['kind'] == 'first letter' else SECOND)[b + n] = r['value']
    elif r['kind'] in ('place', 'person or office'):
        for add in (0, 300, 600):
            NAMES[str(int(r['code']) + add)] = r['value']
    elif r['kind'] == 'grammar page':
        PAGES.add(r['code'])
    else:
        GRAMMAR[r['code']] = r['value']


def telegrams():
    """-> [(telegram, heading, [(seq, group, 'struck' | 'clear' | None)])]"""
    out = []
    for line in open(path('transcription.txt'), encoding='utf-8'):
        if line.startswith('## '):
            out.append((line.split()[1], line.strip(), []))
        elif out and line.strip() and not line.startswith('#'):
            for g in line.split():
                kind = 'struck' if g.startswith('~') else 'clear' if set(g) == {'+'} else None
                out[-1][2].append((len(out[-1][2]) + 1, g.strip('~'), kind))
    return out


def spell(run):
    """run = [(seq, letter group)] -> [(letters, seqs that carry them)], with ('·', ()) between words."""
    out, buf = [], []

    def word_end():
        if any(f != '0' for f, _ in buf):
            raise ValueError(f'figures left over after a word end: {buf} in {run}')
        buf.clear()
        out.append(('·', ()))
    for seq, g in run:
        if buf and buf[0][0] == '0':
            word_end()
        buf += [(f, seq) for f in g[1:]]
        while len(buf) >= 3:
            (b, s1), (r, _), (c, s3) = buf[:3]
            del buf[:3]
            if b == '0':
                if (r, c) != ('0', '0'):
                    raise ValueError(f'figures after a filler 0 in {run}')
                continue
            out.append((FIRST.get(b + r, '') + SECOND.get(b + c, ''), (s1, s3)))
            if '0' in (r, c):
                word_end()
    if any(f != '0' for f, _ in buf):                    # figures left at the end of a run: the last letter(s), incomplete
        f = ''.join(f for f, _ in buf).ljust(3, '0')
        out.append((FIRST.get(f[0] + f[1], '') + SECOND.get(f[0] + f[2], ''), (buf[0][1], buf[-1][1])))
    while out and out[-1][0] == '·':
        out.pop()
    return out


def decode(tel, groups):
    """-> [(seq, group, class, value)] in the terms of groups.tsv."""
    out, i = [], 0
    while i < len(groups):
        seq, g, kind = groups[i]
        if kind:
            out.append((seq, g, kind, g if kind == 'clear' else ''))
        elif re.fullmatch(r'0\d{4}', g):
            j = i
            while j < len(groups) and not groups[j][2] and re.fullmatch(r'0\d{4}', groups[j][1]):
                j += 1
            word = ''.join('[' + t + ']' if any((tel, s) in REPAIR for s in seqs) else t       # [RC]: rests on our repair
                           for t, seqs in spell([(s, REPAIR.get((tel, s), x)) for s, x, _ in groups[i:j]]))
            for k, (s, x, _) in enumerate(groups[i:j]):
                if (tel, s) in REPAIR:
                    out.append((s, x, 'ours', '(letters; first 2 dropped by us)'))
                else:
                    out.append((s, x, 'key', '«' + word + '»' if not k else '(letters)'))
            i = j
            continue
        elif re.fullmatch(r'\d{5}', g):
            p, n = g[:3], g[3:]
            if p in PAGES and n in GRAMMAR:
                out.append((seq, g, 'key', GRAMMAR[n]))
            elif p in NAMES and int(n) >= 45:
                out.append((seq, g, 'key', NAMES[p]))
            else:
                out.append((seq, g, 'open', f'p{p}:{int(n)}'))
        else:
            out.append((seq, g, 'open', ''))              # a figure lost
        i += 1
    return out


def line(rows):
    return ' '.join('{' + g + '}' if c == 'open' else v + ('^OURS' if c == 'ours' else '') for _, g, c, v in rows if c != 'struck')


def mechanical():
    """For docs/_replay.py. A spelled run is one unit; letters that touch the repaired group are given as no value."""
    res = []
    for tel, _, groups in telegrams():
        words, i = [], 0
        rows = decode(tel, groups)
        while i < len(rows):
            seq, g, c, v = rows[i]
            if c in ('struck', 'clear'):
                i += 1
                continue
            if c == 'open' or not v.startswith('«'):
                words.append([(g, v if c == 'key' else None)])
                i += 1
                continue
            j = i + 1
            while j < len(rows) and rows[j][3].startswith('(letters'):
                j += 1
            word = []
            for t, seqs in spell([(s, REPAIR.get((tel, s), x)) for s, x, _, _ in rows[i:j]]):
                ours = any((tel, s) in REPAIR for s in seqs)
                if word and (word[-1][1] is None) == ours:
                    if not ours:
                        word[-1] = (word[-1][0], word[-1][1] + t)
                else:
                    word.append((g + ('...' if j > i + 1 else ''), None if ours else t))
            words.append(word)
            i = j
        res.append((tel, words))
    return res


def reading():
    """decryption.txt with each unread group as a hole."""
    res = {}
    for part in open(path('decryption.txt'), encoding='utf-8').read().split('\n## ')[1:]:
        head, text = part.split('\n', 1)
        text = re.sub(r'\(letters[^)]*\)(\^OURS)?|\++', ' ', text)
        res[head.split()[0]] = re.sub(r'\{[^}]*\}', '[..]', text)
    return res


if __name__ == '__main__':
    assert ''.join(t for t, _ in spell([(1, '06765'), (2, '05366')])) == 'MARIA'   # the key sheet's own example
    want = {}
    for r in csv.DictReader(open(path('groups.tsv'), encoding='utf-8'), delimiter='\t'):
        want.setdefault(r['tel'], []).append((int(r['seq']), r['group'], r['class'], r['value']))
    text = open(path('decryption.txt'), encoding='utf-8').read()
    n = bad = 0
    T = telegrams()
    for tel, head, groups in T:
        rows = decode(tel, groups)
        n += sum(c not in ('struck', 'clear') for _, _, c, _ in rows)
        diff = [(a, b) for a, b in zip(rows, want.pop(tel, [])) if a != b]
        if diff or f'{head}\n{line(rows)}\n' not in text:
            bad += 1
            print(tel, 'differs', diff[:3])
    print(f'{len(T)} telegrams, {n} code groups decoded from transcription.txt with key.tsv; '
          + ('groups.tsv and decryption.txt agree in every group' if not bad and not want else f'{bad} telegrams differ, {len(want)} missing'))
    raise SystemExit(bool(bad or want))
