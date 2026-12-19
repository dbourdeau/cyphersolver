"""Fixed-key replay and section-bounded comparison for the four Hague no. 3 sheets."""
import collections
import csv
from pathlib import Path
import re
import sys
import unicodedata

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from replay import transform

LETTER_KINDS = {'cipher', 'body_clear'}


def read_table(name):
    with (HERE / name).open(encoding='utf-8') as file:
        return list(csv.DictReader(file, delimiter='\t'))


def write_table(name, fields, rows):
    with (HERE / name).open('w', encoding='utf-8', newline='') as file:
        writer = csv.DictWriter(file, fields, delimiter='\t', lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def letters(text):
    return ''.join(c for c in unicodedata.normalize('NFD', text.upper()) if 'A' <= c <= 'Z')


def wire_items():
    section = 0
    seq = 0
    for line in read_table('ORIGINAL_FIRST.tsv') + read_table('ORIGINAL_REMAINING.tsv'):
        scan, line_no = int(line['scan']), int(line['line'])
        tokens = line['strip'].split()
        for i, typed in enumerate(tokens):
            slot = i + 1
            if typed.isdigit() and i and tokens[i - 1] == 'PONTO':
                section += 1
                assert int(typed) == (5 if section == 1 else section)
                kind = 'section_number'
            elif typed in {'PONTO', 'VIRGULA'}:
                kind = 'punctuation_word'
            elif typed in {'-', '='}:
                kind = 'separator'
            elif typed == 'RIOBRANCO':
                kind = 'signature'
            elif section == 0:
                if slot <= 3:
                    kind = 'service_header'
                else:
                    kind = 'body_number' if typed.isdigit() else 'body_clear'
            elif scan == 4 and line_no == 3 and 3 <= slot <= 6:
                kind = 'body_clear'
            else:
                assert re.fullmatch('[A-Z?]+', typed), (scan, line_no, slot, typed)
                kind = 'cipher'
            seq += 1
            yield dict(seq=seq, scan=scan, line=line_no, slot=slot, section=section, kind=kind,
                       printed=typed, literal=transform(typed, -1) if kind == 'cipher' else typed)
    assert section == 11


def verify_first(groups):
    frozen = {}
    for row in (HERE / 'no3-cipher.tsv').read_text(encoding='utf-8').splitlines():
        label, groups_on_row = row.split('\t')
        frozen[int(label)] = groups_on_row.split()
    replayed = collections.defaultdict(list)
    for g in groups:
        if g['scan'] == 1 and g['kind'] == 'cipher':
            replayed[g['section']].append(g['printed'])
    assert replayed == frozen


def align(wire, ref):
    """Yield minimum-edit pairs of zero-based indexes. A question mark costs one edit."""
    n, m = len(wire), len(ref)
    dp = [list(range(m + 1))]
    for i, char in enumerate(wire, 1):
        past = dp[-1]
        row = [i]
        for j, expected in enumerate(ref, 1):
            row.append(min(past[j - 1] + (char != expected), past[j] + 1, row[j - 1] + 1))
        dp.append(row)
    i, j = n, m
    out = []
    while i or j:
        if i and j and dp[i][j] == dp[i - 1][j - 1] + (wire[i - 1] != ref[j - 1]):
            out.append((i - 1, j - 1))
            i, j = i - 1, j - 1
        elif i and dp[i][j] == dp[i - 1][j] + 1:
            out.append((i - 1, None))
            i -= 1
        else:
            out.append((None, j - 1))
            j -= 1
    return out[::-1]


def streams(items, reference):
    wire = [(g['seq'], i + 1, char) for g in items if g['kind'] in LETTER_KINDS
            for i, char in enumerate(g['literal'])]
    words = re.findall(r'[^\W\d_]+', reference, re.UNICODE)
    ref = [(word_no, i + 1, char) for word_no, word in enumerate(words, 1)
           for i, char in enumerate(letters(word))]
    return wire, words, ref


def operation(actual, expected):
    if actual is None:
        return 'author_only'
    if actual == '?':
        return 'unread'
    if expected is None:
        return 'wire_only'
    return 'exact' if actual == expected else 'substitution'


def format_counts(counts):
    return ';'.join(f'{k}={counts[k]}' for k in sorted(counts))


def section_comparison(section, items, ref_text):
    wire, words, ref = streams(items, ref_text)
    # Trace from the start of each section so repeated letters favor the earlier
    # comparable text. The edit distance is unchanged by reversing both streams.
    compared_backwards = align(''.join(x[2] for x in reversed(wire)),
                              ''.join(x[2] for x in reversed(ref)))
    comparisons = [(len(wire) - 1 - w if w is not None else None,
                    len(ref) - 1 - r if r is not None else None)
                   for w, r in reversed(compared_backwards)]
    groups_data = collections.defaultdict(list)
    words_data = collections.defaultdict(list)
    counts = collections.Counter()
    edits = []
    last_w = last_r = None
    for wire_index, ref_index in comparisons:
        wseq, wpos, actual = wire[wire_index] if wire_index is not None else (None, None, None)
        rword, rpos, expected = ref[ref_index] if ref_index is not None else (None, None, None)
        op = operation(actual, expected)
        counts[op] += 1
        group_anchor = wseq or (last_w[0] if last_w else wire[0][0])
        word_anchor = rword or (last_r[0] if last_r else 1)
        point = dict(section=section, op=op, wire_seq=wseq, wire_pos=wpos, wire=actual,
                     author_word_no=rword, author_pos=rpos, author=expected,
                     group_anchor=group_anchor, word_anchor=word_anchor)
        groups_data[group_anchor].append(point)
        words_data[word_anchor].append(point)
        if op != 'exact':
            edits.append(point)
        if actual is not None:
            last_w = wseq, wpos
        if expected is not None:
            last_r = rword, rpos

    group_rows = []
    for g in items:
        points = groups_data[g['seq']]
        reference = ''.join(p['author'] or '' for p in points)
        word_nos = sorted({p['author_word_no'] for p in points if p['author_word_no'] is not None})
        word_span = ','.join(map(str, word_nos))
        changes = collections.Counter(p['op'] for p in points if p['op'] != 'exact')
        note = ''
        if g['scan'] == 2 and g['line'] == 2 and g['slot'] == 11:
            note = 'Circled NXEMF with manuscript MXHGB (EITOA) in margin.'
        if g['printed'] == 'O??K':
            note = 'Two interior signs obscured; the edition projects GRAS, hence OGOK, as a comparator conjecture.'
        group_rows.append(dict(**g, reference=reference, author_word_slots=word_span,
                               status=format_counts(changes) or ('exact' if points else 'separate'), note=note))

    word_rows = []
    for word_no, ref_word in enumerate(words, 1):
        points = words_data[word_no]
        literal = ''.join(p['wire'] or '' for p in points)
        groups = ','.join(map(str, sorted({p['group_anchor'] for p in points})))
        changes = collections.Counter(p['op'] for p in points if p['op'] != 'exact')
        word_rows.append(dict(section=section, word_no=word_no, author_word=ref_word, literal=literal,
                              seqs=groups, status=format_counts(changes) or 'exact'))
    summary = dict(section=section, cipher_groups=sum(g['kind'] == 'cipher' for g in items),
                   cipher_positions=sum(len(g['printed']) for g in items if g['kind'] == 'cipher'),
                   letters_in_comparison=len(wire), author_letters=len(ref),
                   **{k: counts[k] for k in ('exact', 'substitution', 'wire_only', 'author_only', 'unread')})
    return group_rows, word_rows, edits, summary


def diplomatic(words, groups):
    """Restore divisions from the draft while retaining the wire's punctuation."""
    lines = ['# Hague no. 3 · word-divided wire transcript', '',
             'Word divisions follow the published draft. Case and accents are supplied only for exactly aligned words.',
             'A divergent token is displayed as `[wire:… | draft:…]`. A question mark is an unread wire letter.',
             'Punctuation follows the printed PONTO and VIRGULA. Service signs and manuscript annotations are in GROUPS.tsv and ORIGINAL_MARKS.tsv.', '']
    by_section = collections.defaultdict(list)
    for w in words:
        by_section[w['section']].append(w)
    additions = collections.defaultdict(list)
    for mark in groups:
        if mark['kind'] not in {'punctuation_word', 'body_number'}:
            continue
        eligible = [w for w in by_section[mark['section']] if w['seqs']
                    and max(map(int, w['seqs'].split(','))) < mark['seq']]
        if eligible:
            last = eligible[-1]
            sign = {'PONTO': '.', 'VIRGULA': ','}.get(mark['printed'], ' ' + mark['printed'])
            additions[last['section'], last['word_no']].append(sign)
    for section, entries in by_section.items():
        heading = 'Opening' if section == 0 else f'Section {section}' if section != 1 else 'Section 1 (wire label 5)'
        forms = []
        for w in entries:
            form = w['author_word'] if w['status'] == 'exact' else f"`[wire:{w['literal'] or '∅'} | draft:{w['author_word']}]`"
            forms.append(form + ''.join(additions[section, w['word_no']]))
        lines.extend([f'## {heading}', '', ' '.join(forms), ''])
    lines.extend(['## Clear signature', '', 'RIOBRANCO', ''])
    (HERE / 'READING.md').write_text('\n'.join(lines), encoding='utf-8')


def main():
    wire = list(wire_items())
    verify_first(wire)
    references = {int(r['section']): r['text'] for r in read_table('AUTHOR_COMPARATOR.tsv')}
    assert set(references) == set(range(12))
    groups, words, edits, stats = [], [], [], []
    for section, reference in references.items():
        sg, sw, se, ss = section_comparison(section, [g for g in wire if g['section'] == section], reference)
        groups.extend(sg)
        words.extend(sw)
        edits.extend(se)
        stats.append(ss)
    assert [g['seq'] for g in groups] == list(range(1, len(wire) + 1))
    totals = {k: sum(row[k] for row in stats) for k in stats[0] if k != 'section'}
    stats.append(dict(section='total', **totals))
    known_edits = [point for point in edits if point['op'] != 'unread']
    obscured = [point for point in edits if point['op'] == 'unread']
    per_sheet = []
    for scan in range(1, 5):
        sheet = [g for g in groups if g['scan'] == scan]
        cipher = [g for g in sheet if g['kind'] == 'cipher']
        per_sheet.append(dict(scan=scan, wire_items=len(sheet), cipher_groups=len(cipher),
                              cipher_positions=sum(len(g['printed']) for g in cipher),
                              exact_groups=sum(g['status'] == 'exact' for g in cipher),
                              obscured_positions=sum(g['printed'].count('?') for g in cipher)))
    for filename, rows in [('GROUPS.tsv', groups), ('WORDS.tsv', words), ('EDITS.tsv', known_edits),
                           ('UNCERTAINTIES.tsv', obscured), ('STATS.tsv', stats), ('SHEETS.tsv', per_sheet)]:
        write_table(filename, list(rows[0]), rows)
    diplomatic(words, groups)
    print(f"{len(groups)} wire entries, {totals['cipher_groups']} cipher groups, {totals['cipher_positions']} cipher positions")
    print(f"{totals['author_letters']} comparator letters; {totals['exact']} exact aligned positions")
    print(f"{totals['substitution']} substitutions, {totals['wire_only']} wire-only, "
          f"{totals['author_only']} author-only, {totals['unread']} obscured")


if __name__ == '__main__':
    main()
