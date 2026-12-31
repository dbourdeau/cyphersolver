"""Cipher words of the ten readings: exact key output, and holes. Writes counts.json.

Holes: every <reading: key output> (counted by its words), every word with (?), and every sign group that the reading
leaves out, marked <·: key output>. Words written in clear do not count. A word sign of the sheet is one word.
"""
import json, re
import replay as R

out = {}
for rec in R.RECS:
    s = R.text(rec); holes = 0; left_out = 0
    for m in re.finditer(r'<([^<>:]*):([^<>]*)>', s):
        r = m.group(1).strip()
        n = len((m.group(2) if r in ('...', '·') else r).split())
        holes += n; left_out += n if r == '·' else 0
    words = [w for w in re.sub(r'<[^<>]*>', ' ', s).split() if re.search(r'\w', w)]
    doubt = [w for w in words if '(?)' in w]
    toks = [t for _, t in R.signs(rec)]
    skip, runs = R.cancelled(R.signs(rec), rec)
    n = len(words) + holes; ex = len(words) - len(doubt)
    out[rec] = dict(signs=sum(t != '/' for t in toks), kinds=len(set(toks) - {'/', '?'}),
                    cancelled_signs=sum(toks[i] != '/' for i in skip), cancelled_stretches=runs,
                    cipher_words=n, exact=ex, corrected_or_open=holes - left_out, left_out=left_out, doubtful=len(doubt),
                    holes=n - ex, share=round(ex / n, 4))
tot = {k: sum(v[k] for v in out.values()) for k in ('signs', 'cancelled_signs', 'cipher_words', 'exact', 'holes', 'doubtful')}
tot['share'] = round(tot['exact'] / tot['cipher_words'], 4)
out['all'] = tot
if __name__ == '__main__':
    (R.HERE / 'counts.json').write_text(json.dumps(out, indent=1) + '\n', encoding='utf-8', newline='\n')
    for r, v in out.items():
        print(r, v)
