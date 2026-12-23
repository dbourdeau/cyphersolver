import sys,random,itertools; sys.path.insert(0,'.')
from hae import *
a='anciens/'; T3=load(a+'table-v3/TABLE-VH-v3.tsv'); S3={g:x for g,x in T3.items() if x[1] in('sure','null')}
for n in('N22','NOV14','NOV24','H'):
    x,y=('clair-h1/H.txt','clair-h2/H.txt') if n=='H' else (f'clair-a/{n}.txt',f'clair-b/{n}.txt')
    A,B=clear([x])[0],clear([y])[0]; print('copies',n,len(A),len(B),'distance',lev(A,B))
t='depot/transcription_v'
PC={'N22':(['copie-c1/v0018R.txt','copie-c1/v0019L.txt',t+'0021.txt'],['clair-a/N22.txt']),
'N23':([a+'chiffre-n23/CHIFFRE-N23.txt',t+'0041.txt',t+'0042.txt',t+'0039.txt'],[a+'clairs-n23/CLAIR-N23.txt']),
'N31':([a+'chiffre/CHIFFRE-N31.txt',t+'0310.txt',t+'0311.txt'],[a+'clairs/CLAIR-N31.txt']),
'NOV14':(['copie-c1/v0482R.txt','copie-c1/v0483L.txt',t+'0484.txt'],['clair-a/NOV14.txt']),
'NOV24':([t+'0497.txt','copie-c1/v0498L.txt'],['clair-a/NOV24.txt'])}
R,Lb,Lc,E='copie-c2/v0090R.txt','copie-c2/v0091L.txt','copie-c2/v0090L.txt',t+'0093.txt'
for nm,o in {'a':[R,Lb,'|',Lc,E],'b':[R,'|',Lc,'|',Lb,E],'c':[R,'|',Lb,'|',Lc,'|',E]}.items(): PC['N27'+nm]=(o,[a+'clairs-n27/CLAIR-N27-complet.txt'])
if __name__=='__main__':
  def share(G,C,B,T,off):
    A,_=align(G,C,B,T); X=[x for x in A[off:] if T.get(x[0],('',''))[1]=='sure']; return sum(x[3]!='free' for x in X)/len(X),len(X)
  for n,(g,c) in PC.items():
    G=groups(g);C,B=clear(c); off={'N23':218,'N31':283}.get(n,0)
    s,N=share(G,C,B,S3,off); r=random.Random(1798); cs=[k for k in S3 if S3[k][1]=='sure']; vs=[S3[k][0] for k in cs]; q=[]
    for _ in range(200 if not n in('N27b','N27c') else 5):
        w=vs[:]; r.shuffle(w); T=dict(S3); T.update({k:(v,'sure') for k,v in zip(cs,w)}); q.append(share(G,C,B,T,off)[0])
    print(n,'groupes',len(G)-G.count('|'),'surs',N,'lettres',len(C),f'place {s:.3f} temoins max {max(q):.3f} moy {sum(q)/len(q):.3f}',flush=True)
