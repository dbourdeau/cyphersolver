from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
import hashlib
import json
import math
from pathlib import Path
import random
import re
import unicodedata

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
RAW=ROOT/'sources/raw/finish_transposition_2026-12-12'
DB=ROOT/'output/scale_targets_2026-12-12/check'
KEY=DB/'targets/piasecki1771/key.tsv'
DEBOLI=DB/'targets/deboli1789/clear'
LOCK=HERE/'TRAIN_CHOICE.json'
MASK_SEED=17714789
ORDER_SEED=144162
PASS_ORDER=(3,0,2,1)
N=20


def pairwise_compat(values):
    return zip(values,values[1:])


def fold(text):
    normalized=unicodedata.normalize('NFKD',text.lower().replace('ł','l'))
    return re.sub('[^a-z]','',normalized)


class Polish:
    def __init__(self):
        counts=Counter()
        for file in sorted(DEBOLI.glob('*.txt')):
            if file.name in ('p002_1789-01-06.txt','p105_1789-12-18.txt'):
                continue
            clean=' '.join(line for line in file.read_text().splitlines() if not line.startswith('#'))
            text=fold(re.sub(r'\[[^]]*\]',' ',clean))
            counts.update(text[i:i+4] for i in range(len(text)-3))
        total=sum(counts.values())+.1*(26**4)
        self.floor=math.log(.1/total)
        self.score={g:math.log((v+.1)/total) for g,v in counts.items()}
        self.training_tokens=sum(counts.values())

    def measure(self,passages):
        points=0.
        weight=0
        for passage in passages:
            text=fold(''.join(passage))
            count=max(0,len(text)-3)
            points+=sum(self.score.get(text[i:i+4],self.floor) for i in range(count))
            weight+=count
        return points/weight if weight else -math.inf


def load_mask():
    result=[]
    for line in KEY.read_text().splitlines():
        if re.match(r'R\d\d\t',line):
            result.append(tuple(map(int,line.split('\t')[1:])))
    if len(result)!=N or any(len(row)!=N for row in result):
        raise ValueError('Published mask is not a 20×20 grid')
    return tuple(result)


def orbit4(r,c):
    return [(r,c),(c,N-1-r),(N-1-r,N-1-c),(N-1-c,r)]


def validate_mask(mask):
    counts=Counter(value for line in mask for value in line)
    assert counts=={phase:100 for phase in PASS_ORDER}
    assert all(a!=b for row in mask for a,b in pairwise_compat(row))
    assert all(len({mask[i][j] for i,j in orbit4(r,c)})==4 for r in range(N) for c in range(N))
    # The labels advance with one global phase cycle under a physical turn.
    advance={phase:{mask[c][N-1-r] for r,row in enumerate(mask) for c,value in enumerate(row) if value==phase}
             for phase in PASS_ORDER}
    assert all(len(options)==1 for options in advance.values())
    return {phase:next(iter(options)) for phase,options in advance.items()}


def orient(mask,rotation,mirror):
    if mirror:
        mask=tuple(row[::-1] for row in mask)
    for _ in range(rotation):
        mask=tuple(zip(*mask[::-1]))
    return mask


def phase_order(mask,height):
    return [[(r,c) for r in range(height) for c in range(N) if mask[r][c]==phase] for phase in PASS_ORDER]


def apply_routes(grid,routes):
    return [[grid[r][c] for r,c in coordinates if grid[r][c]!='_'] for coordinates in routes]


def alignment_variants(rows):
    if len(rows[0])==N:
        return [('as grouped',rows)]
    assert len(rows[0])==N+1 and all(len(row)==N for row in rows[1:])
    a=rows[0]
    out=[('omit first',[a[1:],*rows[1:]]),('omit last',[a[:-1],*rows[1:]])]
    for i in range(N):
        out.append((f'merge {i+1}/{i+2}',[a[:i]+[a[i]+a[i+1]]+a[i+2:],*rows[1:]]))
    return out


def best(model,rows,option_list):
    variants=alignment_variants(rows)
    choices=[]
    for name,order in option_list:
        for variant,grid in variants:
            plain=apply_routes(grid,order)
            choices.append((model.measure(plain),name,variant,plain))
    return max(choices,key=lambda r:r[0])


def sample_masks(count,seed,advance):
    # Each orbit variable chooses an initial phase. A horizontal edge prohibits one phase difference.
    rng=random.Random(seed)
    index={}
    orbits=[]
    order=[PASS_ORDER[0]]
    for _ in range(3):order.append(advance[order[-1]])
    for r in range(N):
        for c in range(N):
            if (r,c) in index:
                continue
            locations=orbit4(r,c)
            number=len(orbits)
            for i,point in enumerate(locations):index[point]=(number,i)
            orbits.append(locations)
    edge=defaultdict(list)
    for r in range(N):
        for c in range(N-1):
            u,a=index[r,c];v,b=index[r,c+1]
            if u==v:
                assert a!=b
                continue
            edge[u].append((v,(a-b)%4))
            edge[v].append((u,(b-a)%4))

    def search(assignment,remaining):
        if not remaining:
            return True
        avail=[]
        for u in sorted(remaining):
            blocked={(assignment[v]-delta)%4 for v,delta in edge[u] if v in assignment}
            options=set(range(4))-blocked
            if not options:
                return False
            avail.append((len(options),-len(edge[u]),rng.random(),u,options))
        _,_,_,u,options=min(avail)
        remaining.remove(u)
        for value in rng.sample(sorted(options),len(options)):
            assignment[u]=value
            if search(assignment,remaining):
                return True
        del assignment[u]
        remaining.add(u)
        return False

    for _ in range(count):
        assignment={}
        if not search(assignment,set(range(len(orbits)))):
            raise RuntimeError('No physically permitted mask from this search')
        matrix=[[0]*N for _ in range(N)]
        for o,locations in enumerate(orbits):
            for shift,(r,c) in enumerate(locations):
                matrix[r][c]=order[(assignment[o]+shift)%4]
        yield tuple(tuple(row) for row in matrix)


