"""ecrire_formes.py : pour les huit lettres, R*_forms_{signs,decode,reading,text_es} dans dudout/. Même marquage que ecrire_lectures.py (étiquettes B du compte). Rien d'ancien n'est réécrit."""
import re,sys,os,json
L,D=sys.argv[1:3]
U=[('R9607','R9607','R9607','14 May 1522','9/24 ff. 65r-67v'),('R9610','R9610','R9610','2 June 1522','9/24 ff. 132r-134r'),('R9633','R9633','R9633','1522, month not named','9/26 ff. 4r-7v'),('R9636','R9636','R9636','30 September, continued 3 October 1522','9/26 ff. 68r-70v'),('R9639','R9639','R9639','15 October 1522','9/26 ff. 111r-115r'),('R9640','R9640','R9640','23 October 1522','9/26 ff. 139r-141r'),('R9647','R9647','R9647','8 November 1522','9/26 ff. 257r-258v'),('R9651lettre','R9651','R9651_8nov','8 November 1522','9/26 ff. 276r-278r'),('R9651ps','R9651','R9651_13nov','postscript of 13 November 1522','9/26 f. 278r-v')]
tot={}
def put(n,t):
    p=D+'/'+n; assert not os.path.exists(p) or '--again' in sys.argv,p; open(p,'w',encoding='utf-8').write(t)
for u,r,nm,dt,sh in U:
    q=L+'/'+u; w=q+'/comptage' if os.path.isdir(q+'/comptage') else q
    sg=[l for l in open(q+'/'+r+'_signs.txt',encoding='utf-8') if l[0]!='#' and l.strip()]
    CL={l.split()[0] for l in sg if all(t.startswith(('=','[')) or t.rstrip('?') in ('ll','dt','#o') for t in l.split()[1:])}
    C=open(q+'/COMPTE-%s.txt'%u,encoding='utf-8').read(); m=re.search(r'table B : sûrs (\d+) / (\d+) = ([\d.]+) % ; sans les noms (\d+) / (\d+) = ([\d.]+)',C); a=re.search(r'table A : sûrs (\d+) / (\d+)',C); tot[u]=[int(x) for x in (m[1],m[2],m[4],m[5],a[1],a[2])]
    it=iter([l.rstrip('\n').split('\t') for l in open(w+'/ETIQUETTES_B.tsv',encoding='utf-8')]); out=[];pend=''
    for l in open(w+'/lecture1/LECTURE.txt',encoding='utf-8'):
        l=l.rstrip('\n'); f=l.split(' ',1); x=[]
        if not l.strip(): continue
        if f[0] in CL: out.append(l); continue
        for v in re.findall(r'«[^»]*»|\S+',(f[1] if len(f)>1 else '').replace('»[?]','»')):
            if v[0]=='«': x.append(v); continue
            if v.endswith('->'): x.append(v); pend+=v[:-2]+'>'; continue
            if v.endswith('-'): x.append(re.sub(r'[{}†]','',v)); pend+=v[:-1]; continue
            ref,ww,t,s,nom=next(it); assert ww==pend+v,(u,l,ww,pend,v); pend=''
            if s=='S': x.append(v); continue
            z='[?]' in v; c=re.sub(r'[{}†\[\]?]','',v); x.append(v if '<' in v or c=='…' else '{%s%s%s}'%(c,'?' if z else '','' if t=='P' else '†'))
        out.append(f[0]+' '+' '.join(x))
    assert next(it,None) is None,u
    h='# %s: Alonso Sánchez to Charles V, Venice, %s (RAH Salazar %s; DECODE %s).\n'%(r,dt,sh,r)
    put(nm+'_forms_reading.txt',h+'# From %s_forms_signs.txt, copied again by sign form; ../sign_table_forms.tsv (one value per form) and ../key_codes.tsv, unchanged: the count of record since 24 December 2026.\n# plain = sure (spelled exactly by the key, read alike by two blind readers); {w} = probable (a code value marked "?");\n# {w†} = not spelled by this table, or resting on a doubtful sign; {w?} = the reader finds the word strange; <abc> = code group without a value; … = lost sign;\n# «…» = clear, not counted. A word split over two lines is counted where it ends. Line numbers = written lines on the page.\n'%r+'\n'.join(out)+'\n')
    if nm!='R9651_13nov':
        src=L+'/%s/%s'%(r,r); put(r+'_forms_signs.txt',open(src+'_signs.txt',encoding='utf-8').read())
    put(nm+'_forms_decode.txt',open(q+'/'+r+'_decode.txt',encoding='utf-8').read())
    pages={}
    for o in out:
        ref,_,x=o.partition(' '); pg=ref.split('.')[0]; x=re.sub(r'<[^>]*>','[…]',x); x=re.sub(r'(?<!\[)…(?!\])','[…]',x); x=re.sub(r'\{([^}?†]*)\?†?\}',r'\1 [?]',x); x=re.sub(r'[{}†«»]','',x).replace('[…]·','[…]'); pages.setdefault(pg,[]).append(x[:-1] if x.endswith('-') else x+' ')
    b=''.join('\n\n**f. %s.** '%p+re.sub(' +',' ',''.join(z)).strip() for p,z in pages.items())
    put(nm+'_forms_text_es.md','# %s, Venice, %s: Spanish text as read\n\nFrom `%s_forms_reading.txt`, markup removed: probable and corrected readings are kept, code groups without a value and lost signs are […], words the readers find strange carry [?]. Read in part: %s of %s cipher words sure (%s %%). Clear words of the letter are included without marks.%s\n'%(r,dt,nm,f'{int(m[1]):,}',f'{int(m[2]):,}',m[3],b))
json.dump(tot,open(L+'/TOTAUX.json','w'),indent=0); print(tot)
