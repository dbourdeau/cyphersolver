import re,collections,csv,sys
T=sys.argv[1]
OV={ # corrections by hand after the measurement, on repeated context
'1770':('ra','futur en -ra : represente-ra, prete-ra, profite-ra'),'3686':('en',''),'3339':('se',''),'1611':('forme',''),'2116':('vu',''),
'1078':('compter',''),'1076':('ignore',"ignorait, n10"),'1058':("j'",''),'1790':('petersbourg',''),'2266':('quant a',''),'3311':('negociation','contexte : trois lettres'),
'1570':('ux','doute-ux'),'3017':('ve','enle-ve-ment, doi-ve'),'3759':('siege','saint siege x3'),'1278':('sain',''),'1179':('t','sain-t, voulu-t'),
'3033':('la cour imperiale',''),'2393':("s'est",''),'2030':('pretent',''),'3573':('cu',''),'2229':('te',''),'1220':('vi',''),'2939':('indi',''),
'2651':('present','contexte x2'),'2382':('ble','com-ble x2'),'2417':('cza',''),'3730':('tor',''),'1947':('r/tory',''),'3218':('sky',''),
'2547':('courrier/courrir',''),'3566':('hai',''),'2545':('russie',''),'3055':('ambassadeur','contexte x3'),'3645':('represent',''),'3785':('pren',''),
'1517':('ma',''),'1273':('attend',''),'2884':('assure',''),'1530':('officiel',''),'2679':('pens',''),'3106':('doi',''),'3066':('co',''),'1892':('n/ge',''),
'1868':('pourrez','contexte x4'),'3331':('proposition',''),'1755':('aucun',''),'3185':('rasoumoffsky',''),'3179':('cabinet',''),'3793':('imperiale',''),'1309':('preter',''),
'1780':('instruct',''),'2631':('part',''),'2039':('personne',''),'3562':('charge',''),'2937':('circonstances',''),'2455':('actuelle',''),'1563':('je ne',''),
'2877':('la cour de vienne',''),'2499':('es',''),'2946':('lieu',''),'1187':(None,''),'2648':(None,''),'2678':(None,''),'3587':(None,''),'1194':(None,''),'1677':(None,''),'1518':(None,''),'3198':(None,''),'2998':(None,''),'3701':(None,''),'1073':(None,'')}
NUL='2643 2752 2925 3276 1554 2588 3721 3188 3141 3119 2759 3479 2971 2130 1046 3679 1310 1250 3457 3208 3684 3520 2206 2088 2732 1709 2897 3372 2264 3079 3290 3552 3314 3344 1398 1632'.split()
r=collections.defaultdict(collections.Counter)
for l in open('data/em_align3.txt'):
    for g,v in re.findall(r'(\d{4})=(\S*)',l):
        v=v.replace('?','')
        if v:r[g][v]+=1
key={}
for g,c in r.items():
    if g in NUL:continue
    n=sum(c.values());top,k=c.most_common(1)[0]
    fam=[x for x in c if x==top or (len(top)>=4 and x[:4]==top[:4] and abs(len(x)-len(top))<=2)];k=sum(c[x] for x in fam)
    key[g]=[('A' if k>=2 and k/n>=.6 else 'B'),'|'.join(sorted(fam,key=lambda x:-c[x])),k,n,'']
for g,(v,w) in OV.items():
    if v is None:key.pop(g,None);continue
    old=key.get(g,['','',0,0,''])
    key[g]=['C',v,old[2],old[3],'set by hand after the measurement'+(('; aligner gave '+old[1]) if old[1] and old[1]!=v else '')]
for g in NUL:key[g]=['N','','','','filler or paragraph mark']
with open(T+'/key.tsv','w') as f:
    f.write('group\tgrade\tvalue\tagree\toccurrences\tnote\n')
    for g in sorted(key):f.write('\t'.join([g]+list(map(str,key[g])))+'\n')
