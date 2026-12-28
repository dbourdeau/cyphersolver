"""Strict cipher-word count of the glossed letters read on 28 Dec 2026 (escalation pass by this project): 438R, 444R, 425R and the
postscript of 431R. Same rules as ledger_442.py (README Conventions: cipher words only; only sure words count). Standard library only.

    python ledger_glossed.py      writes word_ledger_glossed.tsv and prints the count per text

A cipher element (#...) is one word, unless WORDS says otherwise (a code with a following spelled word; a spelled word split over two
elements; a bare raised ending). The nulls 6, 4000, 3999, 4200 and a run of nulls carry no word. HOLES lists the words that the key
and the glosses of the time do not give.
"""
import pathlib, re, sys

H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import decode_glossed as d

NULLS = {'6', '4000', '3999', '4200'}
TEXTS = {
    'transcription_438R.txt': ('438R', {19: 2, 37: 2, 38: 0, 50: 0}, {}),
    #   19 = 2723 + spelled sterlingicas; 37 = 1140 + repe-, 38 = -ntina (one spelled word over two elements); 50 = 20, the m of pecuniam
    'transcription_444R.txt': ('444R', {3: 0, 16: 0}, {}),
    #   3 = 18.99, the m of russelum; 16 = 88.11, nulls
    'transcription_425R.txt': ('425R', {16: 2}, {12: (1, '2244: no gloss over it; querelae would fit, not given by the key')}),
    #   16 = 828 Consul + spelled Bassius
    'transcription_431Rps.txt': ('431R', {}, {}),
}


def tokens(f):
    t = (H / f).read_text(encoding='utf8')
    t = '\n'.join(l for l in t.splitlines() if not l.startswith('%'))
    return [m.group(1).rstrip(',.:;)') for m in re.finditer(r'#(\S+)', t)]


def main():
    out = ['# Cipher-word ledger of the glossed letters (ledger_glossed.py, 28 Dec 2026). text\ttoken\telement\tdecode\tcipher_words\tholes\tnote',
           'text\ttoken\telement\tdecode\tcipher_words\tholes\tnote']
    for f, (image, words, holes) in TEXTS.items():
        n_all = h_all = 0
        for i, tok in enumerate(tokens(f), 1):
            n = words.get(i, 0 if tok.split('.')[0] in NULLS else 1)
            h, why = holes.get(i, (0, ''))
            n_all += n; h_all += h
            out.append('\t'.join([f, str(i), tok, d.elem(tok, image), str(n), str(h), why]))
        print(f'{f}: {n_all} cipher words, {h_all} holes, {n_all - h_all} read = {(n_all - h_all) / n_all:.3f}')
    (H / 'word_ledger_glossed.tsv').write_text('\n'.join(out) + '\n', encoding='utf8')


if __name__ == '__main__':
    main()
