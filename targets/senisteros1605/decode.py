"""Apply key.tsv to the cipher words of transcription.txt, nothing corrected -> decryption.txt.  python decode.py"""
import re
from pathlib import Path
H = Path(__file__).resolve().parent
NUMBERS = {('1', 2, '22'), ('8', 4, '96'), ('10 left', 24, 'i3'), ('11', 3, '605'), ('11', 3, '23')}      # figures that are numbers


def is_cipher(page, line, tok):
    t = re.sub(r'[\^\u2039\u203a,.;:]', '', tok)
    return (page, line, t) not in NUMBERS and bool(re.search('[23478]', t)) and t not in ('800',)


def main():
    key = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[2:])
    out, page = ['# key.tsv on the cipher words of transcription.txt, nothing corrected; clear words as they stand.'], ''
    for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        m = re.match(r'\[scan (.+)\]', l)
        n = re.match(r'(\d+) (.*)', l)
        if m:
            page = m.group(1); out += ['', l]
        elif n:
            i = int(n.group(1))
            out.append(n.group(1) + ' ' + ' '.join(
                ''.join(key.get(c, c) for c in t) if is_cipher(page, i, t) else t for t in n.group(2).split(' ')))
        elif page:
            out.append(l)
    (H / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')


if __name__ == '__main__':
    main()
