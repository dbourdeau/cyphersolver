"""Rank the glossed books of the four monasteries for outer-leaf viewing. Reads bstk.json, early.json; writes shortlist.json"""
import json,re,sys
sys.stdout.reconfigure(encoding='utf-8')
B=json.load(open('bstk.json',encoding='utf8')); H=json.load(open('early.json',encoding='utf8'))
W={'Geheimschrift':(5,r'Geheimschrift |bfk|cgl'),'Runen':(5,r'Runenschrift|Runen(alphabet|reihe)'),'Alphabet':(3,r'Alphabet'),'Federproben':(3,r'Federprobe'),'Komputus':(3,r'(?i)komput|kalend|ostertafel|astronom'),'Medizin/Rezept':(3,r'(?i)rezept|medizin|heil|segen|zauber'),'Schule':(2,r'(?i)priscian|donat|prudenti|vergil|boethius|horaz|persius|sedul|arator|avian|cato\b|isidor|martian|phocas|eutych|alcuin|alkuin|lucan|juvenal|terenz'),'Glossar':(2,r'(?i)glossar'),'Schreibernotiz':(3,r'(?i)schreiber(name|vers|eintrag|notiz)|kolophon|subskript'),'Eintraege':(2,r'(?i)eintrag|einträge|nachtr|neumen|gebet|hymn')}
R=[]
for k,v in B.items():
    n=k.split('Clm ')[-1]; t=v['text']; i=t.find('Inhalte f'); i=i if i>0 else t.find('Inhalte'); j=t.find('Links ',i); con=t[i:j]
    d=re.search(r'Schrift nach (.{5,110}?)(?: in | wohl| entst| von |;)',t); s=t[:t.find('Literatur zur Handschrift')]
    c=re.findall(r'(\d+)\. (?:oder \d+\. )?(?:Jahrhundert|Drittel des (\d+)|Viertel des (\d+)|Hälfte des (\d+))',s[s.find('- Schrift:'):s.find('Inhalte')])
    cs=[int(next(z for z in x[1:]+(x[0],) if z)) for x in c]
    age=min(cs) if cs else 99
    f=[q for q,(w,r) in W.items() if re.search(r,con)]; sc=sum(W[q][0] for q in f)+max(0,12-age)*0.5
    R.append(dict(clm=n,bsb=v['bsb'],age=age,flags=f,score=sc,contents=con[:600]))
R.sort(key=lambda r:-r['score']); json.dump(R,open('shortlist.json','w',encoding='utf8'),ensure_ascii=False,indent=0)
from collections import Counter
print(len(R),Counter(r['age'] for r in R),sum(not r['bsb'] for r in R))
if len(sys.argv)>1:
    for r in R: print(r['clm'],r['age'],r['score'],','.join(r['bsb']),','.join(r['flags']))
