"""List Halm's entries dated before 1100, with content flags. Writes early.json"""
import re,sys,json
sys.stdout.reconfigure(encoding='utf-8')
from halm_scan import E,rng
F={'gloss':r'(?i)glos+[ae]|glossar|teoti|theoti|germanic','gram':r'(?i)gram+at|donat|prisci|de metr|orthogr|euty|phoc','comp':r'(?i)comput|kalend|calend|astro|cycl|pasch|de temporibus|luna','med':r'(?i)medic|remed|recept|recipe|herb|antidot','alph':r'(?i)alphabet|character|tironian|notae |notis tir|runic|hebraic','neum':r'(?i)neum|music','note':r'(?i)in calce|tegument|in fine|scriptor|manus|subscript|versus|incantat|benedictio','school':r'(?i)boet|martian|virgil|vergil|prudent|horat|persi|terent|iuvenal|lucan|sedul|arator|isidor'}
R={}
for n,e in sorted(E.items()):
    m=re.search(r'[s5]\s*\.\s*([VIX]+[Vv1lIX]*)\s*(?:[-—/]\s*([VIX]+))?',e[:260]) or re.search(r'[s5][,. ]+([VIX]+)()',e[:200])
    if not m: 
        y=re.search(r'a\. ?(\d{3,4})\b',e[:200]); a=int(y[1]) if y else None
        if a and a<1100: R[n]=('a.'+y[1],[k for k,r in F.items() if re.search(r,e)],e)
        continue
    s=m[1].replace('1','I').replace('l','I')
    if s in('VI','VII','VIII','IX','X','XI','VIIII'): R[n]=(s,[k for k,r in F.items() if re.search(r,e)],e)
json.dump(R,open('early.json','w',encoding='utf8'),ensure_ascii=False)
from collections import Counter
print(len(R),Counter((rng(n)) for n in R),Counter(v[0] for v in R.values()))
nodate=[n for n in E if n not in R and not re.search(r'[s5]\s*[.,]\s*[VIX]',E[n][:260])]; print('no date read',len(nodate))
for n,(s,f,e) in R.items():
    if 'alph' in f or len(f)>=4: print(n,s,','.join(f),'|',e[20:210])
