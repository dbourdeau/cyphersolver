"""table2.py: the table of the second round. Union of the proofs of the first round (align.py, 63 volumes) and of recount.py (277 print files, all OR army scans on disk) with
the No. 10 telegrams that the first sorting had left aside (EXTRA: at least two different table words agree with the print and none is against) and the telegram of 18 December 1862 in the Lincoln Papers.
Writes no10_table_final.tsv, round2/new_proofs.tsv (what the second round added) and round2/table_counts.txt"""
import recount as RC
from recount import *
from verify_table import R as R1, date
from final_table import CONTRA,HOMO,VAR
EXTRA='16-8105-3 16-8142-1 16-8164-1 16-8171-2 16-8180-2 16-8181-1 16-8189-1 16-8197-1 16-8240-1 16-8303-2 16-8336-2 16-8397-2 22-6045-1 22-6048-1 22-6039-2 22-6108-2 22-6219-1 22-6220-1 22-6221-1'.split()
B.update(pickle.load(open(R2+'unsorted.pkl','rb')))
LP='Lincoln Papers 20259'
lp=norm("Recd 3.45 PM in Cipher Head Qrs A of P Dec 18th 3.30 PM 1862 His Excellency A. Lincoln Prest U.S. Telegraph Lines have been down all day. Will answer you in reference to George Patten in a day or two Our dead are all buried and the wounded are being cared for. The whole Army is in good condition but our loss will much exceed the figures I first named to you will probably reach ten thousand (10.000) A. E. Burnside Maj Gen Comdg")
# --- places
# not No. 10, though the first sorting put them there (names_check.py): 16-8401-1 has Asia = Halleck and Rodney = Grant; 16-8251-3 has Bangor = Grant and Austria = Secretary of War
OTHERBOOK={'16-8401-1','16-8251-3'}
# the volunteers' "Adam" / "Advent" is Adorn / Adverb on the page image
for i,(x,y) in {'16-8197-1':('Adam','Adorn'),'16-8244-2':('Adam','Adorn'),'16-8247-1':('Adam','Adorn'),'22-6206-1':('Advent','Adverb')}.items():
    assert x in TT[i]['text'],i; TT[i]['text']=TT[i]['text'].replace(x,y,1)
# flagged by names_check.py and settled by reading ledger and print
SETTLED={'16-8197-1':'Adorn (Schenck): print addressed to Whipple, adjutant general at Schenck\'s headquarters in Baltimore','16-8236-1':'Animal is the address, Adonis the first word of the text: both agree, the script took the wrong gap','16-8318-3':'Bogus = L. Thomas, Adjutant General: agrees',
 '22-5984-1':'"Adam P. Sumner": a stray word before Porter in a list; 7 other names agree','22-6024-1':'Berlin is the town in Maryland; adverb is a real disagreement (print: Franklin), 5 other names agree','22-6030-1':'Berlin is the town','22-6037-1':'Berlin is the town',
 '22-6050-1':'McClellan signs in print (name broken in the scan)','22-6063-1':'Burnside signs in print (name broken in the scan)','22-6069-3':'ledger signed Argyle (Burnside), print signed by Parke, the chief of staff: a real disagreement in the signature',
 '22-6139-1':'Adam is in a covering line that the print leaves out','22-6157-2':'Steuben is in a covering line that the print leaves out','22-6194-1':'Advent for Burnside: slip or doubtful reading; the copy in mssEC 16 p. 88 has Adverb','22-6048-1':'two telegrams joined; Argus is in the first, which the print does not have'}
