"""Decode PT/MPR/AAJA/CX257/0039 (record 132177) with the Aug-Sep 1911 Interior Ministry rule.
    python decode.py            write decryption.txt
    python decode.py --check    verify rule against key.tsv and decryption.txt, and print counts

Rule (Diccionario Cryptographico, Lisbon, 1890; Google Books zNuWr_gIfCoC):
    For a five-digit group d1 d2 d3 d4 d5:
        row          = 10 * d5 + d1
        d4d3         = 10 * d4 + d3
        seq_page     = 4 * d4d3 + OFF[d2]
        printed_page = seq_page if seq_page <= 214 else seq_page + 2
    where OFF = {1: -38, 3: -37, 7: -36, 9: -35, 2: 69, 4: 70, 6: 71, 8: 72}.
    Printed pages 215-216 are unnumbered divider leaves between words (pp. 1-214) and places (pp. 217-238).

Nothing is silently corrected: 48734 gives p. 222 r. 44 ("Chemnitz") literally, which is kept in OPEN
because it is almost certainly a one-digit slip (d3: 7 -> 8) for 48834 (p. 226 r. 44, "Horta").
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OFF = {1: -38, 3: -37, 7: -36, 9: -35, 2: 69, 4: 70, 6: 71, 8: 72}
OPEN = {'48734'}


def rule(g):
    if not re.fullmatch(r'\d{5}', g):
        return None
    d = [int(c) for c in g]
    if d[1] not in OFF:
        return None
    seq = 4 * (10 * d[3] + d[2]) + OFF[d[1]]
    if not (1 <= seq <= 236):
        return None
    page = seq if seq <= 214 else seq + 2
    row = 10 * d[4] + d[0]
    return (page, row)


def load_key():
    key = {}
    for line in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
        if line and line[:5].isdigit():
            g, p, r, w, status, note = line.split('\t')
            assert rule(g) == (int(p), int(r)), f'Rule mismatch for {g}: {rule(g)} != ({p}, {r})'
            key[g] = w
    return key


def main():
    check = '--check' in sys.argv
    key = load_key()
    # Verify probable one-digit correction coordinate separately
    assert rule('48834') == (226, 44)
    body = [l for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines() if not l.startswith('#')]
    text = '\n'.join(body)
    groups = re.findall(r'\b\d{5}\b', text)
    n_read = sum(g in key and g not in OPEN for g in groups)
    header = '# key.tsv applied by decode.py to transcription.txt. {entry of the book}; [?group] = open (strict count).\n'
    out = header + re.sub(
        r'\b(\d{5})\b',
        lambda m: '{%s}' % key[m[1]] if m[1] in key and m[1] not in OPEN else '[?%s]' % m[1],
        text,
    ) + '\n'
    dec_path = HERE / 'decryption.txt'
    if check:
        ok = dec_path.read_text(encoding='utf-8') == out
        print(f'horta1911: {n_read} of {len(groups)} groups read strictly ({n_read/len(groups):.3f}); matches file: {ok}')
        sys.exit(0 if ok else 1)
    dec_path.write_text(out, encoding='utf-8', newline='\n')
    print(f'Wrote decryption.txt: {n_read} of {len(groups)} groups read strictly ({n_read/len(groups):.3f})')


if __name__ == '__main__':
    main()
