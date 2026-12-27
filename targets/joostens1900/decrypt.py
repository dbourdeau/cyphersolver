"""Read the eight telegrams with key.tsv. The figures are George Lasry's and are not copied here (INPUTS.md).

Input: a text file with one line per telegram: image number, a space, then the figures; write / where words in
clear interrupt them. Example of the form: 540 02179 40980 ...

    python decrypt.py figures.txt            write decryption_<image>.txt
    python decrypt.py figures.txt --check    compare with them
    python decrypt.py figures.txt --control  24 digit orders x 10,000 pairs of additives, scored on 34 common words
"""
import collections, hashlib, itertools, pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
WEEKDAY = {528: 1, 538: 4, 540: 4, 543: 0, 546: 1, 548: 4, 550: 4, 554: 0}   # date on the form, Sunday = 0
CLEAR = {538: ['Hsintien Chang'], 543: ['Astier', 'Ossent', 'Paoting']}
SHA = {528: 'b4e830374f7d', 538: '910c2daa7840', 540: '85fe01a02244', 543: 'e59e2db6eb76', 546: '360bb80ea290',
       548: '955ffb9264ea', 550: 'd6acb17d089c', 554: 'a653c65404a6'}
COMMON = [int(x) for x in ('0001 0559 0658 0674 0725 0751 0777 2205 2206 2587 2601 2676 2898 3151 3333 3379 3382 4433 '
          '4983 5183 5516 6019 6476 6963 7524 7574 7745 8356 8411 8984 9269 9379 9493 9901').split()]


def load(path):
    texts = {}
    for line in pathlib.Path(path).read_text().splitlines():
        if line.strip():
            image, figures = line.split(None, 1)
            texts[int(image)] = re.sub(r'[^\d/]', '', figures)
    for image in WEEKDAY:
        if not hashlib.sha256(texts.get(image, '').encode()).hexdigest().startswith(SHA[image]):
            sys.exit(f'image {image}: the figures differ from the text used here')
    return {i: [[r[j:j + 4] for j in range(0, len(r) - 3, 4)] for r in texts[i].split('/')] for i in WEEKDAY}


def book_number(unit, weekday):
    """Unit abcd: ba and dc are two separate pairs; take 65 and 5, each less the weekday, off them without carrying."""
    return (int(unit[1] + unit[0]) - 65 + weekday) % 100 * 100 + (int(unit[3] + unit[2]) - 5 + weekday) % 100


def decryption(texts):
    book = {r[0]: r[3] for r in (l.split('\t') for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:])}
    files = {}
    for image, runs in texts.items():
        out = [f'# Image {image}: unedited output of the key, number and printed entry in Sittler 1879. Words in the order sent; the text runs backwards.']
        for i, run in enumerate(runs):
            if i:
                out.append(f'[in clear: {CLEAR[image][i - 1]}]')
            words = [f'{n:04d} ' + (book[f'{n:04d}'] or '(blank line)') for n in (book_number(u, WEEKDAY[image]) for u in run)]
            out += [' | '.join(words[j:j + 8]) for j in range(0, len(words), 8)]
        files[HERE / f'decryption_{image}.txt'] = '\n'.join(out) + '\n'
    return files


def control(texts):
    results = []
    for order in itertools.permutations(range(4)):
        count = collections.Counter()
        for image, runs in texts.items():
            shift = [0, 0]
            for figure in (0, 2):          # the weekday goes back where this order puts the first and third figures
                place = order.index(figure)
                shift[place // 2] += WEEKDAY[image] * (1 if place % 2 else 10)
            for unit in itertools.chain(*runs):
                a, b, c, d = (unit[i] for i in order)
                count[(int(a + b) + shift[0]) % 100, (int(c + d) + shift[1]) % 100] += 1
        results += [(sum(count[(w // 100 + x) % 100, (w + y) % 100] for w in COMMON), order, x, y)
                    for x in range(100) for y in range(100)]
    for hits, order, x, y in sorted(results, reverse=True)[:5]:
        print(hits, 'common words; figures in the order', order, 'additives', x, y)


if __name__ == '__main__':
    texts = load(sys.argv[1])
    if '--control' in sys.argv:
        control(texts)
    elif '--check' in sys.argv:
        same = all(path.read_text(encoding='utf-8') == text for path, text in decryption(texts).items())
        print('same' if same else 'DIFFERENT')
        sys.exit(not same)
    else:
        for path, text in decryption(texts).items():
            path.write_text(text, encoding='utf-8')
