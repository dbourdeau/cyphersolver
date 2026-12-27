"""Find the setting from the telegram alone: try all 25,000 and score the decoded words as English.

    python3 targets/hill1894/setting_scan.py hill1894 hill1893b

No published setting is used. The braces of the transcription are ignored: a word is taken as code when it is in
the book and rare (25 times or fewer) in the word count. The count comes from the English readings of the other
target folders (Hill and Macdonald folders left out), so scores move a little as the repository grows.
Score: mean log frequency of the decoded words. Control: the best score over all settings for as many random book
words, best of 20 draws. The draws are fixed by the item number.
"""
import collections
import json
import math
from pathlib import Path
import random
import re
import sys

TARGETS = Path(__file__).resolve().parent.parent
RARE = 25


def book():
    vocab = {}
    for name in ('hill1893/slater1890_index.json', 'hill1893/slater1890_patch.json', 'hill1895/slater_additions.json',
                 'hill1894/slater_additions.json', 'hill1893b/slater_additions.json'):
        vocab.update({int(i): w.lower() for i, w in json.loads((TARGETS / name).read_text(encoding='utf-8')).items()})
    return vocab


def word_count():
    count = collections.Counter()
    for f in sorted(TARGETS.glob('*/reading*.md')):
        if f.parent.name.startswith(('hill', 'macdonald')):
            continue
        words = re.findall('[a-z]+', f.read_text(encoding='utf-8', errors='ignore').lower())
        if len(words) >= 40 and sum(words.count(x) for x in ('the', 'of', 'to')) / len(words) >= .07:
            count.update(words)
    return count


def main(slugs):
    vocab, count = book(), word_count()
    total = sum(count.values())
    score = [math.log(.1 / (total + 1000))] * 25001
    for i, w in vocab.items():
        score[i] = math.log((count[w] + .1) / (total + 1000))
    ranks = collections.defaultdict(list)
    for i, w in vocab.items():
        ranks[w].append(i)

    def find(w):
        for form in (w, w[:-1] if w.endswith('s') else '', w[:-2] if w.endswith('es') else ''):
            if form in ranks:
                return ranks[form]
        return []

    def best(code):
        found = []
        for k in range(25000):
            found.append((sum(max(score[(n - k - 1) % 25000 + 1] for n in r) for r in code) / len(code), k))
        return sorted(found, reverse=True)

    pool = sorted(ranks)
    print(f'word count: {total} words')
    print('item\tcode words tried\tbest setting\tscore\tnext setting\tscore\tbest of 20 controls')
    for slug in slugs:
        for f in sorted((TARGETS / slug).glob('transcription_*.txt')):
            text = ' '.join(s for s in f.read_text(encoding='utf-8').splitlines() if not s.startswith('#'))
            code = [r for r in (find(w) for w in re.findall('[a-z]+', text.lower()) if count[w] <= RARE) if r]
            top = best(code)
            rng = random.Random(f.stem)
            control = max(best([ranks[rng.choice(pool)] for _ in code])[0][0] for _ in range(20))
            print(f'{f.stem[14:]}\t{len(code)}\t{top[0][1]}\t{top[0][0]:.2f}\t{top[1][1]}\t{top[1][0]:.2f}\t{control:.2f}', flush=True)


if __name__ == '__main__':
    main(sys.argv[1:] or ['hill1894', 'hill1893b'])