def read_witnesses():
    pages=defaultdict(list)
    with (RAW/'wessel_samples.tsv').open() as handle:
        for row in csv.DictReader(handle,delimiter='\t'):
            pages[row['archive_page']].append(row['groups'].split())
    return pages


def planted_control(mask):
    # Only the two Deboli letters excluded from model training supply positive-control text.
    texts=[]
    for file in ['p002_1789-01-06.txt','p105_1789-12-18.txt']:
        text=' '.join(line for line in (DEBOLI/file).read_text().splitlines() if not line.startswith('#'))
        tokens=re.findall(r'[^\W\d_]+',re.sub(r'\[[^]]*\]',' ',text),re.UNICODE)
        for word in tokens:
            fragments=re.findall(r'[^aąeęioóuy]*[aąeęioóuy]+[^aąeęioóuy]*',word.lower())
            texts.extend(fragments or [word.lower()])
    routes=phase_order(mask,6)
    used=iter(texts)
    grid=[['_']*N for _ in range(6)]
    expected=[]
    for coords in routes:
        parts=[]
        for r,c in coords:
            token=next(used)
            parts.append(token)
            grid[r][c]=token
        expected.append(parts)
    assert expected==apply_routes(grid,routes)
    return grid


def key_digest():
    return hashlib.sha256(KEY.read_bytes()).hexdigest()


def train(pages,model,mask):
    options=[(f'rotation {rotation*90} mirror {int(reflect)}',phase_order(orient(mask,rotation,reflect),6))
             for rotation in range(4) for reflect in (False,True)]
    truth=best(model,pages['144-s11'],options)
    score,orientation,align,preview=truth
    number,mirror=map(int,re.findall(r'\d+',orientation))
    data={'trained_on':'144-s11','orientation':orientation,'rotation':number,'mirror':bool(mirror),
          'alignment':align,'training_score':score,'key_sha256':key_digest(),'pass_order':PASS_ORDER}
    LOCK.write_text(json.dumps(data,indent=2)+'\n')
    with (HERE/'training-choice.tsv').open('w') as handle:
        writer=csv.writer(handle,delimiter='\t',lineterminator='\n')
        writer.writerow(['score','orientation','alignment','pass3','pass0','pass2','pass1'])
        for name,coordinates in options:
            for variant,grid in alignment_variants(pages['144-s11']):
                plain=apply_routes(grid,coordinates)
                writer.writerow([model.measure(plain),name,variant,*[' '.join(p) for p in plain]])
    print(data)


def measure(pages,model,mask):
    locked=json.loads(LOCK.read_text())
    assert locked['key_sha256']==key_digest()
    advance=validate_mask(mask)
    random_masks=list(sample_masks(199,MASK_SEED,advance))
    for item in random_masks: validate_mask(item)
    chosen=orient(mask,locked['rotation']//90,locked['mirror'])
    angles=[(i,j) for i in range(4) for j in (False,True)]
    cases=[('control',planted_control(mask),[(0,False)],mask),
           ('144-s11',pages['144-s11'],angles,mask),
           ('144-s18',pages['144-s18'],[(0,False)],chosen),
           ('162-s02',pages['162-s02'],[(0,False)],chosen)]
    with (HERE/'transfer-results.tsv').open('w') as h,(HERE/'transfer-nulls.tsv').open('w') as n:
        result=csv.writer(h,delimiter='\t',lineterminator='\n')
        null=csv.writer(n,delimiter='\t',lineterminator='\n')
        result.writerow(['case','cells','options','score','row_null_ge','row_null_max','stencil_null_ge','stencil_null_max','alignment','pass3','pass0','pass2','pass1'])
        null.writerow(['case','null','trial','score'])
        for label,rows,allowed,reference in cases:
            options=[(str((r,m)),phase_order(orient(reference,r,m),len(rows))) for r,m in allowed]
            score,_,align,plain=best(model,rows,options)
            r_scores=[];k_scores=[];rng=random.Random(ORDER_SEED)
            for i in range(999):
                changed=[rng.sample(row,len(row)) for row in rows]
                r_scores.append(best(model,changed,options)[0])
                null.writerow([label,'matched physical row shuffle',i+1,r_scores[-1]])
            for i,item in enumerate(random_masks,1):
                options=[(str((r,m)),phase_order(orient(item,r,m),len(rows))) for r,m in allowed]
                k_scores.append(best(model,rows,options)[0])
                null.writerow([label,'physical C4 mask without horizontal adjacency',i,k_scores[-1]])
            row_count=sum(s>=score for s in r_scores);key_count=sum(s>=score for s in k_scores)
            result.writerow([label,sum(map(len,rows)),len(allowed)*len(alignment_variants(rows)),score,
                             row_count,max(r_scores),key_count,max(k_scores),align,*[' '.join(p) for p in plain]])
            print(label,round(score,5),row_count,key_count,align,flush=True)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('phase',choices=['train','measure'])
    args=parser.parse_args()
    model=Polish()
    mask=load_mask(); validate_mask(mask)
    pages=read_witnesses()
    if args.phase=='train':
        train(pages,model,mask)
    else:
        measure(pages,model,mask)


if __name__=='__main__':
    main()
