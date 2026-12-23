import sys,json; sys.path.insert(0,'.')
from hae import *
a='anciens/';t='depot/transcription_v'
PC={n:([f'{a}chiffre/CHIFFRE-{n}.txt'],[f'{a}clairs/CLAIR-{n}.txt']) for n in('N29','N30','N32','N33')}
PC['N34']=([a+'chiffre-ecart/CHIFFRE-N34.txt'],[a+'clairs/ECART/CLAIR-N34.txt'])
PC['N22']=(['copie-c1/v0018R.txt','copie-c1/v0019L.txt',t+'0021.txt'],['clair-a/N22.txt'])
PC['N23']=([a+'chiffre-n23/CHIFFRE-N23.txt',t+'0041.txt',t+'0042.txt',t+'0039.txt'],[a+'clairs-n23/CLAIR-N23.txt'])
PC['N26']=([a+'chiffre-n26/CHIFFRE-N26.txt','copie-c3/v0085L.txt','copie-c3/v0089R.txt','copie-c2/v0090L.txt',a+'chiffre-n27/CHIFFRE-N27-v2.txt'],[a+'clairs-n26/CLAIR-N26-complet.txt'])
PC['N27']=(['copie-c2/v0090R.txt','copie-c2/v0091L.txt',t+'0093.txt'],[a+'clairs-n27/CLAIR-N27-complet.txt'])
PC['N31']=([a+'chiffre/CHIFFRE-N31.txt',t+'0310.txt',t+'0311.txt'],[a+'clairs/CLAIR-N31.txt'])
PC['NOV12']=(['copie-c1/v0482R.txt','copie-c1/v0483L.txt',t+'0484.txt'],['clair-a/NOV14.txt'])
PC['NOV23']=([t+'0497.txt','copie-c1/v0498L.txt'],['clair-a/NOV24.txt'])
def pieces(names=None): return {n:(groups(g),*clear(c)) for n,(g,c) in PC.items() if names is None or n in names}
def save(T,log,p):
    with open(p,'w') as f:
        f.write('code\tvalue\tstatus\tevidence\n')
        for g in sorted(T,key=lambda x:(int(re.match(r'\d+',x)[0]),x)): f.write(f'{g}\t{T[g][0]}\t{T[g][1]}\t{log.get(g,"v3")}\n')
if __name__=='__main__':
    T3=load(a+'table-v3/TABLE-VH-v3.tsv'); P=pieces()
    S3={g:x for g,x in T3.items() if x[1] in('sure','null')}
    for n,(G,C,B) in P.items():
        A,s=align(G,C,B,S3);X=[x for x in A if S3.get(x[0],('',''))[1]=='sure'];print(n,len(G),len(C),'v3 places',sum(x[3]!='free' for x in X),len(X),A[0][1],A[-1][2],flush=True)
    T4,log,pr=extend(P,T3); save(T4,log,'TABLE-v4.tsv')
    from collections import Counter
    print('v3',Counter(x[1] for x in T3.values()));print('v4',Counter(x[1] for x in T4.values()),'retrogrades',[g for g in log if log[g]=='retrograde'])
