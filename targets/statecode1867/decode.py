"""Look up every group of the cables in key_1867_values_used.tsv.
python3 -I decode.py          writes decryption_*.txt (the unedited output of the key) and prints the counts
python3 -I decode.py --check  fails if a stored decryption differs
Both ways it checks that the groups of groups_*.tsv use up the letters of ciphertext_*.txt in order, that each state is right, and that the
counts in cables.tsv are those of the group tables. A new cable needs its three files (ciphertext_, groups_, reading_), its row in cables.tsv and its values in the key file."""
import csv, os, re, sys, unicodedata
D = os.path.dirname(os.path.abspath(__file__)) + os.sep
def table(name): return list(csv.DictReader((l for l in open(D + name, encoding='utf-8') if l[0] != '#'), delimiter='\t', quoting=csv.QUOTE_NONE))
K = {r['code']: (r['word'], r['also_printed']) for r in table('key_1867_values_used.tsv')}
UN = {p[2]: p[0] for l in open(D + 'key_1867_values_used.tsv', encoding='utf-8') if l.startswith('# spelling') for p in l.split(': ')[1].split()}
UN['?'] = '?'
CABLES = table('cables.tsv')
TEXTS = {t.split(':')[1]: (t.split(':')[0], c) for c in CABLES for t in c['texts'].split()}
COUNTED = [i for c in CABLES for i in c['counted_text'].split()]
READ = ('as sent',)
CORRECTED = 'corrected on the sheet'   # damaged, right word written on the sheet at the time; shown apart, never counted
IRREGULAR = {'pegd': 'Paid', 'gvjd': 'Submitted', 'agpd': 'Admitted', 'fxdn': 'Given', 'eps': 'Wishes'}   # English forms the endings do not spell out

def value(code):
    """the book's word for a group, with its endings (p. 75): s = plural, genitive or third person; d = past; g = -ing"""
    if code in IRREGULAR: return IRREGULAR[code]
    if code in ENDING_FIRST: return value_of_stem(code)
    if code in K: return K[code][0]
    return value_of_stem(code)

ENDING_FIRST = {'aos', 'uyd', 'mog', 'cmd', 'pmd', 'pid', 'ufd', 'epd', 'hnd', 'vvd', 'yfg', 'ymg'}   # also printed as whole groups (Apart, Impalpable, Paradox, Front, Honor, Hopeful, Imminent, Gazette, Grain, Impenetrable, Clarence, Edmund); the clear texts want Other + s, Request + d, Embarrass + ing, Present + d, Instruct + d, Inform + d, Receive + d, Wish + d, Answer + d, Sign + d, Suggest + ing, Take + ing

def value_of_stem(code):
    if len(code) < 2 or code[-1] not in 'sdg' or code[:-1] not in K: return None
    v, e = K[code[:-1]][0], code[-1]; y = v[-1] == 'y' and v[-2] not in 'aeiou'
    if e == 's': return v[:-1] + 'ies' if y else v + 's'
    if e == 'd': return v[:-1] + 'ied' if y else v + ('d' if v.endswith('e') else 'ed')
    return (v[:-1] if v.endswith('e') else v) + 'ing'

def spelled(code):
    """a word sent letter by letter with the spelling alphabet of p. 75"""
    return ''.join(UN[c] for c in code).capitalize()

def norm(t):
    """a token of the sheet as bare letters: {remarks}, accents, stops and dashes go; the figures Six and five stay as figures"""
    t = re.sub(r'\{[^}]*\}', '', t); t = {'Six': '6', 'five': '5'}.get(t.strip('.'), t)
    t = ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9?]', '', t)

def tokens(text):
    """tokens of a cipher text; (word) = sent in clear; {remark} = ours, not on the sheet"""
    return [x for l in text.strip().split('\n') if l[0] != '#' for x in re.findall(r'\([^)]*\)|(?:\{[^}]*\}|[^\s{(])+', l) if x[0] == '(' or norm(x)]

def output(r):
    """what the key gives for the letters received"""
    g = norm(r['received'])
    if r['meant'] and value(r['meant']) is None and spelled(r['meant']).lower() == r['word'].lower(): return spelled(g) + ' (spelled)'
    return value(g) or ('[not legible]' if '?' in g else '[no such group in the book]')

