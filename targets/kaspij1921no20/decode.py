"""Apply key.tsv to transcription.tsv and write decryption.txt (unedited key output).

The figures of a passage run on through the groups and are cut into pairs. The operators lost or added figures, so the
cut is the best one by a fixed score: a pair the table has +1, a pair it lacks -0.3, a single figure -2.5.
`|` is a single figure, <nn> a pair the table does not have."""
import csv
import pathlib

D = pathlib.Path(__file__).resolve().parent
K = {}
for line in (D / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]:
    p, v = line.split('\t')[:2]
    K[p] = v


def rows():
    with (D / 'transcription.tsv').open(encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def cut(d):
    best, width = [0.0], [0]
    for e in range(1, len(d) + 1):
        single = best[-1] - 2.5
        pair = best[-2] + (1.0 if d[e - 2:e] in K else -0.3) if e >= 2 else -1e9
        best.append(max(single, pair))
        width.append(2 if pair >= single else 1)
    e, out = len(d), []
    while e:
        out.append(d[e - width[e]:e])
        e -= width[e]
    return out[::-1]


def segments():
    """[(name, [(unit, letter or None), ...])] in the order of the sheet. Single figures carry no letter."""
    streams = []
    for r in rows():
        name = r['doc'] + ' ' + r['segment']
        if not streams or streams[-1][0] != name:
            streams.append([name, ''])
        streams[-1][1] += r['group']
    out = []
    for n, s in streams:
        while s.endswith('00'):  # filler at the end of a passage
            s = s[:-2]
        out.append((n, [(p, K.get(p)) for p in cut(s)]))
    return out


if __name__ == '__main__':
    show = lambda p, v: v or ('|' if len(p) == 1 else f'<{p}>')
    text = ''.join(f"# {n}\n{''.join(show(*x) for x in u)}\n" for n, u in segments())
    (D / 'decryption.txt').write_text(text, encoding='utf-8', newline='\n')
    print(text)
