"""Decode transcription.txt with the heemskerck1676 key and the codes of codes.tsv; apply corrections.tsv;
write decryption.txt and print the measures. Run in this folder: python decode.py"""
import csv, re, difflib, unicodedata, collections, os

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda f: os.path.join(HERE, f)

def rows(f):
    return [r for r in csv.DictReader((l for l in open(P(f), encoding='utf-8') if not l.startswith('#')), delimiter='\t')]

KEY1676 = {r['code']: r['letter'] for r in rows('../heemskerck1676/key.tsv')}
CODES = {r['code']: r['value'] for r in rows('codes.tsv')}
CORR = {(r['ref'], r['decode']): r for r in rows('corrections.tsv')}
LETTER_ONLY = {'76': 'z'}   # 76 = z, one group in heemskerck1676 (1676-04-06), not in its key.tsv

def parse():
    groups, letter, cur = [], 0, None
    for ln in open(P('transcription.txt'), encoding='utf-8'):
        ln = ln.rstrip('\n')
        m = re.match(r'# --- Letter (\d+)', ln)
        if m:
            if cur: groups.append(cur)
            letter, cur = int(m.group(1)), None
            continue
        if ln.startswith('#') or not ln.strip():
            continue
        ref, text = ln.split('\t', 1)
        for tok in re.findall(r'\[clear:[^\]]*\]|\{struck[^}]*\}|\d+\[\?\]|\d+\?\(\d+\)|\d+\?|\d+|\[\?\]|[.,:;]|\s+', text):
            if tok.startswith('[clear'):
                if cur: groups.append(cur); cur = None
                groups.append(dict(letter=letter, ref=ref, clear=tok[8:-1].strip()))
            elif tok in '.:;':
                if cur: groups.append(cur); cur = None
            elif tok.startswith('{') or tok.isspace() or tok == ',':
                continue
            else:
                if cur is None:
                    cur = dict(letter=letter, ref=ref, figs=[])
                cur['figs'].append(tok)
    if cur: groups.append(cur)
    return groups

def value(tok):
    if '[?]' in tok:
        return '?'
    v = re.match(r'\d+', tok).group(0)
    if v in CODES: return '{%s}' % CODES[v]
    if v in KEY1676: return KEY1676[v]
    if v in LETTER_ONLY: return LETTER_ONLY[v]
    return '<%s>' % v

def norm(s):
    s = unicodedata.normalize('NFD', s)
    s = ''.join(c for c in s if c.isalpha()).lower()
    return s.replace('v', 'u').replace('j', 'i')

