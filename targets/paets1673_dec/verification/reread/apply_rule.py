"""Apply rule_fr.md once to the two sets of answers. A number is confirmed only if both readers give the number already transcribed;
a word is lifted only if all its doubtful numbers are confirmed; a reader who misses more than a quarter of the controls lifts nothing."""
import pathlib
H=pathlib.Path(__file__).resolve().parent
WORDS={'m01':('0141R line 22','int'),'m02':('0141R line 26','de'),'m03':('0142L line 8','dispenseren'),'m04':('0142L line 20','maeccen'),'m05':('0142R line 7','ondragelycc'),'m06':('0144L line 2','fransche'),'m07':('0144L line 21','uan'),'m08':('0145L line 21','werden'),'m09':('0145R line 12','fransche'),'m10':('0145R line 33','werde'),'m11':('0146L line 2','quamen'),'m12':('0146L line 4','uoorgeuen'),'m13':('0144R line 33','seer'),'m14':('0144R line 33','notable')}
blind=dict(l.split('\t') for l in (H/'answers_blind.tsv').read_text().splitlines() if l.startswith('img'))
person=dict(l.split('=') for l in (H/'answers_person.txt').read_text().splitlines() if l.startswith('P'))
it=[l.split('\t') for l in (H/'items.tsv').read_text().splitlines()[1:]]
c=[(k,v,blind[f[:-4]],person[p]) for k,f,p,v,t in it if t=='temoin']; d=[(k,v,blind[f[:-4]],person[p]) for k,f,p,v,t in it if t!='temoin']
eb=sum(v!=b for _,v,b,_ in c); ep=sum(v!=p for _,v,_,p in c); valid=max(eb,ep)*4<=len(c)
print(f'controls: blind {len(c)-eb}/{len(c)}, person {len(c)-ep}/{len(c)}'); up=0
for w,(pl,s) in WORDS.items():
    x=[r[1:] for r in d if r[0][:3]==w]; ok=valid and all(v==b==p for v,b,p in x); up+=ok
    print(w,pl,s,'| transcribed',' '.join(r[0] for r in x),'| blind',', '.join(r[1] for r in x),'| person',' '.join(r[2] for r in x),'|','lifted' if ok else 'hole')
print(f'lifted {up} of {len(WORDS)}; {541+up} of 575 = {(541+up)/575:.4f}')
