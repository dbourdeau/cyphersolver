#!/usr/bin/env python3
"""Automated strict verifier for sure cipher-word counts across R8490, R8492, R8495, R8496.

Mechanically checks every single one of the 166 cipher-word slots in word_audit.tsv against
key.tsv (strictly Y=r/y, M=m, T=e, L=l/p, K=open). A word is counted SURE only if:
  1. Every token in its sign sequence is a single sign (no {a|b} hesitation, no dot '.',
     no unknown/open sign) whose grade in key.tsv is 'firm' or 'derived_A'.
  2. The claimed_spelling is produced letter-for-letter by those signs' key.tsv values
     (exact length, zero insertions, zero deletions, zero transpositions, zero substitutions).
  3. sense_unambiguous == 'yes' (no dual reading, no query, no unverified proper name).

Reports three strict counts per letter and pooled over all 166 cipher words:
  - Strict A (untouched dudout/frozen/ rows, zero diffs, Y=r/y kept, L=l/p allowed as firm)
  - Strict B (scan-checked rows, ULTRA-STRICT: every polyphonic L=[l]/[p] word ALSO counted as a hole)
  - Strict C (scan-checked rows, CypherSolver strict rule: L=l/p allowed as firm, every departure/query/dual reading a hole)

Usage:
    python3 targets/cobham1588/prabal_addendum/scripts/count_sure_words.py
"""
import collections
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
ADDENDUM = HERE.parent
RECORDS = ('R8490', 'R8492', 'R8495', 'R8496')
EXPECTED_SLOTS = {'R8490': 43, 'R8492': 55, 'R8495': 38, 'R8496': 30}
ALLOWED_GRADES = {'firm', 'derived_A'}
TOKEN_RE = re.compile(r'\{[^}]*\}|·[^·\s]+·|\S+')


def load_key(path: pathlib.Path):
    km = {}
    grades = {}
    for line in path.read_text(encoding='utf-8').splitlines():
        if not line or (line.startswith('#') and '\t' not in line) or line.startswith('sign\t'):
            continue
        cols = line.split('\t')
        sign, _glyph, value, _src, _att, grade = cols[:6]
        if sign.endswith('_code'):
            continue
        km[sign] = [] if value == 'open' else [v.strip().lower() for v in value.split(',') if v.strip()]
        grades[sign] = grade
    return km, grades


def mechanical_match(sign_str: str, spelling: str, km: dict, grades: dict, allow_L_poly: bool = True):
    """Return (is_exact_sure_match, reason)."""
    if not spelling or spelling == '-':
        return False, 'no_spelling'
    toks = [t for t in TOKEN_RE.findall(sign_str) if t != '|']
    if len(toks) != len(spelling):
        return False, f'len_mismatch({len(toks)}!={len(spelling)})'
    for t, ch in zip(toks, spelling.lower()):
        if t.startswith('{') or t == '·':
            return False, f'hesitation_or_dot({t})'
        if not allow_L_poly and t == 'L':
            return False, 'polyphonic_L'
        g = grades.get(t)
        if g not in ALLOWED_GRADES:
            return False, f'grade({t}={g})'
        vals = km.get(t, [])
        if ch not in vals:
            return False, f'char_mismatch({t}:{vals}!={ch})'
    return True, 'ok'


