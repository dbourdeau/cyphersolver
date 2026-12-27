"""Score of plate 228 by its rule (plate228_rule.md). usage: python3 plate228_score.py (from this folder)"""
import re,csv
D=__file__.rsplit('/',1)[0] if '/' in __file__ else '.'
ans=dict(re.findall(r'(\d+):(\S+)',open(D+'/plate228_answers.txt',encoding='utf8').read()))
WANT={'clero':'3','nacional':'8'}           # rule, point 4: the frozen key gives the word only with this figure
ok=n=0; over=False; words={}
for r in csv.DictReader(open(D+'/plate228_key.tsv',encoding='utf8'),delimiter='\t'):
    a=ans.get(r['question'],'-'); w=r['attendu_si_temoin']
    if w:
        n+=1; good=a==w; ok+=good; print('control',r['question'],r['case'],'expected',w,'answer',a,'right' if good else 'WRONG')
        if r['case']=='9surch': over=good
    else: words[r['case']]=(r['question'],a)
valid=ok>=7 and over
print(f'controls {ok}/{n}, overtyped 9 {"right" if over else "wrong"}: plate {"valid" if valid else "not valid"}')
won=0
for w,(q,a) in words.items():
    hit=valid and a==WANT[w]; won+=hit
    print('word',q,w,'needed',WANT[w],'answer',a,'gained' if hit else 'stays a hole')
print(f'before 72/76 0.947 | after {72+won}/76 {int(1000*(72+won)/76)/1000:.3f}')
