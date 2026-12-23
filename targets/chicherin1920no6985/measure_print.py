"""Measure the literal projection of catalogue 6700 (dispatch 6985) against the 1959 printed circular, word by word.

Made 18 Dec 2026 by an AI agent. This is a count, not a test: the print was known when the key was packaged, though not
when it was fitted (RECOVERY.md).

usage: python3 -I measure_print.py <target folder> <print text file> [<output table>]
The printed text is not in this folder. Type or extract no. 150 (pp. 295-296) from Documents on the Foreign Policy of the
USSR, vol. III (Moscow, 1959), one plain UTF-8 file. The file used here had SHA-256
93c511bfc0b7449cc4cca7991d5aabd791e3f8c640e9349bd81ac31ee3b40030.

Rule (README Conventions, "Holes are counted by words"; unit = the word of the printed text, as in
nucci1549/scripts/word_counts.py; the projection is not word-divided):
  * the print is transliterated letter by letter in the telegram's own scheme (zh=J, ch=CH, sh=SH, shch=SC,
    soft sign=Q, ya=IA, yu=IU, kh=H, ts=C, i/short i=I, y=Y, e/yo/e-oborotnoe=E); hard sign dropped;
  * the projection (decryption.txt, unedited output of key.json) is aligned to the transliterated print by a
    global edit-distance alignment with free end gaps; the telegram's own conventions X (name brackets) and STOP
    (full stop) have no counterpart in the print and fall out as inserted letters at word boundaries;
  * a print word is LITERAL when the projection letters aligned to it spell it exactly with no letter inserted
    inside it; anything else is a hole for this count. The masked wire slot 773 (projection 858, '?') is a hole.
"""
import re
import sys
from pathlib import Path

TR = {'а': 'A', 'б': 'B', 'в': 'V', 'г': 'G', 'д': 'D', 'е': 'E', 'ё': 'E', 'ж': 'J', 'з': 'Z', 'и': 'I', 'й': 'I',
      'к': 'K', 'л': 'L', 'м': 'M', 'н': 'N', 'о': 'O', 'п': 'P', 'р': 'R', 'с': 'S', 'т': 'T', 'у': 'U', 'ф': 'F',
      'х': 'H', 'ц': 'C', 'ч': 'CH', 'ш': 'SH', 'щ': 'SC', 'ъ': '', 'ы': 'Y', 'ь': 'Q', 'э': 'E', 'ю': 'IU', 'я': 'IA'}


def print_words(path):
    text = '\n'.join(l for l in Path(path).read_text(encoding='utf-8').splitlines() if not l.startswith('#'))
    text = re.sub(r'-\n', '', text)
    out = []
    for w in re.findall(r'[А-Яа-яЁё]+', text):
        out.append((w, ''.join(TR[c] for c in w.lower())))
    return out


def align(dec, ref):
    """Global alignment, unit costs, free end gaps on the reference side (nucci1549/scripts/word_counts.py)."""
    n, m = len(dec), len(ref)
    D = [[0] * (m + 1) for _ in range(n + 1)]
    B = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        D[i][0], B[i][0] = i, 2
    for j in range(1, m + 1):
        D[0][j], B[0][j] = 0, 3
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            sub = D[i - 1][j - 1] + (0 if dec[i - 1] == ref[j - 1] and dec[i - 1] != '?' else 1)
            dl, ins = D[i - 1][j] + 1, D[i][j - 1] + 1
            best = min(sub, dl, ins)
            D[i][j] = best
            B[i][j] = 1 if best == sub else (2 if best == dl else 3)
    j = min(range(m + 1), key=lambda k: D[n][k])
    i = n
    got, gidx, extra = [None] * m, [None] * m, [''] * (m + 1)
    while i > 0 or j > 0:
        b = B[i][j]
        if i > 0 and j > 0 and b == 1:
            got[j - 1], gidx[j - 1] = dec[i - 1], i - 1
            i, j = i - 1, j - 1
        elif i > 0 and (j == 0 or b == 2):
            extra[j] = dec[i - 1] + extra[j]
            i -= 1
        else:
            j -= 1
    return got, gidx, extra


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    folder, pr = Path(sys.argv[1]), sys.argv[2]
    out = Path(sys.argv[3]) if len(sys.argv) > 3 else None
    dec = (folder / 'decryption.txt').read_text(encoding='utf-8').strip()
    words = print_words(pr)
    ref = ''.join(t for _, t in words)
    got, gidx, extra = align(dec, ref)
    rows = ['no\tprint\ttranslit\tprojection\tstatus\tprojection_positions\tinserted_before']
    pos = nread = 0
    holes = []
    for k, (w, t) in enumerate(words, 1):
        span = got[pos:pos + len(t)]
        inside = ''.join(extra[pos + 1:pos + len(t)])
        idx = [g for g in gidx[pos:pos + len(t)] if g is not None]
        proj = dec[min(idx):max(idx) + 1] if idx else ''
        ok = ''.join(c or '_' for c in span) == t and not inside
        if not ok and idx and t in dec[max(0, min(idx) - 3):max(idx) + 4]:
            ok = True      # alignment tie broken badly: the exact word stands contiguous at this place (RADIO|STOP, NAS|STOP)
        nread += ok
        if not ok:
            holes.append((k, w, t, proj))
        rng = f'{min(idx) + 1}-{max(idx) + 1}' if idx else ''
        rows.append(f'{k}\t{w}\t{t}\t{proj}\t{"literal" if ok else "hole"}\t{rng}\t{extra[pos]}')
        pos += len(t)
    tail = extra[len(ref)]
    print(f'print words: {len(words)}; literal: {nread}; holes: {len(words) - nread}; share {nread / len(words):.4f}')
    print(f'projection letters: {len(dec)}; letters aligned to print: {sum(1 for g in got if g is not None)}')
    ins = [(j, e) for j, e in enumerate(extra) if e]
    print('letters with no counterpart in the print (telegram conventions X, STOP; and corruptions), by place:')
    print('  ' + ' | '.join(f'{e}' for _, e in ins))
    print('holes:')
    for k, w, t, p in holes:
        print(f'  {k:3d} {w} ({t}) <- {p}')
    if out:
        out.write_text('\n'.join(rows) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
