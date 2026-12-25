"""Write key.tsv: letters derived from the glosses (verification/derive.py) plus values inferred from the 1655 letters."""
import sys, os
H=os.path.dirname(os.path.abspath(__file__)); V=os.path.join(H,'verification'); sys.path.insert(0,V)
from derive import runs, table
a=table(runs(os.path.join(V,'copy_A.tsv'))); g=table(runs(os.path.join(V,'copy_agreed.tsv')))
note={7:'one gloss "aen" has 7 where e is expected (copy A: 5 7 54)',82:'the second copy reads 12, not 82, in "te" (view 0027); 12 = e fits the letters of 1655',37:'conflict: "haer" (view 0027) gives h, but "minister" in the letter of 19 Nov 1655 needs i'}
rows=[]
for n in a:
    l,c=a[n].most_common(1)[0]
    tier='gloss, both copies' if n in g else 'gloss, one copy only'
    rows.append((n,l,tier,f'{c} time(s) in copy A'+('; '+note[n] if n in note else '')))
inf={8:('e','Beverningk, ordre'),13:('b','Beverningk'),45:('k','Beverningk'),4:('c','credentiael'),19:('d','credentiael, ordre'),36:('l','credentiael'),77:('s','minister, self'),12:('e','minister'),63:('o','ordre, om'),64:('r','ordre'),40:('l','self'),38:('l','Slezer'),99:('z','Slezer'),29:('g','gaen')}
prob={1:('a','nae(r)'),89:('v','a guess from its place in the alphabet, between 83 v and 91 v')}
for n,(l,w) in inf.items(): rows.append((n,l,'inferred from the 1655 letters',w))
for n,(l,w) in prob.items(): rows.append((n,l,'probable',w))
codes=[(100,'de Prins van Oraigne','gloss','view 0016; doubtful figures in copy A'),(103,'Princesse Royale','gloss','view 0024'),(151,'interest','gloss','view 0016'),(153,"d'alliancie",'gloss','view 0016'),(155,'de commercie','probable','view 0026; copy B'),(162,'Ligue offensive ende defensive','gloss','view 0021; gloss partly read, words from the printed clear text'),(163,'alliancie defensive','gloss','views 0016, 0026'),
(186,'Engelandt','gloss','views 0021, 0026'),(188,'Engelandt?','probable','not glossed; stands next to 186, and "naer 188 te gaen" fits'),(190,'de Protector','gloss','views 0009, 0010, 0016, 0023, 0026'),(192,'de Protector','probable','view 0009; copy B reads 182'),
(204,'Thurloe','gloss','views 0010, 0024; copy B reads 209 on 0010'),(206,'Thurloe','gloss','views 0016, 0024'),(208,'Thurloe','gloss','views 0010, 0016'),(269,'ambassade, ambassadeur','gloss','views 0015, 0020; exact form doubtful'),(292,'Sweden','gloss','views 0021, 0026'),(293,'de Coninck van Sweden','gloss','views 0020, 0026'),(295,'de Coninck van Sweden','gloss','view 0020'),
(300,'Coyet','gloss','view 0006; also in the printed clear text (verification/print_check.tsv)'),(301,'Bonde','gloss','view 0006'),(325,'Coningsbergh','gloss','view 0019'),(342,'Slezer','gloss','views 0009, 0015, 0019; gloss hard to read, name from the printed clear text (verification/print_check.tsv)'),(343,'Brandenburg','gloss','views 0015, 0016, 0019; once "de Ch. van Brandenb."'),(345,'de Cheurvorst van Brandenburg','gloss','views 0016, 0019'),
(350,'de geunieerde Provincien','gloss','views 0026, 0027'),(353,'de geunieerde Provincien','gloss','view 0026'),(355,'Staten Generael','gloss','view 0015; also in the printed clear text (verification/print_check.tsv)'),(365,'Coningsbergen','gloss','view 0027; word from the printed clear text; the number is doubtful (copy B: 358)'),(389,'Hollandt','gloss','view 0016'),(413,'de Secretaris [...]','gloss','view 0016; the margin corrects a word to 423'),(423,'welgeintentioneerden','gloss','view 0016, margin; also in the printed clear text'),(435,'de Heer van Beverningk','gloss','views 0010, 0027'),
(523,'de Cardinael Mazarin','gloss','view 0028'),(564,"'t huys van Oostenrijck",'gloss','view 0021 and inv. 1663 view 0006; copy B less sure'),(566,'Denemarcken','gloss','views 0016, 0021, 0026'),(583,'Portugael','gloss','view 0016')]
rows+=codes
with open(os.path.join(H,'key.tsv'),'w',encoding='utf-8') as f:
    f.write('group\tvalue\ttier\tbasis\n')
    for r in sorted(rows): f.write('\t'.join(map(str,r))+'\n')
print(len(a),'letters from glosses,',len(g),'in both copies;',len(inf),'inferred;',len(prob),'probable;',len(codes),'names and words')
