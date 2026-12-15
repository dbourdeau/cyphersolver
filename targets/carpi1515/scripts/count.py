"""Count the reading (reading/reading_carpi1515.md) and the decryption (decryption_groups.tsv).
Words: the Latin of the two tables, a word broken over a line end ('ini-' / '-micus') counted once, '[sic...]' notes
dropped. A word is
  hole     - a {...} group (one unread word each), or a <...> code sign (identified from print only, counted as a hole
             in the strict share);
  marked   - it holds a [x] or [-x] mark (a departure or a supplied letter); a hole in the strict share;
  read     - everything else, including (x) expansions of written abbreviations.
usage: python3 scripts/count.py"""
import re, csv
from pathlib import Path
T = Path(__file__).resolve().parent.parent
txt = (T / 'reading' / 'reading_carpi1515.md').read_text(encoding='utf8')
res = {}
for page in ('106r', '106v'):
    sec = txt.split('## fol. ' + page)[1].split('\n## ')[0]
    rows = [l.split('|')[2].strip() for l in sec.splitlines() if re.match(r'\|\s*\d+\s*\|', l)]
    s = ' '.join(rows)
    s = re.sub(r'\[sic(:[^\]]*)?\]', ' ', s)
    s = re.sub(r'\{[^}]*\}', ' {HOLE} ', s)
    s = re.sub(r'-\s+-', '', s)          # word broken over the line end
    words = s.split()
    holes = [w for w in words if w == '{HOLE}']
    codes = [w for w in words if w.startswith('<')]
    marked = [w for w in words if re.search(r'\[-?[a-z]+\]', w)]
    res[page] = dict(words=len(words), holes=len(holes), codes=len(codes), marked=len(marked),
                     marks=sum(len(re.findall(r'\[-?[a-z]+\]', w)) for w in marked), marked_words=marked)
tot = {k: res['106r'][k] + res['106v'][k] for k in ('words', 'holes', 'codes', 'marked', 'marks')}
for p, r in list(res.items()) + [('total', tot)]:
    strict = (r['words'] - r['holes'] - r['codes'] - r['marked']) / r['words']
    loose = (r['words'] - r['holes'] - r['codes']) / r['words']
    print(f"{p}: words {r['words']}; unread code/figure groups {r['holes']}; code signs from print {r['codes']}; "
          f"words with a departure or supplied letter {r['marked']} ({r['marks']} marks); "
          f"read share strict {strict:.3f} (marked words and code signs as holes), with marked words read {loose:.3f}")
    if 'marked_words' in r: print('   marked:', ' '.join(r['marked_words']))
n = u = 0
for r in csv.DictReader(open(T / 'decryption_groups.tsv', encoding='utf8'), delimiter='\t'):
    n += len(r['tokens'].split()) - sum(1 for t in r['tokens'].split() if t in '.:/'); u += int(r['unvalued_tokens'])
print(f'decryption: sign tokens {n}, of which with no value in the key {u}')
