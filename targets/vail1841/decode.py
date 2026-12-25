"""Decode the *_transcription.txt files with the State Department code sheet (the = 1385), nothing edited.

Key: ../morris1813/beling/key/codebook_M97_13_transcription.csv, used unchanged. Column `reading`; where that column is
empty because the two halves of the sheet differ, both are printed as numerical|alphabetical.
Marks after a group: (+) doubles the last letter, (s) plural, (d) past tense. A group with an unread figure has no value.

  python targets/<folder>/decode.py            writes the *_decryption.txt files
  python targets/<folder>/decode.py --check    exits 1 if one of them is not this output
"""
import csv, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
KEY = HERE.parent / 'morris1813/beling/key/codebook_M97_13_transcription.csv'
DESPATCHES = ['no17', 'no21', 'no33', 'no34', 'no43']
IRREGULAR = {'give': 'given', 'know': 'known', 'commit': 'committed', 'mur': 'murred'}   # past forms of the (d) mark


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


def lines(despatch):
    """yield (label, tokens)"""
    for l in (HERE / (despatch + '_transcription.txt')).read_text(encoding='utf-8').splitlines():
        if l and not l.startswith('#'):
            lab, body = l.split(':', 1)
            yield lab, re.findall(r'"[^"]*"|[^\s"]+', body)


def groups(token):
    return [re.fullmatch(r'([\d?]+)([sd+]?)', g).groups() for g in token.strip('/').strip('-').split('-')]


def spelled(value, mark):
    """the letters a group stands for once its mark is applied"""
    v = {'I.J.': 'I', 'UV': 'U'}.get(value, value)
    if mark == '+':
        return v + v[-1]
    if mark == 's':
        return v + 's'
    if mark == 'd':
        return IRREGULAR.get(v, v + ('d' if v.endswith('e') else 'ed'))
    return v


def decode(despatch):
    key, out = load(), ['# number=value of the code sheet, unedited; output of decode.py. "..." = written in clear.']
    for lab, toks in lines(despatch):
        row = []
        for t in toks:
            if t.startswith('"'):
                row.append(t)
                continue
            parts = ['%s=%s%s' % (n, key.get(n, '[?]'), m and '(%s)' % m) for n, m in groups(t)]
            row.append(' - '.join(parts) + (' -' if t.endswith('/') else ''))
        out.append(lab + ':  ' + '  '.join(row))
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    bad = 0
    for x in DESPATCHES:
        f, text = HERE / (x + '_decryption.txt'), decode(x)
        if '--check' in sys.argv:
            ok = f.read_text(encoding='utf-8') == text
            print(f.name, 'reproduces' if ok else 'DIFFERS')
            bad += not ok
        else:
            f.write_text(text, encoding='utf-8')
    sys.exit(bool(bad))
