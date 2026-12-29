"""Apply key.tsv to transcription_1885-08-17.txt, count what is read, and check the files against each other. Standard library only.

    python decode.py            writes decryption_1885-08-17.txt and validation.tsv
    python decode.py --check    rebuilds and compares both files, checks reading_1885-08-17.md word by word, prints counts

Lines starting with # are comments. Hyphenated words split across a line break are joined.
Cipher f\u0308 (f with umlaut dots) is treated as a single cipher letter mapping to plain ü.
Fraktur long-s (ſ) and round-s (s) both map to plain h.
In reading_1885-08-17.md, a word with [ ] departs from key.tsv and is counted as a hole; every hole is listed in slips.tsv."""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DATES = ('1885-08-17',)
KEY = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l)
UNIT_RE = re.compile(r'[A-Za-zſ]\u0308|.')
WORD_RE = re.compile(r'(?:[A-Za-zÄÖÜäöüßſ\u0308\[\]])+')


def split_units(s):
    return UNIT_RE.findall(s)


def apply(s):
    out = []
    for u in split_units(s):
        if len(u) == 1 and u.isupper():
            out.append(KEY.get(u.lower(), u.lower()).upper())
        else:
            out.append(KEY.get(u.lower(), u))
    return ''.join(out)


def texts(kind, ext):
    return {d: [l.strip() for l in (H / f'{kind}_{d}.{ext}').read_text(encoding='utf-8').splitlines()
                if l.strip() and not l.startswith('#')] for d in DATES}


def words(lines):
    s = '\n'.join(lines).replace('-\n', '').replace('\n', ' ')
    return [w for w in WORD_RE.findall(s) if re.search(r'[A-Za-zÄÖÜäöüßſ]', w)]


def build():
    t, files = texts('transcription', 'txt'), {}
    pairs = '# model: de-modern\n# source: transcription_1885-08-17.txt and key.tsv, whole cipher words only (decode.py)\n'
    for k, v in t.items():
        files[f'decryption_{k}.txt'] = '# Output of key.tsv, not corrected.\n\n' + '\n'.join(apply(l) for l in v) + '\n'
        pairs += f'# {k}\n'
        for w in words(v):
            for u in split_units(w.lower()):
                if u in KEY:
                    # Normalize Fraktur ſ to s in validation.tsv? Keep exact token so type count matches key.tsv!
                    pairs += f'{u}\t{KEY[u]}\n'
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
        tot_n += len(r); tot_ex += ex; tot_h += len(holes)
        print(f'{k}: {len(r)} words; {ex} exact from scan alone ({ex/len(r):.3f}); {len(holes)} print slip(s)')
    sys.exit(bad)
