"""record.py LOTDIR: cipher of record = copy A + ADJUDICATION.tsv. python3 -I -B"""
import sys,re
d=sys.argv[1]; adj={}
for l in open(d+'/ADJUDICATION.tsv',encoding='utf-8'):
    if l[0]=='#' or l.startswith('label'): continue
    t=l.rstrip('\n').split('\t'); adj[t[0],int(t[1])]=(t[2],t[4])
out=[];done=0
for l in open(d+'/CIPHER_A.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if l.startswith('#') or not l.strip(): out.append(l); continue
    lab=l.split()[0]; toks=re.findall(r'\{[^}]*\}|\S+',l[len(lab):])
    body=re.sub(r'\{[^}]*\}',' {} ',l[len(lab):]).split()  # positions as in compare.py
    toks2=[]
    for i,g in enumerate(toks,1):
        m=re.sub(r'^([~^]*)(\d+)(\??)((?:_.)?)(\??)$',lambda m:m[1]+m[2]+m[4]+('?' if m[3] or m[5] else ''),g)
        if (lab,i) in adj:
            a,r=adj[lab,i]; assert m==a,(lab,i,m,a); m=r; done+=1
        toks2.append(m)
    out.append(lab+' '+' '.join(toks2))
print('applied',done,'of',len(adj)); open(d+'/CIPHER_RECORD.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
