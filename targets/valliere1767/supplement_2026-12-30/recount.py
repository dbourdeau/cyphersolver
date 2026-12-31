"""Strict recount of the 1767 letter with full code values and the letter cuts of the transcription.

python -I recount.py            check words_recount.tsv and print the counts
python -I recount.py --write    write it again

A group may lose letters at its end: `,` one, `''` two, `/n` n. A comma may also be punctuation, so a group with a
comma is tried with and without the cut (`,,` with none, one or two). A word is counted (S) only if its groups give it letter for letter (u = v, i = j,
accents and doubled signs of the old word list dropped) and every value is settled (values.tsv: not probable, not open).
A word that the review of 21 Dec 2026 had counted stays counted only if its groups give it letter for letter.
"""
import collections, csv, difflib, itertools, re, sys, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOP = HERE.parent
# Words whose reading changes, or that were open: (line, groups) -> word. None: joined to the row before.
CHANGED = {
    ('f119v.02', '273 228'): "n'ay", ('f119v.09', '442'): "j'ose", ('f119v.09', '503'): None,
    ('f119v.17', '392'): 'amical', ('f119v.17', '131 414'): None,
    ('f120v.01', '542'): 'nos', ('f131v.09', '542'): 'nos', ('f132r.12', '542'): 'nos',
    ('f121v.05', '54 335'): 'laissera', ('f125v.08', '54'): 'laisse', ('f121v.10', '579'): 'effet',
    ('f127r.13', '465 228'): "n'ayant", ('f128v.14', '108 115'): "l'article", ('f134v.15', '228 147'): 'ayent',
    ('f130r.02', '422'): "l'on", ('f135r.01', '422'): "l'on", ('f135r.05', '422'): "L'on",
}
# Rows that give letters but no word of a sentence, or that rest on one value seen in one word only.
# 486 = mande is known from mandat only (man-oeuvres and drog-man give no more than man).
NOT_COUNTED = {('f119v.08', '610'), ('f120v.15', '337'), ('f122v.06', '486 568')}


def fold(s):
    s = unicodedata.normalize('NFKD', s.lower().replace('œ', 'oe')).replace('j', 'i').replace('v', 'u')
    return ''.join(c for c in s if 'a' <= c <= 'z')


values = {}
for line in (HERE / 'values.tsv').read_text(encoding='utf-8').splitlines():
    if line[:1].isdigit():
        g, v, grade, *_ = line.split('\t')
        values[g] = (v, grade)
tokens = []
for line in (TOP / 'transcriptions/transcription.txt').read_text(encoding='utf-8').splitlines():
    if re.match(r'f\d+[rv]\.\d+\s', line):
        for x in re.sub(r'\[[^\]]*\]', ' ', line.split(' ', 1)[1]).split():
            m = re.match(r'(\d{1,4})(.*)$', x)
            if m:
                tokens.append((m[1], m[2]))
