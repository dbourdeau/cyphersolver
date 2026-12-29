"""Apply key.tsv to the transcriptions, count what is read, and check the files against each other. Standard library only.

    python decode.py            writes decryption_<date>.txt (the unedited output of the key) and validation.tsv
    python decode.py --check    makes them again and compares, compares reading_<date>.md word by word, prints the counts

Lines starting with # are comments. Text in { } is clear text (not counted and left as printed).
Hyphenated words split across a line break are joined. A # in a transcription marks a letter lost to gutter clipping or fading.
In a reading, a word with [ ] departs from the key and is counted as a hole. Every hole is listed in slips.tsv."""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DATES = ('1887-07-19', '1887-07-20', '1887-07-22', '1887-07-23', '1887-07-26', '1887-07-28', '1887-07-30', '1887-08-11')
KEY = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l)
L = 'A-Za-zÄÖÜäöüß#'
WORD = re.compile(rf"[{L}\[\]]*[A-Za-zÄÖÜäöüß][{L}\[\]]*")


def apply(s):
    """Apply key.tsv letter by letter; text in { } stays as printed."""
    out, keep = [], False
    for c in s:
        keep = True if c == '{' else False if c == '}' else keep
        if keep or c == '}':
            out.append(c)
        elif c == '#':
            out.append('#')
        elif c.isupper():
            out.append(KEY.get(c.lower(), c.lower()).upper())
        else:
            out.append(KEY.get(c, c))
    return ''.join(out)


def texts(kind, ext):
    """{date: [lines]} of <kind>_<date>.<ext>, comment lines omitted."""
    return {d: [l.strip() for l in (H / f'{kind}_{d}.{ext}').read_text(encoding='utf-8').splitlines()
                if l.strip() and not l.startswith('#')] for d in DATES}


def words(lines):
    """Cipher words of a notice: line-end hyphens joined, { } clear text removed, punctuation dropped."""
    s = '\n'.join(lines).replace('-\n', '').replace('\n', ' ')
    s = re.sub(r'\{[^}]*\}', ' ', s)
    return WORD.findall(s)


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
              f"{c['doubt']} doubtful sign(s) read in context = {c['exact'] + c['doubt']} ({(c['exact'] + c['doubt']) / c['n']:.3f}); "
              f"{c['hole']} clear slip/gutter hole(s)")
        for q in tot:
            tot[q] += c[q]
    print(f"all: {tot['n']} words; {tot['exact']} from the scan alone ({tot['exact'] / tot['n']:.3f}); "
          f"with doubtful signs read in context {tot['exact'] + tot['doubt']} ({(tot['exact'] + tot['doubt']) / tot['n']:.3f})")
    sys.exit(bad)
