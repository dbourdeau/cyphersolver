"""Replay the figure units and check each accepted span against the cipher and print."""
import csv
import json
import math
import re
import unicodedata
from pathlib import Path

root=Path(__file__).resolve().parent
def rows(name):
    with (root/name).open() as f:
        return list(csv.DictReader(f,delimiter='\t'))
def fold(word):
    text=unicodedata.normalize('NFD',word.lower()).replace('v','u').replace('j','i')
    return re.sub('[^a-z]','',text)
def figure_only_groups(row, probabilities):
    """Most probable partition using figure frequencies from the training side."""
    for piece in re.split(r'(\d\d0\^|0\^|\?)',row):
        if not piece:
            continue
        if '^' in piece or piece=='?':
            yield piece
            continue
        n=len(piece)
        best=[float('-inf')]*n+[0.]
        chosen=['']*n
        for i in reversed(range(n)):
            candidates=[]
            if piece[i] in '07':
                candidates.append(piece[i])
            if i+2<=n:
                candidates.append(piece[i:i+2])
            candidates.append('!'+piece[i])
            for code in candidates:
                j=i+(1 if code.startswith('!') else len(code))
                score=math.log(probabilities.get(code,1e-6))+best[j]
                if score>best[i]:
                    best[i],chosen[i]=score,code
        i=0
        while i<n:
            code=chosen[i]
            i+=1 if code.startswith('!') else len(code)
            yield '?' if code.startswith('!') else code

key={r['code']:r['value'] for r in rows('key.tsv')}
fit=json.loads((root/'fit.json').read_text())
assert key==fit['mapping']
alltext=''
edges={}
raw=rows('transcription.tsv')
segments=rows('segmentation.tsv')
literal=rows('decryption.tsv')
for src,seg,d in zip(raw,segments,literal,strict=True):
    where=(src['folio'],int(src['line']))
    assert where==(seg['folio'],int(seg['line']))==(d['folio'],int(d['line']))
    codes=seg['groups'].split()
    assert ''.join(codes)==src['figures']
    assert ''.join(key.get(c,'['+c+']') for c in codes)==d['frozen_key_with_language_guided_boundaries']
    alternative=figure_only_groups(src['figures'],fit['em07_probability'])
    assert ''.join(key.get(c,'['+c+']') for c in alternative)==d['same_key_with_cipher_only_boundaries']
    digit=0
    for c in codes:
        n=len(c.replace('^',''))
        edges[(*where,digit+1,'start')]=len(alltext)
        alltext+=key.get(c,'?')
        digit+=n
        edges[(*where,digit,'end')]=len(alltext)
def position(coord,side):
    pg,line,g=coord.split('.')
    return edges[(pg,int(line),int(g),side)]
assert len(raw)==84 and sum(len(s['figures'].replace('^','')) for s in raw)==5450
assert sum(s['figures'].count('?') for s in raw)==27
edition=' '.join(line for line in (root/'edition_it.md').read_text().splitlines() if not line.startswith('#'))
edition=fold(edition)
spans=rows('strict_passages.tsv')
secure=reserved=0
prev=-1
for s in spans:
    begin=s['begin_folio_line_figure'];end=s['end_folio_line_figure']
    text=s['manuscript_letter_stream_with_spaces']
    n=len(text.split())
    assert n==int(s['strict_words']) and n>=3
    chars=text.replace(' ','')
    assert alltext[position(begin,'start'):position(end,'end')]==chars
    at=edition.index(chars,prev+1)
    prev=at+len(chars)-1
    secure+=n
    if begin.startswith('87') and end.startswith('87'): reserved+=n
assert (len(spans),secure,reserved)==(21,90,23)
assert all(v['observed']>v['maximum'] for v in json.loads((root/'controls.json').read_text())['sealed_87rv'].values())
print(f'84 manuscript lines replay. {secure} words in {len(spans)} ordered edition matches; {reserved} in wholly reserved spans.')
