"""Apply key.tsv to transcription.txt, nothing corrected -> decryption.txt.  python decode.py
"." = stop or filler, "?" = no value, "x?" = a guess, [[ ]] = written twice by the clerk."""
import re
from pathlib import Path
H = Path(__file__).resolve().parent


def key():
    k = {}
    for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines():
        f = l.split('\t')
        if f[0].isdigit():
            k[f[0]] = (f[1], f[2])
    return k


def main():
    k = key()
    out = ['# key.tsv on transcription.txt, nothing corrected. "." stop or filler, "?" no value, "x?" a guess, [[ ]] written twice.']
    for l in (H / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l.startswith('## '):
            out += ['', l]
        elif re.match(r'\d\d  ', l):
            o = []
            for t in re.findall(r'\d+|\[\[|\]\]', l[4:]):
                if not t.isdigit():
                    o.append(t); continue
                v, s = k[t]
                o.append('.' if s == 'stop' else '?' if s == 'open' else v.replace(' ', '_') + ('?' if s == 'guess' else ''))
            out.append(l[:4] + ' '.join(o))
    (H / 'decryption.txt').write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')


if __name__ == '__main__':
    main()
