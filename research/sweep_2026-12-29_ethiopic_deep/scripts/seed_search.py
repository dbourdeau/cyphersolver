"""Seed search: consonant k-mers of the passage (forward, reversed) in the Beta masaheft texts; report windows with most distinct seeds. Control: shuffled lines."""
import tarfile,re,sys,random,collections
H={'ሀ':'h','ሐ':'h','ኀ':'h','ለ':'l','መ':'m','ሠ':'s','ሰ':'s','ረ':'r','ቀ':'q','በ':'b','ተ':'t','ነ':'n','አ':'A','ዐ':'A','ከ':'k','ወ':'w','ዘ':'z','የ':'y','ደ':'d','ገ':'g','ጠ':'T','ጰ':'P','ጸ':'S','ፀ':'S','ፈ':'f','ፐ':'p'}
def sk(s):
    o=[]
    for c in s:
        if '\u1200'<=c<='\u1357':
            b=chr(0x1200+((ord(c)-0x1200)//8)*8);o.append(H.get(b,'?'))
    return ''.join(o)
L=['ይምልዓእወስሁሚ','ድቅሙወይምእ','እስመተዊረወሐ','ድመላሁቲስውቀ','ኔሐድላመዋልል','ኪይይሙትላእዘ','ትከመለቱሳላጠን','ምለዓንሀድሁግሥ','ተንእበወስንዱቅን','ወርቡክሙደመ','ድቅሕዛብእባንወግ','ተሐርጽተእውድ','ስቱ']
S=[sk(x) for x in L]
var={'fwd':''.join(S),'rev':''.join(S)[::-1]}
random.seed(3)
for i in range(4):
    z=list(var['fwd']);random.shuffle(z);var['ctl%d'%i]=''.join(z)
K=5
seeds={n:{v[i:i+K]:i for i in range(len(v)-K+1)} for n,v in var.items()}
allk=collections.defaultdict(list)
for n,d in seeds.items():
    for k in d: allk[k].append(n)
rx=re.compile('(?=('+'|'.join(allk)+'))')
best=collections.defaultdict(list);tot=collections.Counter()
t=tarfile.open(sys.argv[1])
for m in t:
    if not m.name.endswith('.xml'):continue
    raw=t.extractfile(m).read().decode('utf8','replace')
    x=re.sub(r'<[^>]+>','',raw); txt=[c for c in x if '\u1200'<=c<='\u1357']
    if len(txt)<20: continue
    s=sk(''.join(txt)); hits=collections.defaultdict(list)
    for h in rx.finditer(s):
        for n in allk[h.group(1)]: hits[n].append((h.start(),h.group(1)))
    for n,hh in hits.items():
        tot[n]+=len(hh); j=0
        for i in range(len(hh)):
            while hh[i][0]-hh[j][0]>140:j+=1
            c=len({k for _,k in hh[j:i+1]}); best[n].append((c,m.name.split('/')[-1],hh[j][0],hh[i][0],''.join(txt[max(0,hh[j][0]-10):hh[i][0]+15])))
for n in var:
    b=sorted(best[n],reverse=True);seen=set();print('==',n,var[n],tot[n],[x[0] for x in b[:12]])
    if n[0]!='c':
        for x in b:
            if x[1] in seen:continue
            seen.add(x[1]);print(x[0],x[1],x[4][:170])
            if len(seen)>9:break
