"""Build work/key_book2_mssEC47.tsv (whole Book No. 2, two independent readings) from reader2_book2.tsv + settled places."""
import csv
rows=list(csv.DictReader(open('reader2_book2.tsv'),delimiter='\t'))
# settled on image 585: pencil ticks tie each of these words to the entry one line lower
SHIFT={'Radical':'Officer','Religeon':'Operations','Repeat':'Order','Revenge':'Occupy','Slumber':'Operate'}
NOTE='meaning stands one line lower on this leaf, tied to the word by a pencil tick; the second copy (mssEC 48, image 633) writes the pair on one line'
FROM48={'Presume':('Holly','first copy blotted; second copy (image 633) reads Holly'),'Augusta':('Crook G','first copy writes the initial like S; second copy (image 632) G'),'Flag':('Action','first copy looks like Acton; second copy (image 633) reads Action'),'Telegraph':('Withdraw-n-ing','n-ing from the second copy (image 634)'),'Astonish':('Fricks Gap','second copy (image 632) reads Fricks')}
out=[]
for r in rows:
    for w,m in ((r['left_word'],r['left_meaning']),(r['right_word'],r['right_meaning'])):
        if not w or w=='(blank)' or m in('','(blank)'): continue
        n=r['note'] or ''
        if w in SHIFT and r['page']=='25B': m=SHIFT[w]; n=NOTE
        if w=='Spring': m='In the mean time'
        if w in FROM48 and r['page'] in('25A','25C','27','29','30'): m,n=FROM48[w]
        out.append([w,m.rstrip('?').strip(),r['page'],r['image'],n])
out.append(['Preserve','Halt-ed-ing','48:supplement','633','only in the second copy (mssEC 48)'])
out.append(['Produce','Hold-ed-ing','48:supplement','633','only in the second copy (mssEC 48)'])
with open('work/key_book2_mssEC47.tsv','w') as f:
    f.write('word\tmeaning\tpage\timage\tnote\n')
    for o in out: f.write('\t'.join(o)+'\n')
print(len(out))
