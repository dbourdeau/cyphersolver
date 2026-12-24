from pathlib import Path
from collections import defaultdict
import re
import sys
import unicodedata

root = Path(sys.argv[1]) if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else Path(__file__).resolve().parent.parent
allow_alternates = "--allow-alternates" in sys.argv
key = {}
weak = set()
for filename in ('key_chart.tsv', 'key_added.tsv'):
    for line in (root / filename).read_text().splitlines():
        if line.startswith('#') or line.startswith('label\t') or not line.strip():
            continue
        sign, val, kind, status, *_ = line.split('\t')
        sign = sign.rstrip('*')
        key[sign] = val.split('|')
        if status == 'single' or '?>' in val:
            weak.add(sign)
        else:
            weak.discard(sign)


def normalize(word):
    return ''.join(c for c in unicodedata.normalize('NFD', word.lower().replace('&', 'et')).translate(str.maketrans('vjy','uii')) if c in 'abcdefghijklmnopqrstuvwxyz')


signs = {}
for line in (root / 'signs.txt').read_text().splitlines():
    if not line.startswith('#') and ' | ' in line:
        place, body = line.split(' | ', 1)
        signs[place] = re.findall(r'\{[^}]*\}|\[[^\]]*\]\??|\S+', body)


def decipher(items):
    results = []
    previous = ('?', False)
    cancellation_start = None
    for token in items:
        label = token.rstrip('?') if not token.startswith('[') else token
        if token.startswith('{'):
            results.append(([''], True, 'clear'))
            continue
        if label == 'venus':
            index = len(results) - 1
            while index >= 0 and results[index][2] == 'null':
                index -= 1
            if index >= 0 and results[index][2] != 'clear':
                results[index] = ([''], True, 'null')
            results.append(([''], True, 'null'))
        elif label == 'circleBar':
            cancellation_start = len(results)
            results.append((['?'], False, 'cipher'))
        elif label == 'fourR' and cancellation_start is not None:
            results[cancellation_start:] = [([''], True, 'null')] * (len(results) - cancellation_start)
            results.append(([''], True, 'null'))
            cancellation_start = None
        else:
            values = key.get(label, ['?'])
            if not allow_alternates:
                values = values[:1]
            reliable = label not in weak and not token.endswith('?') and label in key and all('?' not in v and '<' not in v for v in values)
            if label in ('loopCross', 'mR'):
                values, reliable = [previous[0]], previous[1] and not token.endswith('?')
            results.append((values, reliable, 'cipher' if any(values) else 'null'))
            if values[0]:
                previous = (values[0], reliable)
    return results


def check_letter(views):
    references = [place for place in signs if int(place[:3]) in views]
    decoded = decipher([token for place in references for token in signs[place]])
    offset = 0
    totals = defaultdict(lambda: [0,0])
    pending = None
    for row in references:
        view = int(row[:3]); tokens = signs[row]
        values = decoded[offset:offset+len(tokens)]; offset += len(tokens)
        assignments = {line.split(' | ')[0][1:]: line.split(' | ')[1].split() for line in (root/'words'/f'v{view}.txt').read_text().splitlines() if re.match(r'v\d+\.\d+ \| ', line)}
        for item in assignments.get(row, []):
            if item.startswith('+='):
                totals[view][0] += 1
                continue
            match = re.fullmatch(r'(\d+)(?:-(\d+))?=(.+)', item)
            if not match:
                raise ValueError(item)
            first, last, word = int(match[1]), int(match[2] or match[1]), match[3]
            if word in ('0','0?','clear'):
                continue
            segment = values[first - 1:last]
            if pending:
                start_view, part, prior = pending
                assert word.startswith('~'), (row, word, part)
                word = part + word[1:]
                segment = prior + segment
            else:
                start_view = view
            pending = None
            if word.endswith('~'):
                pending = (start_view, word[:-1], segment)
                continue
            count = 1 + word.count('_')
            totals[start_view][0] += count
            possibilities = ['']
            for options, reliable, kind in segment:
                possibilities = [prefix + normalize(option) for prefix in possibilities for option in options]
            if '?' not in word and all(reliable and kind != 'clear' for _, reliable, kind in segment) and normalize(word) in possibilities:
                totals[start_view][1] += count
    assert pending is None
    return totals


all_counts = {}
for name, views in [('Villeroy', range(148,153)), ('Henri IV', range(192,202))]:
    counts = check_letter(views)
    all_counts.update(counts)
    total, sure = (sum(v[i] for v in counts.values()) for i in (0,1))
    print(f'{name}: {sure}/{total} ({100*sure/total:.3f}%)')
    print(dict(counts))
covered = (151, 152, *range(193,202))
total, sure = (sum(all_counts[v][i] for v in covered) for i in (0,1))
print(f'Brice covered folios: {sure}/{total} ({100*sure/total:.3f}%)')
