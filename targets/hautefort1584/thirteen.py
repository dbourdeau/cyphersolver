"""Test single-word expansions of the three occurrences of 13."""
from collections import Counter
from pathlib import Path
import re
import sys
import unicodedata

from code_context import KEYS, streams


def cipher():
    data = list(streams())
    sites = []
    for i,(hand,loc,s) in enumerate(data):
        if s != '13':
            continue
        sites.append(loc)
        print(loc, ''.join(KEYS[hand].get(t,'['+t+']') for _,_,t in data[i-3:i+11]))
    assert sites == [('f158r','22',4), ('f158r','24',6), ('f209v','04',25)]
    for hand in (0,1):
        seq = [(loc,s) for h,loc,s in data if h==hand]
        key = dict(KEYS[hand])
        if hand == 1:
            key['gamma'] = 'm'
        text = ''.join(key[s] if len(key.get(s,'')) == 1 else '?' for _,s in seq)
        for m in re.finditer('compa(?:ig?|g)nie|amitie|nostre|uostre',text):
            print(seq[m.start()][0],text[m.start()-5:m.end()+2])


def contexts(file):
    raw = unicodedata.normalize('NFD',file.read_text().lower())
    words = re.findall('[a-z]+',''.join(c for c in raw if not unicodedata.combining(c)).replace('y','i'))
    data = [Counter() for _ in range(5)]
    for i,w in enumerate(words):
        if i<3:
            continue
        a,b,c = words[i-3:i]
        if w in ('compagnie','compaignie'):
            data[0][c]+=1
            if c in ('dite','dicte'):
                data[1][b]+=1
                if a=='de':
                    data[4][b]+=1
            if b=='sur':
                data[3][c]+=1
        if w=='amitie' and b=='en':
            data[2][c]+=1
    return data


def report(rows):
    a,b,c,d,e = [sum(group,Counter()) for group in zip(*rows)]
    print('short', sorted(a.keys() & b.keys() & c.keys()),
          'with sur and de', sorted(d.keys() & e.keys() & c.keys()))
    for w in ('sa','bonne','nostre','vostre','la','son','mon'):
        print(w, *(counts[w] for counts in (a,b,c,d,e)))


if __name__=='__main__':
    cipher()
    paths = sorted(Path(sys.argv[1]).glob('*henr_djvu.txt'))
    assert len(paths)==5
    rows = [contexts(file) for file in paths]
    report(rows)
    for i,p in enumerate(paths):
        print('omitting',p.name)
        report(rows[:i]+rows[i+1:])
