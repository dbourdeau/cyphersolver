"""Count the cipher words that the key gives, word by word (words.tsv), after checking the list against transcription.txt and key.tsv.

  python targets/lixraven1782/count.py"""
import csv, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
import decode as d

with open(HERE / 'words.tsv', encoding='utf-8') as f:
    rows = list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE))
W = list(d.words())
assert [(r['line'], r['cipher'], r['key_gives']) for r in rows] == [(l, w, d.plain(w)) for l, w in W]
yes = sum(r['read'] == 'yes' for r in rows)
print('cipher words given by the key: %d of %d (%.3f)' % (yes, len(rows), yes / len(rows)))
for r in rows:
    if r['read'] != 'yes':
        print('  not counted: word %s, %s, %s = %s, meant %s: %s' % (r['n'], r['line'], r['cipher'], r['key_gives'], r['meant'], r['note']))
print('with the two doubtful signs accepted as c: %d of %d' % (yes + sum('{c|e}' in r['cipher'] for r in rows), len(rows)))
