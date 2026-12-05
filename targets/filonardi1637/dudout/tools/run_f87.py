# Mesure unique f.87 -> f.88r. Usage: python3 -I run_f87.py <dossier ms437> <sortie.json>
import sys,os,re,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from m2 import decode2,score,witnesses
B=sys.argv[1]
def load_cipher():
    seen=set(); segs=['']
    for f in ('C_f87r.txt','D_f87v.txt'):
        for line in open(os.path.join(B,'test-f87',f),encoding='utf-8'):
            m=re.match(r'^(87[rv]\.\d\d)\t(.*)$',line.rstrip('\n'))
            if not m: continue
            lid,t=m.groups()
            if lid in seen or re.match(r'^\d{1,3}( chiffres|$)',t): continue
            seen.add(lid)
            t=re.sub(r'\[sus:(\d+)\]',r'\1',t); t=re.sub(r'\[barré:\d+\]','',t); t=re.sub(r'\[[^\]]*\]','',t)
            t=re.sub(r'\{([^|}]*)\|[^}]*\}',r'\1',t)
            for part in re.split(r'(«[^»]*»)',t):
                if part.startswith('«'): segs.append('')
                else: segs[-1]+=re.sub(r'[^0-9]','',part)
    return [s for s in segs if s]
def load_ref():
    L=[l.split('\t',1)[1] for l in open(os.path.join(B,'test-f87','CLAIR-f88r-v1.txt'),encoding='utf-8') if re.match(r'^88r\.\d\d\t',l)]
    x=' '.join(L).replace('(?)','').replace('[','').replace(']','').lower().replace('j','i').replace('v','u')
    return re.sub(r'[^a-z]','',x)
if __name__=='__main__':
    KEY=json.load(open(os.path.join(B,'cle','KEY-SYSA-v1.json')))
    C=load_cipher(); ref=load_ref()
    if len(sys.argv)>3 and sys.argv[3]=='--dry':
        print('segments',[len(s) for s in C],'ref',len(ref)); sys.exit()
    dec=''.join(decode2(s,KEY) for s in C)
    sc=score(dec,ref)
    W=[score(''.join(decode2(s,k) for s in C),ref) for k in witnesses(KEY,200,1637)]
    res={'score':sc,'witness_max':max(W),'witness_mean':sum(W)/len(W),'margin':sc-max(W),
         'pass':bool(sc>=0.85 and sc-max(W)>=0.30),'decoded':dec,'ref':ref,'witnesses':W}
    json.dump(res,open(sys.argv[2],'w'),ensure_ascii=False,indent=1)
    print({k:res[k] for k in ('score','witness_max','witness_mean','margin','pass')})
