"""Word ledger and counts of No 9, its enclosure and No 10.
usage, from this folder: python3 build_ledger.py path/to/key.tsv [first|v2] [no-write]
words_*.txt divides the cipher into words by hand; the program checks that its groups are exactly those of the copy, then judges each word:
 key    every ciphered letter is given by key.tsv, nothing corrected (u v w together, i j y together, umlaut = vowel + e, doubled letters apart from the
        spelling the cipher shows); a code word must give the stem of the word. A group without a value makes a hole (null classes ba. bb. ca. ql. rs. excepted).
 strict a run of holes lies between two read words (or the limit of a passage). The clear must have the same two words there, and between them
        exactly as many words as the run has holes; the words must be those of the run, in order. Otherwise every hole of the run stays.
 These are the words counted by place, the rule of PREREG.md. Among them, clear = the letters that the key gives also stand in the word, in order;
        place = they do not (a mute group with a letter in the key, or a slip of the writer).
 wide   the clear has the word in this stretch, though the number of words differs or a neighbour is changed (list WIDE, by hand, with the reason)."""
import re,sys,unicodedata,difflib
key={l.split('\t')[0]:l.split('\t')[2] for l in open(sys.argv[1],encoding='utf8').read().splitlines()[1:]}
ver=sys.argv[2] if len(sys.argv)>2 else 'v2'; write=len(sys.argv)<4
def norm(s,col=False):
    s=unicodedata.normalize('NFD',s.lower().replace('ß','ss')); s=re.sub('([mn])\u0304',r'\1\1',s); s=re.sub('([aou])\u0308',r'\1e',s)
    s=''.join(c for c in s if c.isascii() and c.isalpha()).translate(str.maketrans('vwyj','uuii'))
    return re.sub(r'(.)\1',r'\1',s) if col else s
SAME=dict(l.split('=') for l in '''tallegrand=talleyrand|markoff=marckow|p=|befehl=befehl|koenigs=koenig|kaisl=kaiserliche|rußl=rußland|wiederholt=wiederhohlt|ernannt=ernant|erkannt=erkant|höre=hoere|letzterer=letzterer|grundsätze=grundsaetze|kaiserhöfe=kaiserhoefe|anzuschließen=anzuschliessen|gesandte=gesandter|teutsche=teutsche|churfürsten=churfürst|seye=seye|seyn=seyn|seynd=seynd|laßen=lassen|größerm=größerem|bey=bei|laissé=laisse|à=a|prefets=prefets|hdero=höchstdero|secularisationen=secularisationen|abtrettung=abtrettung|mußte=mußte|art=art|tallegrand=talleyrand'''.split('|'))
SM={norm(a,1):norm(b,1) for a,b in SAME.items()}
def n2(w): x=norm(w,1); return SM.get(x,x)
WIDE={('no10','für'):'clear "für den Rußl. Kaiser": three words for two codes',('no10','Rußland'):'same place; the clear has "den Rußl."',
 ('no10','Wiederspruch'):'between "im" and "mit" the clear has this word alone; the cipher has one more group, boq',
 ('no10','so_oft'):'one code for two words, like aka "so" and ake "so lange" of the key',
 ('no10','Indemnisations'):'the clear has the word with its s; the cipher adds a code, cq, that the clear leaves out',
 ('no10','aber'):'the clear has "dem", the cipher "den" after it',('no10','Maynz'):'clear "das franzl. Gouvernement", cipher without franzl.',('no10','das'):'same place, same difference'}
def cleartoks(t):
    s=open(f'frozen/pclear_{t}.txt',encoding='utf8').read(); s='\n'.join(l.split('\t',1)[1] for l in s.split('\n') if '\t' in l)
    s=re.sub(r'\[au crayon[^\]]*\]|ad (No\.? ?\d+|Lit)\.?( B\.)?','',s); s=re.sub(r'(?<=[a-zäöüß])[-=]\s*\n\s*=?|\n=','',s)
    s=re.sub(r'(?m)^\s*(\d\.|[a-d]\.?\))','¶ ',s); s=s.replace('+','¶').replace('h:dero','höchstdero').replace("n'ont","nont").replace("d'autre","dautre")
    s=re.sub(r'Herzog (v\. W\.|von Würtembg\.)','Herzog',s); s=re.sub(r'\bE\. H\. D\.','Euer Herzoglichen Durchlaucht',s); s=re.sub(r'\./\.|p\. ?p\.|p\.','',s)
    return ['¶' if x=='¶' else x for x in re.findall(r'¶|[^\W\d_](?:[^\W\d_]|\u0304)*',s)]+['¶']
allout={}
def sub(a,b):
    i=iter(b); return all(c in i for c in a)
