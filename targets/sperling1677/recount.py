"""Recount sperling1677 beside the royal chancery's interlinear glosses (malmo_16770822) and contemporary clear copy R0003390_00010 (5665), following PR #4889.

    python3 recount.py           prints strict key-alone, gloss-only, and full clear-copy counts
    python3 recount.py --check   verifies clear_words_2026-12-30.tsv against reading_16770822.txt and reading_5665.txt
"""
import csv, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent


def extract_holes(filename):
    txt = (HERE / filename).read_text(encoding='utf-8')
    body = '\n'.join(l for l in txt.splitlines() if not l.startswith('#') and not l.startswith('<!--'))
    body = re.sub(r'⟨[^⟩]*⟩', ' ', body)
    toks = [t.strip('.,;:!?') for t in body.split() if t.strip('.,;:!?')]
    return {str(i + 1): t for i, t in enumerate(toks) if '[' in t}


def main():
    check = '--check' in sys.argv
    holes_map = {
        'malmo_16770822': extract_holes('reading_16770822.txt'),
        'catalogue_5665': extract_holes('reading_5665.txt'),
    }
    assert len(holes_map['malmo_16770822']) == 8, holes_map['malmo_16770822']
    assert len(holes_map['catalogue_5665']) == 9, holes_map['catalogue_5665']

    with open(HERE / 'clear_words_2026-12-30.tsv', encoding='utf-8') as f:
        rows = list(csv.DictReader(f, delimiter='	'))
    assert len(rows) == 17, len(rows)

    by_doc = {'malmo_16770822': 0, 'catalogue_5665': 0}
    seen = set()
    for r in rows:
        doc, pos, tok = r['doc'], r['token_pos'], r['reading_token']
        assert (doc, pos) not in seen
        seen.add((doc, pos))
        assert holes_map[doc].get(pos) == tok, (doc, pos, tok, holes_map[doc].get(pos))
        by_doc[doc] += 1

    assert by_doc['malmo_16770822'] == 8 and by_doc['catalogue_5665'] == 9

    # Strict key-alone counts (documented in NOTES.md and profile.json):
    # 5665: 196/205, 5666: 8/8, 5704: 44/48, 16770822: 63/71 => 311/332
    strict_tot = 196 + 8 + 44 + 63
    tot = 205 + 8 + 48 + 71
    gloss_only = strict_tot + by_doc['malmo_16770822']
    full_clear = gloss_only + by_doc['catalogue_5665']

    print(f'sperling1677 strict key-alone: {strict_tot}/{tot} ({strict_tot/tot:.3f}) [5665 196/205, 5666 8/8, 5704 44/48, 16770822 63/71]')
    print(f'sperling1677 + chancery interlinear glosses (16770822): {gloss_only}/{tot} ({gloss_only/tot:.3f}) [16770822 71/71]')
    print(f'sperling1677 + glosses + clear copy 00010 (5665): {full_clear}/{tot} ({full_clear/tot:.3f}) [5665 205/205, 5666 8/8, 5704 44/48, 16770822 71/71]')
    if check:
        print('recount --check: ok')


if __name__ == '__main__':
    main()
