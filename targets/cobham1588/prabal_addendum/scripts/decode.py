#!/usr/bin/env python3
"""Pure mechanical decoder for Cobham 1588 (DECODE R8490, R8492, R8495, R8496).

1. Verifies every entry in transcription_diffs.tsv against the untouched files in
   ../dudout/frozen/R849*_chiffre.tsv and writes (or checks) rows_R849*.tsv so no
   unrecorded difference can exist.
2. Applies key.tsv strictly and mechanically (no ad-hoc overrides, Y=r/y kept, M=m,
   T=e, L=l/p, K=open) to produce two separate unedited decode files:
     - decode_dudout_frozen.txt (on untouched ../dudout/frozen/R849*_chiffre.tsv)
     - decode_scan_checked.txt  (on rows_R849*.tsv)

Usage:
    python3 targets/cobham1588/prabal_addendum/scripts/decode.py
    python3 targets/cobham1588/prabal_addendum/scripts/decode.py --check
"""
import hashlib
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ADDENDUM = HERE.parent
TARGET = ADDENDUM.parent
FROZEN = TARGET / 'dudout' / 'frozen'
RECORDS = ('R8490', 'R8492', 'R8495', 'R8496')
TOKEN_RE = re.compile(r'\{[^}]*\}|·[^·\s]+·|\S+')


