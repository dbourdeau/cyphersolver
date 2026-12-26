"""Builds key_additions_001.tsv and align_001_front.tsv from the corrected front of 001 and our values, scores groups_001.txt under the same keys,
and counts the places of Dudout's 20 values (F4). Made after F1-F3; a product, not a measurement. Run from targets/deboli1791."""
import sys
sys.path.insert(0,'verification_kubafracek/001_front'); from front import *
P2={'483':'kra','1490':'tz'}
P1='''1448 ten|2075 Bułhakow|1395 swe|1127 Pana|1236 Polski|288 handl|1243 Potocki|1039a ścią|992 odda|1842 Niedzielę|1812 21|1813 22|801 nadto|434a liśmy|1381a star|1387b str|2154 czas|659 łe|1478 Tur|75 dwor|256 godziny|1354 siebie|1147 pisany|1194 powieść|1061 oznaymuie|980 obowiąz|1893 at|1277 ratyfikacyą|1914 aią|1058 owi|765 może|193 form|1621a ny|1296 rozumi|1296a rozum|921 niepotrzeba|1750 żny|2117 chociaż|1480a trwa|1474 tryb|1995 bałamuctw|1756 zupełn|2067 Berlinem|1925a aliści|1519 usz|755 morze|81 dzieli|1111 pru|1451 teraznieysz|1491 trudności|731 między|1297 rozkaz|403 iednak|1014 okoliczności'''
P1=dict(x.split(' ') for x in P1.split('|'))
A,K,N=key_a(),key_k4(),key_new()
def fix():
    G=[list(x) for x in cipher()]
    for l in open(D+'corrections_001.tsv',encoding='utf8'):
        if l[0]=='#':continue
        ln,n,o,w,_=l.split('\t',4)
        i=[k for k,(a,g) in enumerate(G) if a==ln and g==o][int(n)-1];G[i][1]=w
    return [tuple(x) for x in G]
G=fix()[:626];C=clean(D+'clear_088.txt')
X={**P1,**P2}
vs=[val(g,(X,N,A,K)) for _,g in G];_,sp=al(vs,C,False)
print(score(vs,sp,C))
for g,v in {**P2,**P1}.items():
    o=[(i,C[sp[i][0]:sum(sp[i])]) for i in range(626) if G[i][1].replace('_u','')==g]
    old=lambda k:k.get(g,'-')
    print(g,v,'|',old(N),old(A),old(K),'|',o)
print(' '.join(f'{i}:{G[i][1]}={C[sp[i][0]:sum(sp[i])]}<{vs[i][1:]}>' for i in range(626) if vs[i]!='P' and C[sp[i][0]:sum(sp[i])]!=vs[i][1:]))
drop={'403','1395','1756','1296','2117','1750','921','1147'}
rows=[]
def ev(g):
    return [(i,G[i][0],C[sp[i][0]:sum(sp[i])]) for i in range(626) if G[i][1].replace('_u','')==g]
extra={'483':'002 (0009L L11) kra in Rozenkrantz, read on the image; key K4 12 of 13; Dudout 001:1119, 1171. The value iednak of the old table comes from 032 (0158 last line), where the image has 403 (= iednak in K4), not 483',
'1490':'002 (0009L L11); 032 Schultz, Goltz (2), Potzdamie (clear Poczdamie); 039 Goltz; 045 Goltz. The value by comes from 002, where the image has 1990 at all 7 places (1990 = by, K4 79 of 79)',
'1448':'K4 also ten 14; the value u belongs to 1498 (4 for 9 in the older transcriptions)','1127':'Pana Burka (3), P. Burke (abbreviated in the clear), Pani-ą','1236':'whole word, any case; 019 has it for Polsk-',
'1812':'date "21." in the clear, no letters compared','1813':'date "22." in the clear, no letters compared','801':'K4 also nadto 1; follows 800 = nad; the old value was marked [?]','2154':'czasu in the clear; K4 has czas and parts of it',
'1381a':'po-star-emu','1387b':'Dnie-str-u','434a':'mie-liśmy, the same pair 734c 434a as in 019','1478':'Tur-ka-mi; K4 pairs have turcy 1, turk 1','75':'Dwor-y'}
order=['483','1490']+[g for g in P1 if g not in drop]
with open(D+'key_additions_001.tsv','w',encoding='utf8',newline='\n') as f:
    f.write('# Values added for code A, 25 Dec 2026, beside key_additions_019.tsv (unchanged). They come before the older keys. class: pair2 = the clear letters stand at two or\n# more places of the front of 001 (groups 0-625, ZbPop 421 item 088); pair1 = at one place, weaker; series = the run of numbers 1791 + n (1792 = 1 ... 1812 = 21,\n# 1813 = 22 here; 1815 = 24, 1816 = 25, 1820 = 29 in K4), not seen in a pair. Places are token numbers of 001 from 0 and lines of our transcription.\ngroup\tvalue\tclass\tcount\tplaces in 001\tolder values (key A; K4)\tnote\n')
    for g in order:
        e=ev(g); v=(P2|P1)[g]
        f.write('\t'.join([g,v,'pair2' if len(e)>1 else 'pair1',str(len(e)),'; '.join(f'{i} ({l})' for i,l,_ in e),(A.get(g,'-')+'; '+K.get(g,'-')),extra.get(g,'')])+'\n')
    for g,v in (('1811','20'),('1814','23'),('1816','25')): f.write(f'{g}\t{v}\tseries\t0\t-\t{A.get(g,"-")}; {K.get(g,"-")}\t{"also 25 in K4 (1 place)" if g=="1816" else ""}\n')
with open(D+'align_001_front.tsv','w',encoding='utf8',newline='\n') as f:
    f.write('# Groups 0-625 of 001 (corrected) with the clear letters of item 088, normalised (no diacritics, y and j as i). Made with the additions, so not independent.\n# token\tline\tgroup\tclear letters\tvalue used\tstatus\n')
    for i,(l,g) in enumerate(G):
        t=C[sp[i][0]:sum(sp[i])];v=vs[i]
        f.write('\t'.join([str(i),l,g,t,'' if v=='P' else v[1:], 'punct' if v=='P' else 'exact' if v[1:]==t else 'number' if g in('1812','1813') else 'differs'])+'\n')
# F4: rows of the alignment above, places where the letters are Dudout's value or the older one
for l in open('verification_dudout_001/values_001_k113-114.tsv',encoding='utf8'):
    if l[0]=='#':continue
    k,g,v,o,_=l.rstrip('\n').split('\t'); e=[t for _,_,t in ev(g)]
    print('F4',g,'new',v,sum(t==v for t in e),'| older',o or '-',sum(t==o for t in e),'| all places',len(e),e)
# old transcription under the same key
O=[g for l in open('transcription/groups_001.txt',encoding='utf8') if l[0]!='#' for g in l.split()][:861]
for nme,ks in (('A',(A,)),('A+K4+N',(N,A,K)),('K4 alone',(K,))):
    for w,gg in (('blind',[g for _,g in cipher()]),('groups_001',O)):
        q=[val(g,ks) for g in gg];_,s=al(q,C,True);print(nme,w,score(q,s,C))
