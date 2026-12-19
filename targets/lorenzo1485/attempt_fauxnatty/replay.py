#!/usr/bin/env python3
"""Apply the sheet-attested key to literal frozen or revised sign streams.

Frozen spans preserve the original token positions. Two-token mappings are
reported as spans; no source signs are removed, edited, or filled in.
"""
import argparse
import csv
import hashlib
import re
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def load_tsv(path):
    with path.open(encoding='utf-8', newline='') as stream:
        return list(csv.DictReader(stream, delimiter='\t'))


def lines(path):
    for line in path.read_text(encoding='utf-8').splitlines():
        if re.match(r'^[RV]\d\d\s', line):
            lid, bounds, body = line.split(maxsplit=2)
            yield lid, bounds, re.findall(r'\{[^}]*\}|\S+', body)


def decode(path, key, shape_map, allow_spans=True):
    counts = Counter()
    results = []
    for lid, bounds, tokens in lines(path):
        output = []
        audit = []
        i = 0
        while i < len(tokens):
            tok = tokens[i]
            if tok.startswith('{'):
                output.append(tok)
                audit.append((i+1, 1, tok, '', tok, 'cleartext'))
            elif tok == '[...]':
                output.append('[...]')
                counts['gaps'] += 1
                audit.append((i+1, 1, tok, '', '[...]', 'gap'))
            else:
                pair = ' '.join(tokens[i:i+2])
                span = 2 if allow_spans and i + 1 < len(tokens) and pair in shape_map else 1
                source = pair if span == 2 else tok
                if span == 2:
                    counts['paired_spans'] += 1
                counts['tokens'] += span
                if '?' in source:
                    counts['flagged'] += span
                    value = '[?]'
                    sign = ''
                    grade = 'flagged'
                else:
                    entry = shape_map.get(source)
                    sign = entry['sign_id'] if entry else ''
                    if sign:
                        value = key[sign]['value'].upper()
                        grade = entry['certainty']
                        counts['mapped'] += span
                        counts['clear_mapped' if grade == 'clear' else 'probable_mapped'] += span
                    else:
                        value = '[?]'
                        grade = 'unmapped'
                        counts['unmapped'] += span
                output.append(value)
                audit.append((i+1, span, source, sign, value, grade))
                i += span-1
            i += 1
        results.append((lid, bounds, tokens, output, audit))
    return results, counts


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--key', type=Path, default=HERE/'key_gabbrielli24.tsv')
    parser.add_argument('--map', type=Path, default=HERE/'frozen_shape_map.tsv')
    parser.add_argument('--output', type=Path, default=HERE/'frozen_blind_decode.txt')
    parser.add_argument('inputs', nargs='*', type=Path, default=[HERE/'frozen_transcription.txt', HERE/'frozen_v11_v26.txt'])
    args = parser.parse_args()
    rows = load_tsv(args.key)
    key = {r['sign_id']: r for r in rows}
    assert len(key) == len(rows)
    mappings = load_tsv(args.map)
    shape_map = {r['frozen_shape']: r for r in mappings}
    assert len(shape_map) == len(mappings)
    assert all(r['sign_id'] in key for r in mappings)
    report = []
    for path in args.inputs:
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        report.append(f'# {path.name} sha256={digest}')
        for allow_spans in (False, True):
            results, counts = decode(path, key, shape_map, allow_spans)
            report.append(f'# {"numeric span" if allow_spans else "single token"} replay: {len(results)} lines; ' + ', '.join(f'{k}={v}' for k,v in sorted(counts.items())))
            for lid, bounds, tokens, output, audit in results:
                report.append(f'{lid} {"".join(output)}')
                report.append('  ' + ' '.join(f'{src}:{val}' for _,_,src,_,val,_ in audit))
            report.append('')
    args.output.write_text('\n'.join(report)+'\n', encoding='utf-8')
    print('\n'.join(line for line in report if line.startswith('#')))


if __name__ == '__main__':
    main()
