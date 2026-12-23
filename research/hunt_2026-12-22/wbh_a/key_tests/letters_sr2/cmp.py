import glob,re,difflib,json,os,sys
D='C:/Users/dbour/cypher-hunt500b/research/hunt_2026-12-22/wbh_a/transcripts/'
def parse(f):
    h={};body=[];cur=None
    for l in open(f,encoding='utf8'):
        l=l.rstrip('\n')
        if l.startswith('# '):
            k,_,v=l[2:].partition(':'); 
            if k.strip() in h and not v: continue
            h[k.strip()]=h.get(k.strip(),'')+v.strip(); cur=k.strip()
        elif l.startswith('#') and cur: h[cur]+=' '+l.lstrip('# ').strip()
        elif l.startswith('=='): body.append(('PAGE',l[2:].strip()))
        elif l.strip(): body.append(('L',l.strip()))
    groups=[g for t,x in body if t=='L' for g in x.split()]
    return h,body,groups
if __name__=='__main__':
    out={}
    for fa in sorted(glob.glob(D+'r*.passA.txt')):
        stem=os.path.basename(fa).split('.')[0]; fb=D+stem+'.passB.txt'
        ha,_,ga=parse(fa); hb,_,gb=parse(fb)
        a=''.join(ga); b=''.join(gb)
        sm=difflib.SequenceMatcher(None,a,b,autojunk=False); m=sum(x.size for x in sm.get_matching_blocks())
        out[stem]=dict(nA=len(ga),nB=len(gb),lA=len(a),lB=len(b),agree=round(2*m/max(1,len(a)+len(b)),3))
        print(stem,out[stem], '| A:',' '.join(ga[:3]),'..',' '.join(ga[-2:]),'| B:',' '.join(gb[:3]),'..',' '.join(gb[-2:]))
    json.dump(out,open(os.path.dirname(__file__)+'/cmp.json','w'),indent=0)
