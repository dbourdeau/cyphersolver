"""Reproduce the local transfer and check the transposition, without a public freeze.

In Cyphersolver run python3 targets/arroyo1865/check_order.py from the root.
Optionally pass the target path and Cyphersolver root as positional arguments.
"""
import csv
import difflib
import gzip
import itertools
import json
from pathlib import Path
import random
import re
import statistics
import sys
import unicodedata

HERE = Path(__file__).resolve().parent
TARGET = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE
ROOT = Path(sys.argv[2]) if len(sys.argv) > 2 else TARGET.parents[1]
sys.path.insert(0, str(ROOT))
from lang import lm


def fold(text):
    return re.sub('[^a-z]', '', unicodedata.normalize('NFD', text.lower()))


def table(file, quoting=csv.QUOTE_NONE):
    with (TARGET / file).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=quoting))


def page(n, raw=True):
    rows = table(f"transcription_p0{n}{'_raw' if raw else ''}.tsv")
    return [(int(r['row']), (int(r['x_start'])+int(r['x_end']))/2, r['raw_text'])
            for r in rows]


def key(file):
    return [(int(r['row']), float(r['x_center'])) for r in table(file)]


def train():
    cells = page(5)
    ref = ' '.join((TARGET / 'ref107_clear.txt').read_text(encoding='utf-8').split())
    plain = ref.replace('El Sr Cónsul', 'El S. Cónsul').replace(
        'un Gral Español', 'un general Español').replace(
        'Boston y Cincinati', 'Boston y en Cincinnati')
    target = fold(plain)
    paths = {0: [()]}
    for i in range(len(target)):
        if i not in paths:
            continue
        for j, (_, _, text) in enumerate(cells):
            piece = fold(text)
            if piece and target.startswith(piece, i):
                paths.setdefault(i+len(piece), []).extend(
                    p+(j,) for p in paths[i] if j not in p)
    exact = paths[len(target)]
    print('Reference letters before/after adjustments, distinct-cell parses:',
          len(fold(ref)), len(target), len(exact))
    print('Parse lengths:',sorted(map(len,exact)))
    shortest = min(exact, key=len)
    assert sum(len(p) == len(shortest) for p in exact) == 1
    frozen = [(cells[i][0], int(cells[i][1])) for i in shortest]
    assert frozen == key('key_stage1_frozen.tsv') == key('key.tsv')[:63]
    return frozen


def assign(slots, cells, raw=True, radius=90):
    edges = []
    for i, (r, x) in enumerate(slots):
        for j, (row, center, _) in enumerate(cells):
            dist = abs(x - (int(center) if raw else center))
            if row == r and dist <= radius:
                edges.append((dist, i, j))
    taken, match = set(), {}
    for _, i, j in sorted(edges):
        if i not in match and j not in taken:
            taken.add(j)
            match[i] = cells[j][2]
    assert len(match) == len(slots)
    return [match[i] for i in range(len(slots))], [c for j,c in enumerate(cells) if j not in taken]


def controls():
    first = train()
    trial = key('key_stage2_frozen.tsv')
    assert trial[:63] == first
    with gzip.open(ROOT / 'lang/lexicons/es.json.gz', 'rt', encoding='utf-8') as f:
        lex = {fold(word) for word in json.load(f)}
    models = [lm.load('es-modern', order=order, spaces=spaces)
              for order,spaces in [(5,True),(4,False),(4,True)]]
    print('Each measurement reports score, null z and inclusive exceedances.')
    print('Order: 5 with spaces in training, 4 without, 4 with, split joins.')
    for n,slots in [(1,first),(3,first),(2,first[:7]),(4,first[:5]),(3,trial)]:
        extension = slots == trial
        text,_ = assign(slots, page(n), radius=95 if extension else 90)
        if extension:
            assert text == assign(trial, page(n))[0]
            text = text[63:]
        pieces = [fold(t) for t in text]
        ends = [[fold(w) for w in re.findall('[a-záéíóúñü]+', t.lower())] for t in text]
        ids = list(range(len(text)))
        good = {(i,j) for i in ids for j in ids
                for u,v in [(ends[i][-1],ends[j][0])]
                if len(u+v)>=4 and u+v in lex and (u not in lex or v not in lex)}
        def scores(order):
            s = ''.join(pieces[i] for i in order)
            return [m.score(s)/len(s) for m in models]+[
                sum(pair in good for pair in zip(order, order[1:]))]
        obs = scores(ids)
        if n in (2,4):
            null = [scores(perm) for perm in itertools.permutations(ids)]
        else:
            rnd = random.Random(20261214)
            null = []
            for _ in range(10000):
                rnd.shuffle(ids)
                null.append(scores(ids))
        print('page',n,'cells',len(text),'trials',len(null))
        for value, dist in zip(obs, zip(*null)):
            print(f'  {value:.5f}  {(value-statistics.mean(dist))/statistics.pstdev(dist):+.2f}',
                  sum(x>=value for x in dist))


