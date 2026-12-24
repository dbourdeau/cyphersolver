"""ecrire_lectures.py DUDOUT LETTRES CLE : Rxxxx_reading.txt et _text_es.md avec la table adoptée (étiquettes B du compte AVEC-SIX)."""
import re,sys,os,subprocess
D,L,O=sys.argv[1:4]; tot={}
for r in sorted(os.listdir(L)):
    q=L+'/'+r; sg=[l for l in open(q+'/'+r+'_signs.txt',encoding='utf-8') if l[0]!='#' and l.strip()]
    CL={l.split()[0] for l in sg if all(t.startswith(('=','[')) or t.rstrip('?') in ('ll','dt','#o') for t in l.split()[1:])}
    C=open(q+'/COMPTE-AVEC-SIX.txt',encoding='utf-8').read(); m=re.search(r'table B : sûrs (\d+) / (\d+) = ([\d.]+) % ; sans les noms (\d+) / (\d+) = ([\d.]+)',C); tot[r]=m.groups(); su,to=m[1],m[2]
    it=iter([l.rstrip('\n').split('\t') for l in open(q+'/ETIQUETTES_B.tsv',encoding='utf-8')]); out=[];pend=''
    for l in open(q+'/lecture1/LECTURE.txt',encoding='utf-8'):
        l=l.rstrip('\n'); f=l.split(' ',1); x=[]
        if not l.strip(): continue
        if f[0] in CL: out.append(l); continue
        for w in re.findall(r'«[^»]*»|\S+',(f[1] if len(f)>1 else '').replace('»[?]','»')):
            if w[0]=='«': x.append(w); continue
            if w.endswith('->'): x.append(w); pend+=w[:-2]+'>'; continue
            if w.endswith('-'): x.append(re.sub(r'[{}†]','',w)); pend+=w[:-1]; continue
            ref,ww,t,s,nom=next(it); assert ww==pend+w,(r,l,ww,pend,w); pend=''
            if s=='S': x.append(w); continue
            z='[?]' in w; c=re.sub(r'[{}†\[\]?]','',w); x.append(w if '<' in w else '{%s%s%s}'%(c,'?' if z else '','' if t=='P' else '†'))
        out.append(f[0]+' '+' '.join(x))
    assert next(it,None) is None,r
    old=D+'/%s_reading.txt'%r
    h=open(old,encoding='utf-8').readline() if r!='R9614' else '# R9614 — Alonso Sánchez to Charles V, Venice, 18 June 1522, second cipher copy (RAH Salazar 9/24 ff. 208r-210v; DECODE R9614).\n'
    new=D+('/R9614_forms_reading.txt' if r=='R9614' else '/%s_reading.txt'%r)
    open(new,'w',encoding='utf-8').write(h+'# Words graded with the sign table adopted on 24 December 2026 (../sign_table_forms.tsv, one value per form) and key_codes.tsv: the count of record.\n# plain = sure (spelled exactly by the key, read alike by two blind readers); {w} = probable (a code value marked "?", as the six from sense alone);\n# {w†} = not spelled by this table, or resting on a doubtful sign; {w?} = the reader finds the word strange; <abc> = code group without a value;\n# «…» = clear, not counted. A word split over two lines is counted where it ends.\n'+'\n'.join(out)+'\n')
    pages={}
    for o in out:
        ref,_,x=o.partition(' '); pg=ref.split('.')[0]; x=re.sub(r'<[^>]*>','[…]',x); x=re.sub(r'\{([^}?†]*)\?†?\}',r'\1 [?]',x); x=re.sub(r'[{}†«»]','',x).replace('[…]·','[…]'); pages.setdefault(pg,[]).append(x[:-1] if x.endswith('-') else x+' ')
    es=D+('/R9614_forms_text_es.md' if r=='R9614' else '/%s_text_es.md'%r)
    order=re.findall(r'\*\*f\. (\w+)\.\*\*',open(es,encoding='utf-8').read()) if os.path.exists(es) else list(pages)
    if set(order)!=set(pages): print('ordre',r,order,list(pages)); order=list(pages)
    st='Read in part' if r not in('R9616','R9628','R9614') else 'Deciphered with the key and compared with R9613\'s decipherment' if r=='R9614' else 'Deciphered, not read'
    dt=re.search(r'Venice, ([^(]*) \(',h)[1]
    b=''.join('\n\n**f. %s.** '%p+re.sub(' +',' ',''.join(pages[p])).rstrip() for p in order)
    open(es+'.nouveau' if False else es,'w',encoding='utf-8').write('# %s, Venice, %s: Spanish text as read\n\nFrom `%s`, markup removed: probable and corrected readings are kept, code groups without a value are […], words the readers find strange carry [?]. %s: %s of %s cipher words sure (%s %%), with the sign table adopted on 24 December 2026. Clear words of the letter are included without marks.'%(r,dt,os.path.basename(new),st,su,to,m[3])+b+'\n')
    if r!='R9614':
        p=D+'/%s_en.md'%r; t=open(p,encoding='utf-8').read(); t2,n=re.subn(r'\([\d,]+ of [\d,]+ cipher words sure, [\d.]+ %\)','(%s of %s cipher words sure, %s %%)'%(f'{int(su):,}',f'{int(to):,}',m[3]),t,count=1); print(r,n,su,to); open(p,'w',encoding='utf-8').write(t2.replace('Decoded with the unchanged key','Decoded with the key'))
print(tot)
