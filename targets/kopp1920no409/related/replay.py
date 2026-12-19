"""Offline recheck of the fixed 23-column order and both layouts. No fitting."""
import csv, json
from pathlib import Path
from itertools import product
root=Path(__file__).resolve().parent
def text(name):return (root/name).read_text().strip()
def rows(name):
    with (root/name).open() as f:return list(csv.DictReader(f,delimiter='\t'))
rank=json.loads((root.parent/'key.json').read_text())['wire_block_for_each_plain_column_zero_based']
assert sorted(rank)==list(range(23))
def project(tape):
    permutation=sorted(range(len(tape)),key=lambda i:(rank[i%23],i))
    out=['']*len(tape)
    for index,char in zip(permutation,tape):out[index]=char
    assert ''.join(out[i] for i in permutation)==tape
    return ''.join(out)
def opts(t):
    if len(t)<5:return {t[:i]+'?'*(5-len(t))+t[i:] for i in range(len(t)+1)}
    if len(t)==6:return {t[:i]+t[i+1:] for i in range(6)}
    return {t}
def check():
    assert ''.join(''.join(r['literal_groups'].split()) for r in rows('36171-groups.tsv'))==text('36171.txt')
    assert ''.join(text('36171-cold.rows').split())==text('36171.body.txt')
    for name,file in [('earlier','36171.txt'),('cold','36171.body.txt')]:
        tape=text(file)
        assert len(tape)==170
        for e in [r for r in rows('projections.tsv') if r['edition']==name]:
            trailing={'body':'','observed-h':'H','masked-trailer-diagnostic':'?'}[e['variant']]
            assert project(tape+trailing)==e['projection']
        p=project(tape+'H')
        assert p[149]=='H'
        for row in rows('phrases.tsv'):
            assert p[int(row['start'])-1:int(row['end'])]==row[name]
        if name=='earlier':
            assert text('9018-cipher.txt')==tape+'H'
            assert text('9018-decryption.txt')==p
        print(name,'9018',p)
    raw=''.join(text('838-first.rows').split())
    assert len(raw)==250
    for r in rows('838-raw.tsv'):
        assert project(raw.rjust(int(r['length']),'?'))==r['projection']
    nulls=rows('838-controls.tsv')
    assert len(nulls)==500
    assert round(max(float(r['score']) for r in nulls if int(r['draw'])),3)==-0.250
    pair=[]
    for tag in ('first','second'):
        g=text('838-'+tag+'.rows').split()
        assert g[-1]=='OLI'
        candidates={''.join(r)+g[-1] for r in product(*(opts(t) for t in g[:-1]))}
        assert len(candidates)==500
        tests=[r for r in rows('placements.tsv') if r['edition']==tag]
        assert len(set((r['length'],r['front']) for r in tests))==105
        for r in tests:
            left=int(r['front'])
            x=r['input']
            assert len(x)==int(r['length'])
            assert x[:left]=='?'*left and x[left:left+253] in candidates
            assert x[left+253:]=='?'*int(r['back'])
            assert project(x)==r['output']
        best=max(tests,key=lambda r:float(r['score']))
        assert (best['length'],best['front'],best['ties'])==('273','20','1')
        if tag=='first':
            assert text('838-cipher.txt')==best['input']
            assert text('838-decryption.txt')==best['output']
        pair.append(best['output'])
        print(tag,'838',best['score'],best['output'])
    both=[(a,b) for a,b in zip(*pair) if '?' not in (a,b)]
    assert (sum(a==b for a,b in both),len(both))==(231,238)
    print('Both 838 editions agree at 231/238 jointly legible positions')
    for r in rows('cold-spans.tsv'):
        assert pair[0][int(r['start'])-1:int(r['end'])]==r['projection']
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    check()
