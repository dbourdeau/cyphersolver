"""Random-key control: how many letters of each telegram's reading does its key give, against the best of 20,000
random keys of the same length and rule (seed 1)? Standard library only.  python control.py"""
import random
import decode

R = decode.reading_words()
random.seed(1)
for lab, pg, t in decode.rows('transcription.txt'):
    k, rule = decode.KEY[lab]
    want = decode.fold(''.join(R[lab]))

    def score(key):
        decode.KEY[lab] = (key, rule)
        got = decode.fold(decode.decipher(lab, t))
        return sum(a == b for a, b in zip(got, want))
    real = score(k)
    best = max(score(''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ', k=len(k)))) for _ in range(20000))
    decode.KEY[lab] = (k, rule)
    print(f'{lab}: {len(want)} letters; key {k} ({rule}) gives {real}; best of 20,000 random keys {best}')
