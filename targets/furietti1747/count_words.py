"""Recount every cipher word of the nine letters from the files of this folder and check each one.
words.tsv holds one row per cipher word: letter, number, line, cipher groups, what key.tsv gives, class, slip, reading.
Classes: key = the key gives the word as it stands; image = the same, but one sign was doubtful and was settled on the
photograph; ending = a code word whose last vowel is replaced by the letter group(s) after it (QUESTO + a = questa);
digit = one digit of one group is off by the README's one-digit rule (14 Nov 2026) and the corrected groups spell the
whole word; open = a hole; sign = crosses and stray figures of the punctuation, no word.
Two counts: strict = key only; convention = key + image + ending + digit (the count this folder has always used).
The script stops if a row does not follow its own rule, if a cipher group is missing from words.tsv, or if a reading
file does not show the same number of words and holes.   usage: python -I count_words.py"""
import csv, json, re, sys, unicodedata, collections
sys.path.insert(0, 'verification/test/v2')
from decode import load_key, runs, parse
pairs, codes, _ = load_key('key.tsv')
sure = {(r['code'], r['plaintext'].lower()) for r in csv.DictReader(open('key.tsv', encoding='utf-8'), delimiter='\t') if r['status'] == 'sure'}

def norm(s):
    s = re.sub(r'\{-[^}]*\}', '', s.lower())
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if 'a' <= c <= 'z')
    return s.replace('v', 'u').replace('j', 'i')
def value(g):
    v = (codes if len(g) == 4 else pairs).get(g, (None,))[0]
    return 'Papa' if v == 'Papa N.S.' else v
def spell(groups): return ''.join(norm(value(g) or '') for g in groups)
def with_ending(groups):
    out, code = '', False
    for g in groups:
        v = norm(value(g) or '')
        if code and v[:1] in set('aeiou') and out[-1] in 'aeiou': out = out[:-1]
        out += v; code = len(g) == 4
    return out

rows = list(csv.DictReader(open('words.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
docs = list(dict.fromkeys(r['letter'] for r in rows)); res = {}
for d in docs:
    mine = [r for r in rows if r['letter'] == d]
    want = [g for run in runs(f'transcription_{d}.txt') if not run.startswith('[') for k, g in parse(run) if k in 'DC']
    have = []
    for r in mine:
        gs = [] if r['groups'].startswith('(') else r['groups'].replace('+', '').split()
        if r['class'] not in ('open', 'sign'):
            assert all((g, value(g).lower()) in sure or value(g) == 'Papa' for g in gs), (d, r)
            got = with_ending(gs) if r['class'] == 'ending' else spell(gs)
            if r['class'] == 'digit':
                old, new = r['slip'].split('>'); 
                assert sum(a != b for a, b in zip(old, new)) == 1 and len(old) == len(new) == 2 and len(gs) > 1, (d, r)
                got = next((x for x in (spell(gs[:i] + [new] + gs[i+1:]) for i, g in enumerate(gs) if g == old) if x == norm(r['reading'])), '?')
            ok = got == norm(r['reading']) or (len(gs) == 1 and ' ' in value(gs[0]) and norm(r['reading']) in got)
            assert ok, (d, r, got)
        have += gs[1:] if r['groups'].startswith('+') else gs      # '+5257' = a further word of the same code (Re di Napoli)
    assert have == want, (d, [(i, a, b) for i, (a, b) in enumerate(zip(have, want)) if a != b][:3], len(have), len(want))
    c = collections.Counter(r['class'] for r in mine if r['class'] != 'sign'); n = sum(c.values()); read = n - c['open']
    # the reading file must show the same words and holes
    body = ' '.join(l.split(' ', 1)[1].rstrip('\n') for l in open(f'reading_{d}.md', encoding='utf-8') if re.match(r'L\d+ ', l))
    body = re.sub(r'\{(?![+-])[^}]*\}', ' ', re.sub(r'-\s+-', '', body))
    holes = sum(int(x) for x in re.findall(r'\[\.\.\. (\d+)\]', body)); body = re.sub(r'\[\.\.\. \d+\]', ' ', body)
    marks = re.findall(r"\[[^\]]*\]|[\w'’{}+-]+", body); marks = [m for m in marks if m.startswith('[') or re.search(r'\w', m)]
    holes += sum(m.startswith('[') for m in marks); shown = sum(not m.startswith('[') for m in marks)
    assert (shown, holes) == (read, c['open']), (d, 'reading file shows', shown, holes, 'words.tsv', read, c['open'])
    res[d] = {'cipher_words': n, 'strict_read': c['key'], 'strict_share': round(c['key'] / n, 3), 'read': read, 'holes': c['open'],
              'share': round(read / n, 3), 'by_class': {k: c[k] for k in ('key', 'image', 'ending', 'digit', 'open')}}
tot = {k: sum(r[k] for r in res.values()) for k in ('cipher_words', 'strict_read', 'read', 'holes')}
tot['strict_share'] = round(tot['strict_read'] / tot['cipher_words'], 3); tot['share'] = round(tot['read'] / tot['cipher_words'], 3)
tot['by_class'] = {k: sum(r['by_class'][k] for r in res.values()) for k in ('key', 'image', 'ending', 'digit', 'open')}
for d in docs + ['all']:
    r = res.get(d, tot); print(f"{d}: {r['cipher_words']} words; strict {r['strict_read']} ({r['strict_share']:.1%}); convention {r['read']} ({r['share']:.1%}); holes {r['holes']}")
json.dump({'strict': 'only words the key gives as they stand', 'read': 'the folder convention: strict + signs settled on the photograph + code words with a new ending + one-digit slips (README rule)',
           'documents': res, 'all': tot}, open('COUNTS.json', 'w'), indent=1)
