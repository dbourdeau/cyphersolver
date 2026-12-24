import re,sys
D,R,DATE,FF,SURE,TOT,TO=sys.argv[1:]
CLAIR={l.split()[0] for l in open(R+'_signs.txt',encoding='utf-8') if l[0]!='#' and all(t.startswith(('=','[')) or t.rstrip('?') in ('ll','dt','#o') for t in l.split()[1:])}
def tags(T): return [l.rstrip('\n').split('\t') for l in open('ETIQUETTES_%s.tsv'%T,encoding='utf-8')]
rows=[l.rstrip('\n') for l in open('lecture1/LECTURE.txt',encoding='utf-8')]
for T in 'AB':
    it=iter(tags(T)); out=[]; pend=''
    for l in rows:
        f=l.split(' ',1); r=[]
        if f[0] in CLAIR: out.append(l); continue
        for w in re.findall(r'«[^»]*»|\S+',(f[1] if len(f)>1 else '').replace('»[?]','»')):
            if w[0]=='«': r.append(w); continue
            if w.endswith('->'): r.append(w); pend+=w[:-2]+'>'; continue
            if w.endswith('-'): r.append(re.sub(r'[{}†]','',w)); pend+=w[:-1]; continue
            ref,ww,t,s,nom=next(it); assert ww==pend+w,(ww,pend,w); pend=''
            if s=='S': r.append(w); continue
            q='[?]' in w; c=re.sub(r'[{}†\[\]?]','',w)
            r.append(w if '<' in w else '{%s%s%s}'%(c,'?' if q else '','' if t=='P' else '†'))
        out.append(f[0]+' '+' '.join(r))
    n='%s_reading%s.txt'%(R,'' if T=='A' else '_forms')
    head={'A':"with the repository's sign table (dec2026/decode_signs2.py) and key_codes.tsv, both unchanged: the count that sets the state",
          'B':"with one value per sign form, read off Tomokiyo's printed alphabet (../tomokiyo/AlonsoSanchez.png): a proposal, not the count"}[T]
    open(D+'/'+n,'w',encoding='utf-8').write('# %s — Alonso Sánchez to %s, Venice, %s (RAH Salazar %s; DECODE %s).\n# Words graded %s.\n# plain = sure (spelled exactly by the key, read alike by two blind readers); {w} = probable (a sign or code with more than one value);\n# {w†} = not spelled by this table, or resting on a doubtful sign; {w?} = the reader finds the word strange; <abc> = code group without a value;\n# «…» = clear, not counted. A word split over two lines is counted where it ends.\n'%(R,TO,DATE,FF,R,head)+'\n'.join(out)+'\n')
    if T=='A':
        es=[]; cur=None
        for o in out:
            ref,_,x=o.partition(' '); pg=ref.split('.')[0]
            if pg!=cur: es.append('\n\n**f. %s.** '%pg); cur=pg
            x=re.sub(r'<[^>]*>','[…]',x); x=re.sub(r'\{([^}?†]*)\?†?\}',r'\1 [?]',x); x=re.sub(r'[{}†«»]','',x); x=x.replace('[…]·','[…]')
            es.append(x[:-1] if x.endswith('-') else x+' ')
        t=re.sub(r' +','\x20',''.join(es)).rstrip().replace(' \n','\n')
        open(D+'/%s_text_es.md'%R,'w',encoding='utf-8').write('# %s, Venice, %s: Spanish text as read\n\nFrom `%s_reading.txt`, markup removed: probable and corrected readings are kept, code groups without a value are […], words the readers find strange carry [?]. %s: %s of %s cipher words sure (%.1f %%). Clear words of the letter are included without marks.'%(R,DATE,R,'Deciphered, not read' if R=='R9628' else 'Read in part',SURE,TOT,100*int(SURE)/int(TOT))+t+'\n')
