"""tiers.py SETTLED... : decode settled transcriptions with the frozen system (code/decode.py) and listed doubts.
Doubts: [ab] one sign a or b; (ix|x) alternative spellings of different length (e.g. Berghman's x with an i-like lead-in).
Within a run, alternatives are chosen word by word: the first alternative whose decode is in the lexicon wins and its length
carries the key on; otherwise the first alternative is kept. Lexicon = words seen at least 3 times in the archive's machine text."""
import re,sys,itertools
sys.path.insert(0,'code'); from decode import runs,dec_run,A
_F={l.split('\t')[0]:int(l.split('\t')[1]) for l in open('work/lexicon.txt')}
_SHORT=set(open('work/short_words.txt').read().split())
_EXTRA=set(open('work/lexicon_extra.txt').read().split())
LEX={w for w,f in _F.items() if (len(w)<=3 and w in _SHORT) or (4<=len(w)<=5 and f>=5) or (len(w)>=6 and f>=3)}|_EXTRA|_SHORT
def alts(w):
    parts=re.findall(r'\[([^\]]+)\]|\(((?:[^()])*)\)|([^\[\(])',w)
    opts=[list(a) if a else ([x for o in b.split('|') for x in alts(o)] if b else [c]) for a,b,c in parts]
    return [''.join(p) for p in itertools.product(*opts)]
def nlet(w): return sum(1 for c in w.lower().replace('ij','y') if c in A or c=='?')
def prep(t):
    t=t.replace('æ','x')
    t=re.sub(r'\{([^{}]*)=\}([^{]*?)\{=([^{}]*)\}',lambda m:'{'+m.group(1)+m.group(3)+'}'+m.group(2),t)
    return ''.join(' ' if c in '—–' else c for c in t)
def decode_run(r,beam=300):
    """choose among listed alternatives the path through the run with most lexicon words (ties: earlier alternatives)."""
    paths=[(0,0,[])]  # (score, phase, choices)
    for w in r:
        As=alts(w); nxt=[]
        for sc,ph,ch in paths:
            for i,a in enumerate(As):
                o=dec_run([a],ph)[0]
                nxt.append((sc+(o in LEX and len(o)>1)+0.5*(o in LEX and len(o)==1),ph+nlet(a),ch+[(a,o,i)]))
        nxt.sort(key=lambda x:(-x[0],[c[2] for c in x[2]]))
        seen=set(); paths=[]
        for p in nxt:
            k=(p[1]%4,p[2][-1][0])
            if (p[1]%4,tuple(c[2] for c in p[2][-3:])) in seen: continue
            seen.add((p[1]%4,tuple(c[2] for c in p[2][-3:]))); paths.append(p)
            if len(paths)>=beam: break
    best=paths[0][2]; out=[]; ph=0
    for w,(a,o,i) in zip(r,best):
        As=alts(w); res=[(x,dec_run([x],ph)[0]) for x in As]; good=[(x,y) for x,y in res if y in LEX]
        out.append((w,As,res,good if (a,o) in good else [],o)); ph+=nlet(a)
    return out
def main():
    for f in sys.argv[1:]:
        print('==',f)
        for r in runs(prep(open(f).read())):
            for w,As,res,good,o in decode_run(r):
                outs=sorted({x for _,x in res})
                print(f'  {w:22s} {"/".join(outs)[:60]:60s} {"LEX:"+"/".join(sorted({x for _,x in good})) if good else ""}')
if __name__=='__main__': main()
