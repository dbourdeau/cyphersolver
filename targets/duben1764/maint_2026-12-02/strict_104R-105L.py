"""Strict word count of 104R-105L against the 6 Mar 1764 clear from 103L.08 ("cet ocasion") to 103R.13 ("Ses promesses").

usage (from targets/duben1764/):  python3 -I maint_2026-12-02/strict_104R-105L.py [--json out.json]

Maintainers' check of 2 Dec 2026 (issue #1160): 104R-105L is the cipher of the rest of the 6 Mar 1764 letter. It reuses,
unchanged, the functions of sysA_1616/close1616/scripts/strict_align.py (the count of 101R-102L against 102R.01-103L.08):
the same witness parsing, the same monotone alignment and the same word classes (sure / probable / restored). Only the
inputs differ: cipher sysA_1616/letter104/c104R-105L_merged.txt, key key_c02 (frozen 17 Nov 2026), witness the clear words
from "cet" in 103L.08 to the end of 103R.13, end of the witness not free. Groups below 100 and groups with an empty value
in key_c02 are nulls and dropped. Nothing is tuned on the result.
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'sysA_1616', 'close1616', 'scripts'))
import strict_align as S  # noqa: E402


def main():
    out_json = sys.argv[sys.argv.index('--json') + 1] if '--json' in sys.argv else None
    key = {g: (v[0] if v else '') for g, v in json.load(open('sysA_1616/keyc02/key_c02.json')).items()}
    words = S.clear_words_1764('tx/p1764-03-06.txt')
    start = next(i for i, w in enumerate(words) if w['line'] == '103L.08' and S.norm(w['w']) == 'cet')
    words = words[start:]
    assert words[-1]['line'] == '103R.13', words[-1]
    groups = S.cipher_groups('sysA_1616/letter104/c104R-105L_merged.txt', False)
    groups = [g for g in groups if g['g'] == '???' or (int(g['g']) >= 100 and key.get(g['g'], None) != '')]
    vals = [S.norm(key[g['g']]) if key.get(g['g']) else None for g in groups]
    clear, wpos = '', []
    for w in words:
        n = S.norm(w['w'])
        wpos.append((len(clear), len(clear) + len(n)))
        clear += n
    ends = {b for w, (a, b) in zip(words, wpos) if S.norm(w['w']) in S.ELIDED}
    spans, owner, end, cost = S.align(vals, clear, False, ends)
    res, counts = [], {}
    for w, (a, b) in zip(words, wpos):
        own = owner[a:b]
        kinds = [o[1] if o else 'none' for o in own]
        gi = sorted({o[0] for o in own if o})
        if all(k in ('exact', 'conv') for k in kinds):
            cls = 'sure'
        elif any(k == 'mis' for k in kinds):
            cls = 'probable'
        else:
            cls = 'restored'
        counts[cls] = counts.get(cls, 0) + 1
        res.append({'w': w['w'], 'line': w['line'], 'class': cls,
                    'groups': [groups[g]['g'] + ('?' if groups[g]['doubt'] else '') for g in gi]})
    summary = {'cipher': '104R-105L', 'witness': '103L.08 (cet) - 103R.13', 'key': 'key_c02', 'groups': len(groups),
               'groups_without_value': sum(v is None for v in vals), 'witness_words': len(words),
               'witness_letters': len(clear), 'aligned_to': end, 'cost': round(cost, 2), 'counts': counts}
    print(json.dumps(summary, ensure_ascii=False))
    if out_json:
        json.dump({'summary': summary, 'words': res}, open(out_json, 'w'), ensure_ascii=False, indent=0)


if __name__ == '__main__':
    main()
