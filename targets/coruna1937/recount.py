"""Recount coruna1937 beside the 1937 civil governor's office clear copy (32551-117), following PR #4889.

    python3 recount.py           prints strict key-alone and clear-copy counts
    python3 recount.py --check   verifies every entry in clear_words_2026-12-30.tsv against reading.md, alignment.tsv, and COUNTS.json
"""
import csv, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent


def main():
    check = '--check' in sys.argv
    counts = json.loads((HERE / 'COUNTS.json').read_text(encoding='utf-8'))
    reading_txt = (HERE / 'reading.md').read_text(encoding='utf-8')
    words = [w for run in re.findall(r'⟨(.*?)⟩', reading_txt, re.S) for w in run.split()]
    assert len(words) == counts['cipher_words'] == 21, (len(words), counts['cipher_words'])

    holes_by_idx = {i: w for i, w in enumerate(words, 1) if '[' in w}
    assert len(holes_by_idx) == counts['holes'] == 5, holes_by_idx

    with open(HERE / 'alignment.tsv', encoding='utf-8') as f:
        align_no = [r for r in csv.DictReader(f, delimiter='	') if r['by_key'] == 'no']
    assert len(align_no) == 5, len(align_no)

    with open(HERE / 'clear_words_2026-12-30.tsv', encoding='utf-8') as f:
        rows = list(csv.DictReader(f, delimiter='	'))
    assert len(rows) == 5, len(rows)

    seen = set()
    for r, al in zip(rows, align_no):
        idx = int(r['word_n'])
        assert idx in holes_by_idx and idx not in seen, (idx, r)
        seen.add(idx)
        assert holes_by_idx[idx] == r['reading_token'], (holes_by_idx[idx], r['reading_token'])
        assert al['number'] == r['number'] and al['place_in_key_word'] == r['place_in_key_word'], (al, r)
        assert al['key_letter'] == r['key_letter'] and al['reading'] == r['expected_letter'], (al, r)

    strict_read = counts['by_key']
    total = counts['cipher_words']
    clear_read = strict_read + len(rows)
    without_sesenta = clear_read - counts.get('by_key_but_office_copy_differs', 0)

    print(f'coruna1937 strict key-alone: {strict_read}/{total} ({strict_read/total:.3f}), {counts["holes"]} holes')
    print(f'coruna1937 with 1937 office clear copy (32551-117): {clear_read}/{total} ({clear_read/total:.3f}), 0 holes')
    print(f'coruna1937 setting aside disputed sesenta/setenta: {without_sesenta}/{total} ({without_sesenta/total:.3f})')
    if check:
        print('recount --check: ok')


if __name__ == '__main__':
    main()
