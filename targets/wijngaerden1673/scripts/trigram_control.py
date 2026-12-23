"""Preregistered score of PREREG.md: Dutch letter trigrams, scan 0155, true key against 200 keys whose 24 letters are permuted as blocks of three.
Corpus: decoded letters and readings of 1672-1675 Dutch letters already in the repository (Paets, Brasser, Crommon, Van Beuningen); none is a Wijngaerden letter.
Usage, from this folder: python3 trigram_control.py ../../..   (same as the hashed measure346.py, but reads ../transcription.txt)"""
import re,math,random,subprocess,sys,collections,decode
R=sys.argv[1]
g=lambda p:subprocess.run(['git','-C',R,'show','origin/main:targets/'+p],capture_output=True,text=True).stdout
F='''paets1673_1674/reading_1673-06-21.md paets1673_1674/reading_1674-01-17.md paets1673_1674/reading_1674-12-05.md paets1673_feb/reading_1673-02-01.md
paets1673_mar/reading_1673-03-01.md paets1674_oct/reading_1674-10-10.md paets1674_oct24/reading_1674-10-24.md paets1675_feb/reading_1675-02-12.md
paets1675_mar/reading_1675-03-27.md paets1675_jun/reading_1675-06-20.md brasser1672/reading_dewitt.md brasser1672/reading_may1672.md brasser1672/reading_june1672.md crommon1672/reading_maastricht.md'''.split()
norm=lambda s:re.sub('[^a-z]','',s.lower().replace('ij','y').replace('v','u').replace('j','i'))
c=collections.Counter();n=0
for f in F:
    t=norm(g(f)); n+=len(t); c.update(t[i:i+3] for i in range(len(t)-2))
T=sum(c.values());A=decode.A
def section(t):
    # lines of one scan in ../transcription.txt
    x=open('../transcription.txt',encoding='utf-8').read().split('# 3.01.18 ')
    return next(b for b in x if ('scan '+t) in b.split('\n',1)[0]).split('\n')[1:]
def words(f):
    n=None;out=[[]]
    for l in f:
        for t in re.sub(r'\{[^}]*\}',' / ',l).split():
            m=re.fullmatch(r'(\d+)\??\.',t)
            if m:n=int(m[1]);out.append([]);continue
            v=t.rstrip('?')
            if v=='/':out.append([]);continue
            if v.isdigit():
                x=int(v)
                if 28<=x<=99 and n: out[-1].append((n-1+(x-28)//3)%24)
                else: out+=[[],[]]
    return [w for w in out if w]
def score(ws,p):
    # letters of one passage run on; words joined
    s=''.join(A[p[i]] for w in ws for i in w)
    return sum(math.log10((c[s[i:i+3]]+.1)/(T+.1*24**3)) for i in range(len(s)-2))/(len(s)-2)
if __name__=='__main__':
    print('corpus letters',n)
    for t in ('0155','0159','0173','0194'):
        ws=words(section(t));I=list(range(24));r=random.Random(346)
        k=[score(ws,r.sample(I,24)) for _ in range(200)]
        print(t,'letters',sum(map(len,ws)),'true key %.3f'%score(ws,I),'best of 200 %.3f'%max(k),'mean %.3f'%(sum(k)/200))
