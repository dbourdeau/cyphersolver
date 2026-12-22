# prep_paris.py — normalise R8071, R8072 (paris/) et R8073 (lot1/), retient les lignes, tire la portion tenue à l'écart (graine 22122026)
import re,random,unicodedata,json,sys,math
B='/Users/bdudout/Documents/cypher/dechiffrements-europe/bl-add61574-1717/'
OUT=B+'paris/'
NULS={'1','145','656','859','596','337','443','398','955','577','856','149'}   # « These Cyphers stand for Nothing » (R8072 P18) : exclus de la table et de la mesure
def norm_words(t):
    t=re.sub(r'\([^)]*\)|\[[^\]]*\]','  ',t)            # commentaires du lecteur et mots biffés
    t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if unicodedata.category(c)!='Mn')
    t=re.sub(r"[^a-z0-9]+",' ',t.replace("'",' ').replace('’',' '))
    return [w for w in t.split() if w]
def read_new(f,path):
    nums={};gl={};out={}
    for raw in open(path,encoding='utf-8'):
        s=raw.rstrip('\n')
        g=re.match(r'^#GLOSE P(\d+) L(\d+) :\s*(.*)$',s)
        if g:
            k=(int(g.group(1)),int(g.group(2))); gl[k]=(gl.get(k,'')+' '+g.group(3)).strip(); continue
        m=re.match(r'^P(\d+) L(\d+) \|\s*(.*)$',s)
        if m:
            k=(int(m.group(1)),int(m.group(2))); nums.setdefault(k,[]).extend(m.group(3).split())
    for k in sorted(nums):
        out[k]={'nums':[n for n in nums[k] if re.fullmatch(r'\d{1,3}',n) and n not in NULS],'n_all':len(nums[k]),'words':norm_words(gl.get(k,''))}
    return out
def read_r8073(f,path):   # format lot1 : P L | nombre | mot ; glose de la ligne = mots de la colonne clair concaténés (sans appariement)
    nums={};cl={};out={}
    for raw in open(path,encoding='utf-8'):
        m=re.match(r'^P(\d+) L(\d+) \|\s*([^|]*?)\s*\|\s?(.*)$',raw.rstrip('\n'))
        if m:
            k=(int(m.group(1)),int(m.group(2))); nums.setdefault(k,[]).append(m.group(3).strip()); cl.setdefault(k,[]).append(re.sub(r'[?+=]',' ',m.group(4)).strip())
    for k in sorted(nums):
        out[k]={'nums':[n for n in nums[k] if re.fullmatch(r'\d{1,3}',n) and n not in NULS],'n_all':len(nums[k]),'words':norm_words(' '.join(c for c in cl[k] if c))}
    return out
SRC=[('R8071',B+'paris/R8071.txt',read_new),('R8072',B+'paris/R8072.txt',read_new),('R8073',B+'lot1/R8073.txt',read_r8073)]
allL={}
for f,p,rd in SRC:
    for k,v in rd(f,p).items():
        v.update(f=f,p=k[0],l=k[1]); allL[f'{f}-P{k[0]}-L{k[1]}']=v
kept={i:v for i,v in allL.items() if len(v['nums'])>=3 and v['words']}
ids=sorted(kept); nh=math.ceil(0.2*len(ids))
held=sorted(random.Random(22122026).sample(ids,nh))
open(OUT+'HELDOUT-PARIS.txt','w').write('\n'.join(held)+'\n')
json.dump({'L':kept,'held':held},open(OUT+'data-paris.json','w'),ensure_ascii=False)
print('lignes lues',len(allL),'retenues',len(ids),'tenues a l ecart',nh,'entrainement',len(ids)-nh)
for f,_,_ in SRC: print(f,'retenues',sum(1 for i in kept if kept[i]['f']==f),'sur',sum(1 for i in allL if allL[i]['f']==f),'; nombres propres (retenues)',sum(len(kept[i]['nums']) for i in kept if kept[i]['f']==f),'; nombres lus (toutes lignes)',sum(v['n_all'] for v in allL.values() if v['f']==f))
