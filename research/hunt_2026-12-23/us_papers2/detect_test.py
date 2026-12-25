"""python detect_test.py : hit rate and false alarms of detect.py (and of the old ana2.py) on real and made-up notices put into cached pages. Offline."""
import csv, json, random, re, sys, hashlib, os
S='C:/Users/dbour/AppData/Local/Temp/claude/s/588975942831/scratchpad/h3_us_papers2'; sys.path.insert(0,S); here=os.path.dirname(os.path.abspath(__file__)); os.chdir(S)
from ana import cached
import ana2
sys.path.insert(0,here); import detect
T='C:/Users/dbour/cypher-hunt500b/targets/'
pages=[]
for l in open('index.jsonl',encoding='utf8'):
    r=json.loads(l)
    if r['id'] not in [p[0] for p in pages]: pages.append((r['id'],r['tag'],cached(r['alto'])))
assert min(len(p[2]) for p in pages)>500, 'empty page text'
random.seed(1); random.shuffle(pages); DEV,TEST=pages[:len(pages)//2],pages[len(pages)//2:]
real=[]
def clay(f,tag):
    for b in re.split(r'(?m)^# No\. ',open(T+f,encoding='utf8').read())[1:]: real.append((tag,re.sub(r'\s+',' ',b.split('\n',1)[1]).strip()))
clay('timesfanny1853/clay1881_ads.txt','Times letters, spaced'); clay('timesaibara1854/clay1881_ads.txt','Times no vowels, respaced'); clay('timesdominoes1853/clay1881_ad.txt','Times mixed')
for d in ('times1874kate','blackseal1874aug','blackseal1874sep'):
    f=T+d+('/transcription.txt' if d=='times1874kate' else '/ciphertext.txt')
    if os.path.exists(f): real.append(('Times letters, spaced',re.sub(r'\s+',' ',''.join(re.sub(r'^\d+\s+','',x) for x in open(f,encoding='utf8') if not x.startswith('#')))))
E_='C:/Users/dbour/.codex/worktrees/hunt500/cypher/research/hunt_2026-12-16/newspapers/'
rows=list(csv.DictReader(open(E_+'echo.tsv',encoding='utf8'),delimiter='\t')); rnd=random.Random(2)
for ty in ('alphabetic','alphanumeric'):
    for r in rnd.sample([r for r in rows if r['type']==ty],25): real.append((f'Echo {ty} (28 signs)',r['first14']+' '+r['last14']))
for r in json.load(open(E_+'fides.json',encoding='utf8')):
    p=re.findall(r'\d+\.\d+',r['status']); real.append(('Times FIDES (4 pairs only)','FIDES.--'+' '.join(p[:4])))
PL=['MEET ME AT THE OLD PLACE TUESDAY AT THREE COME ALONE AND BRING THE LETTERS WITH YOU','MY DARLING I CANNOT WRITE TO YOU AT HOME YOUR FATHER SUSPECTS US BE PATIENT AND TRUE','HAVE YOU FORGOTTEN YOUR PROMISE WRITE TO THE HERALD OFFICE OR I SAIL ON SATURDAY',
'THE MONEY WILL BE LEFT WITH THE CLERK ASK FOR THE PARCEL MARKED WITH A RED CROSS','ALL IS FORGIVEN COME HOME AT ONCE MOTHER IS VERY ILL AND ASKS FOR YOU EVERY DAY','DO NOT CALL AGAIN WE ARE WATCHED I WILL PASS YOUR WINDOW ON THURSDAY EVENING']
CW=['Lily falcon amber seventh turnip gravel Boston ledger owl cinder maple','Orange kettle twelve harbor velvet anchor pigeon candle sorrow mill','Violet bishop copper lantern river nine saddle meadow clock ivory']
rr=random.Random(3); AZ='ABCDEFGHIJKLMNOPQRSTUVWXYZ'
def tr(p,k): return p.translate(str.maketrans(AZ,k))
def case(s): return s.capitalize() if rr.random()<.7 else s
made=[]
for p in PL:
    k=rr.randint(1,25); K=list(AZ); rr.shuffle(K); K=''.join(K)
    made+=[('Caesar',case(tr(p,AZ[k:]+AZ[:k]))),('Atbash',case(tr(p,AZ[::-1]))),('reversed',case(p[::-1])),('keyed substitution, spaced',case(tr(p,K))),
           ('keyed substitution, groups of 5',' '.join(re.findall('.{1,5}',tr(p.replace(' ',''),K)))),
           ('digits, letter numbers',' '.join(str(AZ.index(c)+1) for c in p.replace(' ',''))[:120]),('digits, page.line',' '.join(f'{rr.randint(1,300)}.{rr.randint(1,40)}' for _ in range(9))),
           ('digits, 4-5 figure groups',' '.join(str(rr.randint(1000,99999)) for _ in range(8)))]
made+=[('code words (real words)',c) for c in CW]
SUB={'a':'n','e':'c','c':'e','o':'0','l':'1','i':'l','n':'u','u':'n','h':'b','b':'h','r':'t','t':'f','s':'8','m':'rn','w':'vv','y':'v','g':'q','d':'cl','5':'S','0':'O','1':'l','8':'3','6':'5','3':'8'}
def noise(s,rate,r):
    o=''
    for ch in s:
        x=r.random()
        if x<rate*.6 and ch!=' ':
            q=SUB.get(ch.lower(),r.choice("abcdefghijklmnopqrstuvwxyz")); o+=q.upper() if ch.isupper() and len(q)==1 else q
        elif x<rate*.75: continue
        elif x<rate*.9: o+=ch+' '
        elif x<rate: o+=r.choice("*?.,'^")
        else: o+=ch
    return o
def lay(s,r):
    o=[];l=''
    for w in s.split(' '):
        if len(l)+len(w)>r.randint(34,44): o.append(l); l=w
        else: l=(l+' '+w).strip()
    return '\n'.join(o+[l])
def old(t): return [(s,'L',a,b) for s,a,b in ana2.letters(t)]+[(0,'N',m.start(),m.end()) for m in re.finditer(r'(?:\b\d{1,5}\b[ \n.,;:\-—]{1,3}){9,}',t)]
def fa(PG,f): 
    n=[len(f(t)) for _,_,t in PG]; return sum(n)/len(n),sorted(n)[len(n)//2],max(n)
def rate(PG,items,f,nz,reps):
    res={}
    for i,(ty,s) in enumerate(items):
        for k in range(reps):
            r=random.Random(i*100+k); _,_,t=PG[r.randrange(len(PG))]; nl=[m.start() for m in re.finditer('\n',t)] or [0]; q=r.choice(nl); w=lay(noise(s,nz,r),r)
            x=t[max(0,q-6000):q]+'\n'+w+t[q:q+6000]; a=min(q,6000)+1; b=a+len(w)
            h=any(min(e,b)-max(c,a)>=0.3*len(w) for _,_,c,e in f(x)); v=res.setdefault(ty,[0,0]); v[0]+=h; v[1]+=1
    return res
if __name__=='__main__':
    which=sys.argv[1] if len(sys.argv)>1 else 'dev'; PG=DEV if which=='dev' else TEST; k0=0 if which=='dev' else 1; real=real[k0::2]; made=made[k0::2]
    from collections import Counter
    H=[p for p in PG if p[1]=='H']
    for nm,f in (('OLD ana2.py',old),('NEW detect.py',detect.find)):
        print(f'\n{nm}  [{which}: {len(PG)} pages, {len(H)} Herald]  false alarms per page mean/median/max: all %.1f / %d / %d'%fa(PG,f),' Herald %.1f / %d / %d'%fa(H,f))
        R={n:rate(PG,real+made,f,n,6) for n in (0.0,0.04,0.10,0.18)}
        print('  %-36s'%'type (noise 0, 4, 10, 18 per cent)',)
        for ty in R[0.0]: print('  %-36s'%ty,'  '.join('%3d/%-3d'%tuple(R[n][ty]) for n in R))
        for lab,its in (('ALL REAL',real),('ALL MADE-UP',made)):
            tys={a for a,_ in its}; print('  %-36s'%lab,'  '.join('%3.0f%%   '%(100*sum(R[n][t][0] for t in tys)/sum(R[n][t][1] for t in tys)) for n in R))
        if f is detect.find: print('  false alarms by kind',Counter(k.split(':')[0] for _,_,t in PG for _,k,_,_ in f(t)),' on Herald',Counter(k.split(':')[0] for _,_,t in H for _,k,_,_ in f(t)),' by year',{y:'%.1f'%(sum(len(f(t)) for i,_,t in H if '/'+y in i)/max(1,sum('/'+y in i for i,_,_ in H))) for y in ('1866','1874','1878')})
        HR=rate(H,real+made,f,0.1,6); L=[t for t in HR if 'code words' not in t]; print('  Herald pages only, noise 10: %.0f%% (code words left out)'%(100*sum(HR[t][0] for t in L)/sum(HR[t][1] for t in L)))
        # three cipher notices printed one under another
        c=0
        for q in range(60):
            r=random.Random(q); a3='\n'.join(lay(noise(r.choice([m for m in made if 'digit' not in m[0] and 'code' not in m[0]])[1],.1,r),r) for _ in range(3)); t=PG[r.randrange(len(PG))][2]; p=r.choice([m.start() for m in re.finditer('\n',t)])
            x=t[max(0,p-6000):p]+'\n'+a3+t[p:p+6000]; lo=min(p,6000); c+=any(min(e,lo+len(a3))-max(b,lo)>30 for _,_,b,e in f(x))
        print('  three letter-cipher notices in a row, noise 10: %d/60 groups found'%c)
