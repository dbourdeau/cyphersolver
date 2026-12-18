"""Known-key reading, exact dynamic program. See ranking-plan.md before reading results."""
from collections import Counter, defaultdict
from functools import lru_cache
from hashlib import sha256
from math import log
from pathlib import Path
import re
import sys

from vocab import apply, SLOTS, VOLUMES

PLAN = 'f315f916671c62c0a24ac4d08369baa6029e098ca9e57e6d92957f181820e716'
CONTROL = 'OUT A COMPANY OF MOUNTED RANGERS FOR MY COMMAND'
PROPOSAL = 'OUT A CARLOAD OF PRIVATE FREIGHT FOR MR GOODMAN'


def artificial():
    # Hold the lengths and group boundaries fixed. Extra letter at 6.2.
    text = CONTROL.split()
    cipher = iter(apply(''.join(text), phase=14, direction=1))
    rows = [[next(cipher) for _ in w] for w in text]
    rows[1].append('Z')
    assert list(map(len, rows)) == list(map(len, SLOTS))
    return rows


def collect(folder, sources):
    totals, upper, pairs = Counter(), Counter(), Counter()
    for code, check in sources:
        path = folder / f'or{code}.txt'
        if not path.exists():
            path = folder / f'warofrebellion{code}rootrich_djvu.txt'
        raw = path.read_bytes()
        if sha256(raw).hexdigest() != check:
            raise ValueError(code)
        txt = re.sub(r'-\s+(?=[a-z])', '', raw.decode())
        words = [w.replace('-', '') for w in re.findall('[a-zA-Z]+(?:-[a-zA-Z]+)*', txt)]
        upper.update(w.upper() for w in words if w[0].isupper())
        words = [w.upper() for w in words]
        totals.update(words)
        pairs.update(zip(words,words[1:]))
    return totals, upper, pairs


def compare(data):
    counts, upper, pairs = data
    n = sum(counts.values())
    caps = {w: upper[w]*2 > m for w,m in counts.items()}
    mass = sum(m for w,m in counts.items() if caps[w])
    trans, total = Counter(), Counter()
    for (u,v), m in pairs.items():
        total[u] += m
        if caps[v]:
            trans[u] += m
    print('Types',len(counts),'tokens',n)
    for w in ('CARLOAD','PRIVATE','FREIGHT','GOODMAN','MY','MR','MD','ME','LA','OF'):
        print(w,'n, initial capital, then capital type, then Goodman',
              counts[w],upper[w],trans[w],pairs[w,'GOODMAN'])

    @lru_cache(maxsize=200000)
    def score(u,v,style):
        back = counts[v]/n
        if style:
            weight = (trans[u]+10*mass/n)/(total[u]+10)
            back = counts[v]*(weight/mass if caps[v] else (1-weight)/(n-mass))
        return log((pairs[u,v]+10*back)/(total[u]+10))

    lex = defaultdict(list)
    for w in counts:
        if len(w) > 1 or w in ('A','I'):
            lex[len(w)].append(w)

    @lru_cache(None)
    def choices(sites,phase):
        poss = [set(apply(c, phase=phase+i) for c in opt) for i,opt in enumerate(sites)]
        result = defaultdict(list)
        for w in lex[len(sites)]:
            result[sum(a not in b for a,b in zip(w,poss))].append(w)
        return result

    def solve(rows,budget,style):
        # Keep the best path to each (last word, spent budget, group 12 if seen).
        results = defaultdict(list)
        for g,row in enumerate(rows,5):
            for j in range(1,len(row)+1):
                start = 14
                opts = []
                for group,r in enumerate(rows,5):
                    sites = tuple(s for k,s in enumerate(r,1) if (group,k)!=(g,j))
                    opts.append(choices(sites,start))
                    start += len(sites)
                assert start == 53
                low = list(map(min,opts))
                if sum(low) > budget:
                    continue
                states = {('BROUGHT',0,''):(0.,())}
                for i,words in enumerate(opts):
                    limit = budget-sum(low[i+1:])
                    new = {}
                    for (u,d,t),(value,history) in states.items():
                        for m,forms in words.items():
                            if d+m > limit:
                                continue
                            for v in forms:
                                state = v,d+m,v if i==7 else t
                                p = value+score(u,v,style)
                                if state not in new or p > new[state][0]:
                                    new[state] = p,history+(v,)
                    states = new
                for (v,d,t),(p,h) in states.items():
                    results[d].append((p+score(v,'AND',style),f'{g}.{j}',h))
        for d in results:
            results[d].sort(reverse=True)
        return results

    def show(label,r):
        if r:
            print(label,'%.5f'%r[0],r[1],' '.join(r[2]))
        else:
            print(label,'absent')

    for style in (False,True):
        print('Case',style)
        controls = solve(artificial(),0,style)
        show('Control',controls[0][0] if controls[0] else None)
        for r in controls[0][1:]:
            show('Other control',r)
        assert controls[0][0][1]=='6.2' and ' '.join(controls[0][0][2]) == CONTROL
        result = solve(SLOTS,7,style)
        for d in sorted(result):
            show(f'Cost {d}', result[d][0])
        choices7 = result[7]
        if choices7:
            _,site,h = choices7[0]
            show('Other site',next((r for r in choices7 if r[1]!=site),None))
            show('Other g12',next((r for r in choices7 if r[2][7]!=h[7]),None))
            show('Other g13',next((r for r in choices7 if r[2][8]!=h[8]),None))
        seq = ['BROUGHT']+PROPOSAL.split()+['AND']
        if all(w in counts for w in seq):
            show('Proposal',(sum(score(u,v,style) for u,v in zip(seq,seq[1:])), '6.2',seq[1:-1]))
            print('Pair counts',[pairs[u,v] for u,v in zip(seq,seq[1:])])
        else:
            print('Missing', [w for w in seq if w not in counts])
    choices.cache_clear()
    score.cache_clear()


if __name__=='__main__':
    base = Path(__file__).parent
    assert sha256((base/'ranking-plan.md').read_bytes()).hexdigest()==PLAN
    files = [line.split() for line in (base/'ranking.sha256').read_text().splitlines()]
    sources = [(f[2:8],digest) for digest, f in files]
    original = set(VOLUMES) | {'014502','014602'}
    previous = [r for r in sources if r[0] in original]
    new = [r for r in sources if r[0] not in original]
    for label,subset in [('Previous',previous),('Separate',new),('Pooled',sources)]:
        print(label,' '.join(code for code,_ in subset),flush=True)
        compare(collect(Path(sys.argv[1]),subset))
