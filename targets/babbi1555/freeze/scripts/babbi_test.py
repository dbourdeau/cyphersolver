"""Held-out test of the frozen Babbi table on 444 c. 127 (run once, after the freeze)."""
import sys,json,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import babbi_lib as B
R=B.ROOT
table=json.load(open(os.path.join(R,'babbi/table_frozen.json')))['table']
page=sys.argv[1] if len(sys.argv)>1 else 'S_444_127'
lines=B.decode_page(os.path.join(R,'transcripts',page+'.txt'),table)
W,cov,n,words=B.page_score(lines)
long_words=[w for w in words if len(w)>=3]
txt=''.join(lines); q=txt.count('?')
slip=open(os.path.join(R,'babbi/slip_444_126_reading.txt')).read()
slip=''.join(l for l in slip.splitlines() if not l.startswith('#'))
import re; slip=re.sub(r'\[del:[^\]]*\]','',slip); slip=re.sub(r'\[\?\]','',slip).replace('[','').replace(']','')
S=B.similarity(txt,slip) if page=='S_444_127' else None
ctrl=[];ctrlS=[]
for t in B.shuffled_tables(table,1000):
    l2=B.decode_page(os.path.join(R,'transcripts',page+'.txt'),t)
    ctrl.append(B.page_score(l2)[0])
    if S is not None: ctrlS.append(B.similarity(''.join(l2),slip))
ctrl.sort(); mx=ctrl[-1]; p999=ctrl[998]
print('page',page); print('decode:'); [print('  ',l) for l in lines]
print('word share W = %.3f (%d of %d letters); unknown symbols %d; words of 3+ letters %d'%(W,cov,n,q,len(long_words)))
print('controls (1000 shuffled tables): max %.3f, 99.9th pct %.3f, mean %.3f'%(mx,p999,sum(ctrl)/1000))
if S is not None:
    ctrlS.sort(); print('secondary: similarity to slip 126 = %.3f; controls max %.3f mean %.3f'%(S,ctrlS[-1],sum(ctrlS)/1000))
passed = W>=0.70 and W>mx
print('PASS' if passed else 'FAIL', '(rule: W >= 0.70 and W above the maximum of the 1000 controls)')
print('words:',' '.join(words))
