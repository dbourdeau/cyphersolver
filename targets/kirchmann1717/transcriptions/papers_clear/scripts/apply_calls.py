"""apply_calls.py: settled pages = reading A with the settlement calls applied (RULE_PAPERS.md points 4 and 5). Each edit names its place;
every edit must match exactly once, else the script stops. Equal stretches and places that differ in spacing only keep A's spelling."""
from pathlib import Path
R=Path(__file__).resolve().parent.parent; O=R/'settled'; O.mkdir(exist_ok=True)
E=[ # id(s), page, line, reading A, settled
('P003','0045L','8','putain','pulain'),
('P007','0045L','14','servitr','servit.'),
('P013','0055L','5','Brunswig','Brunsvvig'),
('P014','0055L','6','non pas comme','non [del: pas] comme'),
('P015','0055L','11','Brunswig','Brunsvvig'),
('P018','0055R','2','Hetteler','Stetteler'),
('P028','0067L','18','aiggris','aiggri[?]'),
('P030','0081La','6','referendum','[del: 4.] referendum'),
('P031','0081La','13','5. De','[del: 5.] 5. De'),
('P034','0081Lb','3','juste','{juste|jusste}'),
('P035','0081Lb','5','ad','id'),
('P036','0081Lb','15','sur tout','sour tout'),
('P065','0107R','17','19me','19ce'),
('P066','0108L','4','AM','{AM|ECM}'),
('P069','0110L','7','mentation de','mentation des'),
('P037','0084R','13','# pour','# NB. # pour'),
('P043','0097L','9','servitr','servit'),
('P043b','0097L','10','Manteuffel','EManteuffel'),
('P046','0099R','9','26ten','26r.'),
('P049','0100L','17','Cuyavie','Cujavie'),
('P056','0102R','11','jours','jour'),
('P057','0103L','18','[del: H]','[del: ?]'),
('R01','0109R','0','[del: [?]]','[del: [?] [?] [?]]'),
('R02','0109R','10','[del: H. H.] #','[del: H. H.] # [above the line: du Czar]'),
('R03','0109R','21','quelques fois','quelquesfois'),
('C03','0095L','4','projets #','projets [del: le 63] #'),
]
pages={f.stem:[l.rstrip('\n').split('\t') for l in open(f,encoding='utf-8')] for f in sorted((R/'A').glob('0*.tsv'))}
for i,p,ln,a,b in E:
    hit=[x for x in pages[p] if x[1]==ln and x[2].count(a)==1]
    assert len(hit)==1,(i,p,ln,a,[x for x in pages[p] if x[1]==ln])
    hit[0][2]=hit[0][2].replace(a,b)
for p,x in pages.items(): (O/f'{p}.tsv').write_text(''.join('\t'.join(y)+'\n' for y in x),encoding='utf-8')
print(len(pages),'pages',len(E),'edits')
