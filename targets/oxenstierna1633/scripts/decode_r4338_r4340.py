#!/usr/bin/env python3
"""Decode the cipher passages of R4338 and R4340 with their own contemporary glosses.

Each <<group>> of transcription_r4338.txt / transcription_r4340.txt is replaced by {value}, the value taken from the
gloss tables for that letter (glosses_r4338_r4340.tsv, glosses_r4340_f32r_additions.tsv), with the rows of
glosses_r4338_r4340_additions.tsv laid over them; a group glossed only in the other letter takes that letter's gloss,
and a group with no gloss at all is written [?group] and counted as a hole. Writes decode_r4338.txt and
decode_r4340.txt and prints the counts.

    python targets/oxenstierna1633/scripts/decode_r4338_r4340.py           # write and report
    python targets/oxenstierna1633/scripts/decode_r4338_r4340.py --check   # verify the committed files
"""
from __future__ import annotations
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
norm = lambda g: re.sub(r'\s+', '', re.sub(r'\n\S+', '', g))   # drop a line label inside a group run over two lines


def table(path, col):
    rows = []
    for line in (HERE / path).read_text(encoding='utf-8').splitlines():
        if not line.strip() or line.startswith('#') or line.startswith('doc\t'):
            continue
        f = line.split('\t')
        rows.append((f[0], f[1], norm(f[2]), f[col]))
    return rows


def keys():
    k = {'R4338': {}, 'R4340': {}}
    for doc, line, g, v in table('glosses_r4338_r4340.tsv', 4) + table('glosses_r4340_f32r_additions.tsv', 4):
        k[doc].setdefault(g, v)                      # first gloss of the group in the letter
        k[doc][(line.split('-')[0], g)] = v          # the gloss written over this occurrence's line
    for doc, line, g, v in table('glosses_r4338_r4340_additions.tsv', 4):
        k[doc][g] = v
        k[doc][(line, g)] = v
    return k


def decode(doc, k):
    src = (HERE / f'transcription_{doc.lower()}.txt').read_text(encoding='utf-8')
    other = 'R4340' if doc == 'R4338' else 'R4338'
    n = holes = 0
    def sub(m):
        nonlocal n, holes
        n += 1
        raw = m.group(1)
        g = norm(raw)
        line = src[:m.start()].rsplit('\n', 1)[-1].split()[0]
        v = k[doc].get((line, g)) or k[doc].get(g) or k[other].get(g)
        rest = ''
        if '\n' in raw:                              # keep the next line's label
            rest = '\n' + raw.rsplit('\n', 1)[1].split()[0] + ' '
        if v is None:
            holes += 1
            return '[?' + g + ']' + rest
        return '{' + v + '}' + rest
    body = re.sub(r'<<(.*?)>>', sub, src, flags=re.S)
    head = (f'# Mechanical decode of transcription_{doc.lower()}.txt with the contemporary glosses '
            f'(scripts/decode_r4338_r4340.py). {{x}} = gloss value, [?g] = no value.\n'
            f'# {n} cipher groups, {n - holes} valued, {holes} without a value.\n')
    return head + '\n'.join(l for l in body.splitlines() if not l.startswith('#')).lstrip('\n') + '\n', n, holes


def main():
    k = keys(); ok = True
    for doc in ('R4338', 'R4340'):
        text, n, holes = decode(doc, k)
        out = HERE / f'decode_{doc.lower()}.txt'
        if '--check' in sys.argv:
            same = out.exists() and out.read_text(encoding='utf-8') == text
            ok &= same
            print(f'{doc}: {"ok" if same else "DIFFERS"}')
        else:
            out.write_text(text, encoding='utf-8')
            print(f'{doc}: {n} groups, {n - holes} valued, {holes} holes -> {out.name}')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
