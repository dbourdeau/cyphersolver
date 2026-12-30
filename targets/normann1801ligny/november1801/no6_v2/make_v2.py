"""Applies corrections.tsv to the hashed first copy and writes Nr6-chiffre-v2.txt. usage, from this folder: python3 make_v2.py"""
import csv
src='../no6_no7/frozen/Nr6-chiffre.txt'
fix={}
for r in csv.DictReader(open('corrections.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE): fix.setdefault(r['place'],[]).append(r)
out=['# No 6, cipher, version 2: the first copy (../no6_no7/frozen/Nr6-chiffre.txt) with corrections.tsv applied. {ju} = letters written in clear inside a ciphered word.']
page='';n=0;done=0
for l in open(src,encoding='utf8').read().splitlines():
    if l.startswith('## '): page=l.split()[2];n=0
    elif l.strip() and l[0]!='#':
        n+=1
        for r in fix.pop(f'{page}.{n}',[]):
            assert l.count(r['first_copy'])==1,(page,n,r['first_copy'],l)
            l=l.replace(r['first_copy'],r['version_2']);done+=1
    out.append(l)
assert not fix,list(fix)
open('Nr6-chiffre-v2.txt','w',encoding='utf8').write('\n'.join(out)+'\n')
print(done,'corrections applied')
