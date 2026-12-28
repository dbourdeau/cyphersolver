"""Apply key.tsv to the four transcriptions, count what is read, and check the files against each other. Standard library only.

    python decode.py            writes decryption_<date>.txt (the unedited output of the key) and validation.tsv
    python decode.py --check    makes them again and compares, compares reading_<date>.md word by word, prints the counts

Lines starting with # are comments. Text in { } is not counted and is left as printed (a heading in clear, closing
initials). A word joined by an apostrophe inside a line is one word.
In a reading, a word with [ ] departs from the key; it is a hole. Every hole is listed in slips.tsv, whose column
"kind" says whether the printed sign is doubtful on the scan ("doubtful sign") or clear ("slip")."""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DATES = ('1889-05-04', '1889-05-10', '1889-05-30', '1889-06-07')
KEY = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l)
L = 'A-Za-zÆØÅæøå'
WORD = re.compile(rf"\[#+\]|[{L}\[\]]*[{L}][{L}\[\]]*(?:['’-][{L}\[\]]+)*")


def apply(s):
    """The key letter by letter; text in { } is left as printed."""
    out, keep = [], False
    for c in s:
        keep = True if c == '{' else False if c == '}' else keep
        out.append(c if keep or c == '}' else (KEY.get(c.lower(), c.lower()).upper() if c.isupper() else KEY.get(c, c)))
    return ''.join(out)


def texts(kind, ext):
    """{date: [lines]} of the files <kind>_<date>.<ext>, comments left out."""
    return {d: [l.strip() for l in (H / f'{kind}_{d}.{ext}').read_text(encoding='utf-8').splitlines()
                if l.strip() and not l.startswith('#')] for d in DATES}


def words(lines):
    """Words of a notice: { } left out, stops dropped."""
    s = ' '.join(lines)
    s = re.sub(r'\{[^}]*\}', ' ', s)
    return WORD.findall(s)


def build():
    t, files = texts('transcription', 'txt'), {}
    pairs = '# model: da-modern\n# source: transcription_<date>.txt and key.tsv, whole words only (decode.py)\n'
    for k, v in t.items():
        files[f'decryption_{k}.txt'] = '# Output of key.tsv, not corrected. Text in { } is left as printed.\n\n' + '\n'.join(apply(l) for l in v) + '\n'
        pairs += f'# {k}\n' + ''.join(f'{c}\t{KEY[c]}\n' for w in words(v) for c in w.lower() if c in KEY)
    files['validation.tsv'] = pairs
    return t, files


if __name__ == '__main__':
    T, files = build()
    if '--check' not in sys.argv:
        for name, text in files.items():
            with open(H / name, 'w', encoding='utf-8', newline='\n') as f:
                f.write(text)
        sys.exit()
    bad = False
    for name, want in files.items():
        same = (H / name).read_text(encoding='utf-8') == want
        bad |= not same
        print(name, 'same' if same else 'DIFFERS')
    slips = [l.split('\t') for l in (H / 'slips.tsv').read_text(encoding='utf-8').splitlines()[1:] if l]
    R = texts('reading', 'md')
    tot = dict(n=0, exact=0, doubt=0, hole=0)
    for k, v in T.items():
        a, r = words(v), words(R[k])
        if len(a) != len(r):
            bad = True
            print(k, 'word counts differ', len(a), len(r))
        c = dict(n=len(r), exact=0, doubt=0, hole=0)
        listed = {(s[1], s[2]): s[5] for s in slips if s[0] == k}
        holes = []
        for x, y in zip(a, r):
            if '[' in y:
                holes.append((x, apply(x)))
                c['doubt' if listed.get((x, apply(x))) == 'doubtful sign' else 'hole'] += 1
            elif apply(x) == y:
                c['exact'] += 1
            else:
                bad = True
                print(k, 'not marked:', x, apply(x), y)
        if sorted(holes) != sorted(listed):
            bad = True
            print(k, 'slips.tsv does not match the reading', sorted(listed), sorted(holes))
        print(f"{k}: {c['n']} words; {c['exact']} as the key gives them ({c['exact'] / c['n']:.3f}) from the scan alone; "
              f"{c['doubt']} more by a doubtful sign read in context = {c['exact'] + c['doubt']} "
              f"({(c['exact'] + c['doubt']) / c['n']:.3f}); {c['hole']} holes for clear slips")
        for q in tot:
            tot[q] += c[q]
    print(f"all: {tot['n']} words; {tot['exact']} from the scan alone ({tot['exact'] / tot['n']:.3f}); with doubtful signs "
          f"read in context {tot['exact'] + tot['doubt']} ({(tot['exact'] + tot['doubt']) / tot['n']:.3f})")
    sys.exit(bad)
