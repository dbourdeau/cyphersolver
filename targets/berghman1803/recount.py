"""Recount berghman1803 beside the receiving clerk's interlinear glosses (inv. 98A) and Berghman's underlined clear copybook (inv. 98B), following PR #4889.

    python3 recount.py           prints strict key-alone, gloss-only, and gloss + 98B copybook counts
    python3 recount.py --check   verifies every row of clear_words_2026-12-30.tsv against words/*.tsv
"""
import csv, glob, os, pathlib, sys

HERE = pathlib.Path(__file__).resolve().parent


def main():
    check = '--check' in sys.argv
    words_by_doc = {}
    tot = strict_read = 0
    for f in sorted(glob.glob(str(HERE / 'words' / '*.tsv'))):
        bn = os.path.basename(f)[:-4]
        if bn == 'JUDGEMENTS':
            continue
        d = {}
        with open(f, encoding='utf-8') as fh:
            for r in csv.DictReader(fh, delimiter='	'):
                if r['tier'] == 'X':
                    continue
                tot += 1
                if r['tier'] in ('R', 'B'):
                    strict_read += 1
                d[r['n']] = r
        words_by_doc[bn] = d

    assert tot == 1533 and strict_read == 1350, (tot, strict_read)

    with open(HERE / 'clear_words_2026-12-30.tsv', encoding='utf-8') as f:
        rows = list(csv.DictReader(f, delimiter='	'))

    seen = set()
    n_gloss = n_copy = 0
    by_doc = {}
    for r in rows:
        key = (r['doc'], r['word_n'])
        assert key not in seen, key
        seen.add(key)
        w = words_by_doc[r['doc']][r['word_n']]
        assert w['tier'] not in ('R', 'B', 'X'), (key, w)
        assert w['tier'] == r['strict_tier'] and w['cipher'] == r['cipher'] and w['reading'] == r['strict_reading'], (key, w, r)
        if 'interlinear' in r['witness_type']:
            n_gloss += 1
        elif '98B' in r['witness_type']:
            n_copy += 1
        else:
            raise AssertionError(r['witness_type'])
        by_doc[r['doc']] = by_doc.get(r['doc'], 0) + 1

    assert n_gloss == 84 and n_copy == 28, (n_gloss, n_copy)
    gloss_tot = strict_read + n_gloss
    full_tot = strict_read + n_gloss + n_copy
    print(f'berghman1803 strict key-alone: {strict_read}/{tot} ({strict_read/tot:.4f})')
    print(f'berghman1803 + receiving clerk interlinear glosses (98A, +{n_gloss}): {gloss_tot}/{tot} ({gloss_tot/tot:.4f})')
    print(f'berghman1803 + glosses (+{n_gloss}) + Berghman copybook inv. 98B (+{n_copy}): {full_tot}/{tot} ({full_tot/tot:.4f})')
    if check:
        print('recount --check: ok')


if __name__ == '__main__':
    main()
