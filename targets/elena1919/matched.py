"""Internal fixed-length control, following Gemini's pair shuffle on the visible tape."""
import random
import re
from control import corpus, runs
from replay import table, text


def segments():
    for run in runs(text('tape.txt').replace('[?]', '')):
        group = []
        for p in re.findall('..', run):
            if table[p].isalpha() and len(table[p]) <= 2:
                group.append(p)
            elif group:
                yield group
                group = []
        if group:
            yield group


def score(parts, vocab):
    exact, repairs = [], []
    for group in parts:
        raw = ''.join(table[p] for p in group)
        if len(raw) >= 3 and raw in vocab:
            exact.append(raw)
            continue
        # One changed digit at most per segment. Retain its longest dictionary hit.
        best = ''
        for i,p in enumerate(group):
            left = ''.join(table[q] for q in group[:i])
            right = ''.join(table[q] for q in group[i+1:])
            for j in range(2):
                for d in '0123456789':
                    if d == p[j]:
                        continue
                    val = table[p[:j]+d+p[j+1:]]
                    if val.isalpha() and len(val) <= 2:
                        w = left + val + right
                        if len(w) > max(len(best),2) and w in vocab:
                            best = w
        if best:
            repairs.append(best)
    return exact, sorted(repairs,key=len,reverse=True)[:5]


def run(n=10000):
    words = list(segments())
    lengths = list(map(len,words))
    assert lengths == [6,7,12,5,10,5,5,11,3,1]
    pool = sum(words,[])
    vocab = set(corpus())
    # The observed score excludes the clipped tail. The shuffles keep all segments.
    exact,repairs = score(words[:8],vocab)
    print('Observed',exact,repairs)
    def long(items):
        return sum(len(w)>=5 for w in items)
    rng = random.Random(20261214)
    # Reproduce the stream after the earlier triple-shuffle experiment.
    triples = list(range(48))
    for _ in range(n):
        rng.shuffle(triples)
    at_least_exact = at_least_total = 0
    for _ in range(n):
        shuffled = pool.copy()
        rng.shuffle(shuffled)
        it = iter(shuffled)
        a,b = score([[next(it) for _ in range(k)] for k in lengths],vocab)
        at_least_exact += long(a)>=long(exact)
        at_least_total += long(a+b)>=long(exact+repairs)
    print('At least as many words of five or more letters in',n,'shuffles')
    print('exact',at_least_exact,'including up to five repairs',at_least_total)


if __name__ == '__main__':
    run()
