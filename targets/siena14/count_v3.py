"""Count of no. 14, third pass: applies key14_v3.txt to transcripts/no14_v3_words.tsv and prints the share of words read.
A word cut by a line end stands in two rows (cerc- / -are); it is counted once, with the worse status of its halves.
S every sign clear and the key gives the word; D a doubtful sign, its few shapes listed, settled by the sentence;
L a lost sign supplied; O a letter the writer left out or wrote wrongly; U unread; K code sign; C ordinary script."""
import csv, collections, pathlib, re, sys
H = pathlib.Path(__file__).resolve().parent
K = {}
for l in open(H / 'key14_v3.txt', encoding='utf-8'):
    if not l.startswith('#'): K.update(kv.split('=') for kv in l.split())
R = list(csv.DictReader(open(H / 'transcripts/no14_v3_words.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
NEW = {'SR', 'DV', 'PL'}   # values first set in the third pass
def dec(s):
    t = [x.replace('^', '').replace('?', '') for x in s.split()]; o = ''; i = 0
    while i < len(t):
        if t[i] == 'Z' and t[i+1:i+2] == ['O']: o += 'qu'; i += 2; continue
        v = {K.get(x) for x in t[i].split('|')}
        o += v.pop() if len(v) == 1 and None not in v else '[' + t[i] + ']'; i += 1
    return o
W = []
for r in R:
    new = bool(NEW & set(re.split(r'[ |]', r['signs'].replace('^', '').replace('?', ''))))
    if r['read as'].startswith('-') and W and W[-1][0].endswith('-'):
        a = W[-1]; W[-1] = [a[0][:-1] + r['read as'][1:], max(a[1], r['status'], key='SDLOU'.index), a[2] or new]
    else: W.append([r['read as'], r['status'], new])
C = collections.Counter(w[1] for w in W); N = len(W)
def p(label, keys, rows=W): n = sum(w[1] in keys for w in rows); print('%-44s %d of %d words, %.1f%%' % (label, n, N, 100 * n / N))
p('image and key alone (S)', 'S'); p('with doubtful signs settled (S+D)', 'SD'); p('with supplied letters (S+D+L+O)', 'SDLO')
old = [w for w in W if not w[2]]
p('without the three new values (S)', 'S', old); p('without the three new values (S+D)', 'SD', old)
print(dict(C), len(R), 'rows')
if sys.argv[1:] == ['-v']:
    for r in R: print(r['line'], r['status'], dec(r['signs']), '|', r['read as'])
