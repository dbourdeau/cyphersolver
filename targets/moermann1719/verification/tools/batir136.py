# transcription reglee, decodage et cle (Wien 136) ; part de la copie A, places reglees listees
import re,os
K={r[0]:r[1:3]+['moermann1725'] for r in (l.split('\t') for l in open('corpus/key-gelee.tsv',encoding='utf-8').read().splitlines()[1:])}
K['576']=['geheim','B','written above the number, 12 June 1720, image 28, 1 place']
K['523']=['Engelland','D','"dise sach, weilen selbe [523] und Hannover betriffet"; same guess in moermann1720 and moermann1723 on other drafts; next to 525 englisch']
P=[('010G.3','Meckhlenburg: [ajout:er] abge','Meckhlenburg:er abge','copy B; clear word'),('010G.24','gesehen?','gesehen','clear word; image'),('010G.m1',' / Religion zuegethan, (appel en ligne 4)',' Religion zuegethan,','one marginal note'),
('010G.m2','aldieweil? (accolade devant la ligne 18)','aldieweil','clear word; image'),('010D.3','und? der hand','[?und der hand]','clear words, not settled'),('010D.10','nachheng?','nachhengen','copy B; clear word'),('010D.16','keinen [ajout:m?]','keinem','copy B; clear word'),
('010D.23','Aubrij?. s?. Wien? den','Anbey p. Wien den','copy B; image'),('010D.24','14 9bL? 1719 (date en clair)','{14 9br 1719}','date in clear'),('010D.m1','Mechlen- / burgl abgesandten? ich? (accolade devant les lignes 5-6)','Mechlenburgischen abgesandten','clear words'),
('028D.m1',' / ',' ','one note'),('028D.m1',' / ',' ','one note'),('028D.m1',' (autre main, en haut à droite)','','remark of the copyist'),('028D.5',' e?','','flourish'),('028D.7','w.t (date en clair)','{8.t}','date in clear'),('028D.9','31.t','{31.t}','date in clear'),
('028D.15','161=la?','161=la','image: the gloss looks like la; the word wants li (al-li-an-z)'),('028D.17','wissen? nach','wissen nach','copy B'),('028D.18','137=he? 51=er?','137=he 51=n','image; pale; copy B has be? and n?; the key has he and n (ein-ge-he-n)'),('028D.20','12.t Junii A.o 1720','{12.t Junii A.o 1720}','date in clear'),
('028D.23','Jos?: Rädl...? (signature)','[?signature]','not read'),('028D.m2','12.t Juny 1720. (bas de page, autre main)','{12.t Juny 1720}','date in clear'),('028D.m3','v.a?. (coin inférieur gauche)','[?v.a.]','not read'),
('030D.m1','An / Ihro Churfrtl Drtl / die Rais Ihrer Hochfrtl / Drtl: Bischoffen von / Münsters nacher Cassel / betl. Ohrt? von 19.ten / Juny 1720.','An Ihro Churfrtl Drtl die Rais Ihrer Hochfrtl Drtl: Bischoffen von Münsters nacher Cassel betl. [?...] von {19.ten Juny 1720}','date in clear'),
('030D.3','12.','{12.}','date in clear'),('030D.13','[barre:131_]','[barre:131]','cancelled, not used'),('030D.14','[barre:_]','[barre:?]','cancelled, not read'),('030D.18','angerögt: gdigen','angerögt[?en] gdisten','clear words; copy B'),('030D.20','erwenen?. Aubrij? s?','erwenen. Anbey p.','copy B'),('030D.21','19.t Juny','{19.t Juny}','date in clear'),('030D.22','1720','{1720}','date in clear'),('030D.m2','19.t Juny 1720. (bas de page, autre main)','{19.t Juny 1720}','date in clear')]
R=lambda f:{m[1]:m[2] for m in (re.match(r'^W136_(\d{3}[GD]\.\w+): ?(.*)$',l.rstrip('\n')) for l in open(f,encoding='utf-8')) if m}
A,B=R('copies/c-a.txt'),R('copies/c-b.txt'); used=0
D=[('14nov1719','010','End of a draft, Vienna, 14 November 1719 (image 010)'),('12jun1720-rescript','028','Rescript from Munich, 12 June 1720 (image 028), with the syllables and words written above the numbers (n=xx)'),('19jun1720','030','Draft, 19 June 1720 (image 030)')]
os.makedirs('fige',exist_ok=True); os.makedirs('decode',exist_ok=True); occ={}
for n,v,t in D:
    F=[];G=[]
    for k,s in A.items():
        if k[:3]!=v: continue
        for q,a,b,_ in P:
            if q==k and a in s: s=s.replace(a,b,1); used+=1
        s=s.replace('[barre:','[struck:').replace('[ajout:','[+').replace('[marge]','[margin]')
        s=re.sub(r'(?<![\w{])([\dw]*\d[\dw]*)(?=[=\s.,;:\]]|$)',lambda m:m[1].replace('w','8'),s); lab=k[:3]+('L' if k[3]=='G' else 'R')+k[4:]; F.append(f'{lab}: {s}')
        o=[]
        for w in re.findall(r'\{[^}]*\}|\[struck:[^\]]*\]|\S+',s):
            m=re.match(r'^(\d+)(=\S+)?$',w.strip('.,;:'))
            if w.startswith('[struck'): continue
            if m: x=m[1]; occ[x]=occ.get(x,0)+(v!='028'); o.append(f'<{x}>' if x not in K else '{'+K[x][0]+'}' if K[x][1]=='D' else K[x][0])
            else: o.append('"'+w.strip('{}')+'"')
        G.append(f'{lab}: '+' '.join(o).replace('" "',' '))
    h=f'# BayHStA, Gesandtschaft Wien 136. {t}\n# L, R: left and right page of the image; m: marginal line.\n'
    open(f'fige/{n}.txt','w',encoding='utf-8').write(h+'# Settled from two blind copies; the lying knot is written 8. [+ ...] inserted, [struck: ...] cancelled, {...} date in clear.\n'+'\n'.join(F)+'\n')
    open(f'decode/{n}.txt','w',encoding='utf-8').write(h+'# Unedited output of the key. "clear text", {value} grade D; syllables are parted by spaces.\n'+'\n'.join(G)+'\n')
print('places',len(P),'used',used)
with open('key.tsv','w',encoding='utf-8') as f:
    f.write('number\tvalue\tgrade\tplaces_here\tbasis\n')
    for n in sorted(K,key=int): f.write('\t'.join([n,K[n][0],K[n][1],str(occ.get(n,0)),K[n][2]])+'\n')
with open('settled-places.tsv','w',encoding='utf-8') as f:
    f.write('line\tcopy_a\tsettled\twhy\n')
    for q,a,b,w in P: f.write('\t'.join([q[:3]+('L' if q[3]=='G' else 'R')+q[4:],a.replace('barre:','struck:').replace('ajout:','+'),b,w])+'\n')
print(len(K))
