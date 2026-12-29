"""Apply key.tsv to the transcriptions, count what is read, and check the files against each other. Standard library only.

    python decode.py            writes decryption_<date>.txt (unedited output of key.tsv) and validation.tsv
    python decode.py --check    rebuilds and compares both files, checks reading_<date>.md word by word, prints counts

Lines starting with # are comments. Text in { } is clear text (not counted and left as printed).
Hyphenated words split across a line break (including doubled 'zmq- / -olfusqz') are joined.
Ampersand '&' printed inside a cipher word (compositor misreading of handwritten cipher 'x') is kept in the word and left unchanged by key.tsv.
In reading_<date>.md, every word with [ ] departs from key.tsv and counts as a hole; every hole is listed in slips.tsv."""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DATES = ('1886-01-06', '1886-01-30', '1886-02-03')
KEY = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l)
WORD_RE = re.compile(r"(?:[A-Za-zÄÖÜäöüß&\[\]\-])+")


def apply(s):
    """Apply key.tsv letter by letter; text in { } stays as printed."""
    out, keep = [], False
    for c in s:
        keep = True if c == '{' else False if c == '}' else keep
        if keep or c == '}':
            out.append(c)
        elif c.isupper():
            out.append(KEY.get(c.lower(), c.lower()).upper())
        else:
            out.append(KEY.get(c, c))
    return ''.join(out)


def texts(kind, ext):
    return {d: [l.strip() for l in (H / f'{kind}_{d}.{ext}').read_text(encoding='utf-8').splitlines()
                if l.strip() and not l.startswith('#')] for d in DATES}


def words(lines):
    s = '\n'.join(lines).replace('-\n-', '').replace('-\n', '').replace('\n', ' ')
    s = re.sub(r'\{[^}]*\}', ' ', s)
    return [w for w in WORD_RE.findall(s) if re.search(r'[A-Za-zÄÖÜäöüß]', w)]


def build():
    t, files = texts('transcription', 'txt'), {}
    pairs = '# model: de-modern\n# source: transcription_<date>.txt and key.tsv, whole cipher words only (decode.py)\n'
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
    tot_n = tot_ex = tot_h = 0
    for k, v in T.items():
        a, r = words(v), words(R[k])
        if len(a) != len(r):
            bad = True
            print(k, 'word counts differ', len(a), len(r))
        listed = [(s[1], s[2]) for s in slips if s[0] == k]
        holes = []
        ex = 0
        for x, y in zip(a, r):
            if '[' in y:
                holes.append((x, apply(x)))
            elif apply(x) == y:
                ex += 1
            else:
                bad = True
                print(k, 'not marked:', x, apply(x), y)
        if sorted(holes) != sorted(listed):
            bad = True
            print(k, 'slips.tsv does not match reading', sorted(listed), sorted(holes))
        tot_n += len(r)
        tot_ex += ex
        tot_h += len(holes)
        print(f'{k}: {len(r)} words; {ex} exact from scan alone ({ex/len(r):.3f}); {len(holes)} print slip(s)')
    print(f'all: {tot_n} words; {tot_ex} exact from scan alone ({tot_ex/tot_n:.3f}); {tot_h} print slip(s)')
    sys.exit(bad)
