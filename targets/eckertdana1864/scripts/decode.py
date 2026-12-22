"""decode.py: read the coded telegrams of mssEC 35 with the book values (test/frozen/ holds the version that was scored).
   python3 decode.py [--shuffle SEED]   writes work/words.tsv, work/reading.txt, work/counts.tsv"""
import csv,re,sys,random
from collections import OrderedDict,defaultdict
W='work/'
SHUF=int(sys.argv[2]) if len(sys.argv)>2 and sys.argv[1]=='--shuffle' else None
def rows(p): return list(csv.DictReader(open(p),delimiter='\t'))
BOOK={2:defaultdict(list),1:defaultdict(list),12:defaultdict(list)}
for r in rows(W+'key_book2_mssEC47.tsv'): BOOK[2][r['word'].lower()].append(r['meaning'])
for r in rows(W+'key_book1_used.tsv'): BOOK[1][r['word'].lower()].append(r['meaning'])
SRC={}                       # where a value of the November 1863 book comes from: print, draft (the sender's clear draft) or inferred
for r in rows(W+'key_nov1863.tsv'): BOOK[12][r['word'].lower()].append(r['meaning']); SRC[r['word'].lower()]=r['source']
USE={}
for r in rows(W+'book_used.tsv'): USE[r['telegram']]=int(r['book'])
if SHUF is not None:
    rnd=random.Random(SHUF)
    for b in (1,2):
        ks=sorted(BOOK[b]); vs=[BOOK[b][k] for k in ks]; rnd.shuffle(vs); BOOK[b]=defaultdict(list,dict(zip(ks,vs)))
MARK=rows(W+'words_marked.tsv')
FORM={}
for r in rows(W+'forms.tsv'):
    ks=r['written'].lower().split('@'); FORM[(int(r['book']),ks[0],ks[1].upper() if len(ks)>1 else '')]=r['rendering']
LOWER=set(x.strip() for x in open(W+'lowercase.txt') if x.strip())
def clean(w): return re.sub(r"[^a-z']",'',w.lower())
def stems(w):
    w=clean(w); yield w
    for s in ("'s","s","es","ed","d","ing"):
        if w.endswith(s) and len(w)>len(s)+2:
            b=w[:-len(s)]; yield b
            if s in('ing','ed'): yield b+'e'
def look(b,w):
    for s in stems(w):
        if s in BOOK[b]: return s,BOOK[b][s]
    return None
T=OrderedDict(); t=None
for l in open(W+'coded_telegrams.txt'):
    l=l.rstrip('\n')
    if l.startswith('#T'):
        p=[x.strip() for x in l[2:].split('|')]; t=p[0]; T[t]={'head':p[1:],'w':[]}; ln=0; continue
    if not l or l.startswith('#'): continue
    ln+=1
    for w in l.split(): T[t]['w'].append((ln,w))
def mark(t,i,w,seq):
    c=clean(w); same=[j for j,(a,x) in enumerate(seq) if clean(x)==c]; n=same.index(i)+1
    best=None
    for m in MARK:
        if clean(m['word'])!=c or m['telegram'] not in('*',t): continue
        k=m['nth']
        if k=='*' or (k=='*last' and n==len(same)) or (k.isdigit() and int(k)==n):
            if best is None or m['telegram']==t: best=m
    return best
UNITS={'hundred':100,'thousand':1000}
def numeral(v): return v.isdigit() or v.lower() in UNITS
def combine(vals):
    tot=cur=0; ok=True; last=10**9
    for v in vals:
        if v.lower()=='thousand': tot+=(cur or 1)*1000; cur=0
        elif v.lower()=='hundred': cur=(cur or 1)*100
        elif int(v) in(100,1000) and cur: cur*=int(v)
        else: cur+=int(v)
    return f"{tot+cur:,}"
