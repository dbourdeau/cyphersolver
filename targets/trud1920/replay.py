"""Replay the TRUD pair table and the Russian readings of the Polish intercepts.

Run python3 targets/trud1920/replay.py from the repository root. Add --write to refresh the literal decryptions.
The original gloss and reconstructed key remain frozen. key_667.json adds the two attested values, the shifts
of the additional documents and the revised controls. For each document separately, the gloss alone must
select its shift over 99 alternatives. The extended key must beat 1,000 within-run pair shuffles. Use the
Russian Wikipedia corpus of stomoniakov1921, reduced to 30 letters as in natisk1920/check_blind.py.
The shared adapter compares the readings with the received pairs. Standalone counts use the mean word
length to estimate the size of gaps. No word supplied or corrected from context counts as exact."""
import collections
import csv
import gzip
import hashlib
import json
import math
import random
import re
import sys
from pathlib import Path

TARGET = Path(__file__).resolve().parent
FROZEN = TARGET / 'frozen'
KEYS = json.loads((FROZEN / 'key.json').read_text(encoding='utf-8'))
SUPPLEMENT = json.loads((FROZEN / 'key_667.json').read_text(encoding='utf-8'))
DOCS = (6957, 6965, *SUPPLEMENT['shift'])
SHIFTS = KEYS['shift'] | SUPPLEMENT['shift']
TABLE = SUPPLEMENT['chart_631']
ALPHABET = 'абвгдежзиклмнопрстуфхцчшщьыюяэ'
CORPUS = TARGET.parent / 'stomoniakov1921/ru_wiki_corpus.txt.gz'


