# From the firm letters (any vowelling): which word, or pair of words, must be given up for the line to scan as tawil?
import collections, io, contextlib, itertools
with contextlib.redirect_stdout(io.StringIO()):
    import metre8 as M8
M5 = M8.M5; M4 = M8.M4; ws = M8.ws
NL = M5.NL; N = M5.NAMES
def free(i):
    return {x for x in M4.word_scans('.' * NL[i]) if len(x[0]) <= NL[i]}
print('give up one word:')
for i in [0, 1, 2, 3, 4, 5, 6, 8]:
    S = M8.SK[:]; S[i] = free(i); r = M5.test(S)
    if r:
        need = collections.Counter(h[i] for _, _, h in r)
        print('  word %d %s: line can scan; the word must scan as %s' % (i + 1, N[i], ' / '.join(sorted(need))))
    else: print('  word %d %s: no' % (i + 1, N[i]))
print('give up two words:')
for i, j in itertools.combinations([0, 1, 2, 3, 4, 5, 6, 8], 2):
    S = M8.SK[:]; S[i] = free(i); S[j] = free(j); r = M5.test(S)
    print('  words %d+%d: %s' % (i + 1, j + 1, 'can scan' if r else 'no'))
# softer: keep the letters but allow one more sign in a word (a sign lost or missed)
print('one extra letter in a word (a missed sign):')
for i in [0, 1, 2, 3, 4, 5, 6]:
    S = M8.SK[:]
    base = ['.تي', 'شري.', '.ا.', None, 'تلي', 'ال.رار.', '...'][i]
    if i == 3: S[i] = {('L' + w, False, e) for (w, _, e) in ws('م...ه')} | {('L' + w, False, e) for (w, _, e) in ws('م..ه.')}
    elif i == 5: S[i] = ws('ال.رار..', 7, True) | ws('ال..رار.', 7, True)
    else: S[i] = ws(base + '.') | ws('.' + base)
    r = M5.test(S)
    print('  word %d %s: %s' % (i + 1, N[i], 'can scan' if r else 'no'))