ids=[i for i in IDS if i[:2]!='19' and i not in OTHERBOOK]+[i for i in EXTRA if i not in IDS]
P={i:places(i) for i in ids}; P['22-6073-1']=[(1.0,LP,0,lp)]
# first round: place in the 63 volumes
OLD={r['word']:r for r in csv.DictReader(open(R2+'no10_table_round1.tsv'),delimiter='\t')}
import final_table as F
def old_place(i):
    r=R1.get(i)
    if not r or r['book']!='10' or (float(r['coverage'])<.35 and i not in F.LATE): return None
    w=align.norm(TT[i]['text'])
    if i in F.LATE:
        n=NP[i]; v,q=n['volume'],int(n['pos']); a=max(0,q-12); return (0,v,q,align.corpus()[0][v][a:a+45+len(w)])
    return align.find(w)[0]
NP={r['id']:r for r in csv.DictReader(open(O+'noprint.tsv'),delimiter='\t')}
P1={i:p for i in ids if (p:=old_place(i))}
found=[i for i in ids if P[i] or i in P1]
par={i:i for i in found}; RC.par=par; RC.P=P; RC.W=W={i:align.norm(TT[i]['text']) for i in found}
for n,a in enumerate(found):
    for b in found[:n]:
        if root(a)!=root(b) and (same(a,b) or a in P1 and b in P1 and P1[a][1]==P1[b][1] and abs(P1[a][2]-P1[b][2])<=80 and difflib.SequenceMatcher(None,W[a],W[b],autojunk=False).quick_ratio()>.5): par[root(a)]=root(b)
# proofs the script cannot line up, read by eye (print, page, printed words)
EYE={('baltic','16-8147-2'):('OR I/19/2',533,'general schurz to thoroughfare gap'),('banjo','22-6058-1'):('OR I/21',787,'hon gideon welles secretary of the navy washington'),('orbit','16-8307-1'):('OR I/27/3',433,'major general couch harrisburg pa')}
PR=collections.defaultdict(dict); AG=collections.defaultdict(dict); FORM=collections.defaultdict(set); SRC={}; new=[]
for i in found:
    w=W[i]; S=[('2',x,segs(w,x[3])) for x in P[i]]+([('1',P1[i],segs(w,P1[i][3]))] if i in P1 else [])
    for p,x in enumerate(w):
        b=base(x)
        if b not in MEAN: continue
        hit=ag=None; same_=False
        for k,pl,s in S:
            if s[p] is None: continue
            if s[p][0]=='same': same_=True; continue
            if RX[b].search(s[p][1]):
                if not hit or k=='1': hit=(k,pl,s[p])
            elif s[p][0]=='mid' and s[p][1] and not ag: ag=(k,pl,s[p])
        if hit:
            k,pl,s=hit; PR[b].setdefault(root(i),{})[i]=(k,vol(pl[1]) if k=='2' and pl[1]!=LP else pl[1],page(pl[1],pl[2]+70) if k=='2' else '',s,' '.join(w[max(0,p-3):p+4])); FORM[b].add(x)
        elif ag and not same_: AG[b].setdefault(i,f"{i}: {' '.join(w[max(0,p-1):p+2])} > {ag[2][1][:50]}")
for (b,i),(v,p,t) in EYE.items(): PR[b].setdefault(root(i),{})[i]=('2',v,p,('by eye',t),b); FORM[b].add(b); AG[b].pop(i,None)
def yr(i):
    t=TT[i]; h=' '.join(t['text'].split('\n')[:4]); y=re.search(r'18(6[2-5])',h); y2=re.search(r"\b(6[23])\b",h); m=date(t)[:3].lower(); mo='jan feb mar apr may jun jul aug sep oct nov dec'.split(); m={'mch':'mar','apl':'apr'}.get(m,m)
    if m not in mo: return None
    k=mo.index(m)+1; pp=int(t['ptr'][0]); y='18'+y[1] if y else '18'+y2[1] if y2 else ('1862' if k>=7 else '1863') if i[:2]=='22' else ('1862' if pp<8198 else '1863')
    if y=='1862' and k<8: y='1863'
    d=re.search(r'\b(\d{1,2}) [A-Z][a-z]{2,4}\.? 18[56]\d',h)  # day before the month (2 Nov. 1862)
    return y+'-%02d-%02d'%(k,int(d[1] if d else re.search(r'\d+$',date(t))[0]))
