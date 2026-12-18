"""Stress test with free mismatch positions. No chosen sign families or fixed inner words."""
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
import sys
from vocab import SLOTS, apply, vocabulary


def evaluate(counts, pairs, triples, budget):
    index = defaultdict(list)
    for word in counts:
        if len(word) > 1 or word in ('A','I'):
            index[len(word)].append(word)

    @lru_cache(None)
    def matches(group, skip, start):
        sites = [slot for j,slot in enumerate(SLOTS[group-5],1) if j != skip]
        allow = [set(apply(c, phase=start+j) for c in slot) for j, slot in enumerate(sites)]
        vals = defaultdict(list)
        for w in index[len(sites)]:
            vals[sum(c not in opt for c,opt in zip(w,allow))].append(w)
        return vals

    def run(a,b,groups,mins,use_triples):
        # A state retains the last two words and count of deviations. Histories
        # with lower scores there can never catch up to the best at that state.
        states = {('', 'BROUGHT', 0): ((0,0), 1, '')}
        for i,group in enumerate(groups+[None]):
            options = matches(*group) if group else {0:['AND']}
            cap = budget - sum(mins[i+1:])
            new = {}
            for (u,v,d), (score,n,example) in states.items():
                for extra, forms in options.items():
                    if d + extra > cap:
                        continue
                    for word in forms:
                        rank = (score[0] + (use_triples and (u,v,word) in triples),
                                score[1] + ((v,word) in pairs))
                        key = (v if use_triples else '', word, d+extra)
                        best, ways, first = new.get(key, ((-1,-1),0,''))
                        if rank > best:
                            new[key] = (rank, n, example+' '+word)
                        elif rank == best:
                            new[key] = (rank, ways+n, first)
            states = new
        best = {}
        for (_,_,d), (score,n,example) in states.items():
            if d not in best or score > best[d][0]:
                best[d] = score, n, example
            elif best[d][0] == score:
                best[d] = score, n+best[d][1], best[d][2]
        return best

    overall = {}
    for a,slots in enumerate(SLOTS,5):
        for b in range(1,len(slots)+1):
            groups = []
            start = 14
            for g,row in enumerate(SLOTS,5):
                groups.append((g, b if g == a else 0, start))
                start += len(row)-(g == a)
            mins = [min(matches(*group)) for group in groups]
            print('Site',a,b,'minimum',sum(mins))
            if sum(mins) > budget:
                continue
            for mode in (False,True):
                result = run(a,b,groups,mins,mode)
                print('Triples first',mode,'cost -> ((triples, pairs), ways, example)', result)
                for cost,(score,n,ex) in result.items():
                    key = mode,cost
                    if key not in overall or score > overall[key][0]:
                        overall[key] = score, n, [(a,b,ex)]
                    elif score == overall[key][0]:
                        overall[key] = score, n+overall[key][1], overall[key][2]+[(a,b,ex)]
    print('Overall')
    for key in sorted(overall):
        print(key, overall[key])


if __name__ == '__main__':
    evaluate(*vocabulary(Path(sys.argv[1]), with_triples=True), budget=7)
