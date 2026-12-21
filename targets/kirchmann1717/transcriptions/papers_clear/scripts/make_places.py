"""make_places.py: the places that differ in more than spacing, unlabelled, order of the two variants fixed by seed 20261221. The judge of a page is the helper that did not read it."""
import csv,random,re
from pathlib import Path
R=Path(__file__).resolve().parent.parent; random.seed(20261221)
rows=[]
for r in csv.DictReader(open(R/'collate/PLACES.tsv'),delimiter='\t',quoting=csv.QUOTE_NONE):
    s=lambda x:re.sub(r'[\s._:/~-]','',x.replace('m̄','mm'))
    if s(r['A']).lower()==s(r['B']).lower(): continue
    if r['page']=='0107R' and r['line']=='1' or r['page'] in('0099R','0094L') and not r['A']: continue  # a heading / number / catchword that one reader put on line 0
    if r['page'] in('0066L','0066R') and 'Göertz' in r['before']+r['after']+r['B'] or '^Le' in r['B']: continue
    rows.append([r['id'],r['page'],r['line'],'text: '+r['before'],r['A'],r['B'],r['after'],{'B1':'B2','B2':'B1'}[r['reader']]])
X=[('C01','0095L','1','cipher number 2 of the line, after 58','13','23','et alors','B2'),
('C02','0095L','2','cipher number between "Là dessus" and "se prit à rire" (heavily struck)','241','341','','B2'),
('C03','0095L','4','struck after "projets", before 66','le 63, deleted by the writer','63 only, struck','66 59','B2'),
('C04','0095R','14','cipher number between "de" and "que celle de S.M."','read it yourself','','','B2'),
('C05','0096L','1','cipher number at the head of the page','207','read it yourself if not 207','','B2'),
('C06','0096R','3','last number of the line, before "et sur tout"','60','61','','B2'),
('C07','0096R','7','cipher number 6 of the line, after 84','90','96','31','B2'),
('C08','0096R','7','cipher number 10 of the line, after 86 22','211','24','86 47','B2'),
('C09','0096R','12','cipher number 2 of the line, after 212','99','95','41 22','B2'),
('G01','0110R','1','gloss over the line, right','qu il chez vous','qui il chez vous','','B1'),
('G02','0110R','5','gloss over the line, left','dore les','core les','','B1'),
('G03','0110R','8','gloss over the line, right','et s il y a quelqu un','et si il y a quelcun','','B1'),
('G04','0110R','19','gloss over the line, left','arouillan','read it yourself','','B1'),
('G05','0110R','29','gloss over the line, left','aucune in','read it yourself','','B1'),
('G06','0056R','25','gloss over the line, left','puils roit','quil croit','','B1'),
('G07','0056R','30','gloss over the line, right','etaire de','e faire de','','B1'),
('G08','0058L','1','gloss over the line','cles plus','lies plus','','B1'),
('G09','0107R','17','gloss over the numbers after "Mr."','voithwort','read it yourself','','B1')]
rows+=[list(x) for x in X]; key=[]
for j in('B1','B2'):
    o=open(R/f'settle/PLACES_for_{j}.tsv','w'); o.write('id\tpage\tline\tplace\tvariant_1\tvariant_2\tafter\n')
    for r in rows:
        if r[7]!=j: continue
        a,b=r[4],r[5]; sw='read it' not in a+b and random.random()<.5
        key.append((r[0],'BA' if sw else 'AB')); 
        if sw:a,b=b,a
        o.write('\t'.join([r[0],r[1],r[2],r[3],a or '(nothing here)',b or '(nothing here)',r[6]])+'\n')
    o.close()
open(R/'settle/KEY_order.tsv','w').write(''.join('\t'.join(k)+'\n' for k in key))