def main():
    gs = parse()
    out = []
    stats = collections.Counter()
    per_letter = collections.defaultdict(collections.Counter)
    doubtful = []
    figstat = collections.defaultdict(lambda: [0, 0])  # value -> [occurrences in non-code groups, agreeing with the reading]
    words_by_letter = collections.defaultdict(list)
    seen = collections.Counter(); used = set()
    for g in gs:
        if 'clear' in g:
            continue
        figs = g['figs']
        is_code = len(figs) == 1 and re.match(r'\d{3}(\?|$)', figs[0]) is not None
        dec = ''.join(value(t) for t in figs)
        seen[(g['ref'], dec)] += 1
        k = (f"{g['ref']}#{seen[(g['ref'], dec)]}", dec)
        c = CORR.get(k) or CORR.get((g['ref'], dec))
        if c: used.add(k if k in CORR else (g['ref'], dec))
        if c:
            reading, kind = c['reading'], c['kind']
        elif is_code and re.match(r'\{.*\}$', dec):
            reading, kind = dec[1:-1], ('doubt' if '[?]' in dec else 'code')
        elif '<' in dec or '?' in dec:
            reading, kind = '[?]', 'doubt'
        else:
            reading, kind = dec, 'key'
        g.update(dec=dec, reading=reading, kind=kind, code=is_code)
        L = g['letter']
        # words: count reading tokens, joining '+' groups to the previous word
        toks = reading.split()
        if toks and toks[0].startswith('+') and words_by_letter[L]:
            words_by_letter[L][-1][1].append(kind)
            toks[0] = toks[0][1:]
            if not toks[0]:
                toks = toks[1:]
            else:
                words_by_letter[L][-1][0] += toks[0]; toks = toks[1:]
        for t in toks:
            for w in [x for x in re.split(r"(?<=')", t) if x]:
                words_by_letter[L].append([w, [kind]])
        # letters: key decode against the reading, for groups of figures that are not codes
        if not is_code and kind != 'doubt':
            a, b = norm(dec), norm(reading.lstrip('+'))
            sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
            ok = sum(bl.size for bl in sm.get_matching_blocks())
            n = len(figs)
            per_letter[L]['letters'] += n
            per_letter[L]['agree'] += min(ok, n)
            # per figure: equal position-wise when lengths match
            if len(a) == len(b) == n:
                for t, x, y in zip(figs, a, b):
                    v = re.match(r'\d+', t).group(0) if re.match(r'\d', t) else '?'
                    figstat[v][0] += 1; figstat[v][1] += (x == y)
            else:
                for t in figs:
                    v = re.match(r'\d+', t).group(0) if re.match(r'\d', t) else '?'
                    figstat[v][0] += 1
                    # count as agreeing only via matching blocks (approximation): skip
        if kind in ('doubt',) or any('?' in t for t in figs):
            doubtful.append(g)
        out.append(g)
    # write decryption.txt
    with open(P('decryption.txt'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('# One line per word group of figures: letter, place, figures, key decode (heemskerck1676 key.tsv unchanged, 76 = z,\n')
        f.write('# three-digit codes from codes.tsv in braces), reading, kind (key / spelling / join / abbrev / slip / outside / code / doubt).\n')
        f.write('# Written by decode.py; corrections.tsv gives the reason for every reading that is not the plain decode.\n')
        cur = None
        for g in out:
            if g['letter'] != cur:
                cur = g['letter']; f.write(f'# --- Letter {cur} ---\n')
            f.write(f"{g['letter']}\t{g['ref']}\t{','.join(g['figs'])}\t{g['dec']}\t{g['reading']}\t{g['kind']}\n")
    # measures
    tot = collections.Counter()
    print('letter\tgroups\tcipher_words\tread\tdoubt\tread_share\tletters\tkey_agree\tshare')
    for L in sorted(words_by_letter):
        ws = words_by_letter[L]
        nread = sum(1 for w, k in ws if 'doubt' not in k)
        ng = sum(1 for g in out if g['letter'] == L)
        pl = per_letter[L]
        tot.update(dict(groups=ng, words=len(ws), read=nread, letters=pl['letters'], agree=pl['agree']))
        print(f"{L}\t{ng}\t{len(ws)}\t{nread}\t{len(ws)-nread}\t{nread/len(ws):.3f}\t{pl['letters']}\t{pl['agree']}\t{pl['agree']/pl['letters']:.3f}")
    print(f"all\t{tot['groups']}\t{tot['words']}\t{tot['read']}\t{tot['words']-tot['read']}\t{tot['read']/tot['words']:.3f}\t{tot['letters']}\t{tot['agree']}\t{tot['agree']/tot['letters']:.3f}")
    for k in CORR:
        if k not in used:
            print('UNUSED correction:', k)
    kinds = collections.Counter(g['kind'] for g in out)
    print('groups by kind:', dict(kinds))
    print('figures:', sum(len(g['figs']) for g in out))
    print('doubtful or unread groups:')
    for g in doubtful:
        print(f"  L{g['letter']} {g['ref']}\t{','.join(g['figs'])}\t{g['dec']}\t-> {g['reading']} ({g['kind']})")
    return out, figstat

if __name__ == '__main__':
    main()