def sha256_file(path: pathlib.Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_key(path: pathlib.Path):
    letter_map = {}
    grades = {}
    codes = {}
    for line in path.read_text(encoding='utf-8').splitlines():
        if not line or (line.startswith('#') and '\t' not in line) or line.startswith('sign\t'):
            continue
        cols = line.split('\t')
        sign, _glyph, value, _src, _att, grade = cols[:6]
        if sign.endswith('_code'):
            code_tok = sign[:-5]
            if code_tok == 'square':
                codes['◻'] = value
            elif code_tok == '.V.':
                codes['·V·'] = value
            else:
                codes[code_tok] = value
            continue
        if value == 'open':
            letter_map[sign] = ['?']
        else:
            letter_map[sign] = [v.strip() for v in value.split(',') if v.strip()]
        grades[sign] = grade
    return letter_map, grades, codes


def load_diffs(path: pathlib.Path):
    diffs = {}
    for line in path.read_text(encoding='utf-8').splitlines():
        if not line or line.startswith('#') or line.startswith('record\t'):
            continue
        cols = line.split('\t')
        rec, pid, fl, kind, old_ch, new_ch, expl = cols[:7]
        key = (rec, pid)
        if key in diffs:
            raise ValueError(f'Duplicate diff entry for {key}')
        diffs[key] = dict(folio_line=fl, kind=kind, old=old_ch, new=new_ch, explanation=expl)
    return diffs


def build_and_verify_rows(diffs, check_only=False):
    seen = set()
    for rec in RECORDS:
        src = FROZEN / f'{rec}_chiffre.tsv'
        dst = ADDENDUM / f'rows_{rec}.tsv'
        out_lines = [
            f'# Scan-checked sign rows for DECODE {rec}, generated mechanically from ../dudout/frozen/{rec}_chiffre.tsv + transcription_diffs.tsv.',
            f'# Source frozen TSV SHA-256: {sha256_file(src)}',
            f'# Diff table SHA-256: {sha256_file(ADDENDUM / "transcription_diffs.tsv")}',
            '# Every row not listed in transcription_diffs.tsv is identical to ../dudout/frozen/ (which is never modified).',
        ]
        hdr = None
        for line in src.read_text(encoding='utf-8').splitlines():
            if not line or line.startswith('#'):
                continue
            cols = line.split('\t')
            if hdr is None:
                hdr = cols
                ci = hdr.index('chiffre')
                out_lines.append('id\tfolio_line\tchiffre\tdiff_kind')
                continue
            pid, fl, ch = cols[0], cols[1], cols[ci]
            key = (rec, pid)
            if key in diffs:
                seen.add(key)
                d = diffs[key]
                if d['old'] != ch:
                    raise ValueError(
                        f'Mismatch in transcription_diffs.tsv for {rec} {pid}:\n'
                        f'  frozen: {ch!r}\n  diff  : {d["old"]!r}'
                    )
                out_lines.append(f'{pid}\t{fl}\t{d["new"]}\t{d["kind"]}')
            else:
                out_lines.append(f'{pid}\t{fl}\t{ch}\tunchanged')
        content = '\n'.join(out_lines) + '\n'
        if check_only:
            if not dst.exists() or dst.read_text(encoding='utf-8') != content:
                raise SystemExit(f'{dst.name} is out of date; run decode.py without --check')
        else:
            dst.write_text(content, encoding='utf-8')
    unused = set(diffs) - seen
    if unused:
        raise ValueError(f'Unused diff entries not found in frozen TSVs: {sorted(unused)}')


def decode_token(tok, letter_map, codes, is_code_context=False):
    if tok == '|':
        return ' | '
    if tok == '·':
        return '.'
    if tok == '◻':
        return f'[◻:{codes.get("◻", "?")}]'
    if tok.startswith('·') and tok.endswith('·'):
        return f'[{tok}:{codes.get(tok, "open")}]'
    if tok.isdigit() and (len(tok) > 1 or (tok == '7' and is_code_context)):
        return f'[{tok}:{codes.get(tok, "?")}]'
    if tok.startswith('{') and tok.endswith('}'):
        alts = tok[1:-1].split('|')
        vals = []
        for a in alts:
            for v in letter_map.get(a, ['?']):
                if v not in vals:
                    vals.append(v)
        return '(' + '/'.join(vals) + ')' if len(vals) > 1 else vals[0]
    vals = letter_map.get(tok, ['?'])
    return '(' + '/'.join(vals) + ')' if len(vals) > 1 else vals[0]


def decode_passage(chiffre, letter_map, codes, rec='', pid=''):
    toks = TOKEN_RE.findall(chiffre)
    out = []
    for i, t in enumerate(toks):
        # In R8490 C05, standalone initial "7 |" before "A R" is the glossed code 7 (Queen Elizabeth I).
        is_code7 = (rec == 'R8490' and pid == 'C05' and i == 0 and t == '7')
        out.append(decode_token(t, letter_map, codes, is_code_context=is_code7))
    return ''.join(out)


def render_decode(mode, letter_map, codes, include_y_as_m=False):
    key_path = ADDENDUM / 'key.tsv'
    y_as_m_map = dict(letter_map)
    y_as_m_map['Y'] = ['m']

    lines = [
        f'# Unedited mechanical decode ({mode}) produced by scripts/decode.py',
        f'# Key file: prabal_addendum/key.tsv (SHA-256: {sha256_file(key_path)})',
        '# Convention: single-value sign -> letter; polyphonic or {a|b} sign -> (a/b); unknown/open -> ?; code -> [code:value]; isolated dot -> .',
        '# Strictly mechanical output of key.tsv on the sign rows; NO manual editing and separate from reading.md.',
    ]
    if include_y_as_m:
        lines.append('# Rows containing Y also print a diagnostic line "if_Y_is_M" showing Y->m pending @bdudout confirmation of #921 Q1.')

    for rec in RECORDS:
        src = (FROZEN / f'{rec}_chiffre.tsv') if mode == 'dudout_frozen' else (ADDENDUM / f'rows_{rec}.tsv')
        lines.append('')
        lines.append(f'=== {rec} ({src.name}, SHA-256: {sha256_file(src)}) ===')
        hdr = None
        for line in src.read_text(encoding='utf-8').splitlines():
            if not line or line.startswith('#'):
                continue
            cols = line.split('\t')
            if hdr is None:
                hdr = cols
                ci = hdr.index('chiffre')
                continue
            pid, fl, ch = cols[0], cols[1], cols[ci]
            dec = decode_passage(ch, letter_map, codes, rec=rec, pid=pid)
            lines.append(f'{pid}\t{fl}\t{ch}')
            lines.append(f'  decode    : {dec}')
            if include_y_as_m:
                toks = TOKEN_RE.findall(ch)
                has_y = any(t == 'Y' or (t.startswith('{') and 'Y' in t[1:-1].split('|')) for t in toks)
                if has_y:
                    dec_m = decode_passage(ch, y_as_m_map, codes, rec=rec, pid=pid)
                    lines.append(f'  if_Y_is_M : {dec_m}')
    return '\n'.join(lines) + '\n'


def main():
    check_only = '--check' in sys.argv[1:]
    letter_map, _grades, codes = load_key(ADDENDUM / 'key.tsv')
    diffs = load_diffs(ADDENDUM / 'transcription_diffs.tsv')
    build_and_verify_rows(diffs, check_only=check_only)

    outputs = [
        (ADDENDUM / 'decode_dudout_frozen.txt', render_decode('dudout_frozen', letter_map, codes, include_y_as_m=True)),
        (ADDENDUM / 'decode_scan_checked.txt', render_decode('scan_checked', letter_map, codes, include_y_as_m=False)),
    ]
    for path, content in outputs:
        if check_only:
            if not path.exists() or path.read_text(encoding='utf-8') != content:
                raise SystemExit(f'{path.name} is out of date; run decode.py without --check')
        else:
            path.write_text(content, encoding='utf-8')
    print(f'decode.py: OK ({"checked" if check_only else "wrote"} 4 row TSVs and 2 unedited decode files; {len(diffs)} documented diffs verified)')


if __name__ == '__main__':
    main()
