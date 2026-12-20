"""Hand collation of the 247 body groups of 7142 with the Ministry's text (item 10) and the taotai's clear telegram (item 8).
Segments are (first gi, characters, source). Source: B = both texts, 10 = item 10 only, 8 = item 8 only (item 10 omits it),
K = no clear text, the character is given by K1 (frozen key), - = no clear text and no key value.
Writes collation_manual_7142.tsv and prints the count."""
import csv, collections, os
HERE=os.path.dirname(os.path.abspath(__file__)); TG=os.path.join(HERE,"..",".."); os.chdir(HERE)
SEG = [
 (0,'?','-'),            # 5807: before 據; item 10 has no word here (Yao: 頃, code order)
 (1,'據滬道電稟','10'),
 (6,'日領函稱禁烟事已由各國協助中國竭力舉辦聞西歷明年元旦各國又擬派員會議','B'),
 (40,'烟禁','8'),          # item 8 order 煙禁; item 10 writes 禁煙
 (42,'事宜未識滬關已否奉有明文及的實消息請查復云查明正在滬舉行萬國禁烟大會係由美國發起早已見諸泰晤士報','B'),
 (90,'中有大會未開之前中政府宜設法嚴禁輸入馬非日本尤當追隨各國後塵禁阻輸運等語似于日本有不滿意之處','8'),
 (136,'此次日領函詢','B'),
 (142,'殆為覘吾意向對于此事是否踴躍','8'),
 (156,'職道未敢以未奉明文貿然答復擬懇電詢','B'),   # 詢: item 8 (item 10 詳); code 4868 is 詢 at gi 141 where both agree
 (173,'外務部','10'),         # item 8 外部
 (176,'曾否與各使提議此事','B'),
 (185,'我政府','8'),
 (188,'是否','B'),
 (190,'特派大員','8'),        # item 10 派員 (one group less)
 (194,'蒞滬代表迅賜電示俾憑轉達','B'),
 (206,'至禱','8'),
 (208,'等語查美國發給在滬開萬國禁烟大會已否照會鈞部作何預備祈電示飭遵','10'),
 (239,'方','K'),
 (240,'?','-'),(241,'馬非','K8'),(243,'??','-'),(245,'口','K'),(246,'?','-'),  # postscript, no clear text
]
VAR={'烟':'煙','于':'於'}; nv=lambda c: VAR.get(c,c)
body=list(csv.DictReader(open(os.path.join(TG,'item10_k4','results','T7142_body_settled.tsv'),encoding='utf8'),delimiter='\t'))
st=list(csv.DictReader(open(os.path.join(TG,'data','settled_7142.tsv'),encoding='utf8'),delimiter='\t'))
k=[i for i,r in enumerate(st) if r['settled']=='0582'][0]; st=st[k+1:]
clear=[None]*247; src=[None]*247
for a,s,so in SEG:
    for j,ch in enumerate(s): clear[a+j]=ch; src[a+j]=so
assert all(c is not None for c in clear), [i for i,c in enumerate(clear) if c is None]
K1={}; K1G={}
for l in open(os.path.join(TG,'item10_k4','results','K1_AB.tsv'),encoding='utf8'):
    if l.startswith('#') or l.startswith('char'): continue
    f=l.rstrip('\n').split('\t'); K1[f[1]]=f[0]; K1G[f[1]]=f[2]
codes=[r['reading'] for r in body]
SETTLE={}
for l in open('SETTLEMENT_7142.tsv',encoding='utf8'):
    if l.startswith('#') or l.startswith('gi'): continue
    f=l.rstrip('\n').split('\t')
    if f[8]!='-': SETTLE[int(f[0])]=f[8]
for i,v in SETTLE.items():
    if v=='open': st[i]['status']='DIFF'; continue      # unsettled after the further readings: a hole
    codes[i]=v
    if st[i]['status']=='DIFF': st[i]['status']='settled_further'
# code -> chars it faces in clear text
face=collections.defaultdict(collections.Counter)
for g,c,s in zip(codes,clear,src):
    if c!='?' and s in ('B','10','8'): face[g][nv(c)]+=1
SLIP_NOTES={}
# codes per character: K1 A/B and codes facing the character in this telegram
chcodes=collections.defaultdict(set); usecount=collections.Counter()
K2SUP={}
for l in open(os.path.join(TG,'data','K2_wu_key.tsv'),encoding='utf8'):
    f=l.rstrip('\n').split('\t')
    if len(f)>2 and f[2]=='I': K2SUP[nv(f[0])]=f[1]
# K1 codes not used as competitors: those K2 replaced (one-digit misreadings of no. 267 by the K2 argument) and 5880 (mislabelled; 頒)
for ch,cd in ((v,k) for k,v in K1.items() if not (nv(v) in K2SUP and K2SUP[nv(v)]!=k) and k!='5880'): chcodes[nv(ch)].add(cd); usecount[(nv(ch),cd)]+= 2 if K1G[cd]=='A' else 1
for g,c,s in zip(codes,clear,src):
    if c!='?' and s in ('B','10','8') and '?' not in g: chcodes[nv(c)].add(g); usecount[(nv(c),g)]+=1
othercode={ch:g for ch in chcodes for g in chcodes[ch]}
def dominant(ch,g):
    mine=usecount[(ch,g)]; others=[usecount[(ch,x)] for x in chcodes[ch] if x!=g]
    return mine>=max(others)
rows=[]
for i,(g,c,s) in enumerate(zip(codes,clear,src)):
    status=st[i]['status']
    if '?' in g or status=='DIFF': cls='hole: transcription unsettled'
    elif s=='-': cls='hole: no clear text, no key value'
    elif s=='K?': cls='hole: transcription unsettled'
    elif s in ('K','K8'):
        cls='read: K1' if g in K1 and nv(K1[g])==nv(c) else ('read: code fixed by item 8 in this telegram' if s=='K8' and len(face[g])==1 and nv(c) in face[g] else 'hole')
    else:
        if len(face[g])>1:
            top=face[g].most_common()
            # the character this code faces in both texts, or more often, wins; the other places are holes
            sup={ch:sum(1 for gg,cc,ss in zip(codes,clear,src) if gg==g and nv(cc)==ch and ss=='B')*10+n for ch,n in face[g].items()}
            best=max(sup,key=sup.get)
            cls=('read: '+{'B':'item 10 and item 8','10':'item 10','8':'item 8'}[s]+' (code also faces '+'/'.join(x for x in face[g] if x!=best)+' elsewhere: slip there)') if nv(c)==best and sorted(sup.values())[-1]>sorted(sup.values())[-2] else 'hole: code faces two characters ('+'/'.join(face[g])+')'
        elif len(chcodes[nv(c)])>1 and not dominant(nv(c),g): cls='hole: the same character has another code ('+','.join(sorted(chcodes[nv(c)]-{g}))+')'
        elif g in K1 and nv(K1[g])!=nv(c): cls='hole: K1 gives '+K1[g]
        else: cls='read: '+{'B':'item 10 and item 8','10':'item 10','8':'item 8'}[s]
    rows.append((i,g,status,c,s,K1.get(g,''),cls))
with open('collation_manual_7142.tsv','w',encoding='utf8') as f:
    f.write('gi\tcode\ttranscription\tclear\tsource\tK1\tclass\n')
    for r in rows: f.write('\t'.join(map(str,r))+'\n')
cnt=collections.Counter(r[-1].split(':')[0] for r in rows); print(cnt, 'read share %.3f'%(cnt['read']/247))
for r in rows:
    if not r[-1].startswith('read'): print(r)