def check_hashes():
    for line in (TARGET / 'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines():
        digest, name = line.split(None, 1)
        data = (TARGET / name.strip()).read_bytes().replace(b'\r', b'')
        assert hashlib.sha256(data).hexdigest() == digest, name
    for line in (FROZEN / 'SHA256SUMS').read_text(encoding='utf-8').splitlines():
        digest, name = line.split(None, 1)
        data = (FROZEN / name.strip()).read_bytes().replace(b'\r', b'')
        assert hashlib.sha256(data).hexdigest() == digest, name


def gloss_rows(name):
    for line in (FROZEN / name).read_text(encoding='utf-8').splitlines():
        if line.strip() and not line.startswith('#'):
            digits, letters = line.split('\t')
            digits = ''.join(digits.split())
            yield [digits[i:i + 2] for i in range(0, len(digits), 2)], letters.strip()


def gloss_table():
    votes = collections.defaultdict(set)
    for pairs, letters in gloss_rows('gloss_p45.tsv'):
        assert len(pairs) == len(letters), letters
        for p, c in zip(pairs, letters):
            if p.isdigit() and c != '?':
                votes[p].add(c)
    table = {p: next(iter(v)) for p, v in votes.items() if len(v) == 1}
    assert table == KEYS['gloss']
    predicted = correct = 0
    for pairs, letters in gloss_rows('gloss_p47.tsv'):
        for p, c in zip(pairs, letters):
            if p in table and c != '?':
                predicted += 1
                correct += table[p] == c
    assert (correct, predicted) == tuple(KEYS['p47_test']), (correct, predicted)
    print(f'gloss table: {len(table)} values from p. 45; on the p. 47 gloss it gives {correct} of the {predicted} '
          f'letters whose pair it has')
    final = dict(table)
    final.update(KEYS['corrected'])
    final.update(KEYS['added'])
    assert final == KEYS['final']
    assert not final.keys() & SUPPLEMENT['added'].keys()
    assert len(TABLE) == 29 and TABLE['83'] == 'ц' and TABLE['87'] == 'ф' and TABLE['53'] == 'х' and TABLE['77'] == 'ж' and '23' not in TABLE and '27' not in TABLE and '89' not in TABLE
    return table, TABLE


def value(pair, shift, table):
    if len(pair) != 2 or not pair.isdigit():
        return '#'
    return table.get(f'{(int(pair) + shift) % 100:02d}', '#')


def runs(folder):
    """Cipher segments of <folder>/segments.txt: C cipher pairs (one run each; the pairs restart), Z zero pad,
    N figures in clear, H heading groups, D groups sent or written twice and left out (the pairs run on across them),
    U digits not received, W words in clear (no digits). The segments must hold the digits of transcription.txt."""
    segs = []
    for line in (folder / 'segments.txt').read_text(encoding='utf-8').splitlines():
        if line.strip() and not line.startswith('#'):
            body = line.split('#')[0].split()
            assert body[0] in ('C', 'Z', 'N', 'H', 'D', 'U', 'W'), line
            if body[0] == 'Z':
                assert set(''.join(body[1:])) == {'0'}, line
            if body[0] != 'W':
                segs.append((body[0], ''.join(body[1:])))
    trans = ''.join(g for line in (folder / 'transcription.txt').read_text(encoding='utf-8').splitlines()
                    if line.strip() and not line.startswith('#') for g in line.split() if re.fullmatch(r'[\d?]+', g))
    assert ''.join(d for _, d in segs) == trans, folder
    out, joined = [], False
    for code, d in segs:
        if code == 'C':
            if joined:
                out[-1] += d
            else:
                out.append(d)
            joined = False
        else:
            joined = code == 'D'
    return {str(i + 1): d for i, d in enumerate(out)}


def split_pairs(text):
    return [text[i:i + 2] for i in range(0, len(text), 2)]


def measure(streams, words):
    """As in natisk1920: each exact word is one read word; letters outside the exact words count as one hole per L
    letters in each run of them, rounded (at least one), where L is the mean length of the telegram's exact words."""
    covered = {}
    for w in words:
        covered.setdefault(w['run'], set()).update(range(int(w['start']), int(w['end'])))
    mean = sum(int(w['end']) - int(w['start']) for w in words) / len(words)
    holes = 0
    for name, text in streams.items():
        run = 0
        for i in range(len(text) + 1):
            if i < len(text) and i not in covered.get(name, set()):
                run += 1
            elif run:
                holes += max(1, round(run / mean))
                run = 0
    return len(words) + holes, holes


def language_score():
    with gzip.open(CORPUS, 'rt', encoding='utf-8') as handle:
        text = handle.read().lower().replace('ё', 'е').replace('й', 'и').replace('ъ', 'ь')
    text = re.sub('[^' + ALPHABET + ']', '', text)
    singles = collections.Counter(text)
    pairs = collections.Counter(zip(text, text[1:]))
    triples = collections.Counter(zip(text, text[1:], text[2:]))
    n = len(text)

    def score(s):
        gain = 0.
        for seq in re.split('[#]+', s):
            for a, b, c in zip(seq, seq[1:], seq[2:]):
                p1 = (singles[c] + 0.5) / (n + 0.5 * len(ALPHABET))
                p2 = pairs[b, c] / max(singles[b], 1)
                p3 = triples[a, b, c] / max(pairs[a, b], 1)
                gain += math.log2((0.6 * p3 + 0.3 * p2 + 0.1 * p1) / p1)
        return gain
    return score


RUSSIAN = 'абвгдежзийклмнопрстуфхцчшщъыьэюя'
LATIN = dict(zip(RUSSIAN, ['a', 'b', 'w', 'g', 'd', 'e', 'qa', 'z', 'i', 'qi', 'k', 'l', 'm', 'n', 'o', 'p', 'r', 's',
                            't', 'u', 'f', 'h', 'c', 'qc', 'qs', 'qt', 'qb', 'qe', 'qr', 'qd', 'qu', 'qk']))
LATIN['ё'] = 'e'
DIVIDED = False
POLYPHONY = {}
SOURCES = {"key": "frozen/key.json + frozen/key_667.json",
           "transcription": "telegrams/**/{transcription,segments}.txt",
           "reading": "telegrams/*/reading.md"}


def lat(text):
    return ''.join(LATIN.get(c, c) for c in text.lower())


def reading():
    out = {}
    for doc in DOCS:
        path = TARGET / "telegrams" / str(doc) / "reading.md"
        body = path.read_text(encoding="utf-8").splitlines()[2]
        spans = [s.strip() for s in body.split("*")[::2] if s.strip()]
        if doc != 6965:
            if doc in SUPPLEMENT['shift']:
                # A gap in the reading spans the indicated count of received pair positions.
                widths = iter(SUPPLEMENT['gaps'][doc])
                spans = [re.sub(r'\[…\]', lambda _: '#' * next(widths), s) for s in spans]
                assert next(widths, None) is None
            spans = [" ".join(spans)]
        else:
            assert len(spans) == 4 and spans[2].startswith("[…]оща")
            # Expand each gap over the received but unread pairs (strict_words.tsv).
            pairs = runs(path.parent)
            assert spans[1].endswith("[…] и […]") and spans[3].startswith("[…]")
            spans[1] = spans[1][:-9] + "#" * 7 + " и " + "#" * (len(split_pairs(pairs["2"])) - 47)
            spans[3] = "#" * 12 + spans[3][3:]
            # Keep the lost prefix attached to the surviving fragment.
            spans[2] = "[#]" + spans[2][3:]
        for i, span in enumerate(spans, 1):
            out[f"{doc}.{i}"] = lat(span)
    return out


def mechanical():
    for doc in DOCS:
        folder = TARGET / "telegrams" / str(doc)
        data = runs(folder)
        if doc == 6957:
            primary = runs(folder / "primary_copy")
            assert {k: len(s) for k, s in primary.items()} == {k: len(s) for k, s in data.items()}
            # Use the primary reception except for run 2 (командарма).
            primary["2"] = data["2"]
            data = primary
        if doc == 'p045':
            # The second reception preserves р of радио and е of бездеиствует.
            second = runs(folder / 'second_copy')
            for run, positions in SUPPLEMENT['second_copy_pairs'].items():
                pairs = split_pairs(data[run])
                for pos in positions:
                    pairs[pos - 1] = split_pairs(second[run])[pos - 1]
                data[run] = ''.join(pairs)
        blocks = []
        for digits in data.values():
            block = []
            for p in split_pairs(digits):
                c = value(p, SHIFTS[str(doc)], TABLE)
                block.append((p, None if c == "#" else lat(c)))
            blocks.append(block)
        if doc != 6965:
            yield f"{doc}.1", blocks
        else:
            for i, block in enumerate(blocks, 1):
                yield f"6965.{i}", [block]


def controls(doc, sources, shift, gloss, final, score):
    streams = [''.join(value(p, shift, final) for p in split_pairs(d)) for d in sources.values()]
    # controls
    by_shift = [sum(score(''.join(value(p, s, gloss) for p in split_pairs(d))) for d in sources.values())
                for s in range(100)]
    best_other = max(g for s, g in enumerate(by_shift) if s != shift)
    assert by_shift[shift] > best_other, (doc, by_shift[shift], best_other)
    rng = random.Random(doc)
    real = sum(score(t) for t in streams)
    shuffled = []
    for _ in range(1000):
        g = 0.
        for d in sources.values():
            pairs = split_pairs(d)
            rng.shuffle(pairs)
            g += score(''.join(value(p, shift, final) for p in pairs))
        shuffled.append(g)
    assert real > max(shuffled), doc
    got = [round(by_shift[shift], 1), round(best_other, 1), round(real, 1), round(max(shuffled), 1)]
    return got


def main():
    check_hashes()
    gloss, final = gloss_table()
    score = language_score()
    profile = json.loads((TARGET / 'profile.json').read_text(encoding='utf-8'))
    texts = {t['doc']: t for t in profile['outcome']['texts']}
    total = read = 0
    assert set(texts) == set(map(str, DOCS))
    for doc in DOCS:
        shift = SHIFTS[str(doc)]
        folder = TARGET / 'telegrams' / str(doc)
        copies = [folder] + [f for f in (folder / 'primary_copy', folder / 'second_copy') if f.is_dir()]
        decoded = []
        for copy in copies:
            streams, rows = {}, ['run\tpaired_source\tliteral']
            for name, digits in runs(copy).items():
                pairs = split_pairs(digits)
                streams[name] = ''.join(value(p, shift, final) for p in pairs)
                rows.append(f'{name}\t{" ".join(pairs)}\t{streams[name]}')
            text = '\n'.join(rows) + '\n'
            if '--write' in sys.argv:
                (copy / 'decryption.tsv').write_text(text, encoding='utf-8')
            assert (copy / 'decryption.tsv').read_text(encoding='utf-8').replace('\r', '') == text, copy
            decoded.append(streams)
        streams, sources = decoded[0], runs(folder)
        other = decoded[1] if len(decoded) > 1 else streams
        assert all(len(other[k]) == len(v) for k, v in streams.items()), doc
        with (folder / 'strict_words.tsv').open(encoding='utf-8') as handle:
            words = list(csv.DictReader(handle, delimiter='\t'))
        seen = set()
        for w in words:
            a, b = int(w['start']), int(w['end'])
            span = {(w['run'], i) for i in range(a, b)}
            # a letter is received when it stands in either copy at that pair
            assert all(c in (x, y) for c, x, y in zip(w['word'], streams[w['run']][a:b], other[w['run']][a:b], strict=True)), w
            assert span and seen.isdisjoint(span), w
            seen |= span
        n, h = measure(streams, words)
        entry = texts[str(doc)]
        assert (entry['cipher_words'], entry['holes']) == (n, h), (doc, n, h)
        assert entry['read_share'] == round((n - h) / n, 3), doc
        if entry['state'] in ('read', 'read in part'):
            total += n
            read += n - h
        got = controls(doc, sources, shift, gloss, final, score)
        assert got == SUPPLEMENT['controls'][str(doc)], (doc, got)
        if doc == 'p045':
            check = controls('p074', runs(folder / 'second_copy'), shift, gloss, final, score)
            assert check == SUPPLEMENT['controls']['p074'], check
            print('p074: second reception of p045, same shift. Controls:', check)
        print(f'{doc}: shift {shift}; gloss table alone, trigram gain {got[0]} bits against {got[1]} at the best other '
              f'shift; reading table {got[2]} bits against {got[3]} for the best of 1,000 pair shuffles; '
              f"{n - h}/{n} exact words ({entry['state']})")
    out = profile['outcome']
    assert out['fraction_read_unit'] == 'words' and out['fraction_read'] == round(read / total, 6)
    print(f'{read} of {total} cipher words read ({read / total:.1%}).')


if __name__ == '__main__':
    main()
