#!/usr/bin/env python3
"""Count words in the marked reading of 12220 (targets/moskva1920).

Each line is SEGMENT|words. Marks:
  …        a word left unread
  [x]      letters supplied or corrected by sense (not given by the figures)
  {x}      letters the figures give that the reading drops
  ⁺        the word reads exactly only with the pencil copy
A word with no mark reads exactly from the typed copies alone.
"""
import sys
def classify(w):
    if w.startswith('…'): return 'unread'
    if '[' in w or '{' in w: return 'marked'
    if '⁺' in w: return 'pencil'
    return 'typed'
def main(path):
    c={'unread':0,'marked':0,'pencil':0,'typed':0}
    for line in open(path,encoding='utf-8'):
        line=line.strip()
        if not line or line.startswith('#'): continue
        seg,text=line.split('|',1)
        for w in text.split(): c[classify(w)]+=1
    total=sum(c.values()); exact=c['typed']+c['pencil']
    print('words', total)
    print('read exactly', exact, '(typed copies alone %d, with the pencil copy %d)'%(c['typed'],c['pencil']))
    print('read with marked letters', c['marked'])
    print('unread', c['unread'])
    print('words read', exact+c['marked'])
if __name__=='__main__': main(sys.argv[1] if len(sys.argv)>1 else 'reading.txt')
