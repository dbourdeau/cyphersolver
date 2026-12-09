"""Count the words of the cipher readings in this folder (reading_*.md) and write COUNTS.json.

Rules (CONTRIBUTING, "Holes are counted by words"):
- Only manuscript lines ("L01 ...") are counted; clear text in { } and the subscription line are not.
- Signs left out as nulls or marks («X») are not words.
- A word split across lines ("conpre-" / "-ndere") is one word.
- "[...]" is one unread word; "[... n]" is n unread words.
- A word is a hole if it is unread, doubtful ("?" after it), contains a supplied or changed letter ({+x}),
  or contains an unread sign ([·]).
- read_words = cipher_words - holes; read_share = read_words / cipher_words.

Usage: python3 count_words.py          (prints the counts and writes COUNTS.json)
       python3 count_words.py --check  (prints and fails if COUNTS.json differs)
"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
HOLE = re.compile(r'^\[\.\.\.(\d*)\]$')
EDGE = '.,;:'


def manuscript_lines(path):
    out = []
    for ln in open(path, encoding='utf-8'):
        m = re.match(r'L\d\d (.*)', ln.rstrip('\n'))
        if m:
            out.append(m.group(1))
    return out


def words(lines):
    clean = []
    for text in lines:
        text = re.sub(r'\{(?!\+)[^}]*\}', ' ', text)      # clear text
        text = re.sub(r'«[^»]*»', '', text)                # nulls and marks
        text = re.sub(r'\[\.\.\. (\d+)\]', r'[...\1]', text)
        clean.append(text.split())
    toks = []
    for k, line in enumerate(clean):
        line = list(line)
        if k > 0 and toks and toks[-1].endswith('-') and line and line[0].startswith('-'):
            toks[-1] = toks[-1][:-1] + line.pop(0)[1:]
        toks.extend(line)
    return toks


def count(path):
    total = unread = doubtful = supplied = 0
    for tok in words(manuscript_lines(path)):
        core = tok.strip(EDGE)
        if not core:
            continue
        m = HOLE.match(core)
        if m:
            n = int(m.group(1) or 1)
            total += n; unread += n
            continue
        total += 1
        if '[·]' in core:
            unread += 1
        elif core.endswith('?'):
            doubtful += 1
        elif '{+' in core:
            supplied += 1
    holes = unread + doubtful + supplied
    return {
        'cipher_words': total,
        'holes': holes,
        'holes_unread': unread,
        'holes_doubtful': doubtful,
        'holes_supplied_or_changed': supplied,
        'read_words': total - holes,
        'read_share': round((total - holes) / total, 3),
    }


def main():
    result = {}
    for path in sorted(glob.glob(os.path.join(HERE, 'reading_*.md'))):
        rec = os.path.basename(path)[len('reading_'):-len('.md')]
        result[rec] = count(path)
    text = json.dumps(result, indent=2) + '\n'
    print(text, end='')
    target = os.path.join(HERE, 'COUNTS.json')
    if '--check' in sys.argv:
        same = os.path.exists(target) and open(target, encoding='utf-8').read() == text
        print('COUNTS.json matches' if same else 'COUNTS.json DIFFERS')
        sys.exit(0 if same else 1)
    open(target, 'w', encoding='utf-8').write(text)


if __name__ == '__main__':
    main()
