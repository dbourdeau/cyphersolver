"""Run from the repository root with python docs/_replay.py hyde1818 --check.
A bare run of this file checks the transcription, positional table, lookup output and statistical pairs.
"""
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
SOURCES = dict(key='key.tsv', transcription='transcription.txt', reading='reading_fr.md')

def text(filename):
    return (HERE / filename).read_text(encoding='utf-8')

def rows(filename):
    return list(csv.DictReader(text(filename).splitlines(), delimiter='\t'))

def body():
    return [s for s in text('transcription.txt').splitlines() if s and not s.startswith('#')]

def mechanical():
    key = {r['group']:r['value'] for r in rows(SOURCES['key'])}
    assert len(key)==len(rows(SOURCES['key']))
    all_units, decoded, pairs = [], [], []
    for line in body():
        words = []
        for tok in line.split():
            if re.fullmatch(r'\d+\??',tok):
                n=tok.rstrip('?')
                v=key.get(n)
                pairs.append((n,v or '?'))
                words.append([(n,v)])
            else:
                words.append([(None,tok)])
        decoded.append(' '.join(w[0][1] or '[…]' for w in words))
        all_units.extend(words)
    assert decoded==[s for s in text('decryption.txt').splitlines() if s and not s.startswith('#')]
    assert pairs==[tuple(x.split('\t')) for x in text('validation.tsv').splitlines() if not x.startswith('#')]
    assert [x for x,v in pairs]==text('numbers.txt').split()
    G=rows('groups.tsv')
    assert [r['ink'] for r in G]==[s for line in body() for s in line.split() if s[0].isdigit()]
    assert [(r['ink'].rstrip('?'),r['raw_value']) for r in G]==pairs
    assert len(G)==169 and [r['image'] for r in G]==['089L']*59+['092R']*110
    assert G[59]['ink']=='1069' and G[148]['ink']=='688'
    assert [r['ink'] for r in G if r['claim']=='unread']==['126','17','1042','685?','921?','1056?']
    # Respect the end of the extant decipherment. Do not align its last word with
    # any of the five groups beyond it, even if that costs fewer edits.
    return [('6155',all_units[:-5]), ('after f. 86',all_units[-5:])]

def reading():
    s=text(SOURCES['reading']).split('## Reading\n',1)[1].split('\n## Notes',1)[0].strip()
    assert s.count('⟦')==s.count('⟧')==8
    clear=' '.join(re.sub('⟦.*?⟧',' ',s,flags=re.S).replace('’',"'").split())
    assert clear==' '.join(t for l in body() for t in l.split() if not t[0].isdigit())
    main, gap = s.rsplit(' ',1)
    assert gap=='[…]⟧' and main.endswith('[incontestable]')
    return {'6155':main, 'after f. 86':gap}

if __name__=='__main__':
    mechanical()
    print('Body, key output, statistical pairs and clear words agree.' if reading() else '')
