"""export_B.py KEY OUT: key_B_v3 in tools/holdout format: S and P values; punctuation groups 70, 75, 78 and the null range
776-999 (rule of scorer_B.py) as nulls. T and N rows are left out (= no value)."""
import sys
out=['# S and P values of key_B_v3.tsv (Malcolm McBratney, targets/jablonowski1791); empty value = null (70, 75, 78, 776-999)'];seen=set()
for l in open(sys.argv[1],encoding='utf-8'):
    if l[0]=='#' or l.startswith('code\t'): continue
    c=l.rstrip('\n').split('\t')
    if c[2] in 'SP' and c[1] and not(c[0].isdigit() and (int(c[0]) in(70,75,78) or 776<=int(c[0])<=999)): out.append(c[0]+'\t'+c[1]); seen.add(c[0])
out+=[f'{n}\t' for n in [70,75,78,*range(776,1000)]]
open(sys.argv[2],'w').write('\n'.join(out)+'\n'); print(len(seen),'S/P values')