print('key',collections.Counter(v[0] for v in key.values()))
st={}
for n in ('n05','n05b','n06','n06b','n09','n10','n11','n12'):
    out=[];tot=val=0;grp=set()
    for l in open(f'data/{n}.txt'):
        if l[0] in '#P':continue
        if l[0]=='Z':out.append('(fillers: '+l[2:].strip()+')');continue
        o=[]
        for g in l[2:].split():
            if g=='?':o.append('[?]');tot+=1;continue
            k=key.get(g);grp.add(g)
            if k and k[0]=='N':continue
            tot+=1
            if k:val+=1;o.append(k[1].split('|')[0].replace(' ','_'))
            else:o.append(f'[{g}]')
        out.append(' '.join(o))
    st[n]=(tot,val,len(grp));open(f'data/{n}.dec','w').write('\n'.join(out)+'\n')
print(st)
H={'05':'no 5, Munich 15 May 1804, images 244-246 left','06':'no 6, Munich 1 June 1804, images 248-249','09':'no 9 (to Mieg), Munich 20 Nov 1804, images 166-167','10':'no 10, Munich 4 Dec 1804, images 252-254','11':'no 11, Munich 14 Dec 1804, image 255 (continues on image 256, not seen)','12':'no 12, Munich 21 Dec 1804, images 257-258'}
allg=[]
for k,h in H.items():
    src=['# '+h+'; four-figure groups; ? = illegible group; Z = filler run, not barred','']
    con=['# '+h+': clear text of the time '+('(minute in clear, first page only)' if k in('05','06') else '(written between the lines)'),''];dec=['# '+h+': key.tsv applied group by group, nothing corrected; [n] = no value','']
    for part in ('n'+k,'n'+k+'b'):
        try:L=open(f'data/{part}.txt').read().splitlines()
        except FileNotFoundError:continue
        if part.endswith('b'):src.append('# from here no clear text is at hand')
        for l in L:
            if l[:1] in 'CZ' and l[1:2]==' ':
                src.append(l[2:] if l[0]=='C' else 'Z '+l[2:]);allg+=[(k,g) for g in l[2:].split() if l[0]=='C' and g!='?']
            elif l[0]=='P':con.append(l[2:])
        dec+=open(f'data/{part}.dec').read().splitlines()
    open(f'{T}/transcription/n{k}.txt','w').write('\n'.join(src)+'\n');open(f'{T}/transcription/n{k}_contemporary_clear.txt','w').write('\n'.join(con)+'\n');open(f'{T}/decryption/n{k}.txt','w').write('\n'.join(dec)+'\n')
for k in H:
    x=[g for d,g in allg if d==k];print(k,len(x),len(set(x)))
print('distinct all',len({g for _,g in allg}),'n05+06',len({g for d,g in allg if d in('05','06')}), 'open',len({g for d,g in allg if d in('05','06') and g not in key}))
for n in ('05','06'):
    s=open(f'{T}/reading/n{n}.md').read().split('# English')[0]
    A,B=s.split('## B.')[0].split('at the time' )[0].split('## A.')[1],s.split('## B.')[1]
    A=A.split('\n\n',2)[2];B=B.split('\n',1)[1]
    a=len(re.findall(r"[^\W\d_]+",A));hole=len(re.findall(r'\[\d+\]',B));res=len(re.findall(r"\[[^\]\d]+\]",B));prob=sum(len(re.findall(r"[^\W\d_]+",x)) for x in re.findall(r'\{([^}]*)\}',B))
    pl=len(re.findall(r"[^\W\d_]+",re.sub(r'\[[^\]]*\]|\{[^}]*\}',' ',B)))
    print(n,'A words',a,'| B sure',pl,'prob',prob,'restored',res,'open',hole,'B share',round((pl+prob)/(pl+prob+res+hole),3),'total',round((a+pl+prob)/(a+pl+prob+res+hole),3))
