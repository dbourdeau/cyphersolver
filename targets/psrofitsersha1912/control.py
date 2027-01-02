"""Every passage on every page of the story (pp. 9-40, story_ocr.txt), with line 1 set anywhere from two lines above to three below the
first line of the page file, as line/letter and as letter/line. Standard library only, a few seconds.
Passages c and d: how many of the recipient's letters come out. Passage b: how many letters of the word Псковская, which our notes on the
letter have. Passage a: how Russian the output looks, as mean log10 probability of a letter after the three before it, counted in the story
without the page that is tried and in the pages of ../psrriga1912/rules_1901.txt.
The key page is tried as corrected from the scan, and again as read by machine; all other pages only as read by machine."""
import collections, math, re, statistics
from decode import H, LETTERS, decode, key_pages, plain, rows

OCR, KEY = key_pages('story_ocr.txt'), key_pages()
TEXT = {p: plain(''.join(ls[1:])) for p, ls in OCR.items()}
TEXT[0] = plain(''.join(l for l in (H.parent / 'psrriga1912' / 'rules_1901.txt').read_text(encoding='utf-8').splitlines() if l[:1] not in '#@'))
COUNT = {p: [collections.Counter(t[i:i + n] for i in range(len(t) - n + 1)) for n in (1, 2, 3, 4)] for p, t in TEXT.items()}
TOTAL = [sum((c[n] for c in COUNT.values()), collections.Counter()) for n in range(4)]
SIZE = sum(TOTAL[0].values())


def russian(t, page):
    """mean log10 probability of a letter after the three before it; counts of 4, 3, 2 and 1 letters mixed"""
    c = lambda s: TOTAL[len(s) - 1][s] - COUNT[page][len(s) - 1][s]
    out = []
    for i in range(3, len(t)):
        pr = (c(t[i]) + .5) / SIZE
        for n in (1, 2, 3):
            pr = (c(t[i - n:i + 1]) + 5 * pr) / (c(t[i - n:i]) + 5)
        out.append(-3 if '·' in t[i - 3:i + 1] else math.log10(pr))
    return sum(out) / len(out)


def trials(signs, score, pages):
    for swap in (False, True):
        s = re.sub(r'(\d+)/(\d+)', r'\2/\1', signs) if swap else signs
        for p, ls in pages.items():
            for off in range(-2, 4):
                lines = ls[off:] if off >= 0 else [''] * -off + ls
                t = re.sub('[^а-я·]', '', decode(s.replace('|', ''), lines).translate(str.maketrans('ѣіѳй', 'еифи')))
                yield score(t, p), p, off, 'letter/line' if swap else 'line/letter', t


for n, signs in rows('transcription.txt'):
    page, gloss = int(LETTERS[n][3]), plain(LETTERS[n][4]) or {'b': 'псковская'}.get(n)
    score = (lambda t, p: sum(a == b for a, b in zip(t, gloss))) if gloss else russian
    res = sorted(trials(signs, score, OCR), reverse=True)
    true = score(re.sub('[^а-я·]', '', decode(signs.replace('|', ''), KEY[page]).translate(str.maketrans('ѣіѳй', 'еифи'))), page)
    here = max(r for r in res if r[1] == page and r[3] == 'line/letter')
    other = max(r for r in res if r[1] != page)
    f = (lambda x: f'{x} of {len(gloss)}') if gloss else (lambda x: f'{x:.2f}')
    print(f'{n}: page {page} as corrected {f(true)}; as read by machine {f(here[0])}; best of {sum(r[1] != page for r in res)} trials on other pages {f(other[0])} (p. {other[1]}, {other[3]}); all trials: mean {statistics.mean(r[0] for r in res):.2f}, sd {statistics.pstdev(r[0] for r in res):.2f}')
