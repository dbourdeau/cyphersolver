"""Step 3 of the No 17 test (PROTOCOL.md): decode no17-cipher.txt with key-stage2.tsv and write no17-decoded.txt.

python3 decode.py

The lookup is score.py's own (load_key, load_groups, key_rows), imported unchanged, so the decoding is the one the
scorer uses. Standard library only. Written after the cipher was committed (step 2) and before the decipherment
was typed (step 4).
"""
import collections, pathlib, sys

D = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(D))   # so that it also runs with python3 -I
import score  # noqa: E402

TAG = {'ours': 'o', 'both': 'b', 'v4': 'v'}


def main():
    key = score.load_key()
    groups = score.load_groups(D / 'no17-cipher.txt')
    rows = score.key_rows(groups, key)
    count = collections.Counter(r['source'] if r else 'none' for r in rows)
    lines = collections.OrderedDict()
    for (label, g), r in zip(groups, rows):
        lines.setdefault(label, []).append((g, r))
    tagged, plain = [], []
    for label, items in lines.items():
        tagged.append(label + ' ' + ' '.join(
            f"{g}={r['value'].replace(' ', '_')}/{TAG[r['source']]}" if r else f'{g}=?' for g, r in items))
        plain.append(label + ' ' + ' '.join(r['value'] if r else f'[{g}]' for g, r in items))
    missing = sorted({g for g, r in zip((g for _, g in groups), rows) if r is None},
                     key=lambda g: (int(g[:-1]), g[-1]))
    head = [
        '# No 17 decoded with key-stage2.tsv by decode.py (PROTOCOL.md step 3), 26 Dec 2026, Claude Code (Opus 5.5)',
        '# for Team CIARA. Not checked by a person. The cipher is no17-cipher.txt as committed in step 2.',
        f'# {len(groups)} groups: {len(groups) - count["none"]} with a value in the key (ours {count["ours"]}, '
        f'both {count["both"]}, v4 {count["v4"]}), {count["none"]} without.',
        '# Without a value: ' + (', '.join(missing) if missing else 'none') + '.',
        '# First block: each group as group=value/source (o ours, b both, v v4; _ for a space inside a value; ? no value).',
        '# Second block: the values alone, line by line; a group without a value is shown as [group].',
        '# This file is the key applied mechanically, not a reading: nothing in it has been checked against the',
        "# clerk's decipherment.",
    ]
    out = '\n'.join(head + [''] + tagged + [''] + plain) + '\n'
    (D / 'no17-decoded.txt').write_text(out, encoding='utf-8', newline='\n')
    print('\n'.join(head[2:4]))


if __name__ == '__main__':
    main()
