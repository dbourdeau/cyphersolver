"""Count the words that the key gives (words.tsv), after checking the list against transcription.txt and key.tsv.

  python targets/navarro1806/count.py"""
import csv, pathlib, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
import decode as d

with open(HERE / 'words.tsv', encoding='utf-8') as f:
    rows = list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t', quoting=csv.QUOTE_NONE))
k = d.key()
signs = [s for _, t in d.lines() for s in t if s != '.' and k[s.rstrip('?')] != '.']
assert signs == [s for r in rows for s in r['cipher'].split()]
assert all(''.join(k[s.rstrip('?')] for s in r['cipher'].split()) == r['key_gives'] for r in rows)
yes = sum(r['read'] == 'yes' for r in rows)
print('signs: %d, of which %d stop signs; points on the line apart' % (sum(s != '.' for _, t in d.lines() for s in t), sum(s != '.' and k[s.rstrip('?')] == '.' for _, t in d.lines() for s in t)))
print('words given by the key with every sign sure: %d of %d (%.3f)' % (yes, len(rows), yes / len(rows)))
for r in rows:
    if r['note']:
        print('  word %s, %s, %s: %s%s' % (r['n'], r['line'], r['key_gives'], r['note'], '' if r['read'] == 'yes' else ' (not counted)'))
print('without the words that need a sign occurring once: %d of %d' % (sum(not r['note'] for r in rows), len(rows)))
print('with the doubtful signs accepted: %d of %d' % (len(rows), len(rows)))
