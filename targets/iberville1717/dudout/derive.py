#!/usr/bin/env python3
"""Derive the number-only ciphertext files and the mechanical decode from the frozen transcriptions and the key.

    python derive.py          write ciphertext/R807x_numbers.txt and decode/R807x_decode.txt
    python derive.py --check  fail if the committed files differ
"""
import pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
NULLS = set('1 145 656 859 596 337 443 398 955 577 856 149'.split())   # R8072 P18, "These Cyphers stand for Nothing"


def lines_of(doc):
    """[(page, line, [number as written])] in file order; R8073 has one number per row."""
    rows = {}
    for raw in (HERE / 'transcription' / f'{doc}.txt').read_text(encoding='utf-8').split('\n'):
        if doc == 'R8073':
            m = re.match(r'^P(\d+) L(\d+) \|\s*([^|]*?)\s*\|', raw)
        else:
            m = re.match(r'^P(\d+) L(\d+) \|\s*(.*)$', raw)
        if m:
            rows.setdefault((int(m.group(1)), int(m.group(2))), []).extend(m.group(3).split())
    return [(p, l, rows[(p, l)]) for p, l in sorted(rows)]


def main(check):
    key = dict(l.split('\t')[:2] for l in (HERE / 'key' / 'table-paris.tsv').read_text(encoding='utf-8').split('\n')[1:] if l)
    bad = 0
    for doc in ('R8071', 'R8072', 'R8073'):
        cipher = [f'# {doc}: enciphered groups only, from transcription/{doc}.txt (marks ? and ! removed; a group marked ?? is written ??).',
                  '# Pages are in image order, which is not always the order of the leaves.']
        decode = [f'# {doc}: mechanical application of key/table-paris.tsv. Decoded, not read.',
                  '# word = value in the table; [n] = no value; {n} = null by the note on R8072 P18; ? = doubtful digit in the transcription.']
        for p, l, nums in lines_of(doc):
            clean = ['??' if '??' in n else n.rstrip('?!') for n in nums]
            cipher += [f'# P{p} L{l}', ' '.join(clean)]
            out = []
            for n, c in zip(nums, clean):
                q = '?' if n != c else ''
                out.append('{%s}' % c if c in NULLS else key[c] + q if c in key else f'[{c}{q}]')
            decode.append(f'P{p} L{l}: ' + ' '.join(out))
        for path, content in ((HERE / 'ciphertext' / f'{doc}_numbers.txt', cipher), (HERE / 'decode' / f'{doc}_decode.txt', decode)):
            text = '\n'.join(content) + '\n'
            if check:
                if path.read_text(encoding='utf-8') != text:
                    print('differs:', path.relative_to(HERE)); bad += 1
            else:
                path.write_text(text, encoding='utf-8')
    if check:
        print('derived files match' if not bad else f'{bad} file(s) differ')
    return bad


if __name__ == '__main__':
    sys.exit(1 if main('--check' in sys.argv) else 0)