out=[];cnt=[];reads=[]
SPECIAL={'D11':{('2','Thousand','4','80','8'):'2,4[..]88'}}
for t,d in T.items():
    b=USE[t]; seq=d['w']; toks=[]; c=defaultdict(int)
    for i,(ln,w) in enumerate(seq):
        if w.startswith('~'): out.append([t,ln,w,'struck','','','','']); continue
        if w.startswith('^'): out.append([t,ln,w[1:],'pencilled check word or note','','','','']); continue
        m=mark(t,i,w,seq); cls=m['class'] if m else None
        if cls=='plain': r=w; k=v=''; cl='clear'
        elif cls=='blind': r=''; k=v=''; cl='blind'
        elif cls=='runon': r=m['key_word']; k=v=''; cl='run together'
        else:
            h=look(b,m['key_word']) if cls=='near' else look(b,w)
            if h:
                k=h[0]; v=' / '.join(dict.fromkeys(h[1])); cl='key, near spelling' if cls=='near' else 'key'
                if len(h[1])>1 and SHUF is None: pass
                n=1+sum(1 for a in seq[:i] if clean(a[1])==clean(w)); r=(FORM.get((b,clean(w),f'{t}.{n}')) or FORM.get((b,clean(w),t)) or FORM.get((b,clean(w),''))) if SHUF is None else None
                if r is None:
                    r=re.sub(r'\s*[-=]\s*(ed|ing|n|er|Fought|cation)\b.*$','',h[1][0]); r=re.sub(r'\s*\(.*?\)','',r)
                if r in LOWER: r=r[0].lower()+r[1:]
                if v.startswith('['): cl='hole'; r=v
                elif b==12 and SRC[k]=='inferred': cl='key, value inferred'
            else: r=w; k=v=''; cl='clear'
        c[cl]+=1; src=''
        if cl.startswith('key'): src=SRC[k] if b==12 else f'Book No. {b}'
        if src=='print': c['print']+=1; c['print near']+=cl=='key, near spelling'
        if src=='draft': c['draft']+=1
        out.append([t,ln,w,cl,k,v,r,src]); toks.append((cl,w,k,v,r))
    # assemble
    s=[]; i=0
    PUN={'Period':'.','Comma':',','Interrogation':'?','Quotation':'"'}
    while i<len(toks):
        cl,w,k,v,r=toks[i]; base=v.split(' / ')[0]
        if cl=='blind': i+=1; continue
        if cl.startswith('key') and numeral(base):
            j=i
            while j<len(toks) and toks[j][0].startswith('key') and numeral(toks[j][3]): j+=1
            vals=[x[3] for x in toks[i:j]]
            if vals==['Hundred']: s.append(r); i=j; continue
            s.append(SPECIAL.get(t,{}).get(tuple(vals)) or combine(vals)); i=j; continue
        if base in PUN: s.append(PUN[base])
        elif cl=='clear' and clean(w) in('stop','halt','period') and t!='D17' and w!='': s.append('.')
        elif cl=='clear' and clean(w)=='pause': s.append(',')
        elif base in('Signature','Signed'): s.append('(signed)')
        else: s.append(r)
        i+=1
    x=' '.join(s); x=re.sub(r'(\d+)\. ?([AP]\.M\.)',r'\1 \2',x); x=re.sub(r'\s+([.,?])',r'\1',x)
    for a in open(W+'glue.tsv'):
        a=a.rstrip('\n').split('\t'); x=x.replace(a[0],a[1])
    x=re.sub(r'(^|[.?] )([a-z])',lambda m:m[1]+m[2].upper(),x)
    reads.append((t,d['head'],b,x))
    ciph=c['key']+c['key, near spelling']+c['key, value inferred']+c['hole']
    cnt.append([t,b,sum(1 for _,w in seq if w[0] not in '~^'),ciph,c['key'],c['key, near spelling'],c['key, value inferred'],c['hole'],c['print'],c['print near'],c['draft'],c['run together'],c['blind']])
if SHUF is None:
    with open(W+'words.tsv','w') as f:
        f.write('telegram\tledger_line\twritten\tclass\tkey_word\tbook_value\treading\tvalue_from\n')
        for o in out: f.write('\t'.join(map(str,o))+'\n')
    with open(W+'counts.tsv','w') as f:
        f.write('telegram\tbook\twords\tcipher_words\tread_exact\tread_near_spelling\tread_inferred\tholes\tof_which_from_print\tof_which_from_print_near\tof_which_from_draft\trun_together\tblind\n')
        for o in cnt: f.write('\t'.join(map(str,o))+'\n')
        s=[sum(o[i] for o in cnt) for i in range(2,13)]; f.write('all\t\t'+'\t'.join(map(str,s))+'\n')
    with open(W+'reading.txt','w') as f:
        for t,h,b,x in reads: f.write(f"== {t} | {' | '.join(h)} | Book {b}\n{x}\n\n")
else:
    with open(W+f'shuffled_{SHUF}.txt','w') as f:
        for t,h,b,x in reads: f.write(f"== {t} |\n{x}\n\n")