def second(g):
    """a second word the book has for a group"""
    if g in ENDING_FIRST: return K[g][0] if g in K else ''
    return K.get(g, K.get(g[:-1], ('', '')))[1]

def left_open(r):
    """the book has a second word for these letters; a whole group that could also be a word with an ending (ddg, hpg) is open only where that word was meant"""
    o = second(r['meant']); return bool(o) and (' + ' not in o or r['word'].lower() == o.split(' (')[0].lower())

def decrypt(name, rows):
    out = ['# %s: output of the key for the letters received, group by group, unedited (decode.py). A word the key gets wrong stays wrong here.' % name]
    for r in rows:
        if r['state'] == 'clear': out.append(r['received'][1:-1] + '\t(clear)'); continue
        o = second(norm(r['received'])); out.append(norm(r['received']) + '\t' + output(r) + ('\t(the book also has: %s)' % o if o else ''))
    return '\n'.join(out) + '\n'

def check(name, rows):
    sheet = tokens(open(D + 'ciphertext_%s.txt' % name, encoding='utf-8').read())
    assert ''.join(norm(t) for t in sheet if t[0] != '(') == ''.join(norm(r['received']) for r in rows if r['state'] != 'clear'), name + ': letters differ'
    assert [t for t in sheet if t[0] == '('] == [r['received'] for r in rows if r['state'] == 'clear'], name + ': clear words differ'
    for r in rows:
        same = norm(r['received']) == r['meant']
        if r['state'] in ('as sent', 'repeat, as sent', 'two printed words', 'not the initial meant', 'doubtful letter', 'another word in the book'): assert same, (name, r)
        elif r['state'] != 'clear': assert not same, (name, r)
        if r['state'] == 'as sent': assert r['word'].lower() in [x.lower() for x in (output(r).replace(' (spelled)', ''), second(r['meant']).split(' (')[0], second(r['meant']).split(' (')[0] + 's')], (name, r)

def count(rows):
    g = [r for r in rows if r['state'] != 'clear' and not r['state'].startswith('repeat')]; n = [r for r in g if r['state'] in READ]
    return len(g), len(n), sum(1 for r in n if left_open(r)), sum(r['state'] == CORRECTED for r in g)

if __name__ == '__main__':
    bad = 0; sums = {}
    for name, (role, c) in TEXTS.items():
        rows = table('groups_%s.tsv' % name); check(name, rows); n, read, two, corr = count(rows)
        want = c['as_sent' if role == 'sent' else 'as_received'].split('repeated copy ')[-1 if role == 'repeat' else 0]; assert want.startswith('%d of %d' % (read, n)), (name, want, read, n)
        if corr: assert '(%d of %d with the corrections' % (read + corr, n) in want, (name, want, corr)
        o = c['double_codes_left_open'].split('; '); o = [x for x in o if len(o) == 1 or x.endswith('(%s)' % role)]; assert len(o) == 1 and o[0].startswith('%d of %d' % (read - two, n)), (name, o, read - two)
        print('%-28s %-9s %2d of %2d groups; %2d with double codes left open; %s%s' % (name, role, read, n, read - two, '%d with the corrections on the sheet; ' % (read + corr) if corr else '', 'counted, %.3f' % (read / n) if name in COUNTED else 'explained, not counted'))
        kind = 'explained' if name not in COUNTED else 'read in part' if 'read in part' in c['class'] else 'read'
        mine = [t for t in c['texts'].split() if t.split(':')[1] in COUNTED] or c['texts'].split()   # one text a row: the counted one, or else the first (as received, if there is a sheet)
        if mine[0].split(':')[1] == name: sums.setdefault(kind, []).append((read, n))
        text = decrypt(name, rows); p = D + 'decryption_%s.txt' % name
        if '--check' in sys.argv: bad += open(p, encoding='utf-8').read() != text
        else: open(p, 'w', encoding='utf-8').write(text)
    for k, v in list(sums.items()) + [('all rows (cables read and cables explained together)', sum(sums.values(), []))]: print('%s: %d rows, %d of %d groups right' % (k, len(v), sum(a for a, b in v), sum(b for a, b in v)))
    if '--check' in sys.argv: print('stored decryptions identical: %s' % (not bad)); sys.exit(bool(bad))
