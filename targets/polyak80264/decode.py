"""Replay the key of this folder on its typed transcription (PR review of ##2526 and #2527, 17 Dec 2026).

Usage: python targets/polyak80264/decode.py
For each document in key.tsv: remove the indicator group from the typed groups, undo the three rank rows (last row
first), print the decryption, compare it with the contributor's literal output in decryption*.txt, and encrypt that
output again with the rows (first row first) to check that it gives back the typed body. Written for this repository
from the issue text: plain Python, no solver, nothing taken from the contributor's replay folder.
"""
import pathlib, re, sys

here = pathlib.Path(__file__).parent


def enc_stage(txt, ranks):
    n = len(ranks)
    rows = [txt[i:i + n] for i in range(0, len(txt), n)]
    out = ''
    for c in sorted(range(n), key=lambda c: ranks[c]):
        out += ''.join(r[c] for r in rows if c < len(r))
    return out


def dec_stage(txt, ranks):
    n = len(ranks)
    full, rest = divmod(len(txt), n)
    # column lengths: the last row is short on the right
    lens = [full + (1 if c < rest else 0) for c in range(n)]
    cols, pos = {}, 0
    for c in sorted(range(n), key=lambda c: ranks[c]):
        cols[c] = txt[pos:pos + lens[c]]
        pos += lens[c]
    out = ''
    for r in range(full + (1 if rest else 0)):
        out += ''.join(cols[c][r] for c in range(n) if r < len(cols[c]))
    return out


def load_key():
    docs = {}
    for l in (here / 'key.tsv').read_text(encoding='utf-8').splitlines():
        if l.startswith('#') or not l.strip():
            continue
        doc, what, *val = l.split('\t')
        d = docs.setdefault(doc, {'rows': {}})
        if what == 'indicator_group':
            d['group'], d['ind'] = int(val[0]), val[1]
        elif what.startswith('row'):
            d['rows'][int(what[3:])] = [int(x) for x in val[0].split()]
    return docs


def suffix(doc, docs):
    return '' if len(docs) == 1 else '_' + doc.split('/')[0]


def main():
    ok = True
    docs = load_key()
    for doc, d in docs.items():
        sfx = suffix(doc, docs)
        groups = []
        for l in (here / f'transcription{sfx}.txt').read_text(encoding='utf-8').splitlines():
            m = re.match(r'C\d\d\s+(.*)', l)
            if m:
                groups += m.group(1).split()
        assert groups[d['group'] - 1] == d['ind'], 'indicator group not where key.tsv says'
        body = ''.join(groups[:d['group'] - 1] + groups[d['group']:])
        rows = d['rows']
        plain = body
        for k in (3, 2, 1):
            plain = dec_stage(plain, rows[k])
        want = ''.join(l[5:].strip() for l in (here / f'decryption{sfx}.txt').read_text(encoding='utf-8').splitlines()
                       if re.match(r'D\d{3} ', l))
        again = plain
        for k in (1, 2, 3):
            again = enc_stage(again, rows[k])
        same, back = plain == want, again == body
        ok &= same and back
        print(f'{doc}: {len(groups)} groups, {len(body)} body letters, widths {[len(rows[k]) for k in (1, 2, 3)]}; '
              f'decryption equals decryption{sfx}.txt: {same}; re-encryption gives the typed body: {back}')
        for i, s in enumerate(range(0, len(plain), 60)):
            print(f'  D{s + 1:03d}  {plain[s:s + 60]}')
    sys.exit(0 if ok else 1)


main()
