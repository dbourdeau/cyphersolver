"""corrected_transcription_p191_194.txt = blind transcriptions of pp. 191-194 + corrections_after_blind.tsv + the clear opening
lines (from pp191_198_transcription.txt), in page order, with the number each line has in the existing file ('none' = missing there).
decode_v2.txt = the same lines with key_proposal_v2.tsv. (x) = letter from a doubtful sign, _ = blot, ~ = lost in the fold.
Run: python -I -B corrected.py"""
import pathlib, re
H = pathlib.Path(__file__).resolve().parent
rd = lambda f: [l.split('\t') for l in (H / f).read_text(encoding='utf-8').splitlines()[1:]]
KEY = {r[0]: r[2] for r in rd('key_proposal_v2.tsv')}
KEY.update({'8': 'a', 'lam': 's', 'wb': 's', '/': '', 'i': '?'})
M = {r[0]: r[1] for f in ('line_map.tsv', 'heldout_line_map.tsv') for r in rd(f)}
FIX = {(r[0], int(r[1])): r for r in rd('corrections_after_blind.tsv')}
def lines():
    for l in (H.parent / 'main_files_before_2026-12-25/pp191_198_transcription.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'(p191\.0\d) \{(.*)\}$', l)
        if m: yield 'p191.c' + m[1][-1], m[1], '|' + m[2] + '|'
    for p in ('191', '192', '193', '194'):
        for l in (H / f'blind_transcription_p{p}.txt').read_text(encoding='utf-8').splitlines():
            i, r = l.split(' ', 1); t = []
            for part in re.split(r'(\|[^|]*\|)', r): t += [part] if part.startswith('|') else part.split()
            for (k, n), c in FIX.items():
                if k == i: assert t[n - 1].rstrip('?') == c[2], (i, n, t[n - 1]); t[n - 1] = c[3]
            q = f"p191.{int(i[5:]) + 9:02d}" if p == '191' else i
            yield i, M.get(q, 'p193.44'), ' '.join(t)
def dec(r):
    o = []
    for part in re.split(r'(\|[^|]*\|)', r):
        if part.startswith('|'): o.append(f" <{part.strip('|')}> "); continue
        for t in part.split():
            b = t.replace('^', '')
            if b in ('X', 'X?', '?'): o.append('_')
            elif b == '~': o.append('~')
            elif b.endswith('?'): o.append(f"({KEY.get(b[:-1], '?')})")
            else: o.append(KEY[b])
    return re.sub(' +', ' ', ''.join(o)).strip()
if __name__ == '__main__':
    L = list(lines())
    (H / 'corrected_transcription_p191_194.txt').write_text('# line on the page / line in pp191_198_transcription.txt / own signs (signlist_v2.txt; cb = curl over a box, new on p. 193)\n'
        + ''.join(f'{i}\t{m}\t{r}\n' for i, m, r in L), encoding='utf-8', newline='\n')
    (H / 'decode_v2.txt').write_text(''.join(f'{i} {dec(r)}\n' for i, m, r in L), encoding='utf-8', newline='\n')
    print(len(L), 'lines;', sum(m == 'none' for _, m, _ in L), 'missing in the existing file')
