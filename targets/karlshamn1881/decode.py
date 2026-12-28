"""Apply key.tsv to the two transcriptions, count what is read, and check the files against each other. Standard library only.

    python decode.py            writes decryption_<date>.txt (the unedited output of the key) and validation.tsv
    python decode.py --check    makes them again and compares, compares reading_<date>.md word by word, prints the counts

Lines starting with # are comments. Text in { } is not counted (initials cut short). A word joined by a hyphen or an
apostrophe inside a line is one word; a hyphen at a line end joins the two halves.
In a reading, a word with [ ] departs from the key, and [#] (one # per printed letter) is an open word; both are holes. Every hole is listed in slips.tsv,
whose column "kind" says whether the printed sign is doubtful on the scan ("doubtful sign") or clear ("slip", "open")."""
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent
DATES = ('1881-04-23', '1882-04-29')
KEY = dict(l.split('\t')[:2] for l in (H / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:] if l)
POLYPHONY = {'ö': ['ö']}          # the writers leave ö unshifted, so printed ö is ä or ö (NOTES, "The key")
L = 'A-Za-zÅÄÖåäö'
WORD = re.compile(rf"\[#+\]|[{L}\[\]]*[{L}][{L}\[\]]*(?:['’-][{L}\[\]]+)*")


def apply(s):
    """The key letter by letter. A sign without a value (a) stays as printed."""
    return ''.join((KEY.get(c.lower(), c.lower()).upper() if c.isupper() else KEY.get(c, c)) for c in s)


def variants(w):
    """Every reading of a key output that the declared double value of ö allows (cipher word w)."""
    out = ['']
    for c in w:
        v = [apply(c)] + ([x.upper() if c.isupper() else x for x in POLYPHONY.get(c.lower(), [])])
        out = [o + x for o in out for x in v]
    return out


def texts(kind, ext):
    """{date: [lines]} of the files <kind>_<date>.<ext>, comments left out."""
    return {d: [l.strip() for l in (H / f'{kind}_{d}.{ext}').read_text(encoding='utf-8').splitlines()
                if l.strip() and not l.startswith('#')] for d in DATES}


def words(lines):
    """Words of a notice: line-end division joined, { } left out, stops dropped."""
    s = '\n'.join(lines).replace('-\n', '').replace('\n', ' ')
    s = re.sub(r'\{[^}]*\}', ' ', s)
    return WORD.findall(s)


def build():
    t, files = texts('transcription', 'txt'), {}
    pairs = '# model: sv-modern\n# source: transcription_<date>.txt and key.tsv, whole words only, first value of each letter (decode.py)\n'
    for k, v in t.items():
        files[f'decryption_{k}.txt'] = '# Output of key.tsv, not corrected (first value of each letter; a has no value).\n\n' + '\n'.join(apply(l) for l in v) + '\n'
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
    tot = dict(n=0, exact=0, poly=0, doubt=0, hole=0)
    for k, v in T.items():
        a, r = words(v), words(R[k])
        if len(a) != len(r):
            bad = True
            print(k, 'word counts differ', len(a), len(r))
        c = dict(n=len(r), exact=0, poly=0, doubt=0, hole=0)
        listed = {(s[1], s[2]): s[5] for s in slips if s[0] == k}
        holes = []
        for x, y in zip(a, r):
            if '[' in y:
                holes.append((x, apply(x)))
                kind = listed.get((x, apply(x)))
                c['doubt' if kind == 'doubtful sign' else 'hole'] += 1
            elif apply(x) == y:
                c['exact'] += 1
            elif y in variants(x):
                c['poly'] += 1
            else:
                bad = True
                print(k, 'not marked:', x, apply(x), y)
        if sorted(holes) != sorted(listed):
            bad = True
            print(k, 'slips.tsv does not match the reading', sorted(listed), sorted(holes))
        img = c['exact'] + c['poly']
        print(f"{k}: {c['n']} words; {c['exact']} as the key gives them, {c['poly']} more with the second value of ö "
              f"= {img} ({img / c['n']:.3f}) from the scan alone; {c['doubt']} more by a doubtful sign read in context "
              f"= {img + c['doubt']} ({(img + c['doubt']) / c['n']:.3f}); {c['hole']} holes")
        for q in tot:
            tot[q] += c[q]
    img = tot['exact'] + tot['poly']
    print(f"all: {tot['n']} words; {tot['exact']} exact ({tot['exact'] / tot['n']:.3f}); with the second value of ö {img} "
          f"({img / tot['n']:.3f}); with doubtful signs read in context {img + tot['doubt']} ({(img + tot['doubt']) / tot['n']:.3f})")
    sys.exit(bad)