words = list(csv.DictReader(open(TOP / 'texts/words.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
groups = [(i, re.match(r'\d+', g)[0], '?' in g) for i, w in enumerate(words) for g in w['groupes'].split()]
mark = {}
for m in difflib.SequenceMatcher(None, [t[0] for t in tokens], [g[1] for g in groups], autojunk=False).get_matching_blocks():
    for k in range(m.size):
        mark[m.b + k] = tokens[m.a + k][1]
mine = collections.defaultdict(list)
for j, (i, g, doubt) in enumerate(groups):
    mine[i].append((g, mark.get(j, ''), doubt or '?' in mark.get(j, '')))


def cuts(m):
    n = re.search(r'/(\d)', m)
    if n:
        return {int(n[1])}
    if "''" in m:
        return {2}
    if ',,' in m:
        return {0, 1, 2}
    return {0, 1} if ',' in m else {0}


def decodes(gs):
    opts = []
    for g, m, _ in gs:
        v = values.get(g, ('', 'open'))[0]
        if not v:
            return set()
        opts.append({v[:len(v) - c] if c else v for c in cuts(m)})
    return {''.join(p) for p in itertools.product(*opts)}


out = ['line\tword\tgroups\tdecode\tstatus of 21 Dec\tstatus of 30 Dec\twhy not counted']
n = collections.Counter()
for i, w in enumerate(words):
    if w['statut'] == 'X':
        continue
    gs = mine[i]
    k = (w['ligne'], ' '.join(g for g, _, _ in gs))
    word = re.sub(r'[{}…,.;:]', '', w['mot'])
    if k in CHANGED:
        if CHANGED[k] is None:
            continue
        word = CHANGED[k]
        if (following := (w['ligne'], ' '.join(g for g, _, _ in mine[i + 1]))) in CHANGED and CHANGED[following] is None:
            gs = gs + mine[i + 1]
    ds = decodes(gs)
    best = min(ds, key=lambda d: (d != fold(word), abs(len(d) - len(fold(word))), d), default='')
    bad = sorted({values.get(g, ('', 'open'))[1] + ' ' + g for g, _, _ in gs
                  if values.get(g, ('', 'open'))[1] in ('open', 'probable')})
    exact = fold(word) in ds and fold(word) != ''
    if [g for g, _, _ in gs] == ['16'] and word in ('parce', 'que'):
        exact = True  # one group, parceque, two words in the list
    why = []
    if not exact:
        why.append('letters differ')
    if any(d for _, _, d in gs):
        why.append('digit in doubt')
    if bad and not (w['statut'] == 'S' and exact):
        why += bad
    if k in NOT_COUNTED:
        why.append('not settled')
    new = 'hole' if why else 'S'
    n[w['statut'], new] += 1
    n[new] += 1
    out.append('\t'.join([w['ligne'], word, ' '.join(g + m for g, m, _ in gs), best, w['statut'], new, '; '.join(why)]))
text = '\n'.join(out) + '\n'
f = HERE / 'words_recount.tsv'
if '--write' in sys.argv:
    f.write_text(text, encoding='utf-8', newline='\n')
if f.read_text(encoding='utf-8') != text:
    raise SystemExit('words_recount.tsv differs from its inputs')
total = n['S'] + n['hole']
print(f"cipher words {total}; counted {n['S']} ({n['S'] / total:.1%}); holes {n['hole']}")
print('counted on 21 Dec and now', n['S', 'S'], '- counted on 21 Dec, letters differ or value open', n['S', 'hole'],
      '- new', n['P', 'S'] + n['R', 'S'] + n['I', 'S'])

# The French text with the statuses of this recount, from ../texts/reading_fr.md (word for word the same order).
v6 = (TOP / 'texts/reading_fr.md').read_text(encoding='utf-8')
v6 = v6[v6.index('### Bloc 1'):]


def key(s):
    s = unicodedata.normalize('NFKD', s.lower())
    return ''.join(c for c in s if c.isalnum())


spans = [m for m in re.finditer(r'«[^»]*»|⟨[^⟩]*⟩|^###.*$|‹[^›]*›[^\s]*|[^\s«»]+', v6, re.M) if m[0][0] not in '«⟨#']
rows = [line.split('\t') for line in out[1:]]
SHOWN = {'laisse': 'laissé'}
piece, last = [], 0
for tag, i, j, k, l in difflib.SequenceMatcher(None, [key(m[0]) for m in spans], [key(r[1]) for r in rows],
                                               autojunk=False).get_opcodes():
    if tag == 'equal':
        pairs = [(spans[i + x], spans[i + x], rows[k + x]) for x in range(j - i)]
    elif l - k == 1:
        pairs = [(spans[i], spans[j - 1], rows[k])]
    else:
        raise SystemExit(f'reading and word list do not run together at {spans[i][0]}')
    for first, end, r in pairs:
        tail = re.search(r'[.,;:]*$', end[0])[0]
        plain = re.sub(r'[{}\[\]°]', '', first[0]).rstrip('.,;:') if tag == 'equal' else SHOWN.get(r[1], r[1])
        if r[5] == 'S':
            shown = re.sub(r'[‹›?]', '', plain)
        elif '‹' in first[0]:
            shown = first[0].rstrip('.,;:')
        else:
            shown = '{' + plain + '}'
        piece.append(v6[last:first.start()] + shown + tail)
        last = end.end()
fr = ('# Vallière to Praslin, Algiers, 30 December 1767: the cipher passages in French, recount of 30 December 2026\n\n'
      'Written by recount.py from ../texts/reading_fr.md and words_recount.tsv; do not edit. Plain = counted; {word} = read, but its\n'
      'groups do not give it letter for letter or a value is not settled (a hole); ‹code› or ‹…› = unread (a hole); «…» = clear text of\n'
      'the letter; ⟨…⟩ = a remark of the first reader. Accents and word division are ours.\n\n' + ''.join(piece) + v6[last:])
f = HERE / 'reading_fr.md'
if '--write' in sys.argv:
    f.write_text(fr, encoding='utf-8', newline='\n')
if f.read_text(encoding='utf-8') != fr:
    raise SystemExit('reading_fr.md differs from its inputs')
