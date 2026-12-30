"""Rebuilds transcription.txt, decryption.txt and words.tsv in memory from the frozen files of verification/frozen (the four
copies, the agreed numbers, the two readers' word lists) and compares them with the committed files. Writes nothing.
Rule for a word: sure only when both readers have it sure and identical; otherwise the more cautious of the two classes.

    python targets/escobedo1869div3b/verification/check_texts.py
"""
import re,csv,sys,collections,os
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); V=D+'/verification/frozen/'
def w(name,s):
    print(name,'same as rebuilt:',open(os.path.join(D,name),encoding='utf8',newline='').read()==s)
K={}
for l in open(D+'/key.tsv',encoding='utf8'):
    if l[0]=='#' or l.startswith('cipher'):continue
    a,b=l.split('\t')[:2];K[a]=b
# --- letters
LET=[('1','v2p131','Teodoro Corella, Orcasitas, 28 December 1868','vol. 2 p. 131',['v2_p131'],'D1'),
('2','v3p050','López (initial read as J.), place uncertain, 13 January 1869','vol. 3 p. 50',['v3_p050'],'D2'),
('3','v3p053','Juan López, no place or date on the page','vol. 3 p. 53',['v3_p053'],'D3'),
('4','v3p081','Juan N. Cortina, Padilla, 15 March 1869','vol. 3 pp. 81-82',['v3_p081','v3_p082'],'D4'),
('5','v3p168','Padilla, 30 January 1869 (signature not on p. 168)','vol. 3 pp. 168-169',['v3_p168','v3_p169'],'D5'),
('6','v3p171','Juan N. Cortina, Padilla, 11 March 1869','vol. 3 p. 171',['v3_p171'],'D6'),
('7','v3p289','Juan López, Tampico, month torn (May or March), year not on the page','vol. 3 p. 289 (signed on p. 290)',['v3_p289'],'D7'),
('8','v3p303','P. Martínez, C. Victoria, 13 February 1869','vol. 3 p. 303',['v3_p303'],'D8'),
('9','v3p325','Juan López, Tampico, 8 June 1869, reference copy','vol. 3 pp. 325-326 (second photographs: pp. 327-328)',['v3_p325','v3_p326'],'D9a'),
('9b','v4p045','Juan López, Tampico, 8 June 1869, second manuscript copy, used as a control','vol. 4 pp. 45-46',['v4_p045','v4_p046'],'D9b'),
('10','v4p048','Juan López, no place or date on the page','vol. 4 p. 48',['v4_p048'],'D10'),
('11','v4p053','Tampico, 15 June 1869 (no signature on these pages)','vol. 4 pp. 53-54',['v4_p053','v4_p054'],'D11'),
('12','v4p164','Juan N. Cortina, Soto la Marina, 25 February 1869','vol. 4 p. 164',['v4_p164'],'D12'),
('13','v4p167','Tancasneque, 9 January 1869 (no signature on p. 167)','vol. 4 p. 167',['v4_p167'],'D13')]
# --- signs: agreed copy of A and B, and of C and E for the two pages found later
P=collections.OrderedDict()
for l in list(open(V+'measure/m_consensus.tsv',encoding='utf8'))[1:]:
    p,n,a,t,b=l.rstrip('\n').split('\t'); P.setdefault(p,[]).append((n,t.split()))
base=lambda x:(re.match(r'(\d\d)(?!\d)',x) or [0,'#'])[1]
CE={}
for c in 'CE':
    for r in csv.DictReader(open(V+f'copies/copie_{c}.tsv',encoding='utf8'),delimiter='\t',quoting=3):
        CE.setdefault(r['page'],{}).setdefault(c,[]).append((r['ligne'],[base(x) for x in r['nombres'].split() if x!='/']))
for p,q in CE.items():
    for (n,a),(m,b) in zip(q['C'],q['E']):
        assert n==m and len(a)==len(b)
        o=[]
        for i,(x,y) in enumerate(zip(a,b)):
            if x==y:o.append(x)
            elif p=='v3_p169' and n=='1' and i==14: o.append('98') # C reads 98, E 9?; see NOTES
            else:o.append('#')
        P.setdefault(p,[]).append((n,o))
