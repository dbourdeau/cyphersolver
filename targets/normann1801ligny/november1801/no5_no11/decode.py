"""Group by group decoding, no interpretation. usage: python3 decode.py cipher.txt key.tsv
letters of numbers run on, code words in [ ], a null is dropped, a group without a value is shown as <group>, words in clear in { }."""
import sys
from groups import groups
NULL=('ba','bb','ca','ql','rs')
def load(p): return {l.split('\t')[0]:l.split('\t')[2] for l in open(p,encoding='utf8').read().splitlines()[1:]}
if __name__=='__main__':
    key=load(sys.argv[2]); line=None; o=[]
    for p,g,k,d in groups(sys.argv[1]):
        if p!=line: o.append(f'\n{p}\t'); line=p
        if k!='g': o.append(' {'+g+'} '); continue
        if g in key: v=key[g]; o.append(v if g.isdigit() else f'[{v}]' if v else '')
        elif len(g)==3 and g[:2] in NULL: pass
        else: o.append(f'<{g}>')
    print(''.join(o).strip())
