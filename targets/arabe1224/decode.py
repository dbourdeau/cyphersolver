"""Applies the sign values to runs.tsv -> decoded.txt. Values fixed on the sura names (ff. at views 248-249) and three
ingredients; the rest (b, d, j, d(ad), t(ah), th) from the incense list of view 223."""
import csv,re,os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
K={'H':'ا','Hs':'ا','4':'ل','4x':'ل','V':'ب','3':'ن','8':'و','W':'ر','O':'ي','Os':'ي','C':'ق','OT':'ه','EQ':'د','Y':'ع','HF':'ج','T':'ز','HR':'ك',
'SSA':'س','Ws':'ف','SG':'ط','HE':'ش','M':'م','K':'م','ALA':'ت','ALAd':'ث','2I':'خ','S':'ح','NY':'ص','BX':'ض','NM':'ض','BR':'ذ','PH I PH':'[فلان]'}
if __name__=='__main__':
    o=[];n=k=0
    for r in csv.DictReader(open('runs.tsv',encoding='utf8'),delimiter='\t',quoting=csv.QUOTE_NONE):
        s=r['signs_right_to_left'].replace('PH I PH','PHIPH'); t=''
        for g in s.split():
            if g=='|': t+=' '; continue
            if g=='PHIPH': t+='[so-and-so]'; n+=3; k+=3; continue
            if g[0]=='{': t+=g; continue
            q=g.rstrip('?'); n+=1; v=K.get(q); k+=v is not None; t+=v or '<'+q+'>'
        o.append(f"{r['view']}{r['page']} {r['line']}\t{r['words_before']}\t{t}\t{r['words_after']}")
    open('decoded.txt','w',encoding='utf8').write('\n'.join(o)+'\n'); print(len(o),'runs',n,'signs, valued',k)
