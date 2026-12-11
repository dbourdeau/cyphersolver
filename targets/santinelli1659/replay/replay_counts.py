"""Own replay (not the contributor's script) for Viktor Kvant's Santinelli 1659 transcription (issue #1377): counts the cipher
tokens (numbers inside braces or in the cipher column), the distinct groups, the split at 150 and the most frequent groups, to
compare with his statistics. Run from the repository root: python -I targets/santinelli1659/replay/replay_counts.py"""
import glob, collections
c = collections.Counter(); lines = 0; clear_words = 0
for f in sorted(glob.glob('targets/santinelli1659/contributor_kvant/D/*.tsv')):
    for l in list(open(f, encoding='utf-8'))[1:]:
        p = l.rstrip('\n').split('\t')
        lines += 1
        clear_words += len([w for w in p[1].split() if not w.startswith('{') and not w.endswith('}')])
        if len(p) > 2:
            for t in p[2].split():
                t = t.strip('?')
                if t.isdigit():
                    c[t] += 1
n = sum(c.values()); lo = [k for k in c if int(k) <= 150]; hi = [k for k in c if int(k) > 150]
print('lines', lines, '| cipher tokens', n, '| distinct', len(c))
print('groups <= 150: %d tokens, %d distinct | groups > 150: %d tokens, %d distinct' %
      (sum(c[k] for k in lo), len(lo), sum(c[k] for k in hi), len(hi)))
print('most frequent above 150:', [(k, c[k]) for k in sorted(hi, key=lambda k: -c[k])[:6]])
