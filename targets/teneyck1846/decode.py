"""Decode transcription.txt with the State Department code sheet (the = 1385), nothing edited.

Key: ../morris1813/beling/key/codebook_M97_13_transcription.csv, used unchanged. Column `reading`; where that column is
empty because the two halves of the sheet differ (here only 681), both are printed as numerical|alphabetical.

  python targets/<folder>/decode.py            writes decryption.txt
  python targets/<folder>/decode.py --check    exits 1 if decryption.txt is not this output
"""
import csv, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
KEY = HERE.parent / 'morris1813/beling/key/codebook_M97_13_transcription.csv'


def load():
    out = {}
    with open(KEY, newline='', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            v = r['reading']
            if not v:
                v = '|'.join(x for x in (r['numerical_sheet_1057_first_reading'],
                                         r['alphabetical_sheet_1056_reading_where_read']) if x)
            out[r['code_number']] = v
    return out


def lines():
    for l in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if l and not l.startswith('#'):
            lab, body = l.split(':', 1)
            yield lab, re.findall(r'"[^"]*"|[^\s"]+', body)


def decode():
    key, out = load(), ['# number=value of the code sheet, unedited; output of decode.py. "..." = written in clear.']
    for lab, toks in lines():
        row = []
        for t in toks:
            if t.startswith('"'):
                row.append(t)
                continue
            parts = []
            for g in t.strip('/').strip('-').split('-'):
                n, mark = re.fullmatch(r'(\d+)([sx+]?)', g).groups()
                parts.append('%s=%s%s' % (n, key[n], mark and '(%s)' % mark))
            row.append(' - '.join(parts) + (' -' if t.endswith('/') else ''))
        out.append(lab + ':  ' + '  '.join(row))
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    f, text = HERE / 'decryption.txt', decode()
    if '--check' in sys.argv:
        ok = f.read_text(encoding='utf-8') == text
        print('decryption.txt', 'reproduces' if ok else 'DIFFERS')
        sys.exit(not ok)
    f.write_text(text, encoding='utf-8')
