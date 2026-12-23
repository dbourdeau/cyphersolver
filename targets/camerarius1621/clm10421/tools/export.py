"""Rebuild first-decode/ (decryption.txt, key.tsv, counts.tsv) from the frozen files (no reading added).

This is the decode of 22 Dec 2026, with the letter key from the glosses of this volume alone. The current one is in ../redecode/.

    python3 tools/export.py [--check]      # from anywhere; --check compares instead of writing

Runs the frozen D-departage/regle_d.py up to the adjudicated positions, with its hard-coded folder replaced by this one,
then applies the frozen letter key. The status of each word comes from D-departage/lecture-D.tsv, written by the same rule.
"""
import builtins, collections, contextlib, functools, io, json, pathlib, sys

# forward slashes on every system: the path is written into the source text of regle_d.py, where a Windows backslash is an escape
T = pathlib.Path(__file__).resolve().parents[1].as_posix() + '/'
OUT = T + 'first-decode/'
src = open(T + 'D-departage/regle_d.py', encoding='utf-8').read()
hard = src.split('R="', 1)[1].split('"', 1)[0]
argv, sys.argv = sys.argv, ['regle_d.py', T + 'D-departage/lecture-C.txt']
g = {'open': functools.partial(builtins.open, encoding='utf-8')}  # the frozen script names no encoding
with contextlib.redirect_stdout(io.StringIO()):
    exec(src.replace(hard, T).split('\nrd=lambda', 1)[0], g)
sys.argv = argv
E = json.load(open(T + 'B-mesure-cle/cle-etendue.json', encoding='utf-8'))
K = E['lettres']
DOC = {'v73': 'L1', 'v74': 'L1', 'v75': 'L2', 'v76': 'L2', 'v77': 'L3'}
words, table = {}, collections.defaultdict(collections.Counter)
for l in open(T + 'D-departage/lecture-D.tsv', encoding='utf-8').read().splitlines()[1:]:
    f = l.split('\t')
    words[int(f[1][1:])] = f[3]
out = ['# Unedited output of the frozen letter key (key.tsv) on the numbers of scans 73-77, after the third reading (D-departage).',
       '# scan | series | numbers | key output: <n> = number not in the key, {n} = code group, ? = the transcriptions still differ |',
       '# words given by the two blind text readers (they saw the key output, not the numbers): S sure, P probable, O open.',
       '# Nothing here is a reading: see NOTES.md.']
split = {f: {int(l.split('|')[0]): sum(set(w) != {'-'} for w in l.rstrip('\n').split('|')[1].split())
             for l in open(T + 'C-lecture/' + f, encoding='utf-8')} for f in ('L1.txt', 'L2.txt')}
for s, v in g['S'].items():
    live = [p for p in v if not p.get('suppr')]
    if not live:
        continue
    d = DOC[live[0]['vue']]
    num = ' '.join((p['num'] or '?') + ('' if p['accord'] else '?') for p in live)
    txt = ''.join((K.get(p['num'], '<%s>' % p['num']) + ('' if p['accord'] else '?')) if p['lettre'] else '{%s}' % p['num'] for p in live)
    out.append(' | '.join([live[0]['vue'], 'S%d' % s, num, txt, words.get(s, '')]).rstrip(' |'))
    table[d]['codes'] += sum(not p['lettre'] for p in v)
    st = [w.rsplit(':', 1)[1] for w in words.get(s, '').split()]
    if 'O' in st:  # the rule's denominator is the reader who gives more words (S25 and S50: two against one)
        st += ['O'] * (max(split[f][s] for f in split) - len(st))
    for x in st:
        table[d][x] += 1
rows = ['letter\tsure\tprobable\topen\tspelled_words\tcodes\tstrict_sure\tstrict_sure_or_probable']
tot = collections.Counter()
for d in ('L1', 'L2', 'L3', 'all'):
    c = table[d] if d != 'all' else tot
    if d != 'all':
        tot.update(c)
    n = c['S'] + c['P'] + c['O']
    m = n + c['codes']
    rows.append('\t'.join(map(str, [d, c['S'], c['P'], c['O'], n, c['codes'], '%d/%d=%.4f' % (c['S'], m, c['S'] / m),
                                    '%d/%d=%.4f' % (c['S'] + c['P'], m, (c['S'] + c['P']) / m)])))
state = {'sur': 'sure', 'probable': 'probable', 'douteux': 'doubtful'}
key = ['number\tvalue\tkind\tstatus\tsource']
key += ['%s\t%s\tletter\tglossed\tglosses of scans 497-503' % (n, K[n]) for n in sorted(K, key=int)]
key += ['%s\t%s\tcode\t%s\tgloss of scans 497-503' % (n, x[0], state[x[1]]) for n, x in sorted(E['codes'].items(), key=lambda t: int(t[0]))]
res = {'decryption.txt': out, 'counts.tsv': rows, 'key.tsv': key}
bad = 0
for f, lines in res.items():
    text = '\n'.join(lines) + '\n'
    if '--check' in sys.argv:
        same = open(OUT + f, encoding='utf-8').read() == text
        bad |= not same
        print(f, 'ok' if same else 'DIFFERS')
    else:
        open(OUT + f, 'w', encoding='utf-8', newline='\n').write(text)
sys.exit(bad)
