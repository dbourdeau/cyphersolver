import re
from collections import Counter
seen={};L=[]
for l in open('dl/wz_cdx.txt'):
    u=l.split()[0]; m=re.search(r'/ub/([^/]+)/ueber\.html',u)
    if m and '..' not in u:
        if m[1] in seen and 'locale=de' not in u: continue
        seen[m[1]]=u
for b,u in seen.items(): L.append((f'wz/desc/{b}.html',f'http://web.archive.org/web/2018id_/{u}'))
im=[];odd=[]
for l in open('dl/wz_img.txt'):
    u=l.split()[0]; m=re.search(r'books/([^/]+)/([^/]+)/(?:.*/)?([^/]+)$',u)
    if not m: odd.append(u); continue
    im.append((m[1],m[2],m[3],u))
print(odd[:5],Counter(x[1] for x in im))
order=['mpthf28','mpthq31','mpthf3','mpthf33','mpthq3','mpthf66','mpthq32','mpthf70']
im=[x for x in im if x[1].startswith('folio')]
im.sort(key=lambda x:(order.index(x[0]) if x[0] in order else 99,x[2]))
for b,s,f,u in im: L.append((f'wz/{b}/{s}_{f}',f'http://web.archive.org/web/2018id_/{u}'))
print(len(seen),len(L)); open('wz.lst','w').write('\n'.join('\t'.join(x) for x in L)+'\n')
