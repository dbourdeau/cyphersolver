"""Round 37 (10 Dec 2026): collation of the two witnesses of Jessen's despatches of 13 and 16 August 1704.

  originals (262319): Brice Dudout's two blind passes A and B and their consensus (PR #1649,
                      ../contributor_dudout_4236_4237/transcription_pass_A.txt, _B.txt, prereg/transcription_consensus.txt)
  duplicates (261461): Viktor Kvant's transcription of the cipher and the gloss of the time, passage by passage
                      (../contributor/r31_2026-12-09/dup_4236_*.tsv, dup_4237_*.tsv)

Both are decoded with ../key_jessen1704.tsv, unedited. Writes, for 4236 and 4237:
  collation_<n>.tsv  one row per aligned position: duplicate image/passage/group, original frame/consensus/A/B,
                     key values, status
  reading_<n>.txt    the gloss of the time, passage by passage, with every word the key does not give from the
                     duplicate's groups marked [word] (a word counts as given when all its letters fall in the
                     letter alignment of the decode with the gloss; normalisation w=v, j=y=i, umlauts and ß folded);
                     <word> = in the gloss only, nothing in the decode at that place (not counted as a cipher word); an unvalued code
                     counts as letters that match nothing, so the word over it is a hole; the key's figures (40,
                     50, 1000 ...) are compared as German number words
and prints the counts. Run from this folder: python collate.py
Statuses: same; settled-A / settled-B (consensus ? where pass A or B has the duplicate's group); open-dispute
(consensus ? and neither pass has it); differ (both witnesses have a group, not the same); dup-only; orig-only.
gloss_fit (differ and open-dispute rows): whose key value is found in the letters of the passage's gloss of the time
(duplicate, original, both, neither); a hint for the image check, not a ruling.
The images were not compared (api.rigsarkivet.dk does not answer through this session's proxy)."""
import csv, re, difflib, collections, pathlib

H = pathlib.Path(__file__).resolve().parent
T = H.parent
O = T / 'contributor_dudout_4236_4237'
FR = {'4236': ['49100094', '49100095', '49100096', '49100097'], '4237': ['49100113', '49100114', '49100115']}
DUP = {'4236': 'dup_4236_48926766_48926770L.tsv', '4237': 'dup_4237_48926770R_48926772.tsv'}

K = {}
for l in open(T / 'key_jessen1704.tsv', encoding='utf8'):
    p = l.rstrip('\n').split('\t')
    if len(p) > 1 and not p[0].startswith('#') and p[0] != 'code':
        K[p[0]] = p[1]


def load(fn):
    d = collections.OrderedDict()
    for l in open(fn, encoding='utf8'):
        if l.startswith('#') or '|' not in l:
            continue
        p = l.rstrip('\n').split('|', 3)
        if len(p) < 4:
            continue
        img, pg, ln, c = p
        c = re.sub(r'⟨[^⟩]*⟩', ' ', c); c = re.sub(r'\{[^}]*\}', ' ', c)
        c = re.sub(r'\[(?!bar)[^\]]*\]', ' ', c)
        d.setdefault((img, pg), []).extend(re.findall(r'\d+(?:\[bar\])?|\[bar[^\]]*\]|[X∝αλ+]', c))
    return d


def norm_tok(t):
    t = t.strip('.')
    return {'X': 'x', 'λ': 'alpha', 'α': 'alpha'}.get(t, t)


def val(t):
    return K.get(t, '[' + t + ']')


def orig_seq(letter):
    A = load(O / 'transcription_pass_A.txt'); B = load(O / 'transcription_pass_B.txt')
    seq = []
    keys = [k for k in A if k[0] in FR[letter]]
    keys.sort(key=lambda k: (FR[letter].index(k[0]), k[1] != 'G'))
    for k in keys:
        a = [norm_tok(t) for t in A[k]]; b = [norm_tok(t) for t in B.get(k, [])]
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
            if op == 'equal':
                seq += [dict(frame=k[0] + k[1], cons=t, A=t, B=t) for t in a[i1:i2]]
            else:
                n = max(i2 - i1, j2 - j1)
                aa = a[i1:i2] + [''] * (n - (i2 - i1)); bb = b[j1:j2] + [''] * (n - (j2 - j1))
                seq += [dict(frame=k[0] + k[1], cons='?', A=x, B=y) for x, y in zip(aa, bb)]
    return seq


