"""SOLNZE radiogram on frame 0885 (message a), sheet of 16 April 1921: apply the published table to transcription.txt.

    python targets/solnze1921f0885a/replay.py           # check the files, print the decode; exit 1 if anything differs
    python docs/_replay.py solnze1921f0885a             # compare the decode with words.tsv, the ledger behind reading.md

Table: ../solnze1921c4/key.json, unchanged. The last two digits of a four-digit group are row and column. Nothing is fitted
here. A group gives a letter only when every digit reading left open gives the same letter; otherwise it is a hole.
"""
import csv, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
META = json.loads((HERE / 'key.json').read_text(encoding='utf-8'))
TABLE = json.loads((HERE / META['table_file']).read_text(encoding='utf-8'))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': META['table_file'], 'transcription': 'transcription.txt', 'reading': 'words.tsv'}
SERVICE = {'тчк': '.', 'нр': '№', 'зпт': ','}


def groups(folder=HERE):
    """The groups of the text; the closing 3399 33 (or 36) is not text."""
    g = [x for l in (folder / 'transcription.txt').read_text(encoding='utf-8').splitlines()
         if not l.startswith('#') for x in l.split()]
    return g[:-2] if g[-2:] in (['3399', '33'], ['3399', '36']) else g


def suffixes(g):
    """Every pair of last digits still possible, the preferred one at the head; [] for a gap or a malformed group."""
    d = [a or b for a, b in re.findall(r'\[(\d+)\]|(\d)', g)]
    if len(d) != 4: return []
    head = d[2][0] + d[3][0]
    return [head] + sorted({a + b for a in d[2] for b in d[3]} - {head})


def letters(g):
    s = [TABLE['map'][x] for x in suffixes(g)]
    return s[0] + ''.join(dict.fromkeys(x for x in sorted_letters(g) if x != s[0])) if s else '?'


def sorted_letters(g):
    return [TABLE['map'][x] for x in sorted(suffixes(g))]


def value(g):
    v = letters(g)
    return v if len(v) == 1 and v != '?' else None


def decode():
    return ''.join('…' if g == '…' else value(g) or '?' for g in groups())


def ledger():
    with open(HERE / 'words.tsv', encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def shown(r):
    w = r['reading']
    return {'sure': w, 'rare cell': w + '°', 'probable': '{' + w + '}', 'restored': '[' + w + ']', 'short': w,
            'service': SERVICE.get(w), 'open': '[...]'}[r['class']]


def audit():
    with open(HERE / META['table_file'].replace('key.json', 'cells.tsv'), encoding='utf-8', newline='') as f:
        seen = {r['AB']: int(r['train_N']) for r in csv.DictReader(f, delimiter='\t')}
    gs, pos, rows = groups(), 1, ledger()
    for r in rows:
        a, b, w, c = int(r['from']), int(r['to']), r['reading'], r['class']
        assert a == pos and b >= a, r
        pos, part = b + 1, [letters(g) for g in gs[a - 1:b]]
        assert ' '.join(x if len(x) == 1 else f'[{x}]' for x in part) == r['key_letters'], r
        if c in ('open', 'restored'): continue
        assert len(w) == len(part) and all(x in y for x, y in zip(w, part)), r
        low = min(seen[suffixes(g)[0]] if suffixes(g) else 0 for g in gs[a - 1:b])
        clear = all(len(x) == 1 for x in part)
        want = ('probable' if not clear else 'service' if w in SERVICE else 'short' if len(w) < 3 else
                'sure' if low >= 2 else 'rare cell')
        assert c == want and int(r['fewest_cell_count']) == low, r
    assert pos == len(gs) + 1
    quote = ' '.join(re.findall(r'^> (.+)$', (HERE / 'reading.md').read_text(encoding='utf-8'), re.M))
    assert quote == ' '.join(map(shown, rows)), 'reading.md is not the ledger'


def latin(c):
    # docs/_replay.py compares a-z only and folds u=v, i=j: two safe letters for each Cyrillic letter
    n = TABLE['alphabet'].index(c.replace('й', 'и'))
    return 'ab'[n // 16] + 'abcdefghklmnopqr'[n % 16]


def mechanical():
    return [('text', [[(g, latin(value(g)) if value(g) else None) for g in groups()]])]


def reading():
    """Probable and restored words are bracketed (a marked difference); an open stretch is a hole of its length."""
    out, gs = [], groups()
    for r in ledger():
        if r['class'] == 'open':
            out.append(''.join('##' if value(g) else '#' for g in gs[int(r['from']) - 1:int(r['to'])]))
        else:
            w = ' '.join(''.join(map(latin, x)) for x in r['reading'].split())
            out.append(f'[{w}]' if r['class'] in ('probable', 'restored') else w)
    return {'text': ' '.join(out)}


if __name__ == '__main__':
    audit()
    print(decode())
    same = (HERE / 'decryption.txt').read_text(encoding='utf-8').strip() == decode()
    print('words.tsv and reading.md: agree with the key output')
    print('decryption.txt:', 'same' if same else 'DIFFERENT'); sys.exit(0 if same else 1)
