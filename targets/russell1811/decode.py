"""Decode the *_transcription.txt files with the code in which 972 = the, nothing edited.

Keys: ../armstrong/key972.js (the published sheet, used unchanged), then values_972.tsv, columns key_sep02 and key_mar26.
Those columns hold only values with a use OUTSIDE the letter being decoded: in the other Russell letter, in adams1811, or
in the texts of 1806, 1807 and 1810 in ../armstrong. They replace the sheet's value where it has one. A value known only
from the letter itself is never used here.

Output: number=value; "*" after a value taken from values_972.tsv; [?] = no value; (x) plural mark, (h) hook, (+) cross;
"?" after a number = its last figure is doubtful on the film; "..." = written in clear.

  python targets/russell1811/decode.py            writes the *_decryption.txt files
  python targets/russell1811/decode.py --check    exits 1 if one of them is not this output
"""
import csv, json, pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
LETTERS = ['sep02', 'mar26']
GROUP = re.compile(r'(\d+)([xh+]?)([\^?]*)')


def sheet():
    s = (HERE.parent / 'armstrong/key972.js').read_text(encoding='utf-8-sig')
    return {n: v[0] for n, v in json.loads(s[s.index('{'):s.rindex('}') + 1]).items()}


def table():
    with open(HERE / 'values_972.tsv', newline='', encoding='utf-8') as f:
        return list(csv.DictReader((l for l in f if not l.startswith('#')), delimiter='\t'))


def key(letter):
    """number -> (value, True when it comes from values_972.tsv)"""
    out = {n: (v, False) for n, v in sheet().items()}
    out.update({r['number']: (r['key_' + letter], True) for r in table() if r['key_' + letter]})
    return out


def lines(letter):
    """yield (label, tokens)"""
    for l in (HERE / (letter + '_transcription.txt')).read_text(encoding='utf-8').splitlines():
        if l and not l.startswith('#'):
            lab, body = l.split(':', 1)
            yield lab, re.findall(r'"[^"]*"|[^\s"]+', body)


def decode(letter):
    k = key(letter)
    out = ['# number=value, unedited; output of decode.py. Keys: ../armstrong/key972.js; * = values_972.tsv, column key_%s.' % letter]
    for lab, toks in lines(letter):
        row = []
        for t in toks:
            if t.startswith('"'):
                row.append(t)
                continue
            n, mark, note = GROUP.fullmatch(t).groups()
            v, ours = k.get(n, ('[?]', False))
            row.append(n + ('?' if '?' in note else '') + '=' + v + ('*' if ours else '') + (mark and '(%s)' % mark))
        out.append(lab + ':  ' + '  '.join(row))
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    bad = 0
    for x in LETTERS:
        f, text = HERE / (x + '_decryption.txt'), decode(x)
        if '--check' in sys.argv:
            ok = f.read_text(encoding='utf-8') == text
            print(f.name, 'reproduces' if ok else 'DIFFERS')
            bad += not ok
        else:
            f.write_text(text, encoding='utf-8')
    sys.exit(bool(bad))
