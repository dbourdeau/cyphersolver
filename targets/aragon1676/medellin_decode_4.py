"""Apply medellin_key.tsv to medellin_transcription_4.txt (twelve letters of 1675-1677 and f. 660r). Standard library only. Writes medellin_decryption_4.txt.
Nothing is corrected. (x) = value of a sign marked doubtful; … = lost in the fold; clear words stand between « »."""
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent


def key():
    return {r.split('\t')[0]: r.split('\t')[1] for r in (H / 'medellin_key.tsv').read_text(encoding='utf-8').splitlines()[1:]}


def letters():
    """-> [(letter, [(line, [(sign, value, sure)])])]; value None = lost in the fold, sign None = clear text."""
    K, out = key(), []
    for l in (H / 'medellin_transcription_4.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'# (?:Letter|Paper) (\d+)', l)
        if m:
            out.append((m[1], []))
        if l.startswith('#') or not l:
            continue
        line, ct = l.split('\t')
        row = []
        for t in re.findall(r'«[^»]*»|\S+', ct):
            u = t.rstrip('?')
            if t[0] == '«':
                row.append((None, t, True))
            elif t == '…':
                row.append((t, None, False))
            elif u == 'xe':
                rows = [row] + [r for _, r in reversed(out[-1][1])]
                r = next((r for r in rows if r), None)
                while r and r[-1][1] == '':
                    r.pop()
                if r:
                    r.pop()
            elif u != 'p.':
                row.append((u, K[u].replace('.', ''), t == u))
        out[-1][1].append((line, row))
    return out


if __name__ == '__main__':
    L = ['# Output of medellin_key.tsv on medellin_transcription_4.txt, not corrected. … = lost in the fold; (x) = value of a doubtful sign; « » = clear.']
    for n, rows in letters():
        L.append(f'# Letter {n}')
        L += [a + '\t' + ''.join(f' {s[1]} ' if s[0] is None else '…' if s[1] is None else s[1] if s[2] else f'({s[1]})' for s in r).strip() for a, r in rows]
    (H / 'medellin_decryption_4.txt').write_text('\n'.join(L) + '\n', encoding='utf-8', newline='\n')
    print(len(L), 'lines')
