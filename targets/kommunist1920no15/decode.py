"""Standalone decoder for kommunist1920no15 (CAW I.301.8.664/5, p. 97, f. 656).

Derives the 29-letter substitution table directly from the indicator "коммунист"
(deduplicated "комунист", width 8, Polish Cipher Bureau outside-in alternating columns)
and decodes the 345-digit continuous stream of transcription.txt as XXN triplets
(where N is a variable null digit 0-9).

Run: python decode.py
"""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding='utf-8')

ALPH29 = 'абвгдежзиклмнопрстуфхцчшщьыюя'
INDICATOR = 'коммунист'
WIDTH = 8
HERE = Path(__file__).resolve().parent


def build_table(indicator=INDICATOR, width=WIDTH, alph=ALPH29):
    dedup = []
    for ch in indicator:
        if ch in alph and ch not in dedup:
            dedup.append(ch)
    full = ''.join(dedup) + ''.join(ch for ch in alph if ch not in dedup)
    cols = [[full[i] for i in range(c, len(full), width)] for c in range(width)]
    seq = []
    left, right = 0, width - 1
    while left <= right:
        seq.extend(cols[left])
        left += 1
        if left <= right:
            seq.extend(reversed(cols[right]))
            right -= 1
    return {f'{i + 1:02d}': ch for i, ch in enumerate(seq)}


# Explicit framing resynchronizations for the 5 archival anomalies in g47-g63 (see NOTES.md):
# Each entry maps (digit_offset) -> (advance_digits, raw_label)
ANOMALIES = {
    231: (1, '6'),          # g47+1: stray '6' after 018 (к) before 287 (д)
    256: (2, '66'),         # g52+1: stray '66' after 129 (ч) before 214 (и)
    261: (1, '6'),          # g53+1: stray '6' after 214 (и) before 075 (т)
    265: (2, None),         # g54+0: '12' (ч) missing its third null digit before 101 (п)
    297: (4, '0058'),       # g60+2..g61+0: '0058' (00 filler + garbled [м] 158?) -> hole
    310: (2, '73'),         # g63+0: '73' (context: д=28 for еже[д]невны) -> hole
}


def load_stream():
    lines = [
        ln.strip()
        for ln in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines()
        if ln.strip() and not ln.strip().startswith('#')
    ]
    return ''.join(g for ln in lines for g in ln.split())


def decode_tokens(stream, table):
    tokens = []
    i = 0
    while i < len(stream):
        if i in ANOMALIES:
            adv, label = ANOMALIES[i]
            raw = stream[i:i + adv]
            if label is None:
                tokens.append((raw, table[raw[:2]], 'no-d3'))
            else:
                tokens.append((raw, None, 'anomaly'))
            i += adv
            continue
        if i + 3 <= len(stream):
            raw = stream[i:i + 3]
            code = raw[:2]
            tokens.append((raw, table.get(code), 'ok' if code in table else 'oob'))
            i += 3
        else:
            raw = stream[i:]
            tokens.append((raw, None, 'tail'))
            i = len(stream)
    return tokens


def main():
    table = build_table()
    # Cross-check against key.tsv
    tsv_map = {}
    for ln in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
        if ln and ln[:2].isdigit():
            parts = ln.split('\t')
            tsv_map[parts[0]] = parts[1]
    assert table == tsv_map, 'Generated table differs from key.tsv!'

    stream = load_stream()
    tokens = decode_tokens(stream, table)
    out = ''.join(ch if ch is not None else f'[?{raw}]' for raw, ch, _ in tokens)
    ok_count = sum(1 for _, ch, _ in tokens if ch is not None)
    print(f'Digits: {len(stream)} | Triplets/chars decoded: {ok_count} | Anomalies: {len(tokens) - ok_count}')
    print(f'Raw stream: {out}')
    print(f'Clean table: {"".join(table[f"{k:02d}"] for k in range(1, 30))}')


if __name__ == '__main__':
    main()
