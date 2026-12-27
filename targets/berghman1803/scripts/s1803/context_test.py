"""context_test.py: METHODS.md 'Context test for doubtful signs', kept apart from the strict count.
Step 1 (image): for every word, the set of readings the image allows = our settled alternatives (frozen 25 Dec) + every reading either
blind reader gave (first choice, [xy] alternatives, {or ...}), each reader letter expanded to all key letters it stands for in the control
map (words/S1803_slips/glyph_map.json). Written to words/S1803_slips/image_allowed.tsv and hashed before step 2.
Step 2 (context): for each word not counted in the strict key-with-slips count (words/S1803_slips/count_R2.tsv, vetted), try every allowed reading
at the key position the neighbouring words fix (key-only path), and at the position the Translaat alignment fixes.
Kinds: K = exactly one allowed reading gives a word at the key-only position and it fits the sentence (the same word read elsewhere in
the letter or the clear grammar) - settled without the clear versions; C = a fitting word appears only at a position or with a choice that
the clear versions supply - a hole under Daniel's rule; O = no allowed reading gives the word (writer's slip or unread sign); A = two words fit."""
import re,json,itertools,csv,sys
sys.path.insert(0,'scripts/s1803'); from ruletest import load,dec,LEX,AMEN,expand
src=[l for l in open('words/S1803_slips/S1803_strict_source.txt') if not l.startswith('#') and l.strip()]
toks=[t for l in src for t in re.findall(r'\{[^}]*\}',l)]
GM=json.load(open('words/S1803_slips/glyph_map.json'))
al={}
for l in list(csv.DictReader(open('words/S1803_slips/reader_alignment.tsv'),delimiter='\t')):
    al[int(l['n'])]=(l['readerA'],l['readerB'])
def reader_variants(raw,gm):
    out=set()
    for r in [x.strip() for x in raw.split(' / ') if x.strip() and not x.strip().endswith('~')]:
        forms=[r.split('{')[0]]
        m=re.search(r'\{or[ _]([^}]*)\}',r)
        if m: forms+= [x for x in re.split(r'[_/ ]+',m.group(1)) if x]
        for f in forms:
            parts=re.findall(r'\[[^\]]+\]|.',f)
            opts=[]
            for p in parts:
                letters=list(p[1:-1]) if p.startswith('[') else [p]
                s=set()
                for g in letters:
                    g2=g.replace('j','i').replace('J','I'); e=gm.get(g2)
                    s|=set(e['maps']) if e and e['n']>=3 else {g2.lower()}
                opts.append(sorted(s))
            if len(opts)>12: continue
            for c in itertools.product(*opts): out.add(''.join(c))
    return out
allowed=[]
with open('words/S1803_slips/image_allowed.tsv','w') as f:
    f.write('n\tsettled_token\treaderA\treaderB\tallowed\n')
    for n,t in enumerate(toks,1):
        a,b=al.get(n,('',''))
        S=set(expand(t))|reader_variants(a,GM['A'])|reader_variants(b,GM['B'])
        S={x for x in S if re.fullmatch('[a-z]+',x)}
        allowed.append(sorted(S)); f.write(f'{n}\t{t}\t{a}\t{b}\t{"|".join(sorted(S))}\n')
print('image_allowed written',len(allowed))
# ---- step 2
want=open('words/S1803_slips/clear_guide.txt').read().split('\n',1)[1].split()
def norm(w): return re.sub(r'(.)\1',r'\1',w)
R1=list(csv.DictReader(open('words/S1803_slips/count_R2.tsv'),delimiter='\t'))
counted=set()
for r in R1:
    n=int(r['n'])
    if r['read']=='1' and norm(r['decode'])==norm(want[n-1]): counted.add(n)
# alignment with the clear versions: DP over phase, maximise agreements - 0.5 per slip (any phase)
st={0:(0.0,[])}
for n in range(1,110):
    cand={}
    for p,(sc,path) in st.items():
        for q in range(4):
            r=0 if q==p else 1
            for v in allowed[n-1]:
                o=dec(v,q,AMEN); g=1 if norm(o)==norm(want[n-1]) else 0
                np=(q+len(v))%4; s=sc+g-0.5*r
                if np not in cand or s>cand[np][0]: cand[np]=(s,path+[(n,v,q,o,g,r)])
    st=cand
apath=max(st.values(),key=lambda x:x[0])[1]
agree=sum(x[4] for x in apath); slips=[(x[0],x[2]) for x in apath if x[5]]
print('agreement with the clear versions once slips are marked:',agree,'of 109; slips before words',slips)
rows=['n\tclear_word\tkey_only_phase\twords_at_key_phase\talign_phase\talign_reading\tkind']
kinds={}
for n in range(1,110):
    if n in counted: continue
    q=int(R1[n-1]['phase']); W=sorted({dec(v,q,AMEN) for v in allowed[n-1] if dec(v,q,AMEN) in LEX})
    x=apath[n-1]; target=want[n-1]
    if len(W)==1 and norm(W[0])==norm(target): k='K'
    elif any(norm(w)==norm(target) for w in W): k='A'
    elif x[4]: k='C'
    else: k='O'
    kinds[n]=k
    rows.append(f"{n}\t{target}\t{q}\t{'/'.join(W)[:60]}\t{x[2]}\t{x[1]+'='+x[3] if x[4] else ''}\t{k}")
open('words/S1803_slips/context_test.tsv','w').write('\n'.join(rows)+'\n')
from collections import Counter
print('strict counted',len(counted),'| not counted',109-len(counted),'| kinds',dict(Counter(kinds.values())))
