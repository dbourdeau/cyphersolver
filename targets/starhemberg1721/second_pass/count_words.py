"""count_words.py: per-letter counts in cipher words for targets/starhemberg1721 (4 Dec 2026).

Usage: python3 -I count_words.py <units.tsv> <words.tsv> <pass2_units.tsv> <out.txt>

Rules (README bar): a word is read if a period gloss gives it, or if every cipher unit of it reads as sense; anything
else is a hole. A document under 40 cipher words is read with at most 2 holes; otherwise 95% of its words.
W0 = the record as it stands (upstream units.tsv, key K21), counted in words.
W1 = second pass: a unit also reads if it carries the doubling mark (R1) or is listed in pass2_units.tsv (R2-R6).
A word marked force=H stays a hole in both passes (writer's slip with a supplied letter, or a group given no word).
Standard library only.
"""
import sys, math, collections


def rows(p):
    out = []
    for l in open(p, encoding='utf-8'):
        if not l.strip() or l.startswith('#'):
            continue
        f = l.rstrip('\n').split('\t')
        if f[0] == 'doc':
            continue
        out.append(f)
    return out


def span(s):
    for part in s.split(';'):
        line, rng = part.split(':')
        a, b = (rng.split('-') + [rng])[:2]
        for i in range(int(a), int(b) + 1):
            yield line, i


def main(units_p, words_p, pass2_p, out_p):
    U = {}
    for f in rows(units_p):
        U[(f[0], f[1], int(f[2]))] = dict(raw=f[3], mark=f[5], dbl=f[6] == 'yes', reason=f[8] if len(f) > 8 else '')
    P2 = {(f[0], f[1], int(f[2])): f[5] for f in rows(pass2_p)}
    W = rows(words_p)
    seen = collections.Counter()
    out = ['count_words.py, 4 Dec 2026. Counts in cipher words; full arithmetic.', '']
    gains = collections.Counter()
    summary = []
    for doc in ['starhemberg_1720-12-21', 'starhemberg_1721-05-31', 'starhemberg_1721-06-14']:
        ws = [w for w in W if w[0] == doc]
        out.append(doc)
        n = len(ws); r0 = r1 = 0; holes0 = []; holes1 = []; ur0 = ur1 = un = 0
        for w in ws:
            _, k, word, sp, gloss, force, note = (w + [''] * 7)[:7]
            us = [(doc, l, i) for l, i in span(sp)]
            for u in us:
                if u not in U:
                    raise SystemExit('unit not in units.tsv: %s (word %s)' % (u, word))
                seen[u] += 1
            ok0 = all(U[u]['mark'] == 'S' for u in us)
            ok1u = [U[u]['mark'] == 'S' or U[u]['dbl'] or u in P2 for u in us]
            ok1 = all(ok1u)
            glossed = gloss != '-'
            if glossed:
                R0 = R1 = True; why = 'gloss'
            elif force == 'H':
                R0 = R1 = False; why = 'forced hole'
            else:
                R0, R1 = ok0, ok1; why = 'units'
            if R1 and not R0:
                rules = sorted({('R1' if (U[u]['mark'] != 'S' and U[u]['dbl']) else P2.get(u, '')) for u in us if U[u]['mark'] != 'S'})
                for r in rules:
                    gains[(doc, r)] += 1
                why += ' (second pass: %s)' % '+'.join(rules)
            r0 += R0; r1 += R1
            if not R0: holes0.append(word)
            if not R1: holes1.append(word)
            out.append('  %3s %-18s %-26s gloss=%-16s W0=%s W1=%s  %s' % (k, word, sp, gloss, 'R' if R0 else 'H', 'R' if R1 else 'H', why))
        def verdict(r, n):
            h = n - r
            if n < 40:
                return 'under 40 words: read if holes <= 2; holes %d -> %s' % (h, 'READ' if h <= 2 else 'not read')
            need = math.ceil(0.95 * n)
            return 'need ceil(0.95 x %d) = ceil(%.2f) = %d; %s' % (n, 0.95 * n, need, 'READ' if r >= need else 'not read (short by %d)' % (need - r))
        out.append('  words: %d' % n)
        out.append('  W0 (record, in words): read %d, holes %d; %d + %d = %d; %d/%d = %.2f%%; %s' % (r0, n - r0, r0, n - r0, n, r0, n, 100 * r0 / n, verdict(r0, n)))
        out.append('     holes: ' + ', '.join(holes0))
        out.append('  W1 (second pass, in words): read %d, holes %d; %d + %d = %d; %d/%d = %.2f%%; %s' % (r1, n - r1, r1, n - r1, n, r1, n, 100 * r1 / n, verdict(r1, n)))
        out.append('     holes: ' + ', '.join(holes1))
        out.append('     words gained W0 -> W1: %d - %d = %d; rules they needed (a word that needed two rules is listed under both): ' % (r1, r0, r1 - r0) + (', '.join('%s %d' % (r, c) for (d, r), c in sorted(gains.items()) if d == doc) or 'none'))
        out.append('')
        summary.append((doc, n, r0, r1))
    missing = [u for u in U if seen[u] == 0]
    dup = [u for u in seen if seen[u] > 1]
    out.append('Coverage: %d units in units.tsv; %d covered by words; uncovered %d; covered twice %d' % (len(U), sum(1 for u in U if seen[u]), len(missing), len(dup)))
    if missing or dup:
        out.append('  uncovered: %s; twice: %s' % (missing, dup))
    out.append('Totals (each letter is judged on its own): words %s = %d; W0 read %s = %d; W1 read %s = %d' % (
        ' + '.join(str(s[1]) for s in summary), sum(s[1] for s in summary),
        ' + '.join(str(s[2]) for s in summary), sum(s[2] for s in summary),
        ' + '.join(str(s[3]) for s in summary), sum(s[3] for s in summary)))
    open(out_p, 'w', encoding='utf-8').write('\n'.join(out) + '\n')
    print('\n'.join(out))


if __name__ == '__main__':
    main(*sys.argv[1:5])
