"""Count the cipher words from the three copies of the signs, and check that the reading marks them so.

  image    every sign is settled (decode.py) and the key gives the word
  context  a sign is doubtful, the shapes are few, and only one gives a word that fits; that shape is also seen by a reader who could not see the glosses
  open     the rest: a sign that no reader could name, a value needed that only copy 1 has (its reader saw the glosses), a slip of the writer, or
           a sign that occurs once. The period gloss above the line, or the chancery's copy (f. 66), gives the word; it stands in brackets in the reading
Fourteen words need a judgment that the rule cannot make; they are in judged.tsv with the reason.

  python targets/cracow1532/count.py            the count, the words that are not plain, and the shuffled-key control
  python targets/cracow1532/count.py --check    only the checks; exits 1 if the reading does not agree
"""
import itertools, random, re, sys

import decode as d

ONCE = {'YG', 'CN', 'GR'}      # signs that occur in one word only


def norm(s):
    return re.sub('[^a-z]', '', s.lower().replace('j', 'i').replace('v', 'u'))


def words():
    """{place: (word, class)} from reading.md; the words in order of copies.tsv"""
    t = ''.join(l for l in open(d.HERE / 'reading.md', encoding='utf-8') if l[0] != '#')
    out = []
    for w in re.findall(r'⟦(.*?)⟧', t, re.S):
        out.append((w.strip('[?]'), 'context' if w.startswith('[?') else 'open' if w[0] == '[' else 'image'))
    return out


def classify(row, word):
    s, extra = d.settle(row)
    if any(ok and x[0] in ONCE for ok, x, _ in s):
        return 'open'
    if any(set(map(d.value, y)) != {''} for e in extra for y in e):
        return 'open'
    vals = [{d.value(x[0])} if ok else {d.value(q) for q in x} for ok, x, _ in s]
    if any('?' in v for v in vals):
        return 'open'
    fits = [c for c in itertools.product(*map(sorted, vals)) if norm(''.join(c)) == norm(word)]
    if all(ok for ok, _, _ in s):
        return 'image' if fits else 'open'
    blind = any(all(a in b for a, (_, _, b) in zip(c, s)) for c in fits)
    return 'context' if fits and blind else 'open'


if __name__ == '__main__':
    rows, got, judged = d.table('copies.tsv'), words(), {r['place']: r for r in d.table('judged.tsv')}
    bad = [] if len(rows) == len(got) else ['%d words in the reading for %d' % (len(got), len(rows))]
    n = {'image': 0, 'context': 0, 'open': 0}
    for r, (word, c) in zip(rows, got):
        rule = classify(r, word)
        mine = judged[r['place']]['class'] if r['place'] in judged else rule
        n[mine] += 1
        if mine != c:
            bad.append('%s %s: %s in the reading, %s by the rule' % (r['place'], word, c, mine))
        elif '--check' not in sys.argv and mine != 'image':
            print('%-12s %-8s %-14s %s%s' % (r['place'], mine, word, d.decode(r), '   (%s)' % judged[r['place']]['reason'] if r['place'] in judged else ''))
    t = len(rows)
    print('cipher words %d' % t)
    print('from the image alone                          %d = %.3f' % (n['image'], n['image'] / t))
    print('with a doubtful sign settled by the sentence  %d more, together %d = %.3f' % (n['context'], n['image'] + n['context'], (n['image'] + n['context']) / t))
    print('known only from the gloss or the clear copy   %d' % n['open'])
    print('checks:', '; '.join(bad) or 'reading.md marks every word as counted')
    if '--check' not in sys.argv:
        random.seed(1532)
        ks, best, full = [s for s in d.K if d.K[s]], [], dict(d.K)
        plain = [([x[0] for _, x, _ in d.settle(r)[0]], norm(w)) for r, (w, c) in zip(rows, got) if c == 'image']
        for _ in range(1000):
            v = [full[s] for s in ks]
            random.shuffle(v)
            q = {**full, **dict(zip(ks, v))}
            best.append(sum(norm(''.join(q[s] for s in x)) == w for x, w in plain))
        print('1000 keys with the values shuffled: at most %d of the %d words, mean %.2f' % (max(best), len(plain), sum(best) / 1000))
    sys.exit(bool(bad))