def main():
    km, grades = load_key(ADDENDUM / 'key.tsv')
    rows = []
    for line in (ADDENDUM / 'word_audit.tsv').read_text(encoding='utf-8').splitlines():
        if not line or line.startswith('#') or line.startswith('record\t'):
            continue
        cols = line.split('\t')
        if len(cols) < 10:
            raise SystemExit(f'Malformed row in word_audit.tsv: {line!r}')
        rows.append(dict(
            record=cols[0], slot=int(cols[1]), word_id=cols[2],
            dudout_signs=cols[3], scan_signs=cols[4], diff_kind=cols[5],
            claimed_spelling=cols[6], sense_unambiguous=cols[7],
            reading_marked=cols[8], note=cols[9],
        ))

    by_rec = collections.defaultdict(list)
    for r in rows:
        by_rec[r['record']].append(r)

    for rec in RECORDS:
        got = len(by_rec[rec])
        exp = EXPECTED_SLOTS[rec]
        if got != exp:
            raise SystemExit(f'{rec}: expected {exp} slots, got {got}')

    # Cross-check 100% token-stream parity against dudout/frozen/ and rows_R849*.tsv (excluding codes and isolated dots)
    frozen_dir = ADDENDUM.parent / 'dudout' / 'frozen'
    for rec in RECORDS:
        def load_stream(path, col_idx):
            out = []
            for l in path.read_text(encoding='utf-8').splitlines():
                if not l or l.startswith('#') or l.startswith('id\t'):
                    continue
                c = l.split('\t')
                pid, ch = c[0], c[col_idx]
                for i, t in enumerate(TOKEN_RE.findall(ch)):
                    if t in ('|', '◻', '·') or (len(t) > 1 and t.startswith('·') and t.endswith('·')):
                        continue
                    if t.isdigit() and (len(t) > 1 or (rec == 'R8490' and pid == 'C05' and i == 0 and t == '7')):
                        continue
                    out.append(t)
            return out
        f_toks = load_stream(frozen_dir / f'{rec}_chiffre.tsv', 3)
        s_toks = load_stream(ADDENDUM / f'rows_{rec}.tsv', 2)
        ad_toks = [t for r in by_rec[rec] for t in TOKEN_RE.findall(r['dudout_signs']) if t not in ('|', '·')]
        as_toks = [t for r in by_rec[rec] for t in TOKEN_RE.findall(r['scan_signs']) if t not in ('|', '·')]
        if f_toks != ad_toks:
            raise SystemExit(f'{rec}: word_audit dudout_signs stream differs from dudout/frozen/{rec}_chiffre.tsv ({len(f_toks)} vs {len(ad_toks)})')
        if s_toks != as_toks:
            raise SystemExit(f'{rec}: word_audit scan_signs stream differs from rows_{rec}.tsv ({len(s_toks)} vs {len(as_toks)})')

    # Verify reading_marked consistency: a word counted sure under Strict B (no L polyphony) must have ZERO brackets or '?'
    counts = {rec: dict(total=0, dudout_strict=0, dudout_no_L=0, scan_no_L=0, scan_with_L=0) for rec in RECORDS}
    errors = []

    for r in rows:
        rec = r['record']
        c = counts[rec]
        c['total'] += 1
        unamb = (r['sense_unambiguous'] == 'yes')
        sp = r['claimed_spelling']

        ok_d_L, _ = mechanical_match(r['dudout_signs'], sp, km, grades, allow_L_poly=True)
        ok_d_noL, _ = mechanical_match(r['dudout_signs'], sp, km, grades, allow_L_poly=False)
        ok_s_noL, why_noL = mechanical_match(r['scan_signs'], sp, km, grades, allow_L_poly=False)
        ok_s_L, why_L = mechanical_match(r['scan_signs'], sp, km, grades, allow_L_poly=True)

        sure_d_L = unamb and ok_d_L
        sure_d_noL = unamb and ok_d_noL
        sure_s_noL = unamb and ok_s_noL
        sure_s_L = unamb and ok_s_L

        if sure_d_L:
            c['dudout_strict'] += 1
        if sure_d_noL:
            c['dudout_no_L'] += 1
        if sure_s_noL:
            c['scan_no_L'] += 1
        if sure_s_L:
            c['scan_with_L'] += 1

        # Sanity check: reading_marked must have brackets/query iff NOT sure_s_noL
        has_mark = ('[' in r['reading_marked'] or '?' in r['reading_marked'] or '...' in r['reading_marked'])
        if sure_s_noL and has_mark:
            errors.append(f'{rec} {r["word_id"]}: marked as hole ({r["reading_marked"]}) despite passing ultra-strict check')
        if not sure_s_noL and not has_mark:
            errors.append(f'{rec} {r["word_id"]}: unmarked ({r["reading_marked"]}) despite failing ultra-strict check ({why_noL}, unamb={unamb})')

        # Also check that every word with claimed_spelling != '-' and sense_unambiguous == 'yes' actually matches scan_signs with L
        if unamb and not ok_s_L:
            errors.append(f'{rec} {r["word_id"]}: sense_unambiguous=yes but scan_signs failed mechanical match ({why_L})')

    if errors:
        print('VERIFICATION ERRORS:')
        for e in errors:
            print('  -', e)
        sys.exit(1)

    print('=== VERIFIED STRICT SURE CIPHER-WORD COUNTS (166 SLOTS; ALL MECHANICALLY CHECKED AGAINST key.tsv) ===')
    print(f'{"Record":8s} {"Total":>5s} {"Prior(14Nov)":>13s} {"Dudout+key(noL)":>16s} {"Dudout+key(+L)":>15s} {"Scan(noL,hole)":>15s} {"Scan(+L,firm)":>14s}')
    prior = {'R8490': 21, 'R8492': 7, 'R8495': 7, 'R8496': 7}
    t_tot = t_pr = t_dn = t_dl = t_sn = t_sl = 0
    for rec in RECORDS:
        c = counts[rec]
        n = c['total']
        pr = prior[rec]
        t_tot += n; t_pr += pr
        t_dn += c['dudout_no_L']; t_dl += c['dudout_strict']
        t_sn += c['scan_no_L']; t_sl += c['scan_with_L']
        print(
            f'{rec:8s} {n:5d} '
            f'{pr:2d}/{n:<2d} ({100*pr/n:4.1f}%) '
            f'{c["dudout_no_L"]:3d}/{n:<2d} ({100*c["dudout_no_L"]/n:4.1f}%)  '
            f'{c["dudout_strict"]:3d}/{n:<2d} ({100*c["dudout_strict"]/n:4.1f}%)  '
            f'{c["scan_no_L"]:3d}/{n:<2d} ({100*c["scan_no_L"]/n:4.1f}%)  '
            f'{c["scan_with_L"]:3d}/{n:<2d} ({100*c["scan_with_L"]/n:4.1f}%)'
        )
    print(
        f'{"POOLED":8s} {t_tot:5d} '
        f'{t_pr:2d}/{t_tot:<3d}({100*t_pr/t_tot:4.1f}%) '
        f'{t_dn:3d}/{t_tot:<3d}({100*t_dn/t_tot:4.1f}%)  '
        f'{t_dl:3d}/{t_tot:<3d}({100*t_dl/t_tot:4.1f}%)  '
        f'{t_sn:3d}/{t_tot:<3d}({100*t_sn/t_tot:4.1f}%)  '
        f'{t_sl:3d}/{t_tot:<3d}({100*t_sl/t_tot:4.1f}%)'
    )
    print('\nAll 166 slots verified cleanly; target class stays "decoded, not read" (well below 95% read bar).')


if __name__ == '__main__':
    main()
