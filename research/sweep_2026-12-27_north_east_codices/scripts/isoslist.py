import re,glob,urllib.parse
S={}
for f in glob.glob('isos/col_*.html'):
    t=open(f,encoding='utf-8').read()
    for u,x in re.findall(r'<a[^>]+href="(https://www\.isos\.dias\.ie/[A-Z][^"]+\.html)"[^>]*>(.*?)</a>',t,re.S):
        if '/collection/' in u: continue
        S[u]=1
with open('isos_ms.txt','w',encoding='utf-8') as o:
    for u in sorted(S): o.write(u+'\tisos/ms/'+re.sub(r'[^A-Za-z0-9]+','_',urllib.parse.unquote(u.split('.ie/')[1]))+'.html\n')
print(len(S))
