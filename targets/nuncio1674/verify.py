"""Check the 1674 nuncio letter: apply key.tsv to every group of alignment.tsv, compare with the clear copy, count.

python verify.py            prints the per-page counts and every group that is not counted as read
A control: the same comparison with 300 keys whose plain letters are shuffled (random seed fixed).
"""
import csv, random, unicodedata, pathlib, collections
here = pathlib.Path(__file__).parent
key = {}
for r in csv.DictReader(open(here / 'key.tsv', encoding='utf-8'), delimiter='\t'):
    key[r['sign']] = r['plain'].split()[0].split('/')[0]
def dec(w, k):
    if w == 'n': return 'que'
    return ''.join('q' if c == 'n' else k.get(c, c) for c in w)
def norm(s):
    s = unicodedata.normalize('NFD', s.split(' (')[0].replace('?', ''))
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return s.lower().replace('v', 'u').replace('j', 'i').replace(' ', '')
def match(d, p):
    d, p = norm(d), norm(p)
    return p != '' and p in {d, d.replace('que', 'qu'), d.replace('que', 'q'), d.replace('z', 's')}
rows = list(csv.DictReader(open(here / 'alignment.tsv', encoding='utf-8'), delimiter='\t'))
tot, read, auto = collections.Counter(), collections.Counter(), 0
rows = [r for r in rows if r['counted_read'] != 'clear']   # words the writer left in clear (see transcription.txt)
for r in rows:
    d = ' '.join(dec(w, key) for w in r['cipher_as_read'].split())
    if '?' not in r['cipher_as_read'] and d != r['key_output']:
        print('key output differs:', r['cipher_as_read'], d, r['key_output'])
    n = 1 if r['clear_copy_word'].startswith('(') else len(r['clear_copy_word'].split(' (')[0].split()) or 1   # a group can spell two words (se poderia)
    tot[r['page']] += n
    read[r['page']] += n * (r['counted_read'] == 'yes')
    auto += match(d, r['clear_copy_word'])
    if r['counted_read'] != 'yes':
        print(f"hole  {r['page']} {r['line']:>3}  {r['cipher_as_read']:<16} {d:<16} clear copy: {r['clear_copy_word']}")
for p in tot:
    print(f'{p}: {read[p]} of {tot[p]} words read ({read[p]/tot[p]:.1%})')
print(f'all: {sum(read.values())} of {sum(tot.values())} ({sum(read.values())/sum(tot.values()):.1%}); '
      f'groups whose key output matches the clear copy exactly: {auto} of {len(rows)}')
random.seed(1674)
letters = list(key.values()); best = 0; s = 0
for _ in range(300):
    sh = letters[:]; random.shuffle(sh); k = dict(zip(key, sh))
    m = sum(match(' '.join(dec(w, k) for w in r['cipher_as_read'].split()), r['clear_copy_word']) for r in rows)
    s += m; best = max(best, m)
print(f'control, 300 shuffled keys: {s/300:.1f} exact matches on average, {best} at most')