for t in ('no9','piece40','no10'):
    src=open(f'frozen/prepared_{t}.txt' if ver=='first' else f'cipher_{t}_v2.txt',encoding='utf8').read()
    G=[x.strip('.').lower() for x in re.findall(r'[^\s;/:,]+',re.sub(r'\{[^}]*\}','','\n'.join(l for l in src.replace('[?]','').split('\n') if l[:1]!='#')))]
    G=[{'iii':'111'}.get(x,x) for x in G if re.search('[a-z0-9]',x)]
    U=[];pos=0
    for l in open(f'words_{t}.txt',encoding='utf8'):
        if l[0]=='#': continue
        for m in re.finditer(r"(¶)|(<\w+>|[^\W\d_][\w']*)?(\{[^}]*\})|([^\W\d_][\w']*)",l):
            if m[1]: U.append(['¶',None])
            elif m[4]: U.append([m[4],None])
            else:
                g=m[3].strip('{}').split(); g0=G[pos:pos+len(g)]; pos+=len(g)
                assert g0==g or ver=='first',(t,m[0],g0); 
                if m[2]: U.append([m[2],g0])
                else: assert all(not key.get(x,'') for x in g0)
    assert pos==len(G),(t,pos,len(G))
    rows=[];st={}
    for i,(w,g) in enumerate(U):
        if g is None: continue
        bad=[x for x in g if x not in key and not re.fullmatch('(ba|bb|ca|ql|rs).',x)]
        show=''.join(norm(key.get(x,'')) for x in g); W=norm(w); cod=[x for x in g if not x.isdigit() and key.get(x)]
        num=any(x.isdigit() and key.get(x) for x in g)
        if bad or not show: ok=False
        elif cod and not num and len(cod)==1: k=min(len(show),4 if W[:3]!='sei' else 3); ok=W[:k]==show[:k]
        else: ok=show==W
        st[i]='key' if ok else 'hole'; rows.append([i,w,g,show if show else '',bad])
    K=cleartoks(t); A=[n2(w) if w!='¶' else '¶' for w,_ in U]; A=[norm('Herzog') if w.startswith('Herzog_') else a for (w,_),a in zip(U,A)]
    B=['¶' if x=='¶' else n2(x) for x in K]
    m={}
    for a,b,n in difflib.SequenceMatcher(None,A,B,False).get_matching_blocks():
        for q in range(n): m[a+q]=b+q
    i=0;res=dict(st)
    while i<len(U):
        if st.get(i)!='hole': i+=1; continue
        j=i
        while st.get(j)=='hole': j+=1
        l,r=m.get(i-1),m.get(j)
        if r is not None and U[i-1][0]=='¶' and r-(j-i)-1>=0 and B[r-(j-i)-1]=='¶': l=r-(j-i)-1 # limit of a passage
        if l is not None and r is not None and r-l-1==j-i and all(A[i+q]==B[l+1+q] for q in range(j-i)):
            for q in range(i,j): 
                g=U[q][1]; w=norm(U[q][0]); lets=''.join(norm(key[x]) for x in g if x.isdigit() and key.get(x)); cods=[norm(key[x],1) for x in g if not x.isdigit() and key.get(x)]
                res[q]='clear' if sub(lets,w) and all(c[:4] in norm(U[q][0],1) for c in cods) else 'place'
        i=j
    out=[]
    for i,w,g,show,bad in rows:
        s=res[i]; note=''
        if s=='hole' and (t,w) in WIDE: s='wide'; note=WIDE[t,w]
        out.append([t,w,' '.join(g),show,s,K[m[i]] if i in m and U[i][0]!='¶' else '',note,' '.join(bad)])
    N=len(out);k=sum(x[4]=='key' for x in out);c=sum(x[4]=='clear' for x in out);wd=sum(x[4]=='wide' for x in out);p=sum(x[4]=='place' for x in out)
    print(f'{t}: words {N}; key alone {k} ({k/N:.1%}); with the clear, place and letters {k+c} ({(k+c)/N:.1%}); place alone {k+c+p} ({(k+c+p)/N:.1%}); wide {k+c+p+wd} ({(k+c+p+wd)/N:.1%})')
    for x in out:
        if x[4] in('hole','wide','place'): print('   ',x[4],x[1],x[2],x[6])
    allout[t]=out
if write:
    f=open('word_ledger.tsv','w',encoding='utf8'); f.write('no\ttext\tword\tgroups\tletters_or_words_of_the_key\tread_by\tclear\tnote\tgroups_without_value\n')
    q=0
    for t in allout:
        for x in allout[t]: q+=1; f.write(f'{q}\t'+'\t'.join(x)+'\n')
