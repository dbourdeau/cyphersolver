"""Check this folder: every code word of key.tsv stands in its telegram, and compare the values with the other tables of
limantour1905. Prints the counts; exit 1 on a code word missing from its telegram or a changed count."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
UP = HERE.parent


def table(p):
    rows = [l.split('\t') for l in p.read_text(encoding='utf-8').splitlines() if '\t' in l and not l.startswith('#')]
    return [dict(zip(rows[0], r)) for r in rows[1:]]


key, tel = table(HERE / 'key.tsv'), table(HERE / 'transcriptions.tsv')
text = {t['telegram_id'].replace('CDLIV.2a.', ''): t['cipher_verbatim'].lower().split() for t in tel}
bad = [(r['code_word'], w) for r in key for w in r['telegram'].split(',') if w in text and r['code_word'] not in text[w]]
others = {}
for name, k in (('key_frozen.tsv', 'code'), ('key.tsv', 'code'), ('speyer1905_06/key.tsv', 'code_word')):
    others[name] = {r[k].lower() for r in table(UP / name)}
t04 = {r['code'].lower() for r in table(UP / 'speyer1904/table_1904.tsv')}
known = set().union(*others.values())
new = [r['code_word'] for r in key if r['status'].startswith('NEW')]
counts = (len(key), len(new), len([c for c in new if c not in known]), len([c for c in new if c not in known | t04]), len([r for r in key if r['code_word'] in t04]))
print('code words %d, marked new %d, not in the 1905-06 tables %d, nor in the 1904 table %d; also in the 1904 table %d' % counts)
print('missing from their telegram:', bad or 'none')
sys.exit(0 if not bad and counts == (62, 41, 41, 35, 14) else 1)
