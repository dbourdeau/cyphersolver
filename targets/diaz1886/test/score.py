"""Score the two frozen witnesses, with tie-broken alignment and refitted controls."""
import csv, io, json, re, random
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
import sys
work = Path(__file__).resolve().parent
def tsv(name):
    with (work / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))

def check_rows(name, rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, rows[0].keys(), delimiter="\t", lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    assert buf.getvalue() == (work / name).read_text(encoding="utf-8"), name

def norm(s):
    s=re.sub(r'\[[^\]]+\?\]','¤',s.lower().replace('n~','ñ').replace('-\n',''))
    s=s.translate(str.maketrans('áéíóúü','aeiouu'))
    return ' '.join(re.findall(r'[a-zñ0-9¤]+',s))
key=tsv('../KEY_FROZEN.tsv')
idx={r['code']:i for i,r in enumerate(key)}
assert len(idx)==len(key)
classes=defaultdict(list)
for i,r in enumerate(key):
    classes[r['kind']].append(i)
known={r['code']:(r['plain'],r['kind']) for r in key}
ev=tsv('evidence_pairs.tsv')
assert {(r['code'],r['plain'],r['kind']) for r in ev}=={(r['code'],r['plain'],r['kind']) for r in key}
for r in key:
    rs=[e for e in ev if e['code']==r['code']]
    assert len(rs)==int(r['n_obs']) and len({e['doc'] for e in rs})==int(r['n_docs'])
pred=tsv('PREDICTIONS.tsv')
bydoc=defaultdict(list)
for r in pred:
    bydoc[r['doc']].append(r)
    assert (r['predicted'],r['key_kind'])==known.get(r['token'],('?','unknown'))
tr=json.loads((work / 'heldout_transcripts.json').read_text(encoding='utf-8'))
selection = [r['doc'] for r in tsv('selection.tsv')]
assert selection == list(bydoc) == [r['doc'] for r in tr['documents']]
training = {e['doc'] for e in ev}
assert len(key) == 673 and len(ev) == 1682 and len(training) == 105
assert not training.intersection(r['doc'] for r in tsv('../open_counts.tsv'))
assert all(abs(int(t.split('.')[2]) - int(h.split('.')[2])) > 2 for t in training for h in selection)
for r in key:
    rows = [e for e in ev if e['code'] == r['code']]
    rows.sort(key=lambda e: tuple(map(int, e['doc'].split('.')[1:])))
    citations = dict.fromkeys(f"{e['doc']}:{e['page']}({e['cipher_span']}->{e['trans_span']})" for e in rows)
    assert r['evidence'] == ' | '.join(citations), r['code']
assert len(tr['documents'])==len(bydoc)==8
for d in tr['documents']:
    tokens=[(str(line['line']),t['t'],t['k'],str(t.get('d',0)),t.get('note','')) for line in d['lines'] for t in line['tokens']]
    assert tokens==[(r['line'],r['token'],r['token_kind'],r['doubtful_digit'],r['note']) for r in bydoc[d['doc']]]
    assert all(int(r['pos'])==n+1 for n,r in enumerate(bydoc[d['doc']]))
text = (work / "TRANSLATIONS_LITERAL.md").read_text(encoding="utf-8")

def matches(clerk,k):
    v=norm(k['plain'])
    s=clerk.replace(' ','')
    if k['kind']=='syl':
        return tuple((i,i+len(v)) for i in range(len(s)) if s.startswith(v,i))
    if k['kind'] in ('word','state_special'):
        return tuple((len(clerk[:m.start()].replace(' ','')),len(clerk[:m.end()].replace(' ',''))) for m in re.finditer(r'(?<!\S)'+re.escape(v)+r'(?!\S)',clerk))
    return ()
def trace(table,codes):
    @lru_cache(None)
    def solve(t,left):
        if t==len(codes):
            return (0,0,())
        opts=[solve(t+1,left)]
        for i,j in table[codes[t]]:
            if i>=left:
                n,letters,path=solve(t+1,j)
                opts.append((n-1,letters-(j-i),((t,i,j),)+path))
        return min(opts)
    return {t:(i,j) for t,i,j in solve(0,0)[2]}

# One earliest end per attainable length. Process spans in reverse so each row
# can contribute at most once. The secondary tie rules never affect the count.
def count(table,codes,perm):
    from bisect import bisect_right
    ends=[0]
    for c in codes:
        for i,j in reversed(table[perm[c]]):
            t=bisect_right(ends,i)
            if t==len(ends):
                ends.append(j)
            elif j<ends[t]:
                ends[t]=j
    return len(ends)-1

blocks=[]
allrows=[]
for doc,rs in bydoc.items():
    marked=text.split('## '+doc+'\n')[1].split('```text\n')[1].split('```')[0]
    end=0
    for a,b,v in re.findall(r'{(\d+)-(\d+)}(.*?){/}',marked,re.S):
        a,b=int(a),int(b)
        assert a==end+1 and a<=b
        end=b
        sub=rs[a-1:b]
        clerk=norm(v)
        table=[matches(clerk,k) for k in key]+[()]
        codes=[idx.get(r['token'],len(key)) for r in sub]
        hits=trace(table,codes)
        assert len(hits)==count(table,codes,range(len(table)))
        blocks.append((doc,table,[c for c in codes if c<len(key) and key[c]['kind'] in ('word','syl','state_special')]))
        if '--inspect' in sys.argv:
            print(doc.split('.')[2],a,b,clerk)
            print(' '.join(r['pos']+(':' if j in hits else '=')+r['predicted'] for j,r in enumerate(sub)))
        for j,r in enumerate(sub):
            matched=j in hits
            start,stop=hits.get(j,(-1,-1))
            allrows.append(dict(doc=doc,pos=r['pos'],line=r['line'],token=r['token'],doubt=r['doubtful_digit'],kind=r['key_kind'],pred=r['predicted'],block=f'{a}-{b}',clerk=clerk,span=f'{start}:{stop}' if matched else '-',label='E' if matched else ('?' if r['predicted']=='?' else 'W'),reason='literal' if matched else ('unmapped' if r['predicted']=='?' else 'unexplained miss')))
    assert end==len(rs)
assert len(allrows)==len(pred)
E=sum(r['label']=='E' for r in allrows)
if '--inspect' in sys.argv:
    print('Literal count',E)
    sys.exit(0)

def controls():
    result={}
    for size in [len(key),10]:
        rng=random.Random(1460)
        bins=[group[i:i+size] for group in classes.values() for i in range(0,len(group),size)]
        dist=Counter()
        clean=Counter()
        for it in range(10000):
            perm=list(range(len(key)))
            for bin_ in bins:
                p=bin_.copy()
                rng.shuffle(p)
                for i,j in zip(bin_,p):
                    perm[i]=j
            scores=[(d,count(tab,cod,perm)) for d,tab,cod in blocks]
            n=sum(k for _,k in scores)
            clean[sum(k for d,k in scores if d!="DLI.7.1202.1")]+=1
            if it<5:
                assert n==sum(len(trace(tab,[perm[c] for c in cod])) for _,tab,cod in blocks)
            dist[n]+=1
        for name,hist,obs in [('all8',dist,E),('blind7',clean,sum(r['label']=='E' and r['doc']!='DLI.7.1202.1' for r in allrows))]:
            total=sum(hist.values())
            exceed=sum(v for k,v in hist.items() if k>=obs)
            result[name+('_within_kind' if size>10 else '_within_kind_blocks10')]=dict(observed=obs,trials=total,at_least=exceed,tail_add_one=(1+exceed)/(1+total),mean=sum(k*v for k,v in hist.items())/total,maximum=max(hist),histogram=dict(sorted(hist.items())))
    assert json.loads(json.dumps(result)) == json.loads((work/'null.json').read_text(encoding='utf-8'))
    for k,v in result.items():
        print(k,{a:b for a,b in v.items() if a!='histogram'})

def label(doc,positions,tag,reason):
    found=[r for r in allrows if int(r['doc'].split('.')[2])==doc and int(r['pos']) in positions]
    assert len(found)==len(positions) and all(r['reason']=='unexplained miss' for r in found),found
    for r in found:
        r.update(label=tag,reason=reason)
# Morphology is assessed per surface form. An unknown base remains '?'.
for n,forms in {
    745:[([12,13],'tenga'),([34],'merodea')],
    751:[([28],'influirá')],
    1023:[([1,2],'estoy')],
    1202:[([8,9],'ha despedido'),([11],'despedido'),([15],'marcha'),([27,28],'ha de ver'),([33],'negocios'),([51],'conoce'),([60,61],'conocemos')],
    1204:[([5,6],'avisa'),([7,8],'ha pasado'),([9,10],'pasado'),([17,18],'armados'),([23],'viene'),([27],'ellos'),([46,47],'pueda'),([76,77],'relaciones')],
    1286:[([3],'marchará'),([18,19],'asegura'),([21],'dedicará'),([25],'negocios'),([26,27],'particulares'),([38],'he dado'),([39,40],'dado'),([57],'sorprenda')],
    1318:[([2],'interesa'),([19,20],'suplico in suplicole, le is the next literal syllable')],
    1329:[([13,14],'sería'),([17,18],'ocupe'),([31,32],'quede')]
}.items():
    for positions,form in forms:
        label(n,positions,'I',form)
for n,gaps in {
    745:[([5,6],'W','la-ra vs Nava'),([8],'W','vi vs no'),([17],'W','bu vs Ta'),([35,36],'P','S. before Fernando, abbreviation')],
    751:[([8],'P','Lic. only'),([15],'W','va vs ba in Cabazos')],
    1202:[([24,25],'W','detenerlo joined, neither entry is a whole word'),([30],'P','Ud. only'),([38],'W','tiene, index unknown'),([41,42,44],'W','influenciarlo sin, no literal whole-word match'),([48],'W','hiciera, index unknown'),([59],'P','no conocemos lacks lo between no and conocemos')],
    1204:[([38,39],'P','Gral abbreviation lacks first syllables, even lo-ne is unverified'),([48],'W','salirle joined, salir is a word entry'),([50],'W','extra s after le'),([61],'W','ayuda vs ayudar'),([63],'P','Ud only'),([80],'W','ho vs hu in Matehuala')],
    1286:[([15],'W','nu vs ñ, frozen 317'),([30],'W','se joined to ingerir, not a whole word'),([34],'W','asunto vs asuntos, literal s follows but no plural index'),([49],'W','el vs en')],
    1318:[([9],'P','o marked doubtful in Bocat[o?]che')],
    1329:[([4,5],'W','pudiera, not conditional podría'),([12],'W','z vs s in Resendes'),([28],'P','q abbreviation'),([30],'W','expediente vs espediente')]
}.items():
    for positions,tag,reason in gaps:
        label(n,positions,tag,reason)
assert not [r for r in allrows if r['reason']=='unexplained miss'],[r for r in allrows if r['reason']=='unexplained miss']
check_rows('groups.tsv',allrows)
summary=[]
for name in list(bydoc)+['all8','blind7']:
    rr=[r for r in allrows if name in (r['doc'],'all8') or (name=='blind7' and r['doc']!='DLI.7.1202.1')]
    c=Counter(r['label'] for r in rr)
    e,w,p=c['E'],c['W'],c['P']
    assert not any(r['kind'] in ('plural','conj') and r['label'] not in ('I','W') for r in rr)
    forms={(r['doc'],r['reason']) for r in rr if r['label']=='I'}
    exact=[r for r in rr if r['label']=='E']
    dw=sum(r['kind']=='word' for r in exact)
    result=dict(doc=name,rows=len(rr),mapped=len(rr)-c['?'],E=e,I=c['I'],P=p,W=w,unknown=c['?'],exact_scored=f'{e}/{e+w}',pct=f'{100*e/(e+w):.2f}',penalize_P=f'{e}/{e+w+p}',strict_pct=f'{100*e/(e+w+p):.2f}',word_E=dw,syl_E=e-dw,types_E=len({r['token'] for r in exact}),forms_I=len(forms),single_letter_E=sum(len(r['pred'])==1 for r in exact),doubt_E=sum(r['doubt']!='0' for r in exact),all_mapped_pct=f'{100*e/(len(rr)-c["?"]):.2f}')
    summary.append(result)
check_rows('scores.tsv',summary)
print((work/'scores.tsv').read_text(encoding='utf-8'))
blind = [r for r in allrows if r['doc'] != 'DLI.7.1202.1']
print('Distinct mapped entries in the seven:',len({r['token'] for r in blind if r['label']!='?'}))
if '--null' in sys.argv:
    controls()
