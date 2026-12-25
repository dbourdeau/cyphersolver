"""Contributor's original portions. Tests the two fixed versions of one table."""
import csv, gzip, hashlib, re
from replay import D, read, records, run, edition, main, auto, string
corpus=gzip.decompress((D.parent/'stomoniakov1921/ru_wiki_corpus.txt.gz').read_bytes())
assert hashlib.sha256(corpus).hexdigest()=='6eb50ffca5338956769716719f87ed0cdd0297298ee50953a905aa0dab162c9d'
text=re.sub('[^а-я]','',corpus.decode('utf-8').lower().replace('ё','е').replace('ъ','ь').replace('й','и'))
grams={text[i:i+4] for i in range(len(text)-3)}
def hits(s):return sum(s[i:i+4] in grams for i in range(len(s)-3))
def size(ws):return len(ws),sum(len(w)>=3 for w in ws)
words=list(csv.DictReader(read('words.tsv').splitlines(),delimiter='\t'))
def literal(n):return [w['output_without_nulls'] for w in words if w['wire']==n and w['status']=='literal']
obs={'6191':(77,85),'6197':(55,46),'6198':(166,168),'6200':(63,60),'6201':(149,154),'6203':(66,69),'6205':(92,94)}
machine={'6191':'армии','6197':'вопрос непонятен еще нет такового будет',
'6198':'о мне выехать в состояние вполне может меня обстановка работы такова продолжительное пребывание одного лица невозможно',
'6200':'но все нужно делать с достоинством и не держаться получение подтвердить',
'6201':'меры нас вторично и настоятельно о замене меня так как нервность и здоровье могут отрицательно сказаться на работе',
'6203':'реввоенсовет донести более подробные бандах если таковые',
'6205':'непонятно до сих пор не он был послан курьером с тем в'}
post=[]; fixed=[]; raw=[]
for n,expected in obs.items():
    a=records(n)
    ps=run(n,a['reserve'],'reserve')
    s=string(ps)
    v=string(ps,auto)
    assert (hits(s),hits(v))==expected,(n,hits(s),hits(v))
    idx={'6200':-13,'6201':-25}.get(n,0)
    revised=literal(n)[idx:]
    ed=string(edition(n,a))
    base = revised[:-2] if n=='6201' else revised
    locked=[w for w in base if w in s and (n!='6191' or w in ('из','армии','могилева','всеи','польскои','ввиду','об','прувск')) and (n!='6205' or w not in ('днеи','его'))]
    machines=machine[n].split()
    for values,t in [(locked,s),(machines,v),(revised,ed)]:
        pos=0
        for w in values:pos=t.index(w,pos)+len(w)
    print(n,'four-gram hits',expected,'locked',size(locked),'automatic',size(machines),'edition',size(revised))
    print('  locked',' '.join(locked))
    print('  automatic',machine[n])
    post+=revised;fixed+=locked;raw+=machines
print('Reserve (all, at least three letters)',size(fixed),size(raw),size(post))
assert (size(fixed),size(raw),size(post))==((103,86),(71,56),(121,103))
ws=[x for l in read('witness.txt').splitlines() if not l.startswith('#') for x in l.split()]
for token in ('784?52','784452'):
    ws[1]=token
    print('6192 transfer only',token,string(run('6192',ws,'witness')))
