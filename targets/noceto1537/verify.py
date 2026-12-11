"""Checks for the Noceto enclosure (MdP 331, c. 71r).

1. The blind test, as frozen: the single-letter table fitted on lines 1-12 of the first copy (frozen_fit_key.json,
   transcription_first.txt) and its reserve count against the second, independent transcription of lines 13-20
   (second_reserve.txt, reserve_words.tsv), and the saved refit and shuffle controls (control_results.json).
2. The reading key (key.json) on the corrected transcription (transcription.txt): decryption.tsv and validation.tsv
   are its output, the occurrences listed in key.json are where its groups stand, editorial_collation.tsv records
   every line where the corrected transcription differs from the first copy, and the read share of reading_it.md.

    python3 targets/noceto1537/verify.py            check
    python3 targets/noceto1537/verify.py --write    regenerate decryption.tsv and validation.tsv from key.json
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def rows(name):
    with (ROOT / name).open(encoding='utf-8') as file:
        return list(csv.DictReader(file, delimiter='\t'))


def lines_of(name):
    return [r.split() for r in (ROOT / name).read_text(encoding='utf-8').splitlines() if r and not r.startswith('#')]


def reading_key():
    """{group: (kind, value)}: kind letter, word, name, open or unread; value None where the key has none."""
    k = json.loads((ROOT / 'key.json').read_text(encoding='utf-8'))
    out = {}
    for kind in ('letters', 'words', 'names', 'open'):
        for g, d in k[kind].items():
            out[g] = (kind[:-1] if kind.endswith('s') else kind, d['value'])
    for g in k['unread']:
        out[g] = ('unread', None)
    return k, out


def shown(kind, value, group):
    """How one group appears in decryption.tsv: a letter as itself, a word value in angle brackets, a name or open
    code as {group}, an unread group as ?."""
    if kind == 'letter': return value
    if kind == 'word': return '⟨' + value + '⟩'
    if kind == 'unread': return '?'
    return '{' + group + '}'


def blind_test():
    key = json.loads((ROOT / 'frozen_fit_key.json').read_text(encoding='utf-8'))
    lines = lines_of('transcription_first.txt')
    second = lines_of('second_reserve.txt')
    assert len(lines) == 20 and len(second) == 8
    assert second[3][10] == '70' and lines[15][10] == '30'
    second[3][10] = '30'  # the independent reviewer settled this sign at higher magnification

    def decode(rs):
        return ''.join(key.get(c, '?') for row in rs for c in row)
    literal, reviewed = decode(lines[12:]), decode(second)
    assert len(literal) == len(reviewed) == 242
    secure = conditional = letters = 0
    for r in rows('reserve_words.tsv'):
        a, b = int(r['start_1_based']) - 1, int(r['end_inclusive'])
        assert literal[a:b] == r['folded_word']
        same = reviewed[a:b] == r['folded_word']
        assert same == (r['status'] == 'secure')
        secure += same
        letters += (b - a) if same else 0
        conditional += not same
    assert (secure, conditional, letters) == (35, 1, 165)
    controls = json.loads((ROOT / 'control_results.json').read_text(encoding='utf-8'))
    assert controls['refit_seed4101_equals_frozen']
    shuffles = controls['shuffle']['runs']
    assert len(shuffles) == 200 and max(r['heldout_score'] for r in shuffles) < controls['refit_seed4101_heldout_score']
    print('Blind test (frozen fit, first copy): 35 secure reserve words (165 positions); 36 if line 13 group 11 is 90. '
          'None of 200 saved shuffled refits reaches the training-only fit on the reserve.')


def reading_checks(write=False):
    k, key = reading_key()
    lines = lines_of('transcription.txt')
    first = lines_of('transcription_first.txt')
    assert len(lines) == 20
    missing = sorted({g for l in lines for g in l} - set(key))
    assert not missing, f'groups with no entry in key.json: {missing}'
    # decryption.tsv: the key applied group by group, nothing edited
    dec = ['line\tgroups\tkey_output'] + [f"{i}\t{' '.join(l)}\t{''.join(shown(*key[g], g) for g in l)}"
                                          for i, l in enumerate(lines, 1)]
    # validation.tsv: one pair per group for docs/_validate.py; no value = unread
    val = ['# model: it-cinquecento',
           '# source: transcription.txt with key.json (letters and word groups); name codes, 96 and the blotted group unread',
           '# note: replaces the pairs of the frozen single-letter fit on the first copy (see verify.py, blind test)']
    val += [f"{g}\t{key[g][1] if key[g][1] is not None else '?'}" for l in lines for g in l]
    for name, content in (('decryption.tsv', dec), ('validation.tsv', val)):
        text = '\n'.join(content) + '\n'
        if write:
            (ROOT / name).write_text(text, encoding='utf-8')
        assert (ROOT / name).read_text(encoding='utf-8') == text, f'{name} is not the output of key.json'
    # key.json counts and occurrences
    flat = [(i + 1, j + 1, g) for i, l in enumerate(lines) for j, g in enumerate(l)]
    for kind in ('letters', 'words', 'names', 'open', 'unread'):
        for g, d in k[kind].items():
            places = [f'{ln}.{gi}' for ln, gi, x in flat if x == g]
            assert d['count'] == len(places), (g, d['count'], len(places))
            if 'occurrences' in d:
                assert [o.split(':')[0] for o in d['occurrences']] == places, g
    # editorial_collation.tsv lists exactly the lines that differ from the first copy
    diff = {i + 1 for i, (a, b) in enumerate(zip(first, lines, strict=True)) if a != b}
    col = rows('editorial_collation.tsv')
    assert {int(r['line']) for r in col} == diff
    for r in col:
        n = int(r['line'])
        assert r['first_groups'].split() == first[n - 1] and r['corrected_groups'].split() == lines[n - 1]
    print(f'Reading key: {len(flat)} groups, decryption.tsv and validation.tsv are the output of key.json; '
          f'{len(diff)} lines corrected from the first copy, each listed in editorial_collation.tsv.')
    measure()


def measure():
    """Read share of reading_it.md by the repository's word rule (research/reading_audit/v10_relabel.py)."""
    repo = ROOT.parents[1]
    sys.path[:0] = [str(repo / 'research' / 'reading_audit'), str(repo / 'docs')]
    try:
        import v10_relabel as v
    except ImportError:
        print('read share: research/reading_audit not in this checkout, not measured')
        return
    m = v.measure_text((ROOT / 'reading_it.md').read_text(encoding='utf-8'))
    total = m['words'] + m['holes']
    print(f"Read share (README word rule): {m['words']} of {total} words read, {m['holes']} holes, {m['share']}")
    profile = json.loads((ROOT / 'profile.json').read_text(encoding='utf-8'))
    t = profile['outcome']['texts'][0]
    assert (t.get('cipher_words'), t.get('holes'), t.get('read_share')) == (total, m['holes'], m['share']), \
        'profile.json outcome.texts[0] cipher_words / holes / read_share differ from the measure'


if __name__ == '__main__':
    blind_test()
    reading_checks(write='--write' in sys.argv)
