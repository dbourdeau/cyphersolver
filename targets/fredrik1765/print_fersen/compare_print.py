"""Compare the marked reading of U1 made on 10 Dec 2026, before the print was known (reading_u1/marked_U1.txt), word by word
with the decipherment printed in Fersen III (print_fersen_XXIII.txt). Words are aligned by difflib on normalised forms
(lower case, no accents or punctuation, oi/ai endings and i/y levelled). Also counts runs of 4+ consecutive SURE words that
occur in the print, and in the 3 March 1765 letter as control. Run from the repository root:
python -I targets/fredrik1765/print_fersen/compare_print.py"""
import re, difflib, unicodedata, collections
T = 'targets/fredrik1765/'
def n(w):
    w = ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if unicodedata.category(c) != 'Mn')
    w = re.sub('[^a-z0-9]', '', w)
    return re.sub(r'oi(s|t|ent)$', r'ai\1', w).replace('croient', 'croyent').replace('craient', 'croyent')
def marked():
    text = ''
    for l in open(T + 'reading_u1/marked_U1.txt', encoding='utf-8'):
        if re.match(r'\d\d ', l):
            l = l.rstrip('\n')[3:].replace('<nulls>', ' ')
            text += l[:-1] if l.endswith('-') else l + ' '
    out = []
    for w in text.split():
        m = re.fullmatch(r'\[\?(\d*)\]', w.strip('.,;:'))
        if m: out += [('unread', '?', '[?]')] * int(m.group(1) or 1)
        elif re.search(r'\w', w): out.append(('probable' if '{' in w else 'sure', n(w), re.sub('[{}]', '', w)))
    return out
def body(p):
    return ' '.join(l for l in open(p, encoding='utf-8') if not l.startswith('#'))
def words(t): return [w for w in t.split() if n(w)]
M, P = marked(), words(body(T + 'print_fersen/print_fersen_XXIII.txt'))
a, b = [m[1] for m in M], [n(w) for w in P]
res, diffs = collections.Counter(), []
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    for i in range(i1, i2): res[(M[i][0], 'same' if op == 'equal' else 'differs')] += 1
    if op != 'equal':
        diffs.append('%-34s | %-34s | %s' % (' '.join(M[i][2] for i in range(i1, i2)), ' '.join(P[j1:j2]), ','.join(M[i][0] for i in range(i1, i2))))
print('marked words %d, printed words %d' % (len(M), len(P)))
for k in sorted(res): print(k, res[k])
print('\nmarked reading | print | grade'); print('\n'.join(diffs))
def runs(ref):
    r = ' ' + ' '.join(n(w) for w in ref) + ' '; c = 0; i = 0
    while i < len(M):
        j = i
        while j < len(M) and M[j][0] == 'sure' and ' ' + ' '.join(a[i:j + 1]) + ' ' in r: j += 1
        if j - i >= 4: c += 1
        i = max(j, i + 1)
    return c
print('\nruns of 4+ sure words found in the print: %d; in the 3 March 1765 letter (control): %d; 26 Jan 1765: %d' % (
    runs(P), runs(words(body(T + 'contributor_kvant/text/F2_dec.txt'))), runs(words(body(T + 'contributor_kvant/text/F1_dec.txt')))))
