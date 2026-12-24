"""audit_v4.py (run in lot4/): key B v4 from key/strict_audit_v4.tsv (output of Malcolm McBratney's em_align_ab.py and build_key.py, unchanged, on his 18 training files plus
training/pairs_1788-1792.txt). His audit makes T every S/P value off the longest alphabetical run of its section. With twice as many values the code proves alphabetical only roughly
(lettered variants and near neighbours change places) and that audit rejects values such as 493 = se (142 of 148 places). Two changes, fixed before any test page was decoded:
 1. a value off the run that meets the S rule (3 places, 2 passages, share 0.6) keeps S when its first letter is one the section allows (table SECT of em_align_ab.py); otherwise, and for P values, T as before;
 2. a code that was S or P in key B v3 keeps its v3 status when its commonest value is still the same.
Rows whose code carries a doubt mark are dropped."""
import re,sys
src=open('../../jablonowski1791/scripts/em_align_ab.py').read(); SECT=eval(re.search(r'SECT=(\[.*?\)\])',src,re.S)[1])
def allowed(n): return ''.join(L for lo,hi,L in SECT if lo<=n<=hi)
f=lambda v:v[0].replace('j','i').replace('v','u')
v3={c[0]:c for c in (l.rstrip('\n').split('\t') for l in open('../../jablonowski1791/key/key_B_v3.tsv',encoding='utf-8')) if len(c)>2}
out=[];cnt={};n1=n2=0
for l in open('key/strict_audit_v4.tsv'):
    c=l.rstrip('\n').split('\t')
    if c[0]=='code': out.append('code\tvalue\tstatus\tn_seen\tn_modal\tn_units_modal\tother_values\taudit\tin_v3'); continue
    if '?' in c[0]: continue
    o=v3.get(c[0]); N=int(c[0].split('_')[0])
    if c[7]=='off':
        A=allowed(N).replace('j','i').replace('v','u'); s,m,u=int(c[3]),int(c[4]),int(c[5])
        if m>=3 and u>=2 and m/s>=.6 and A and f(c[1]) in A: c[2]='S'; c[7]='off, kept (rule 1)'; n1+=1
    if o and o[2] in('S','P') and o[1]==c[1] and c[2] not in('S','P'): c[2]=o[2]; c[7]='kept from v3 (rule 2)'; n2+=1
    cnt[c[2]]=cnt.get(c[2],0)+1; out.append('\t'.join(c+[f'{o[1]}/{o[2]}' if o else '-']))
open('key/key_B_v4.tsv','w').write('\n'.join(out)+'\n'); print(cnt,'total',sum(cnt.values()),'rule 1:',n1,'rule 2:',n2)
