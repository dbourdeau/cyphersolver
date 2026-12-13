"""Coverage of each part of the number lines on its own (T1-T2, C1-C2 = the address crib, C3-C4), with the frozen key,
lexicon and 1,000 shuffled keys of verification/freeze. Measured after the test, not registered.
usage (from verification/freeze, after build_lex.py has written lex_de.txt): python -I ../check_parts.py"""
import statistics, sys
sys.path.insert(0, '.')
import decode
from decode import load_key, load_text, permuted
from measure import segments, coverage
key = load_key('key_settled.tsv'); lines = load_text('settled.txt')
lex = {w.strip() for w in open('lex_de.txt', encoding='utf-8') if w.strip()}
for label, groups in [('T1-T2', [['T1', 'T2']]), ('C1-C2', [['C1', 'C2']]), ('C3-C4', [['C3', 'C4']]), ('T1-T2 + C3-C4', [['T1', 'T2'], ['C3', 'C4']])]:
    decode.GROUPS = groups
    real, tot = coverage(segments(decode.stream(lines, key)), lex)
    nulls = sorted(coverage(segments(decode.stream(lines, permuted(key, s))), lex)[0] for s in range(1, 1001))
    print(f'{label}: coverage {real:.3f} over {tot} letters; shuffled mean {statistics.mean(nulls):.3f}, max {nulls[-1]:.3f}; at or above: {sum(x >= real for x in nulls)}')
