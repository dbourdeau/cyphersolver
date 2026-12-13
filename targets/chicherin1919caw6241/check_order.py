"""Replay a ciphertext-only search and score the complete orders. Requires NumPy."""
from itertools import combinations
import json
import random
import re
import sys

import numpy as np
from replay import HERE, decrypt, streams, text

sys.path.insert(0, str(HERE.parent / 'stomoniakov1921'))
from verify_stomoniakov import BASE_TR, load_frozen_wikipedia


def training():
    # Cyrillic to early NKID telegraph spelling. No intercept or edition in training.
    letters = dict(BASE_TR, х='h', ц='c', щ='sc', ъ='', ь='')
    rng = random.Random(1)
    start = True
    for t in re.findall(r'[А-Яа-яЁё]+|[.,:;]', load_frozen_wikipedia()):
        if t in '.;':
            if rng.random() < .7:
                yield 'stop'
            start = True
        elif t == ',':
            start = False
        elif t == ':':
            if rng.random() < .5:
                yield 'dvoetocie'
        else:
            s = ''.join(letters.get(c, '') for c in t.lower())
            yield 'x'+s+'x' if t[0].isupper() and not start and rng.random() < .7 else s
            start = False


def vec(z):
    return np.frombuffer(z.encode('ascii'), np.uint8).astype(np.int32)-97


def model():
    x = vec(''.join(training()))
    indices = ((x[:-3]*26 + x[1:-2])*26 + x[2:-1])*26 + x[3:]
    c = np.bincount(indices, minlength=26**4).reshape([26]*4)
    c3 = c.sum(3)
    c2 = c3.sum(2)
    c1 = c2.sum(1)
    p1 = (c1+1)/(c1.sum()+26)
    p2 = (c2+4*p1)/(c1[:,None]+4)
    p3 = (c3+6*p2)/(c2[:,:,None]+6)
    p4 = (c+8*p3)/(c3[:,:,:,None]+8)
    return np.log10(p2), np.log10(p3), np.log10(p4)


def search(cipher, width, p2, p3, keep=3000):
    # Each path is a possible left-to-right arrangement of the sent slices.
    cols = vec(cipher).reshape(width, -1)
    assert cols.min() >= 0
    pair = p2[cols[:,None], cols[None,:]].sum(-1)
    tri = p3[cols[:,None,None], cols[None,:,None], cols[None,None,:]].sum(-1)
    paths = np.arange(width)[:,None]
    scores = np.zeros(width)
    for step in range(1, width):
        cost = pair[paths[:,-1]]
        if step > 1:
            cost = tri[paths[:,-2], paths[:,-1]]
        candidate = scores[:,None] + cost
        candidate[np.arange(len(paths))[:,None], paths] = -np.inf
        ix = np.argsort(-candidate.ravel(), kind='stable')[:keep]
        ix = ix[np.isfinite(candidate.ravel()[ix])]
        scores = candidate.ravel()[ix]
        paths = np.column_stack((paths[ix//width], ix%width))
    # Include the two trigrams crossing each row break. The second letter of
    # every row except the first now has two predecessors, so replace its bigram.
    a, b = cols[paths[:, -2], :-1], cols[paths[:, -1], :-1]
    c, d = cols[paths[:, 0], 1:], cols[paths[:, 1], 1:]
    scores += (p3[a, b, c] + p3[b, c, d] - p2[c, d]).sum(1)
    return np.argsort(paths[np.argmax(scores)]).tolist()


def main():
    p2, p3, p4 = model()
    fitted = streams(first=True)['body'][0]
    recovered = search(fitted, 27, p2, p3)
    print('Beam, first transcription, one-based:', *[i+1 for i in recovered])
    order = json.loads(text('key.json'))['order']
    assert recovered == order
    ct, copies = streams()['body']
    for name, z in dict(composite=ct, **copies).items():
        def score(k):
            x = vec(decrypt(z, k))
            q = np.lib.stride_tricks.sliding_window_view(x, 4)
            return p4[tuple(q[q.min(1)>=0].T)].mean()
        actual = score(order)
        swaps = []
        for i, j in combinations(range(27), 2):
            k = order.copy()
            k[i], k[j] = k[j], k[i]
            swaps.append(score(k))
        rivals = sum(s >= actual for s in swaps)
        print(f'{name}: {actual:.6f}, best swap {max(swaps):.6f}, {rivals}/{len(swaps)} reach order')
        if name != 'N':
            assert rivals == 0
    j27 = [2,9,15,22,26,5,12,16,20,23,3,10,19,1,6,8,13,24,14,25,4,11,21,17,7,18,27]
    def joins(k):
        return set(zip(k, k[1:]))
    shared = joins([i+1 for i in order]) & joins(j27)
    print('Shared directed joins with no. 53:', sorted(shared))
    assert len(shared) == 8


if __name__ == '__main__':
    main()
