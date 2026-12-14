"""Apply Kvant's blind key (resultat.json 'nyckel') to his corpus D, page by page, in file order.
Output: per page, the decoded letter stream of each cipher run (consecutive CH rows), with the clerk's
gloss words collected for the same run. Unsure groups ('37?') are decoded as their digits; '??' -> '_';
numbers with no key value -> '[n]'."""
import json, re, sys, glob, os
DEP = os.path.join(os.path.dirname(__file__), '../../../research/kvant_zenodo_2026-12-05/lilliecrona1657')
key = json.load(open(os.path.join(DEP, 'resultat.json')))['nyckel']
def dec(tok):
    t = tok.strip()
    d = re.sub(r'[^0-9]', '', t)
    if not d: return '_'
    return key.get(str(int(d)), '[%s]' % d)
runs = []
for f in sorted(glob.glob(os.path.join(DEP, 'D_corpus/D/*.tsv'))):
    page = os.path.basename(f)[:3]
    cur = None
    for line in open(f, encoding='utf-8').read().splitlines()[1:]:
        p = line.split('\t') + ['', '', '', '']
        row, typ, tal, tolk = p[:4]
        if typ == 'CH':
            if cur is None:
                cur = {'page': page, 'row': row, 'tok': [], 'gloss': []}
                runs.append(cur)
            cur['tok'].append(tal)
            if tolk and tolk != '^': cur['gloss'].append(tolk)
        else:
            cur = None
if __name__ == '__main__':
    for r in runs:
        print('%s r%s n=%d' % (r['page'], r['row'], len(r['tok'])))
        print('  D:', ''.join(dec(t) for t in r['tok']))
        if r['gloss']: print('  G:', ' '.join(r['gloss']))
