"""README = notes.md (hand-written) + table of books built from seen.jsonl and run.log. Args: destination folder, number of the last sheet looked at."""
import json,re,sys,collections
D,lastv=sys.argv[1],int(sys.argv[2])
seen=[json.loads(l) for l in open('seen.jsonl',encoding='utf8')]
nom=[l.split()[-1] for l in open('run.log',encoding='utf8') if l.startswith('NO MANIFEST')]
def ok(b): return True
rows=[];pages=0;books=0
def fold(L):
    o=[]
    for x in L:
        y=x.split('.')[0]
        if y not in o: o.append(y)
    return o
main=[r for r in seen if 'shown' in r]; inner=collections.defaultdict(list)
for r in seen:
    if 'inner' in r: inner[r['sm']].append(r['inner'].replace(',',', '))
for r in main:
    s=r['shown']; pages+=len(fold(s))*(2 if r['film'] else 1); books+=1
    rows.append(f"| {r['sm'].replace('.gr.',' gr. ').replace('Vat gr','Vat. gr').replace('Barb gr','Barb. gr').replace('Ott gr','Ott. gr').replace('Pal gr','Pal. gr').replace('Urb gr','Urb. gr')}{' (film)' if r['film'] else ''} | {', '.join(fold(s))} | {'; '.join(inner[r['sm']])} |")
t=open('notes.md',encoding='utf8').read().replace('{BOOKS}',str(books)).replace('{PAGES}',str(pages)).replace('{SHEETS}',str(lastv)).replace('{NOM}',', '.join(x.replace('Vat.gr.','') for x in nom if x.startswith('Vat')) + ''.join(', '+x for x in nom if not x.startswith('Vat')))
open(D+'/README.md','w',encoding='utf8').write(t.rstrip()+'\n\n## Books seen\n\n"Film" is a microfilm: numbers are frames (double pages). Pages the ink test called blank were looked at small.\n\n| Book | Outer leaves | Inner leaves |\n|---|---|---|\n'+'\n'.join(rows)+'\n')
print(books,pages,len(nom))