def check_tail():
    first = key('key_stage1_frozen.tsv')
    # Use only the first 63 coordinates to define unused cells and two anchors.
    start,a = assign(first, page(1,False), False)
    _,b = assign(first, page(3,False), False)
    left_anchor = fold(start[-1].split(',')[-1])
    right_anchor = fold(''.join(assign(first[:2], page(4,False), False)[0]))
    print('Unused cells:',len(a),len(b),'anchors:',left_anchor,right_anchor)
    assert right_anchor.endswith(('i','y'))
    for limit in (45,90):
        pairs = [(i,j,fold(x),fold(y)) for i,(r,c,x) in enumerate(a)
                 for j,(s,d,y) in enumerate(b) if r==s and abs(c-d)<=limit and fold(x) and fold(y)]
        def extend(u,v,used_a,used_b,path):
            # The last name ends in i on page 1. On page 4 the
            # descending final stroke can also be read y.
            if u in (v+right_anchor[:-1]+'i', v+right_anchor[:-1]+'y'):
                yield path
            for i,j,x,y in pairs:
                if i in used_a or j in used_b:
                    continue
                aa,bb = u+x,v+y
                if aa.startswith(bb) or bb.startswith(aa):
                    yield from extend(aa,bb,used_a|{i},used_b|{j},path+[(i,j)])
        results = list(extend(left_anchor,'',set(),set(),[]))
        print('Tolerance, compatible pairs, complete paths:',limit,len(pairs),len(results))
        path, = results
        print('Length and rows:',len(path),[a[i][0] for i,j in path])
        proposed = key('key.tsv')
        for n,mask in [(1,[a[i] for i,j in path]),(3,[b[j] for i,j in path])]:
            assert [x[2] for x in mask] == assign(proposed,page(n,False),False)[0][63:]
    for raw in (True,False):
        x,y = [fold(''.join(assign(proposed,page(n,raw),raw)[0][63:])) for n in (1,3)]
        print('Raw' if raw else 'Collated', len(x),len(y),
              difflib.SequenceMatcher(None,x,y,autojunk=False).find_longest_match())



def collated():
    # A description of the fitted text only. The shuffles do not repeat the fit.
    model = lm.load('es-modern', order=4, spaces=False)
    slots = key('key.tsv')
    pages = {}
    for n in (1,3):
        pieces = [fold(t) for t in assign(slots,page(n,False),False)[0]]
        pages[n] = pieces
    def lm_score(strings):
        return model.per_char(''.join(strings))
    def common(order):
        a,b = [''.join(pages[n][i] for i in order) for n in (1,3)]
        return difflib.SequenceMatcher(None,a,b,autojunk=False).find_longest_match().size
    def compare(seq,score,seed):
        value = score(seq)
        rng = random.Random(seed)
        nulls = []
        for _ in range(10000):
            rng.shuffle(seq)
            nulls.append(score(seq))
        return dict(observed=round(value,5), null_mean=round(statistics.mean(nulls),5),
                    null_max=round(max(nulls),5), ge=sum(s>=value for s in nulls), trials=len(nulls))
    out = {'design': 'Post hoc only. Selection, transcription revision and fitting are not repeated in the shuffles.',
           'model': 'es-modern order 4, spaces=False'}
    for n,seq in pages.items():
        out[f'page_{n}'] = compare(seq[:],lm_score,186500+n)
        out[f'page_{n}_64_77'] = compare(seq[63:],lm_score,186509+5*n)
    out['shared_substring_64_77'] = compare(list(range(63,77)),common,186577)
    return out


if __name__ == '__main__':
    controls()
    check_tail()
    report = collated()
    print(json.dumps(report,indent=2))
    assert report == json.loads((TARGET / 'full77_collated_eval.json').read_text(encoding='utf-8'))
