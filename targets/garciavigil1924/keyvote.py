"""Build key.tsv by majority vote over the aligned words, and run the held-out test (standard library only).

    python keyvote.py            print the votes, the ties and the held-out test
    python keyvote.py --write    also write key.tsv
    python keyvote.py --check    exit 1 unless key.tsv is the vote's result

aligned.txt gives each cipher run's words letter for number as the sense requires. Every number that carries a
letter there votes for it, except: an extra number (_), a doubtful figure ({a/b} in transcription.txt) and the lost
number. A number whose top two letters tie is left out of the key (13, 46, 71). The key was first found by the
ciphertext-only solver in solver/ on no. 1; the alignment and this vote are the hand finishing (NOTES.md).

Held-out test: for each message, a key voted from the other two messages only is applied to it, and its letters are
compared with the aligned letters (counting only numbers that the other messages contain and that do not tie).
"""
import sys
from collections import Counter, defaultdict
from pathlib import Path
import decode

HERE = Path(__file__).parent
MSGS = ('no997', 'no79', 'no1')


def letters():
    """-> [(message, number, aligned letter, doubtful)] for every cipher number in text order."""
    al = {}
    for m, r, w in decode.rows('aligned.txt'):
        al[(m, int(r[1:]))] = ''.join(t.split('=')[0].rstrip('+~?') for t in w.split())
    out = []
    for m in MSGS:
        run = 0
        for kind, x in decode.segments(m):
            if kind == 'c':
                continue
            run += 1
            a = al[(m, run)]
            assert len(a) == len(x), (m, run, len(a), len(x))
            out += [(m, v, ch, d) for (v, d), ch in zip(x, a)]
    return out


def vote(excl=None):
    votes = defaultdict(Counter)
    for m, v, ch, d in letters():
        if m != excl and ch != '_' and v != '??' and not d:
            votes[v][ch] += 1
    key, ties = {}, {}
    for v, c in votes.items():
        top = c.most_common(2)
        if len(top) > 1 and top[0][1] == top[1][1]:
            ties[v] = dict(c)
        else:
            key[v] = top[0][0]
    return key, ties, votes


def keyfile():
    key, ties, votes = vote()
    head = ('# garciavigil1924 key: number -> letter, by majority vote over the aligned words of all three messages\n'
            '# (keyvote.py; doubtful figures, extra numbers and the lost number do not vote). Third column: the votes.\n'
            '# Left open, votes tied: ' + '; '.join(f'{v} {"/".join(sorted(c))}' for v, c in sorted(ties.items())) + '.\n'
            '# Plain k, w and x (x only in the tie 13) have no number of their own; ñ is written n; y appears only in the tie 13.\n'
            '# number\tletter\tvotes\n')
    body = ''.join(f'{v}\t{key[v]}\t' + ' '.join(f'{c}:{n}' for c, n in votes[v].most_common()) + '\n'
                   for v in sorted(key))
    return head + body


def heldout():
    L = letters()
    for m in MSGS:
        key, ties, _ = vote(excl=m)
        n = ok = 0
        for mm, v, ch, d in L:
            if mm == m and ch != '_' and v in key:
                n += 1; ok += key[v] == ch
        print(f'held out {m}: key from the other two gives {ok} of {n} letters as aligned ({100 * ok / n:.1f}%)')


if __name__ == '__main__':
    key, ties, votes = vote()
    text = keyfile()
    if '--write' in sys.argv:
        (HERE / 'key.tsv').write_text(text)
    if '--check' in sys.argv:
        same = (HERE / 'key.tsv').read_text() == text
        print('key.tsv is the vote over aligned.txt:', same)
        sys.exit(0 if same else 1)
    print(f'{len(key)} numbers with a letter; ties left open: {ties}')
    print('numbers with minority votes:', {v: dict(c) for v, c in votes.items() if len(c) > 1 and v not in ties})
    heldout()
