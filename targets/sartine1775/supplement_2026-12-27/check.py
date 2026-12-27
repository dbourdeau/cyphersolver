"""Rebuild the 27 December supplement from the 24 December supplement, which is not changed, and count it.

python3 -IB check.py             verify every generated file and print the counts
python3 -IB check.py --write     write them again
python3 -IB check.py --control   decode the 1765 passages with the 24 December key and with 200 shuffled keys
"""
from pathlib import Path
import difflib
import random
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
D = HERE.parent
BASE = D / 'supplement_2026-12-24'
sys.path[:0] = [str(D)]
import replay

SOURCE = 'period decipherment of 1765, AN AE/B/I/132 '
NEW = {
    '8': ('vant', SOURCE + 'f. 46r "passavant" (404 510 8) and "passavants" (404 510 8 341); June f. 144v.16 "reservant"'),
    '355': ('vaisseaux', SOURCE + 'f. 46r "leur vaisseau" (539, 355, with the comma that takes one letter off); June f. 142r.13, f. 142v.6, f. 143r.8, uncut'),
    '626': ('faut', SOURCE + 'f. 45v "qu\'il s\'en faut de beaucoup" (66, 413 626 222 445)'),
    '626_/': ('fau', '1-letter cut of 626 = faut; June f. 138v.15 626_/ 341 503 = "fausse"'),
}


def read(path):
    return Path(path).read_text(encoding='utf-8')


def emit(name, text):
    f = HERE / name
    if '--write' in sys.argv:
        f.write_text(text, encoding='utf-8', newline='\n')
    if read(f) != text:
        raise SystemExit(f'{name} differs from its inputs')


def alter(text, changes):
    for old, new in changes:
        if text.count(old) != 1:
            raise SystemExit(f'not found exactly once: {old}')
        text = text.replace(old, new)
    return text


def base(t):
    return re.split(r'[_{]', t, maxsplit=1)[0]


def load(path):
    return {r.split('\t')[0]: r.split('\t')[1:] for r in read(path).splitlines() if r[:1].isdigit()}


old = load(BASE / 'key.tsv')
if set(NEW) & set(old):
    raise SystemExit('a new value replaces an old one')


def control():
    """Share of letters in common between the decode of 1765 and the period words, real key against shuffled keys."""
    plain, groups = [], []
    for line in read(HERE / 'witness_1765.txt').splitlines():
        body = re.sub(r'\[.*?\]', ' ', line[2:])
        if line.startswith('P '):
            plain.append(body)
        elif line.startswith('C '):
            groups += re.findall(r"(\d+)(,|''|/\d)?", body)

    def letters(s):
        import unicodedata
        s = unicodedata.normalize('NFKD', s.lower()).replace('j', 'i').replace('v', 'u')
        return ''.join(c for c in s if 'a' <= c <= 'z')

    def score(key):
        out = []
        for g, mark in groups:
            v = letters(key.get(g, ''))
            cut = {'': 0, ',': 1, "''": 2}.get(mark, int(mark[1:]) if mark[:1] == '/' else 0)
            out.append(v[:-cut] if cut and len(v) > cut else v)
        return difflib.SequenceMatcher(None, ''.join(out), letters(' '.join(plain)), autojunk=False).ratio()

    key = {g: v[0] for g, v in old.items() if '_' not in g}
    known = sum(g in key for g, _ in groups)
    rng = random.Random(1765)
    codes, vals, null = list(key), list(key.values()), []
    for _ in range(200):
        rng.shuffle(vals)
        null.append(score(dict(zip(codes, vals))))
    print(f'1765: {len(groups)} groups, {known} with a value in the 24 December key; letters in common {score(key):.3f}; '
          f'200 shuffled keys: mean {sum(null) / 200:.3f}, best {max(null):.3f}')


if '--control' in sys.argv:
    control()
    raise SystemExit

key = {**old, **{g: list(v) for g, v in NEW.items()}}
emit('key.tsv', '# group\tvalue\tsource\n' + ''.join(
    '\t'.join([g] + key[g]) + '\n' for g in sorted(key, key=lambda x: (int(base(x)), x))))

stream, dots, open_groups = [], [], []
for line in read(BASE / 'cipher.txt').splitlines():
    if not re.match(r'^f\d+[rv]\.\d+\s', line):
        continue
    label, *tokens = line.partition('  #')[0].split()
    row = []
    for t in tokens:
        if '{struck}' in t:
            continue
        v = replay.SHORTENED.get(t) or (key.get(t) or key.get(base(t)) or [None])[0]
        if v is None:
            open_groups.append(base(t))
        shown = '?' if v is None else '-' if v == '0' else f'[{v}]' if t in replay.SHORTENED else v
        row.append('[' + base(t) + ']' if v is None else '·' if v == '0' else v)
        stream.append([base(t), shown])
        for seq, (i, alt) in replay.COMBINATIONS.items():
            if tuple(x[0] for x in stream[-len(seq):]) == seq:
                stream[i - len(seq)][1] = alt
    dots.append(label + ' ' + '.'.join(row))
emit('decode.txt', "# Decoded line-by-line values applying key.tsv and replay.py shortenings to ../supplement_2026-12-24/cipher.txt.\n"
     + '\n'.join(dots) + '\n')
emit('values.tsv', '# model: fr-1750-nospace\n# key.tsv applied to ../supplement_2026-12-24/cipher.txt\n'
     + ''.join(f'{g}\t{v}\n' for g, v in stream))

emit('reading_fr_diplomatic.md', alter(read(BASE / 'reading_fr_diplomatic.md'), [
    ('with the 24 December key', 'with the 27 December key'),
    ('une opinion [626]sse en elle-même', 'une opinion fausse en elle-même'),
    ('la relâche de ses [355].', 'la relâche de ses vaisseaux.'),
    ('soit\n[355], frégates', 'soit\nvaisseaux, frégates'),
    ('Les [355] son commandés', 'Les vaisseaux son commandés'),
    ("en se réser[8] d'observer", "en se réservant d'observer"),
]))
emit('reading_en_diplomatic.md', alter(read(BASE / 'reading_en_diplomatic.md'), [
    ('The December 24 supplement updates\nthe December 20 supplement',
     'The December 27 supplement updates\nthe December 24 and 20 supplements'),
    ('an opinion [626]sse in itself', 'an opinion false in itself'),
    ('626 remains unread.', '626 is faut (1765), so 626 with its stroke, s and se give fausse.'),
    ('the putting-in of his [355].', 'the putting-in of his ships.'),
    ('namely [355], frigates', 'namely ships of the line, frigates'),
    ('The [355] are commanded', 'The ships are commanded'),
    ('*Note: "[355]" is probably "vessels" (vaisseaux); ', '*Note: 355 is vaisseaux (1765); '),
    ('while reserving [8]', 'while reserving to himself'),
]))

print('groups without a value:', len(set(open_groups)), 'distinct,', len(open_groups), 'places')
probable = ','.join(g for g, v in key.items() if v[1].startswith('inferred-probable'))
print(subprocess.run([sys.executable, '-IB', str(D / 'scripts/count_words.py'), str(HERE / 'reading_fr_diplomatic.md'),
                      str(HERE / 'values.tsv'), '--holes', probable], check=True, text=True, capture_output=True).stdout.strip())
