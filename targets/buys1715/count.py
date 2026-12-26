"""Count the word numbers that key.tsv gives, letter by letter.

corrections.tsv lists every word number (n = its place in the letter) that the key does not give rightly as it stands:
  mark    the mark on the sheet is missing or misplaced; the clear copy of the time shows which mark was meant
  wrong   the sheet's number gives another word than the clear copy
  cut     lost in the binding, or not to be divided
  chosen  (letters to Heinsius) the print shows no mark; the mark was chosen by the sense
Every other word number counts as given. The script checks that the list fits the transcription and the key, and that the words stand in [ ] in the reading.
Letter signs are counted apart: how many have a value, and how many have it from another document than the letter itself.

  python targets/buys1715/count.py
"""
import csv, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.dont_write_bytecode = True
import decode as d


def corrections():
    with open(HERE / 'corrections.tsv', encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))


def rows(doc):
    """[(n, sheet, key value, correction or None)] for the word numbers of one letter"""
    c = {int(r['n']): r for r in corrections() if r['doc'] == doc}
    w = [(t, v) for _, k, t, v, _ in d.tokens(doc) if k == 'word']
    out = [(i, t, v, c.pop(i, None)) for i, (t, v) in enumerate(w, 1)]
    assert not c, (doc, 'correction without a number', c)
    return out


if __name__ == '__main__':
    words, tables, source = d.key()
    print('letter\tword numbers\tgiven\tshare\tmark\twrong\tcut\tchosen\tletter signs\twith a value\tvalue from another document')
    tot = [0] * 9
    for doc in d.DOCS:
        reading = (HERE / (doc + '_reading.md')).read_text(encoding='utf-8')
        cls = dict.fromkeys(('mark', 'wrong', 'cut', 'chosen'), 0)
        R = rows(doc)
        for n, t, v, c in R:
            if c is None:
                assert v, (doc, n, t, 'no value and not in corrections.tsv')
                continue
            assert c['sheet'] == t, (doc, n, t, c['sheet'])
            assert '[%s]' % c['word'] in reading, (doc, n, c['word'], 'not marked in the reading')
            if c['class'] in ('mark', 'chosen'):
                assert words[c['number_meant']] == c['word'], (doc, n)
            if c['class'] == 'wrong':
                assert v and c['number_meant'] in words, (doc, n)
            cls[c['class']] += 1
        L = [(t, v, tab) for _, k, t, v, tab in d.tokens(doc) if k == 'letter']
        given = len(R) - sum(cls.values())
        r = [len(R), given] + list(cls.values()) + [len(L), sum(bool(v) for _, v, _ in L), sum(bool(v) and source[tab, d.bare(t)] != doc for t, v, tab in L)]
        print(doc, r[0], r[1], '%.3f' % (given / len(R)), *r[2:], sep='\t')
        if not doc.endswith('heinsius'):
            tot = [a + b for a, b in zip(tot, r)]
    print('seven letters to Fagel', tot[0], tot[1], '%.3f' % (tot[1] / tot[0]), *tot[2:], sep='\t')
