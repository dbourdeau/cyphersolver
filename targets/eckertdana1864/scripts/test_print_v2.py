"""test_print_v2.py: made AFTER the frozen test, to separate faults of the scorer from faults of the key.
Changes: words broken at a line end are joined; number words and numerals are compared as numbers; short stems (3 letters) count.
 score the book values against the Official Records print.
 python3 -I test_print.py WORKDIR PRINTDIR"""
import csv,re,sys,random,difflib
W,P=sys.argv[1]+'/',sys.argv[2]+'/'
VOL={'D05':['013202'],'D06':['013702','014003'],'D07':['013702','014003'],'D08':['013702','014003'],'D09':['013702','014003'],'D10':['013702','014003'],'D11':['013702','014003'],'D12':['013702','014003'],'D13':['013702','014003'],'D15':['013702','014003'],'D16':['013702','014003'],'D19':['013702','014003']}
NUM={'one':'1','two':'2','three':'3','four':'4','five':'5','six':'6','seven':'7','eight':'8','nine':'9','ten':'10','first':'1','eighth':'8','nineteenth':'19','twenty':'20','thirty':'30','fifty':'50','sixty':'60','seventy':'70'}
def tok(s): return [NUM.get(w,w) for w in re.findall(r'[a-z0-9]+',s.lower().replace(',',''))]
SKIP={'Period','Comma','Interrogation','Quotation','Signature','Signed'}
STOP={'the','of','in','a','to','and','or','be','been','has','gen','genl','maj','lieut','brig','d','c','ed','ing'}
def load(book): 
    d={}
    for r in csv.DictReader(open(W+('key_book2_mssEC47.tsv' if book=='2' else 'key_book1_used.tsv')),delimiter='\t'): d.setdefault(r['word'].lower(),[]).append(r['meaning'])
    return d
USE={r['telegram']:r['book'] for r in csv.DictReader(open(W+'book_used.tsv'),delimiter='\t')}
KEY={b:load(b) for b in '12'}
rows=[r for r in csv.DictReader(open(W+'words.tsv'),delimiter='\t')]
TXT={}
def text(v):
    if v not in TXT: TXT[v]=tok(open(P+f'warofrebellion{v}rootrich.norm',errors='replace').read())
    return TXT[v]
def locate(clear,v):
    """best window by clear words only: 5-word runs of the ledger's own clear text"""
    t=text(v); idx={}
    for i in range(len(t)-3): idx.setdefault(tuple(t[i:i+4]),[]).append(i)
    hits=[]
    for run in clear:
        for i in range(len(run)-3):
            for j in idx.get(tuple(run[i:i+4]),[]) if len(idx.get(tuple(run[i:i+4]),[]))<6 else []: hits.append(j)
    if not hits: return None
    hits.sort(); best=max(hits,key=lambda h:sum(1 for x in hits if abs(x-h)<900)); near=[x for x in hits if abs(x-best)<900]
    return len(near),min(near),max(near),v
def score(t,values,win):
    ws=[r for r in rows if r['telegram']==t and r['class'] not in('blind','struck','commencement')]
    print_=text(win[3])[max(0,win[1]-60):win[2]+80]
    A=[];own=[]
    for i,r in enumerate(ws):
        if r['class'].startswith('key'): A.append(f'\x00{i}'); own.append(i)
        else:
            for w in tok(r['reading'] if r['class']=='run together' else r['written']): A.append(w); own.append(i)
    m=difflib.SequenceMatcher(None,A,print_,autojunk=False).get_matching_blocks()
    ok=n=0; miss=[]
    pos={}
    for b in m:
        for k in range(b.size): pos[b.a+k]=b.b+k
    keys=sorted(pos)
    for a,x in enumerate(A):
        if not x.startswith('\x00'): continue
        r=ws[int(x[1:])]; vals=values(r)
        if r['book_value'].split(' / ')[0] in SKIP: continue
        lo=max([pos[k] for k in keys if k<a] or [-1]); hi=min([pos[k] for k in keys if k>a] or [len(print_)])
        la=max([k for k in keys if k<a] or [-1]); ha=min([k for k in keys if k>a] or [len(A)])
        if la<0 or ha>=len(A) or ha-la>9 or hi-lo>25: continue      # place not bracketed by print
        seg=print_[lo+1:hi]; seg2=seg+[seg[q]+seg[q+1] for q in range(len(seg)-1)]; n+=1; good=False
        for v in vals:
            full=tok(v); c=[w for w in full if w not in STOP] or full
            for w in c:
                for s in seg2:
                    if s==w or (len(w)>3 and len(s)>3 and s[:4]==w[:4]) or (w=='hundred' and re.fullmatch(r'\d+00',s)) or (w=='thousand' and re.fullmatch(r'\d+000',s)) or (w.isdigit() and s.isdigit() and len(s)>len(w) and s.startswith(w.rstrip('0'))) or s==w+'th' or (len(w)==4 and w.endswith('e') and s.startswith(w[:3])) or (w=='city' and s=='cities') or (w=='day' and s=='days') or (w=='gun' and s=='guns') or (w=='rhodes' and s=='rodes'): good=True
            if v.startswith(('Right','Hardee')) and any(s in('wright','hardie') for s in seg): good=True
        ok+=good
        if not good: miss.append((r['written'],'/'.join(vals),' '.join(seg)[:70]))
    return ok,n,miss
def main():
    clear={}; 
    for t in VOL:
        run=[];runs=[]
        for r in rows:
            if r['telegram']!=t: continue
            if r['class']=='clear': run+=tok(r['written'])
            else: runs.append(run); run=[]
        clear[t]=runs+[run]
    real=lambda r: r['book_value'].split(' / ')
    tot=[0,0]; wins={}
    for t in VOL:
        c=[x for x in (locate(clear[t],v) for v in VOL[t]) if x]
        if not c or max(c)[0]<8: print(t,'not found in print',max(c)[0] if c else 0); continue
        wins[t]=max(c); ok,n,miss=score(t,real,wins[t]); tot[0]+=ok; tot[1]+=n
        print(t,wins[t][3],'run hits',wins[t][0],f'{ok}/{n}',miss)
    print('REAL',tot,round(tot[0]/max(1,tot[1]),4))
    res=[]
    for seed in range(100):
        rnd=random.Random(seed); sh={}
        for b in '12':
            ks=sorted(KEY[b]); vs=[KEY[b][k] for k in ks]; rnd.shuffle(vs); sh[b]=dict(zip(ks,vs))
        a=b_=0
        for t in wins:
            ok,n,_=score(t,lambda r:sh[USE[r['telegram']]][r['key_word']],wins[t]); a+=ok; b_+=n
        res.append(a/b_)
    print('SHUFFLED mean',round(sum(res)/100,4),'max',round(max(res),4))
main()
