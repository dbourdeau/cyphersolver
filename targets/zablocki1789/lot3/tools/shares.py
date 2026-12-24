"""shares.py (run in lot3/): share of read words per piece, both readers, with and without proper names (NAMES files), the share both
readers give alike and unmarked, and, for P1 and P2d, how many unmarked words stand in the Warsaw clear copy at their place.
Counter: v10_relabel.measure_text, unchanged. 'Without names' = the name tokens are taken out of the text before counting."""
import sys,os,re,difflib,unicodedata
sys.path[:0]=['../../../docs','../tools','../../../research/reading_audit','../../..']
import v10_relabel as v
P={'R71':('P1','374','No 47, beginning'),'R72':('P1','363-364','No 43, end'),'R74':('P1','353','No 38, end'),'R75':('P1','373','No 46, end'),'R76':('P1','354','No 39, beginning'),
 'R82':('P2a','57','end of a despatch, June 1787 or before'),'R88':('P2a','58','30 June 1787, beginning'),'R87':('P2b','108','end of a despatch, March 1788 or before'),'R84':('P2b','109','18 March 1788, beginning'),
 'R81':('P2c','189-190','30 December 1788'),'R86':('P2d','300','No 16, end'),'R83':('P2d','301','No 17, beginning'),'R73':('decoy','-','v8 shuffled'),'R85':('decoy','-','B v3 shuffled')}
def norm(s): return re.sub('[^a-z0-9]','',''.join(c for c in unicodedata.normalize('NFD',s.lower().replace('œ','oe')) if unicodedata.category(c)!='Mn'))
def body(t):
    b=v.reading_body(t); b=re.sub(r'(?m)^[*`]*p\d+\.\w+[*`:]*',' ',b); b=re.sub(r'(?m)^#.*$','',b); return re.sub(r'(\w)-\s*\n\s*-?(\w)',r'\1\2',b)
def toks(t): return [('['+w) if '[' in w or ']' in w else norm(w) for w in body(t).split() if '[' in w or norm(w)]
def noname(t,f):
    miss=0
    h,_,r=t.partition('## Reading');
    r,s,e=r.partition('## English')
    for l in open(f,encoding='utf-8'):
        if '\t' not in l or l.startswith('line'): continue
        lab,w=l.rstrip('\n').split('\t')[:2]; w=w.strip()
        m=re.search(r'(?m)^(?:[*`]*)'+re.escape(lab)+r'\b.*$',r); done=False
        if m:
            seg=r[m.start():m.end()]; i=seg.find(w,len(lab))
            if i>=0: r=r[:m.start()]+seg[:i]+seg[i+len(w):]+r[m.end():]; done=True
        if not done: miss+=1
    return h+'## Reading'+r+s+e,miss
clear={}
for l in open('scorer_P1_clear.txt',encoding='utf-8'):
    m=re.match(r'\[s(\d+)\]$',l.strip())
    if m: pg=int(m[1]); continue
    clear.setdefault('R74' if pg<=210 else 'R76' if pg<=212 else 'R72' if pg<=224 else 'R75' if pg<=236 else 'R71',[]).append(l)
n16=[];n17=[]
C={l.split(' ',1)[0]:l.split(' ',1)[1] for l in open('transcription/CLEAR_C.txt',encoding='utf-8') if l[0]!='#' and ' ' in l}
for k,l in C.items():
    s=int(re.search(r'_s(\d+)',k)[1])
    if s<=121: n16.append(l)
    elif s<=124: n17.append(l)
clear['R86']=n16; clear['R83']=n17
def acc(t,cl):
    c=norm(' '.join(cl)); o=[];tk=toks(t); s='';own=[]
    for i,w in enumerate(tk):
        w2='#' if w[0]=='[' else w; own+=[i]*len(w2); s+=w2
    hit=[0]*len(s)
    for b in difflib.SequenceMatcher(None,s,c,autojunk=False).get_matching_blocks():
        for x in range(b.a,b.a+b.size): hit[x]=1
    n=ok=0;p=0
    for w in tk:
        L=1 if w[0]=='[' else len(w)
        if w[0]!='[': n+=1; ok+=all(hit[p:p+L])
        p+=L
    return ok,n
print('test\tscans\tcontent\tlabel\twords1\tholes1\tshare1\twords2\tholes2\tshare2\tof_record\tof_record_without_names\tboth_alike\tunmarked_words_matching_clear_1\t_2\tname_tokens_not_found')
for L,(t,sc,ct) in sorted(P.items(),key=lambda x:(x[1][0],x[1][1])):
    T=[open(f'readings/reader{r}/READING_{L}.md',encoding='utf-8').read() for r in(1,2)]; m=[v.measure_text(x) for x in T]
    nn=[noname(x,f'readings/reader{r}/NAMES_{L}.tsv') for r,x in zip((1,2),T)]; mn=[v.measure_text(x[0]) for x in nn]
    a,b=[toks(x) for x in T]; A=[x if x[0]!='[' else 'A'+str(i) for i,x in enumerate(a)]; B=[x if x[0]!='[' else 'B'+str(i) for i,x in enumerate(b)]
    j=sum(z.size for z in difflib.SequenceMatcher(None,A,B,autojunk=False).get_matching_blocks())/max(len(a),len(b))
    ac=['%d/%d'%acc(x,clear[L]) if L in clear else '-' for x in T]
    print(t,sc,ct,L,m[0]['words'],m[0]['holes'],m[0]['share'],m[1]['words'],m[1]['holes'],m[1]['share'],'%.3f'%min(x['share'] for x in m),'%.3f'%min(x['share'] for x in mn),'%.3f'%j,*ac,nn[0][1]+nn[1][1],sep='\t')
