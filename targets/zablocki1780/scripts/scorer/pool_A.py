"""pool_A.py: A5 pooled figures across despatches ("Reported for each despatch and pooled").

Written 3 Dec 2026 by an AI agent. Not checked by a person. R and K are per despatch and are NEVER pooled (A14b);
this script prints only the A5 (a)-(d) counts summed over the given <name>_figures.json files, line by line.
Usage: python3 -I pool_A.py OUT/No119_figures.json OUT/No176_figures.json OUT/No205_figures.json
"""
import json
import sys

KEYS = ('stream', 'cls', 'trim', 'fallback', 'wavy', 'short')


def main(paths):
    tot = {}
    for p in paths:
        for f in json.load(open(p, encoding='utf-8'))['figures']:
            k = tuple(f[x] for x in KEYS)
            t = tot.setdefault(k, [0, 0, 0, 0, 0, 0])
            for i, x in enumerate(('groups_scored', 'groups_valued', 'hits', 'matched_chars', 'stream_chars')):
                t[i] += f[x]
            t[5] += 1
    print('POOLED A5 figures over %d files (R and K are per despatch, never pooled)' % len(paths))
    for k, t in tot.items():
        if t[5] != len(paths):
            continue  # a line present in only some despatches (e.g. A12, A10) is not pooled
        a, v, h, m, c = t[:5]
        print('%-11s %-4s %-19s fb=%-5s wavy=%-3s short=%-7s | all %5d val %5d hits %5d | prec %5.1f%% gcov %5.1f%% '
              'hitrate %5.1f%% ccov %5.1f%%' % (k[0], k[1], k[2][:19], k[3], k[4], k[5], a, v, h,
                                                 100 * h / v if v else 0, 100 * v / a if a else 0, 100 * h / a if a else 0,
                                                 100 * m / c if c else 0))


if __name__ == '__main__':
    main(sys.argv[1:])
