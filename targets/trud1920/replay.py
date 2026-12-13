"""Replay the TRUD pair table (Red Army field cipher, June–July 1920) and the two telegrams read with it, 6957 and 6965.

Run from the repository root:  python3 targets/trud1920/replay.py   (add --write to rewrite the decryption files)

Pairs of digits stand for Russian letters. The table is read off the Polish pencil glosses on another TRUD telegram,
catalogue 6986 (CAW I.301.8.671/1, p. 45; relay 324 of 12 July 1920), and tested on the separate gloss of p. 47. The
telegrams of 30 June and 3 July write every number one higher than 6986 does: the letter of a written pair p is the
table letter at p + 99 (mod 100), "shift 99". The script
  1. checks the frozen files against frozen/SHA256SUMS (carriage returns removed before hashing);
  2. rebuilds the gloss table from frozen/gloss_p45.tsv and tests it on frozen/gloss_p47.tsv;
  3. applies the one corrected and nine added values of frozen/key.json (each listed with its contexts in
     evidence/table_values.txt) to obtain the reading table;
  4. checks that each telegram's segments hold exactly the digits of its transcription, decodes every cipher segment at
     the telegram's shift (the pairs restart at each segment) and compares decryption.tsv; for 6957 it does the same
     for the catalogue's primary copy (telegrams/6957/primary_copy);
  5. checks the exact words (strict_words.tsv; a letter counts when it stands in either copy) and measures cipher
     words and holes, which must equal profile.json;
  6. scores the decoded text with a Russian letter-trigram model: with the gloss table alone (no value added from these
     telegrams), shift 99 must beat the other 99 shifts; with the reading table, the text must beat 1,000 shuffles
     of its own pairs.
The language model is the Russian Wikipedia corpus of targets/stomoniakov1921, reduced to 30 letters as in
targets/natisk1920/check_blind.py."""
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
DOCS = (6957, 6965)
ALPHABET = 'абвгдежзиклмнопрстуфхцчшщьыюяэ'
CORPUS = TARGET.parent / 'stomoniakov1921/ru_wiki_corpus.txt.gz'


def check_hashes():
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
    return table, final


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
SOURCES = {"key": "frozen/key.json",
           "transcription": "telegrams/{6957,6957/primary_copy,6965}/{transcription,segments}.txt",
           "reading": "telegrams/{6957,6965}/reading.md"}


def lat(text):
    return ''.join(LATIN.get(c, c) for c in text.lower())


def reading():
    out = {}
    for doc in DOCS:
        path = TARGET / "telegrams" / str(doc) / "reading.md"
        body = path.read_text(encoding="utf-8").splitlines()[2]
        spans = [s.strip() for s in body.split("*")[::2] if s.strip()]
        if doc == 6957:
            spans = [" ".join(spans)]
        else:
            assert len(spans) == 4 and spans[2].startswith("[…]оща")
            # Expand each gap over the received but unread pairs (strict_words.tsv).
            pairs = runs(path.parent)
            assert spans[1].endswith("[…]") and spans[3].startswith("[…]")
            spans[1] = spans[1][:-3] + "#" * (len(split_pairs(pairs["2"])) - 39)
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
        blocks = []
        for digits in data.values():
            block = []
            for p in split_pairs(digits):
                c = value(p, KEYS["shift"][str(doc)], KEYS["final"])
                block.append((p, None if c == "#" else lat(c)))
            blocks.append(block)
        if doc == 6957:
            yield "6957.1", blocks
        else:
            for i, block in enumerate(blocks, 1):
                yield f"6965.{i}", [block]


def main():
    check_hashes()
    gloss, final = gloss_table()
    score = language_score()
    profile = json.loads((TARGET / 'profile.json').read_text(encoding='utf-8'))
    texts = {t['doc']: t for t in profile['outcome']['texts']}
    total = read = 0
    for doc in DOCS:
        shift = KEYS['shift'][str(doc)]
        folder = TARGET / 'telegrams' / str(doc)
        copies = [folder] + ([folder / 'primary_copy'] if (folder / 'primary_copy').is_dir() else [])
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
        total += n
        read += n - h
        # controls
        by_shift = [sum(score(''.join(value(p, s, gloss) for p in split_pairs(d))) for d in sources.values())
                    for s in range(100)]
        best_other = max(g for s, g in enumerate(by_shift) if s != shift)
        assert by_shift[shift] > best_other, (doc, by_shift[shift], best_other)
        rng = random.Random(doc)
        real = sum(score(t) for t in streams.values())
        shuffled = []
        for _ in range(1000):
            g = 0.
            for d in sources.values():
                pairs = split_pairs(d)
                rng.shuffle(pairs)
                g += score(''.join(value(p, shift, final) for p in pairs))
            shuffled.append(g)
        assert real > max(shuffled), doc
        saved = KEYS['controls'][str(doc)]
        got = [round(by_shift[shift], 1), round(best_other, 1), round(real, 1), round(max(shuffled), 1)]
        assert got == saved, (doc, got)
        print(f'{doc}: shift {shift}; gloss table alone, trigram gain {got[0]} bits against {got[1]} at the best other '
              f'shift; reading table {got[2]} bits against {got[3]} for the best of 1,000 pair shuffles; '
              f'{len(words)} exact words, {n - h}/{n} cipher words read')
    out = profile['outcome']
    assert out['fraction_read_unit'] == 'words' and out['fraction_read'] == round(read / total, 6)
    print(f'{read} of {total} cipher words read ({read / total:.1%}).')


if __name__ == '__main__':
    main()