NUM = {'6': 'sechs', '7': 'sieben', '15': 'funfzehn', '40': 'viertzig', '50': 'funfftzig', '100': 'hundert',
       '1000': 'tausendt'}


def nrm(s):
    s = ' '.join(NUM.get(w, w) for w in s.split())
    s = re.sub(r'\[[^\]]+\]', '#####', s)
    s = s.lower().replace('ß', 'ss').replace('w', 'v').replace('ä', 'a').replace('ö', 'o').replace('ü', 'u')
    return re.sub('[^a-z#]', '', s.replace('j', 'i').replace('y', 'i'))


def mark(gloss, dec):
    """mark the gloss words: plain = every letter matched by the decode; [word] = not given by the key (a letter
    unmatched where the decode has something else, or only part of the word matched); <word> = the gloss has the
    word and the decode has nothing at that place (an insertion in the letter alignment: a word the glossator
    supplied, such as an article, not a cipher word; not counted)"""
    words = re.findall(r"\[\?\]|[^\s]+", gloss)
    g = ''; spans = []
    for w in words:
        s = len(g); g += nrm(w); spans.append((s, len(g)))
    d = nrm(dec)
    kind = ['?'] * len(g)
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, d, g, autojunk=False).get_opcodes():
        for j in range(j1, j2):
            kind[j] = {'equal': 'ok', 'insert': 'ins'}.get(op, 'bad')
    flags = []
    for w, (s, e) in zip(words, spans):
        k = set(kind[s:e])
        flags.append('hole' if w == '[?]' else 'none' if s == e else 'ok' if k == {'ok'} else 'ins' if k == {'ins'}
                     else 'hole')
    return words, flags


def render(words, flags):
    out, read, tot = [], 0, 0
    for w, f in zip(words, flags):
        if f == 'none':
            out.append(w)
        elif f == 'ins':
            out.append('<' + w + '>')
        elif f == 'ok':
            out.append(w); read += 1; tot += 1
        else:
            out.append(w if w == '[?]' else '[' + w + ']'); tot += 1
    return ' '.join(out), read, tot


