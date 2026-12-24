import re,sys
t=open('copie-0007.txt',encoding='utf8').read()
ls=re.findall(r'^L\d+b?\s+(.*)$',t,re.M)
s='\n'.join(ls); s=re.sub(r'\{[^}]*\}','',s)
s=re.sub(r'(?<=\d)(\.?)\[\.\.\.\]',r'\1',s)
s=re.sub(r'\?\[[^\]]*\]','?',s)
n=0; out=[]
def f(m):
    global n
    g=re.findall(r'\d+',m.group(0)); n+=1; out.append((n,g)); return f' [S{n:02d}] '+('\n' if '\n' in m.group(0) else '')
s=re.sub(r'\d{2,3}[\d.?:/=\s]*(?<![\s])',f,s)
open(sys.argv[1],'w').write(s)
open('segments-0007.tsv','w').write(''.join(f'S{i:02d}\t{".".join(g)}\n' for i,g in out))
print(n,sum(len(g) for _,g in out))
