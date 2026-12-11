"""Apply key.tsv to the settled transcription and write decryption_musty1864.txt (one diary line per line).

    python scripts/decode.py        (from targets/musty1864)

Figures 1-9 are replaced by their letters; every other sign is kept as written ("ş" and the 2-like s are given as s).
Clock times and number figures (kind "time" or "number") are left as written. It also lists every token whose
decoding differs from the `reading` column, i.e. where the reading supplies or corrects something (marked with [ ]
in the reading). Standard library only.
"""
import csv, pathlib
HERE = pathlib.Path(__file__).resolve().parent.parent
key = {r['figure']: r['letter'] for r in csv.DictReader(open(HERE / 'key.tsv', encoding='utf-8'), delimiter='\t')}
rows = list(csv.DictReader(open(HERE / 'transcription_musty1864.tsv', encoding='utf-8'), delimiter='\t',
                           quoting=csv.QUOTE_NONE))
def dec(tok, kind):
    if kind in ('time', 'number'):
        return tok
    return ''.join(key.get(c, 's' if c == 'ş' else 'S' if c == 'Ş' else c) for c in tok)
out, cur, diffs = [], None, 0
for r in rows:
    pl = (r['page'], r['line'])
    if pl != cur:
        if cur and cur[0] != r['page']:
            out.append('')
        out.append(f"p{r['page']} l{r['line']}:")
        cur = pl
    d = dec(r['settled'], r['kind'])
    out[-1] += ' ' + d
    rd = r['reading']
    if d.lower() != rd.lower():
        diffs += 1
        print(f"p{r['page']} l{r['line']} {r['settled']} -> {d} | reading: {rd}")
(HERE / 'decryption_musty1864.txt').write_text('\n'.join(out) + '\n', encoding='utf-8')
print(f"{len(rows)} tokens; {sum(r['kind'] == 'code' for r in rows)} coded; {diffs} where the reading differs from the decoding")
