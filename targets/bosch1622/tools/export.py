"""Rebuild key.tsv, key-v2.tsv, decryption.txt and counts.tsv from the frozen files of H-bosch/ (no reading added).

    python3 tools/export.py [--check]      # from anywhere; --check compares instead of writing

The status of each word comes from H-bosch/lecture-regle.tsv, written by H-bosch/regle.py before this export existed.
Key v2 (9 = h, 20 = f, from later glosses) is only printed beside the frozen key: it changes no status and no count.
"""
import collections, json, os, sys

T = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
H = T + 'H-bosch/'
C = json.load(open(H + 'cle-111-112.json', encoding='utf-8'))
K, codes = C['lettres'], C['codes']
V2 = {'9': ('h', 'scan 114: 9.6.22.27.19.24 "halten", 9.6.7.19[..] "habent", 10.8.9.27.19.24.26 in "Lichtenstein"; not in the frozen key'),
      '20': ('f', 'scan 122: 20.14.6.24.11.19.24.18.6.22 "Frankendal"; scan 114: 20.10[..]19.23 "fine[m]"; scan 112: 18.10.20.20[..] "diferendo"; replaces e, from one struck-out gloss on scan 112')}
K2 = {**K, **{n: v[0] for n, v in V2.items()}}
R = json.load(open(H + 'resultat-regle.json', encoding='utf-8'))
CODE = {n for n in codes if n.isdigit() and int(n) > 30}
series = collections.OrderedDict()
for p in json.load(open(H + 'positions-H.json', encoding='utf-8')):
    series.setdefault(p['serie'], []).append(p)
words = {}
for l in open(H + 'lecture-regle.tsv', encoding='utf-8').read().splitlines()[1:]:
    f = l.split('\t')
    words[int(f[1][1:])] = f[5]
out = ['# Unedited output of the frozen key (key.tsv) on the numbers of scans 89-90.',
       '# scan | series | numbers | key output: <n> = number not in the key, {n} = number glossed as a name, ? = the two transcriptions differ |',
       '# words given by the two blind text readers from the frozen key: S sure, P probable, O open |',
       '# output of key-v2.tsv (9 = h, 20 = f), only where it differs; no reader saw it and it is not counted.',
       '# Clear German and Latin text stands between the series: see H-bosch/transcription-B.txt.',
       '# Nothing here is a reading: see NOTES.md.']
count = collections.defaultdict(collections.Counter)
for s, v in series.items():
    q = lambda p: '' if p['accord'] else '?'
    num = ' '.join(p['num'].rstrip('?') + q(p) for p in v)
    dec = lambda k: ' '.join(('{%s}' % p['num'] if p['num'] in CODE else k.get(p['num'], '<%s>' % p['num'] if p['num'] != '?' else '<>')) + q(p) for p in v)
    txt, txt2 = dec(K), dec(K2)
    out.append(' | '.join(['v' + v[0]['vue'], 'S%d' % s, num, txt, words.get(s, '')] + (['v2: ' + txt2] if txt2 != txt else [])))
    d = count['v' + v[0]['vue']]
    d['codes'] += sum(p['num'] in CODE for p in v)
    for w in words.get(s, '').split():
        d[w.rsplit(':', 1)[1]] += 1
tot = sum(count.values(), collections.Counter())
assert [tot['S'], tot['P'], tot['O']] == R['mots_SPO'] and tot['codes'] == R['codes'], (tot, R)
rows = ['scan\tsure\tprobable\topen\tspelled_words\tcodes\tstrict_sure\tstrict_sure_or_probable\tcodes_left_out_sure_or_probable']
for d, c in list(count.items()) + [('all', tot)]:
    a, n = c['S'] + c['P'], c['S'] + c['P'] + c['O']
    m = n + c['codes']
    rows.append('\t'.join(map(str, [d, c['S'], c['P'], c['O'], n, c['codes'], '%d/%d=%.4f' % (c['S'], m, c['S'] / m),
                                    '%d/%d=%.4f' % (a, m, a / m), '%d/%d=%.4f' % (a, n, a / n)])))
key = ['number\tvalue\tkind\tvotes\tsource']
for n in K:
    key.append('%s\t%s\tletter\t%s\tglosses of scans 111-112' % (n, K[n], ' '.join('%s%d' % x for x in C['votes'][n].items())))
for n in sorted(CODE, key=int):
    key.append('%s\t%s\tcode\t%d\tgloss of scans 111-112' % (n, codes[n][0][0], len(codes[n])))
key2 = ['number\tvalue\tkind\tsource']
for n in sorted(K2, key=int):
    key2.append('%s\t%s\tletter\t%s' % (n, K2[n], V2[n][1] if n in V2 else 'as in key.tsv'))
for n in sorted(CODE, key=int):
    key2.append('%s\t%s\tcode\tas in key.tsv' % (n, codes[n][0][0]))
bad = 0
for f, lines in {'decryption.txt': out, 'counts.tsv': rows, 'key.tsv': key, 'key-v2.tsv': key2}.items():
    text = '\n'.join(l.rstrip() for l in lines) + '\n'
    if '--check' in sys.argv:
        same = open(T + f, encoding='utf-8').read() == text
        bad |= not same
        print(f, 'ok' if same else 'DIFFERS')
    else:
        open(T + f, 'w', encoding='utf-8', newline='\n').write(text)
sys.exit(bad)
