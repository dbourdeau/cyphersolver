"""Apply ../key.tsv and ../key_additions.tsv to transcription.txt and write decryption.txt (unedited key output).

The figures of a message run on without division. They are cut into pairs by the rule of the main target: a pair that the table
has counts +1, a pair that it lacks -0.3, a single figure -2.5, and the best cut is taken.
| is a single figure, · a pair the table lacks, ¶ a separator (14 20 full stop, 14 08 comma or stroke) or padding 00."""
import pathlib

D = pathlib.Path(__file__).resolve().parent


def table():
    out = {}
    for name in ('key.tsv', 'key_additions.tsv'):
        for line in (D.parent / name).read_text(encoding='utf-8').splitlines()[1:]:
            pair, value = line.split('\t')[:2]
            if value != '?':
                out[pair] = value
    return out


K = table()


def cut(digits):
    best = [(0.0, 0)]
    for i in range(1, len(digits) + 1):
        choice = [(best[i - 1][0] - 2.5, 1)]
        if i > 1:
            choice.append((best[i - 2][0] + (1 if digits[i - 2:i] in K else -0.3), 2))
        best.append(max(choice, key=lambda c: (round(c[0], 6), c[1])))
    out, i = [], len(digits)
    while i:
        out.append(digits[i - best[i][1]:i])
        i -= best[i][1]
    return out[::-1]


def messages():
    """{message: [run of figures, ...]}"""
    out, name = {}, None
    for line in (D / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if line.startswith('## '):
            name = line[3:]
            out[name] = ['']
        elif line == '# break':
            out[name].append('')
        elif name and line and not line.startswith('#'):
            out[name][-1] += line.replace(' ', '')
    return out


def segments():
    """[(message, [(pair, output), ...])]"""
    out = []
    for name, runs in messages().items():
        ps = [p for run in runs if run for p in cut(run)]
        marks = []
        for i, p in enumerate(ps):
            sep = p == '14' and ps[i + 1:i + 2] in (['20'], ['08']) or p in ('20', '08') and i and ps[i - 1] == '14' or p == '00'
            marks.append('¶' if sep else '|' if len(p) == 1 else K.get(p, '·'))
        out.append((name, list(zip(ps, marks))))
    return out


if __name__ == '__main__':
    text = ''.join(f"# {n}\n{''.join(v for _, v in u)}\n" for n, u in segments())
    (D / 'decryption.txt').write_text(text, encoding='utf-8', newline='\n')
    print(text)
