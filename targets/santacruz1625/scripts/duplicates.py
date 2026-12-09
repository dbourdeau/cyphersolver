"""Decode the witnesses with key.tsv and compare D.86 with D.92 (same text, re-enciphered).
Usage: python3 scripts/duplicates.py   (run from the target folder)"""
import sys, difflib
sys.path.insert(0, 'scripts')
from decode import load_key
K = load_key('key.tsv')
def toks(f):
    return [t for l in open(f, encoding='utf-8') if not l.startswith('#') for t in l.split()]
def dec(ts):
    return ' '.join(K.get(t, '‹%s›' % t) for t in ts)
for part in ('opening', 'closing'):
  a, b = toks('transcription_D86_%s.txt' % part), toks('transcription_D92_%s.txt' % part)
  print('==', part)
  sm = difflib.SequenceMatcher(a=a, b=b, autojunk=False)
  same = sum(m.size for m in sm.get_matching_blocks())
  print('D.86 tokens', len(a), '| D.92 tokens', len(b), '| identical tokens in order', same)
  da, db = [K.get(t, '?') for t in a], [K.get(t, '?') for t in b]
  sm2 = difflib.SequenceMatcher(a=da, b=db, autojunk=False)
  print('identical decoded values in order', sum(m.size for m in sm2.get_matching_blocks()))
  print('D.86:', dec(a)); print('D.92:', dec(b))
for f in ('transcription_D28.txt', 'transcription_D94_par2.txt'):
    print('\n==', f)
    for l in open(f, encoding='utf-8'):
        print(l.rstrip() if l.startswith('#') else dec(l.split()))