def run(letter):
    rows = list(csv.DictReader(open(T / 'contributor' / 'r31_2026-12-09' / DUP[letter], encoding='utf8'), delimiter='\t'))
    dup = []
    for r in rows:
        for t in r['cipher_tokens'].split():
            dup.append(dict(img=r['image'], psg=r['passage'].strip(':'), tok=norm_tok(t)))
    org = orig_seq(letter)
    a = [x['cons'] if x['cons'] != '?' else '?%d' % i for i, x in enumerate(org)]
    b = [x['tok'] for x in dup]
    st = collections.Counter()
    alt = {}
    out = [['dup_image', 'dup_passage', 'dup_group', 'dup_value', 'orig_frame', 'orig_consensus', 'orig_A', 'orig_B',
            'orig_value', 'status', 'gloss_fit']]
    gl = {(r['image'], r['passage'].strip(':')): nrm(r['contemporary_gloss']) for r in rows}

    def fit(v, g):
        v = nrm(v)
        return bool(v) and '#' not in v and v in g
    ordered = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal' or (op == 'replace' and i2 - i1 == j2 - j1):
            ordered += list(zip(range(i1, i2), range(j1, j2)))
        else:
            ordered += [(i, None) for i in range(i1, i2)] + [(None, j) for j in range(j1, j2)]
    for i, j in ordered:
        o = org[i] if i is not None else None
        d = dup[j] if j is not None else None
        if o and d:
            if o['cons'] == d['tok']:
                s = 'same'
            elif o['cons'] == '?':
                s = 'settled-A' if o['A'] == d['tok'] else 'settled-B' if o['B'] == d['tok'] else 'open-dispute'
            else:
                s = 'differ'
        else:
            s = 'dup-only' if d else ('orig-only' if o['cons'] != '?' else 'orig-only-dispute')
        st[s] += 1
        gf = ''
        if s in ('differ', 'open-dispute'):
            g = gl.get((d['img'], d['psg']), '')
            alts = [o['cons']] if s == 'differ' else [x for x in (o['A'], o['B']) if x]
            fd = fit(val(d['tok']), g); fo = [x for x in alts if fit(val(x), g)]
            gf = ('duplicate' if fd else '') + ('+' if fd and fo else '') + ('original ' + '/'.join(fo) if fo else '')
            gf = gf or 'neither'
            if s == 'differ':
                alt[j] = o['cons']
            elif fo:
                alt[j] = fo[0]
            st['fit ' + gf.split(' ')[0]] += 1
        out.append([d['img'] if d else '', d['psg'] if d else '', d['tok'] if d else '', val(d['tok']) if d else '',
                    o['frame'] if o else '', o['cons'] if o else '', o['A'] if o else '', o['B'] if o else '',
                    val(o['cons']) if o and o['cons'] != '?' else '', s, gf])
    with open(H / f'collation_{letter}.tsv', 'w', encoding='utf8', newline='') as f:
        csv.writer(f, delimiter='\t', lineterminator='\n').writerows(out)
    # reading
    R, W = 0, 0
    lines = [f'# {letter}: the gloss of the time over the cipher of the duplicate (261461), passage by passage, from Viktor Kvant\'s',
             '# transcription; a word in [brackets] is not given by ../key_jessen1704.tsv applied to the duplicate\'s groups,',
             '# a word in <angle brackets> is in the gloss with nothing in the decode at that place (not counted);',
             '# (decode shown after "key:"); [?] = a word the gloss transcription leaves unread. Clear text between the',
             '# passages is not transcribed in the files and is shown only as the context columns give it, in «».',
             '# Generated by collate.py; not compared with the images.']
    R2 = 0
    j0 = 0
    for r in rows:
        toks = [norm_tok(t) for t in r['cipher_tokens'].split()]
        dec = ' '.join(v for v in (val(t) for t in toks) if v)
        toks2 = [alt.get(j0 + i, t) for i, t in enumerate(toks)]
        j0 += len(toks)
        dec2 = ' '.join(v for v in (val(t) for t in toks2) if v)
        words, f1 = mark(r['contemporary_gloss'], dec)
        m, rd, tot = render(words, f1)
        _, f2 = mark(r['contemporary_gloss'], dec2)
        fb = ['ok' if 'ok' in (a, b) else a for a, b in zip(f1, f2)]
        _, rd2, tot2 = render(words, fb)
        R += rd; W += tot; R2 += rd2
        extra = [w for w, a, b in zip(words, f1, fb) if a != 'ok' and b == 'ok']
        lines.append(f"{r['image']} {r['passage']}\t«{r['context_before']}» {m} «{r['context_after']}»")
        lines.append(f"\tkey: {dec}")
        if dec2 != dec:
            lines.append(f"\tkey on the original's groups where they differ: {dec2}"
                         + (f"  (gives also: {', '.join(extra)})" if extra else ''))
    lines.append(f'# words: {R} given by the key from the duplicate\'s groups of {W} gloss words ({R / W:.3f}); '
                 f'{R2} ({R2 / W:.3f}) when the original\'s group is taken where the two witnesses differ')
    open(H / f'reading_{letter}.txt', 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    nd = sum(1 for x in dup if x['tok'].isdigit())
    print(f'{letter}: originals {len(org)} positions ({sum(x["cons"] == "?" for x in org)} disputed), duplicate {len(dup)} '
          f'tokens ({nd} number groups, {sum(1 for x in dup if x["tok"].isdigit() and x["tok"] in K)} with a key value); '
          + ', '.join(f'{k} {v}' for k, v in sorted(st.items()))
          + f'; reading: {R} of {W} gloss words given by the key ({R / W:.3f}), {R2} with the original as second witness ({R2 / W:.3f})')


if __name__ == '__main__':
    for L in ('4236', '4237'):
        run(L)
