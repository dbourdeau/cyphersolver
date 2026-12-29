# second ranking: medieval voice (first person, 1200-1400, not humanist style), one line per manuscript
from pick import *
done={b['i'] for t,b in json.load(open('ranked.json',encoding='utf8'))[:130]}
B=[]
for i,v in G.items():
    if i in done:continue
    v=[x for x in v if x['dig']<.012 and x['lang']!='x']
    if not v:continue
    b=max(v,key=lambda x:x['ego']/20+x['style']*6+x['gen'])
    tot=sum(x['len'] for x in v);yr=b['nb'] if isinstance(b['nb'],int) else 1400
    B.append((min(b['ego'],30)/20+b['style']*6+b['gen']+(.35 if yr<1400 else 0)+.4*min(1,tot/15),tot,b))
B.sort(key=lambda t:-t[0])
for n,(s,t,x) in list(enumerate(B))[int(sys.argv[1]):int(sys.argv[2])]:print(f"{n}|{sh(x).replace('Paris. ','')}|{x['nb']}|{t}b/{x['of']}@{x['start']}|{x['b'][:190]}")
