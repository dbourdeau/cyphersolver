"""Exhaustively place three ordered five-letter groups in the fixed Warsaw gap."""
from collections import defaultdict
from pathlib import Path
import csv
import itertools
import random
import re
import sys

HERE = Path(__file__).resolve().parent
OUT = Path(sys.argv[1]).resolve() if len(sys.argv) == 2 else None
SOURCE = HERE.parent / 'refit'
ANCHORS = HERE.parent / 'reading/grammar-anchors.tsv'
HEIGHT, WIDTH = 40, 21
LENGTH = HEIGHT * WIDTH
GROUP_SIZE = 5
NUMBERS = (74, 75, 76)


def load_fit():
    lines = (SOURCE / 'fit-0.log').read_text().splitlines()
    order = list(map(int, lines[2].split()))
    edits = [(int(a), int(b)) for a, b in re.findall(r'(\d+):(\d+)', lines[3])]
    flat = ''.join(lines[4:])
    to_plain = [(i % HEIGHT) * WIDTH + order.index(i // HEIGHT) for i in range(LENGTH)]
    groups = (SOURCE / 'corrected.txt').read_text().split()
    break_before = next(i for i, group in enumerate(groups) if group.startswith('/'))
    del groups[break_before]
    assert break_before + 1 == NUMBERS[0]
    edit_iter = iter(edits)
    for i, group in enumerate(groups):
        if len(group) != GROUP_SIZE:
            size, offset = next(edit_iter)
            assert len(group) == size
            groups[i] = group[:offset] + ('?' if size == 4 else '') + group[offset + (size == 6):]
    prefix = ''.join(groups[:break_before])
    suffix = ''.join(groups[break_before:])
    original = LENGTH - len(suffix)
    end = original + GROUP_SIZE * len(NUMBERS)
    body = prefix + '?' * (original - len(prefix)) + suffix
    assert ''.join(flat[i] for i in to_plain) == body
    baseline = list(flat)
    default = list(range(original, end, GROUP_SIZE))
    for i in range(original, end):
        baseline[to_plain[i]] = '?'
    return ''.join(baseline), to_plain, len(prefix), end, default, tuple(groups[n - 1] for n in NUMBERS)


def load_anchors(excluded):
    letters = defaultdict(set)
    phrases = defaultdict(set)
    with ANCHORS.open(encoding='utf-8', newline='') as source:
        for row in csv.DictReader(source, delimiter='\t'):
            start = (int(row['row']) - 1) * WIDTH + int(row['column']) - 1
            for i, expected in enumerate(row['expected'], start):
                i %= LENGTH
                if expected != '.' and i not in excluded:
                    letters[i].add(expected)
                    phrases[i].add(row['phrase'])
    return {i: next(iter(x)) for i, x in letters.items() if len(x) == 1}, phrases


def profile(group, to_plain, start, end, expected):
    vals = []
    for pos in range(start, end - GROUP_SIZE + 1):
        pairs = [(to_plain[pos + j], letter) for j, letter in enumerate(group)]
        yes = tuple(i for i, letter in pairs if expected.get(i) == letter)
        no = tuple(i for i, letter in pairs if i in expected and expected[i] != letter)
        vals.append((len(yes) - len(no), len(yes), yes, no))
    return vals


def instances(lo, hi):
    for a, b, c in itertools.combinations(range(lo, hi - 2 * (GROUP_SIZE - 1) - GROUP_SIZE + 1), 3):
        yield a, b + GROUP_SIZE - 1, c + 2 * (GROUP_SIZE - 1)


def best_ordered_score(profiles):
    paths = [p[0] for p in profiles[0]]
    for profile in profiles[1:]:
        best_prefix = -1000
        new = []
        for i, row in enumerate(profile):
            if i >= GROUP_SIZE:
                best_prefix = max(best_prefix, paths[i - GROUP_SIZE])
            new.append(best_prefix + row[0])
        paths = new
    return max(paths)


def main():
    if OUT is None or not OUT.is_dir():
        sys.exit('usage: placements.py EXISTING_SCRATCH_DIRECTORY')
    baseline, to_plain, start, end, default, groups = load_fit()
    print('groups:', groups, 'default starts:', tuple(i + 1 for i in default))
    print('candidate interval (1-based, inclusive):', start + 1, end)
    for mode, excluded in [('full', set()), ('masked', {to_plain[i] for i in range(default[0], end)})]:
        expected, phrases = load_anchors(excluded)
        profiles = [profile(group, to_plain, start, end, expected) for group in groups]
        grouped = defaultdict(list)
        rng = random.Random(6216278)
        actual = best_ordered_score(profiles)
        control = []
        for _ in range(499):
            shuffles = [''.join(rng.sample(list(g), len(g))) for g in groups]
            control.append(best_ordered_score([profile(g, to_plain, start, end, expected) for g in shuffles]))
        with (OUT / f'{mode}-null.tsv').open('w') as out:
            out.write('iteration\tmaximum_score\n')
            out.writelines(f'{i}\t{value}\n' for i, value in enumerate(control, 1))
        print(f'{mode}: {len(expected)} anchor cells; maximum {actual}, null maximum {max(control)}, null >= real {sum(x >= actual for x in control)}/499')
        with (OUT / f'{mode}-all.tsv').open('w') as out:
            print('g74\tg75\tg76\tnet\tmatches\tmismatches\tphrase_count', file=out)
            for starts in instances(start, end):
                parts = [rows[pos - start] for pos, rows in zip(starts, profiles)]
                scores, _, matches, misses = zip(*parts)
                yes = tuple(itertools.chain.from_iterable(matches))
                no = tuple(itertools.chain.from_iterable(misses))
                seen = {text for i in yes for text in phrases[i]}
                item = (sum(scores), len(yes), len(no), len(seen), starts)
                print(*(i + 1 for i in starts), *item[:4], sep='\t', file=out)
                t = ['all']
                if starts[1] == starts[0] + GROUP_SIZE:
                    t.append('74+75')
                if starts[2] == starts[1] + GROUP_SIZE:
                    t.append('75+76')
                if len(t) == 3:
                    t.append('contiguous')
                if all((a - b) % GROUP_SIZE == 0 for a, b in zip(starts, default)):
                    t.append('on-five')
                for category in t:
                    best = grouped[category]
                    if not best or item[0] > best[0][0]:
                        grouped[category] = [item]
                    elif item[0] == best[0][0]:
                        best.append(item)
        print(f'{mode}: default score {sum(rows[p - start][0] for p, rows in zip(default, profiles))}')
        for category, results in sorted(grouped.items()):
            print(f'  {category}: net {results[0][0]}, tied {len(results)}, starts (one-based) {[tuple(i + 1 for i in row[4]) for row in results[:12]]}')
        with (OUT / f'{mode}-best.tsv').open('w') as out:
            print('category\tstarts_received\tshifts\tnet\tmatches\tmismatches\tphrases\tareas', file=out)
            for category, results in sorted(grouped.items()):
                for score, yes, no, nphrases, starts in results:
                    shapes = []
                    for group, pos in zip(groups, starts):
                        if not 0 <= pos <= end - GROUP_SIZE:
                            raise ValueError(starts)
                        shapes.append(','.join(f'{to_plain[pos + j]//WIDTH+1}:{to_plain[pos + j]%WIDTH+1}={letter}{"+" if expected.get(to_plain[pos + j]) == letter else "!" if to_plain[pos + j] in expected else ""}' for j, letter in enumerate(group)))
                    print(category, ','.join(str(p + 1) for p in starts), ','.join(str(p - a) for p, a in zip(starts, default)), score, yes, no, nphrases, '|'.join(shapes), sep='\t', file=out)
    return baseline, to_plain, default, groups


if __name__ == '__main__':
    main()