TR=['# Pages of catalogue 13034 not in targets/escobedo1869div3: thirteen letters, one of them in two manuscript copies',
'# AHSEDENA, Fondo Operaciones Militares, exp. XI/481.4/14609, vols. 2-4. Two-digit numbers of the shared 3rd Division key (key.tsv).',
'# One line per cipher passage: <letter>.<n> <page> l.<line of the page>: numbers. "#" inside a passage = no number agreed (hidden, illegible or read differently by the two copyists).',
'# Agreed copy of two copyists (AI agents) who did not see each other\'s work: A and B; C and E for vol. 3 p. 169 and vol. 4 p. 46.']
DE=['# Unedited output of key.tsv applied to transcription.txt, sign by sign. "#" = no number agreed; {nn} = number without a value in the key.']
ntok=collections.OrderedDict(); tokpos={}
for num,i,t,sh,pg,d in LET:
    for x in (TR,DE): x+=['',f'# {num}. {t} ({sh})']
    k=0;pos=[]
    for p in pg:
        for n,tk in P[p]:
            k+=1; lab=f'{num}.{k:02d} {p.replace("_","")} l.{n}'
            TR.append(f'{lab}: '+' '.join(tk)); DE.append(f'{lab}: '+''.join('#' if x=='#' else K.get(x,'{'+x+'}') for x in tk)); pos+=[(p,n,x) for x in tk]
    ntok[num]=len(pos);tokpos[num]=pos
w('transcription.txt','\n'.join(TR)+'\n'); w('decryption.txt','\n'.join(DE)+'\n')
# --- words, both readers
R1={};doc=None
for l in open(V+'reader1_lecture_mots.txt',encoding='utf8'):
    if l[0]=='#':continue
    if l[0]=='@':doc=l[1:].split()[0];continue
    for x in l.split():
        if x=='|':continue
        m=re.match(r'(.+?)=(.+)!(.)$',x)
        R1.setdefault(doc,[]).append((m[1],m[2],m[3]) if m else (x,x,'s'))
M=dict(zip('A B C D E F G H I1 I2 J K L M'.split(),'D1 D2 D3 D4 D5 D6 D7 D8 D9a D9b D10 D11 D12 D13'.split()))
R2={}
for r in csv.DictReader(open(V+'reader2_FICHE-2E-LECTEUR.tsv',encoding='utf8'),delimiter='\t',quoting=3): R2.setdefault(M[r['lettre']],[]).append(r)
C1={'s':'sure','p':'probable','r':'supplied','i':'unresolved'}; C2={'SÛR':'sure','PROBABLE':'probable','RESTITUÉ':'supplied','IRRÉSOLU':'unresolved'}
ORD=['sure','probable','supplied','unresolved']
rows=[];cnt=collections.OrderedDict();marks={}
for num,i,t,sh,pg,d in LET:
    a=R1[d];b=R2[d];j=0;c=collections.Counter();ms=[];q=0
    ii=0
    while j<len(b):
        r=b[j]; w1,o1,c1=a[ii]
        w2=r['lecture'].strip('~'); plain=w2.replace('[','').replace(']','')
        dis=False; split=(w1=='gen' and plain=='y')
        if split:
            out=[(r,'gen (one word)','y'),(b[j+1],'gen (one word)','en')]
        else: out=[(r,w1,w2)]
        for r_,x1,x2 in out:
            k1=C1[c1];k2=C2[r_['classe']]; p2=x2.replace('[','').replace(']','')
            cl=max(k1,k2,key=ORD.index)
            if p2!=x1.strip('.') : cl='readers differ'
            if x1=='mensales': cl='supplied'
            if x1=='50': cl='unresolved'
            raw=r_['décodage brut'].replace('~42~','{42}').replace('~47~','{47}').replace('~89~','{89}').replace('~50~','{50}')
            if raw.startswith('{8?'): raw='#e'
            if split: mk='['+p2+'?]'
            elif cl=='sure': mk=x1
            elif x1=='y' and p2=='g': mk='[y?]'
            elif '[' in x2: mk=x2
            else: mk='{'+(x1)+'}'
            if raw=='#e': mk='[d]e'
            if x1=='50': mk='{50}'
            c[cl]+=1; ms.append(mk)
            rows.append([num,r_['page'].replace('_',''),r_['ligne'].replace('v4_',''),str(len(ms)),raw,mk,k1,x1,k2,x2,cl,'sure' if cl=='sure' else 'hole'])
        ii+=1; j+=len(out)
    assert ii==len(a); cnt[num]=c; marks[num]=ms
hdr='letter page line word_no key_output reading reader1_class reader1_word reader2_class reader2_word strict_class counted_as'.split()
w('words.tsv','\t'.join(hdr)+'\n'+''.join('\t'.join(r)+'\n' for r in rows))
S=T=0
for n,c in cnt.items():
    print(n,'tokens',ntok[n],'words',sum(c.values()),dict(c),round(c['sure']/sum(c.values()),4)); S+=c['sure'];T+=sum(c.values())
print('both copies of 8 June:',S,'of',T,'| 8 June once:',S-cnt['9b']['sure'],'of',T-sum(cnt['9b'].values()),'| numbers:',sum(ntok.values()),'and',sum(ntok.values())-ntok['9b'])
