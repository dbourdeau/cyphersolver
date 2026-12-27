"""Halm's Catalogus (archive.org OCR): cut into entries for the four monasteries, search terms, count hits. Usage: halm_scan.py [show]"""
import re,sys,glob
sys.stdout.reconfigure(encoding='utf-8')
T={'secret':r'secret[aeio]|secretior','cryptogr/steganogr':r'(?i)cr[yi]ptogr|steganogr','occult':r'(?i)occult[aeio]\w* (lit|script|not|char)|(lit|script|not|char)\w* occult','ignot':r'(?i)(lit|script|not|char|lingu)\w* ignot|ignot\w* (lit|script|not|char|lingu)','arcan':r'(?i)arcan','enigm':r'(?i)a?enigm','runic':r'(?i)run(ic|ae|ar|is)\b|runic','notis':r'(?i)tironian|notis? ','characteres':r'(?i)character(es|ibus|a)\b','alphabet':r'(?i)alphabet','legi nequit':r'(?i)legi ne|legi non|difficil\w* lect|vix leg','Graecis litteris':r'(?i)gr[ae]+cis litt?eris|litt?eris gr','hebraic':r'(?i)hebraic\w* (lit|alph|char)','magic/incant':r'(?i)magic|incantat|carmin\w* ad sang|benedictio\w* ad','peregrin':r'(?i)peregrin\w* (lit|char)|barbar\w* (lit|char)'}
def rng(n): return 'Fr' if 6201<=n<=6800 else 'Te' if 18000<=n<=19900 else 'Em' if 14000<=n<=15028 else 'Bb' if 4501<=n<=4663 else ''
E={}
for f in glob.glob('halm/*.txt'):
    t=open(f,encoding='utf8').read()
    # entry heading: number then "(old mark)" at line start
    ms=[(m.start(),int(m[1])) for m in re.finditer(r'(?m)^\s*(\d{4,5})[.\s]*\(',t)]
    ms=[x for x in ms if rng(x[1])]
    for i,(p,n) in enumerate(ms):
        e=t[p:ms[i+1][0] if i+1<len(ms) else p+3000][:12000]
        if n not in E or len(e)>len(E[n]): E[n]=' '.join(e.split())
def age(e):
    m=re.search(r's(?:aec)?\.\s*([VIXL1l]+)',e[:400]); return m[1] if m else '?'
if __name__=='__main__':
    from collections import Counter
    print(Counter(rng(n) for n in E))
    for k,r in T.items():
        h=[(n,m) for n in sorted(E) for m in re.finditer(r,E[n])]
        print(f'## {k}: {len(h)} hits in {len({n for n,_ in h})} entries')
        if len(sys.argv)>1 and k in sys.argv[1:]:
            for n,m in h: print(f'  {n} [{E[n][:0]}{re.sub(chr(10)," ",E[n][:70])}] ..{E[n][max(0,m.start()-90):m.end()+90]}')
