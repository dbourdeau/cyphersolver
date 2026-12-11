"""Write texts/decryption_*.txt: the key file applied group by group to the contributor's transcription.

    python targets/lillieroot1694/replay/make_texts.py

Key: contributor_kvant/nyckel_1694.tsv (kod, typ, varde). A null prints '-', a group with no value in the key
'[n]'. Where the key gives alternatives ('kunde / [händelse]') or a note ('mottaga (del)'), the first value is
printed without the note. A '?' in the transcription (an uncertain group) is kept on the group number.
Nothing is corrected.
"""
import os, re, csv

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = os.path.join(HERE, 'contributor_kvant')


def key():
    out = {}
    for r in csv.DictReader(open(os.path.join(K, 'nyckel_1694.tsv'), encoding='utf8'), delimiter='\t'):
        v = r['varde'].strip()
        if r['typ'] == 'blindtal':
            out[r['kod']] = ''
            continue
        v = v.split(' / ')[0]
        v = re.sub(r'\s*\([^)]*\)', '', v).strip()
        out[r['kod']] = v
    return out


def value(k, t):
    n = t.rstrip('?')
    if n not in k:
        return None
    return k[n]


def lines(page):
    for r in csv.DictReader(open(os.path.join(K, 'D', page + '.tsv'), encoding='utf8'), delimiter='\t'):
        yield r['rad'], r['punkt'], r['tal'].split()


def show(k, t):
    v = value(k, t)
    if v is None:
        return '[%s]' % t
    return v if v else '-'


def main():
    k = key()
    with open(os.path.join(HERE, 'texts', 'decryption_dutch_items.txt'), 'w', encoding='utf8') as f:
        f.write('# Key nyckel_1694.tsv applied to the transcription of 00322L, 00322R, 00323L and 00324 (items 1-21),\n'
                '# group by group, nothing corrected. "-" null, [n] no value in the key, ? an uncertain group.\n')
        for page in ('322_L', '322_R', '323_L', '324'):
            f.write('\n## %s\n' % page.replace('_', ''))
            for rad, punkt, toks in lines(page):
                f.write('%s (item %s): %s\n' % (rad, punkt, ' '.join(show(k, t) for t in toks)))
    with open(os.path.join(HERE, 'texts', 'decryption_00323R.txt'), 'w', encoding='utf8') as f:
        f.write('# Key nyckel_1694.tsv applied to the transcription of 00323R, group by group, nothing corrected.\n'
                '# "-" null, [n] no value in the key (read from the writer\'s gloss in the reading), ? an uncertain group.\n\n')
        for rad, punkt, toks in lines('323_R'):
            f.write('%s: %s\n' % (rad, ' '.join(show(k, t) for t in toks)))


if __name__ == '__main__':
    main()
