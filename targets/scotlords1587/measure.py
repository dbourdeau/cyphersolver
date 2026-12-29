import random,re,difflib,json,sys
D=sys.argv[1]
key=dict(l.rstrip('\n').split('\t') for l in open(D+"/key_tomokiyo.tsv"))
rows=[l.rstrip('\n').split('\t') for l in open(D+'/transcription.tsv')]
ref=dict(l.rstrip('\n').split('\t') for l in open(D+'/ref_gloss.txt'))
def norm(s): return re.sub('[^a-z?]','',s.lower().replace('j','i').replace('v','u'))
def dec(k,pg):
    out=[]
    for p,r,t in rows:
        if p!=pg: continue
        for tok in t.split():
            if tok==',': continue
            v=k.get(tok)
            if v is None and tok.endswith('_'): v=k.get(tok[:-1])
            if v is None and tok.isdigit(): v=k.get(tok+'_')
            out.append(v if v else '?')
    return ''.join(out)
def score(k):
    m=n=0;txt={}
    for pg in ('40r','41r'):
        a=norm(dec(k,pg)); b=norm(ref[pg]); txt[pg]=a
        sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
        m+=sum(x.size for x in sm.get_matching_blocks()); n+=len(b)
    return m/n,txt
s,txt=score(key)
letters=[k for k in key if not k[0].isdigit()]; nums=[k for k in key if k[0].isdigit()]
rnd=random.Random(2812); ctl=[]
for i in range(200):
    lv=[key[k] for k in letters]; nv=[key[k] for k in nums]; rnd.shuffle(lv); rnd.shuffle(nv)
    k2=dict(zip(letters,lv)); k2.update(zip(nums,nv)); ctl.append(score(k2)[0])
print(json.dumps({'agreement':round(s,4),'best_control':round(max(ctl),4),'mean_control':round(sum(ctl)/200,4),'pass':s>=0.85 and s>=max(ctl)+0.30,'decoded':txt},indent=1))
