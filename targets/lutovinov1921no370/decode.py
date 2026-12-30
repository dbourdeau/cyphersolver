"""Undo the transposition of transcription.txt with key.json, apply key.tsv and write decryption.txt (unedited).

Framing and order are those of the SWET radiograms (targets/swet1921): a first group, a counter after every 25 groups, ten
indicator figures (the third figure of the first ten body groups), two indicator groups before the last group, filler
zeros at the end. The rest is written block by block into the columns of a grid and read off by rows, in pairs.
In decryption.txt a dot is a pair with a figure missing or without a value; . and " are values of the table."""
import json
import pathlib

D = pathlib.Path(__file__).resolve().parent
META = json.loads((D / 'key.json').read_text(encoding='utf-8'))
K = dict(l.split('\t')[:2] for l in (D / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])


def grid():
    groups = [g for l in (D / 'transcription.txt').read_text(encoding='utf-8').splitlines() if l and l[0] != '#' for g in l.split()]
    gaps = META['groups_missing_before']
    body = []
    for i, g in enumerate(groups):
        body += ['?????'] * gaps.get(str(i), 0)
        if i and i not in META['counters']:
            body.append(''.join(c if c.isdigit() else '?' for c in g).ljust(5, '?'))
    late = {len(body) - 3, len(body) - 2}
    s = ''.join(g[:2] + g[3:] if i < 10 else g for i, g in enumerate(body) if i not in late)
    s = s[:len(s) - META['filler']]
    out, at = ['?'] * len(s), 0
    for col in META['order']:
        for i in range(col, len(s), len(META['order'])):
            out[i] = s[at]
            at += 1
    return ''.join(out)


def pairs():
    s, i, out = grid(), 0, []
    while i < len(s):
        n = 1 if i == META['stray_figure_at'] else 2
        out.append((i, s[i:i + n]))
        i += n
    return out


def segments():
    """[(name, [(unit, letter or None), ...])]. Units of one character (stops, quotation marks, the stray figure) have
    no letter; a pair with two letters gives two units."""
    u = []
    for i, p in pairs():
        v = K.get(p, '?') if '?' not in p else '?'
        if len(p) == 1 or v in '."':
            u.append(('.', None))
        elif v == '?':
            u.append((f'{i}:{p}', None))
        else:
            u += [(f'{i}:{p}{"ab"[n]}', c) for n, c in enumerate(v)]
    return [(META['name'], u)]


if __name__ == '__main__':
    text = ''.join('' if len(p) == 1 else '·' if '?' in p or K.get(p, '?') == '?' else K[p] for _, p in pairs())
    (D / 'decryption.txt').write_text(f'# {META["name"]}\n' + '\n'.join(text[i:i + 100] for i in range(0, len(text), 100)) + '\n', encoding='utf-8', newline='\n')
    print(text)
