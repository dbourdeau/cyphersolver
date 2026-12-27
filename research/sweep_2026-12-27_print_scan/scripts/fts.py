import sys,json,subprocess,time,urllib.parse,os,re
sys.stdout.reconfigure(encoding='utf8')
LA="""scriptor scripsit scripsi scribere scribat scriptum scriptus liber librum libri nomen nomine deo deus dei gratias amen finit finito explicit incipit presbiter presbyter monachus monachi frater fratris christus christi domini dominus domino qui sancti sancte sancta sanctus maria iohannes iohannis petrus paulus episcopus abbas legis legerit legentem anima animam peccator indignus sacerdos diaconus levita memento mei orate pro oremus puella puellam amor amica femina feminam mulier mulierem uxor virgo virginem vinum vino medicina contra sanguis sanguinem probatum secretum omnipotens omnis semper eternam vitam eius illius magister magistri clericus cum que non sunt est esse vita mors auctor filius patris spiritus regis rex rogo quicumque aliquis hominem homo coitum meretrix lacrimas miserere salve vale valete lector lege feliciter wilhelmus henricus heinricus rodbertus conradus nicolaus adam benedictus gregorius gerardus hugo""".split()
A23='abcdefghiklmnopqrstuxyz'
def n(w): return w.replace('j','i').replace('v','u').replace('w','uu')
def sysA(w): return ''.join({'a':'b','e':'f','i':'k','o':'p','u':'x'}.get(c,c) for c in n(w))
def sysB(w): return ''.join(A23[(A23.index(c)+1)%23] for c in n(w))
GR='αμην θεου θεος κυριε κυριου χειρ γραφω γραψας γραψαντος μοναχος μοναχου ιερευς ιερεως ιερομοναχος δοξα τελος ταπεινος αμαρτωλος αμαρτωλου νικολαος ιωαννης ιωαννου γεωργιος γεωργιου κωνσταντινος δημητριος μιχαηλ βοηθει βοηθησον δουλω δουλου χριστε χριστου βιβλος ονομα τον του και θεω χαρις ετελειωθη εγραφη παρα διακονος αναγνωστης νοταριος μαρια παναγια θεοτοκε θεοδωρος βασιλειος γρηγοριος μανουηλ λεων λεοντος στεφανος'.split()
N=dict(zip('αβγδεϛζηθικλμνξοπϙρστυφχψωϡ','θηζϛεδγβαϙποξνμλκιϡωψχφυτσρ'))
def sysG(w): return ''.join(N[c] for c in w.replace('ς','σ'))
def page(term,p,rows):
    f='out/'+urllib.parse.quote(term,safe='')+'_%d.json'%p
    if not os.path.exists(f):
        u='https://archive.org/services/search/beta/page_production/?service_backend=fts&hits_per_page=%d&page=%d&user_query=%s'%(rows,p,urllib.parse.quote('"%s"'%term))
        for t in range(40):
            r=subprocess.run(['curl','-s','-m','60','-A','manuscript-research-script/1.0','-w','\n%{http_code}',u],capture_output=True).stdout.decode('utf8','replace'); b,c=r.rsplit('\n',1); time.sleep(3)
            if c in('403','429'): sys.exit('BLOCKED '+c)
            try: ok=json.loads(b)['response']['header']['succeeded']
            except Exception: ok=False
            if ok: break
            time.sleep(min(120,10*(t+1)))
        else: print('FAILED',term,p,flush=True); return None
        open(f,'w',encoding='utf8').write(b)
    return json.load(open(f,encoding='utf8'))['response']['body']['hits']
def q(term,rows=8,maxp=4):
    o=[]; tot=0
    for p in range(1,maxp+1):
        h=page(term,p,rows)
        if not h: break
        tot=h.get('total',0) or 0
        for x in h['hits'] or []:
            fl=x['fields']
            for s in x.get('highlight',{}).get('text',[]): o.append((term,fl['identifier'],str(fl.get('title'))[:80],str(fl.get('date',''))[:4],re.sub(r'\s+',' ',s)))
        if p*rows>=tot or tot>(400 if maxp<5 else 4000): break
    print(term,tot,len(o),flush=True); return o
if __name__=='__main__':
    T=[]
    for w in LA:
        if len(w)>=4:
            for s in (sysA(w),sysB(w)):
                if s!=n(w): T.append((s,w))
    for w in GR:
        if len(w)>=4: T.append((sysG(w),w))
    if sys.argv[1:]: T=[(t,'') for t in sys.argv[1:]]
    R=[]
    for s,w in T:
        R+=[(w,)+x for x in q(s)]; json.dump(R,open('all.json','w',encoding='utf8'),ensure_ascii=False)
    json.dump(R,open('all.json','w',encoding='utf8'),ensure_ascii=False); print(len(R))