def pg(i): return 'mssEC %s p. %s'%(i[:2],TT[i]['pages'][0][5:].strip('[]'))
FZ={l.split('\t')[0] for l in open(O+'no10_table.tsv')}
rows=[]
for b in sorted(MEAN):
    n=len(PR[b]); cls='two or more telegrams' if n>=2 else 'one telegram' if n==1 else 'by the printed pair only'
    if not n and not PR[MATE[b]]: continue
    dd=sorted(x for x in (yr(next(iter(v))) for v in PR[b].values()) if x); rng=dd[0]+' to '+dd[-1] if len(dd)>1 else ''.join(dd)
    rows.append([b,MEAN[b],cls,n,MATE[b],len(PR[MATE[b]]),'; '.join(' = '.join(dict.fromkeys(pg(x) for x in v)) for v in PR[b].values()),rng,' '.join(sorted(FORM[b]-{b})),' | '.join(AG[b].values()),'yes' if b in HOMO else '','yes' if b in FZ else '',CONTRA.get(b,'')])
    o=OLD.get(b); on=int(o['independent_telegrams']) if o else -1
    if min(max(on,0),2)!=min(n,2) or not o:
        for r,v in PR[b].items():
            for i,z in v.items(): new.append([b,MEAN[b],o['class'] if o else 'not in the table',cls,i,pg(i),z[1],z[2],z[4],z[3][0]+': '+z[3][1][-90:] if z[3][0]=='head' else z[3][0]+': '+z[3][1][:90]])
if __name__=='__main__':
    csv.writer(open(O+'no10_table_final.tsv','w'),delimiter='\t',lineterminator='\n').writerows([['word','meaning','class','independent_telegrams','printed_pair','telegrams_for_pair','proof','date_range','other_forms','against','also_a_plain_word','in_the_frozen_table','reassigned']]+rows)
    csv.writer(open(R2+'new_proofs.tsv','w'),delimiter='\t',lineterminator='\n').writerows([['word','meaning','class_before','class_now','telegram','ledger_page','print','page','ledger_words','printed_words']]+new)
    c=collections.Counter(r[2] for r in rows); T={x for b in PR for v in PR[b].values() for x in v}; G={r for b in PR for r in PR[b]}
    L={frozenset((r[0],r[4])) for r in rows}; both=[l for l in L if all(PR[x] for x in l)]
    def own(l):
        a,b=(set(PR[x]) for x in l); return bool(a and b and len(a|b)>=2)
    out=[f"words {len(rows)} on {len(L)} printed lines; {dict(c)}",f"ledger telegrams with a proof {len(T)} ({dict(collections.Counter(x[:2] for x in T))}), independent {len(G)}",f"lines with both words proved {len(both)}; each in a telegram of its own {sum(map(own,both))}",
      f"No. 10 telegrams looked for {len(ids)}, found in print {len(found)}"]
    open(R2+'table_counts.txt','w').write('\n'.join(out)+'\n'); print('\n'.join(out))
    print('round 1 words lost:',[(b,OLD[b]['independent_telegrams'],len(PR.get(b,{}))) for b in OLD if len(PR.get(b,{}))<int(OLD[b]['independent_telegrams'])])
    for r in new: print(r)
    import names_check as NC
    bad=[]
    for i in found:
        ok,o,nn=NC.check(i,P[i]+([P1[i]] if i in P1 else []))
        if (o or nn) and i not in SETTLED: bad.append((i,ok,o,nn))
    print('names check:',len(found),'telegrams, not settled:',bad); assert not bad, 'a proof telegram contradicts the names of No. 10: read it before it is used'
    print('AGAINST'); [print(r[0],'|',r[9]) for r in rows if r[9]]
