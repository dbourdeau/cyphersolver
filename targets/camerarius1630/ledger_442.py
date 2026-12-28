"""Strict count of image 442 by cipher words (README Conventions: the read share counts cipher words only, 16 Nov 2026;
only sure words count, 19 Nov 2026). Escalation pass of 28 Dec 2026 by this project. Standard library only.

    python ledger_442.py          writes word_ledger_442.tsv and prints the count

Each cipher element of transcription_442.txt (#...) is one code word, a code word with spelled letters after it (an
ending, or a following spelled word: WORDS gives the count), or a spelled word; the nulls 6, 4000, 3999, 4200 carry
no word (3999 in 3999.20.62.81.60.73.89.11 carries the spelled 'mutua'). The value is the decode (key.tsv for the
numbers 10-99, the gloss over the same element on the glossed original 439R/439L, by codes_438-444.tsv). HOLES lists
the words that are not sure, with the reason; every other cipher word is read from the key or the gloss of the time.
Clear words are not counted.
"""
import pathlib, re, sys

H = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(H))
import decode_glossed as d

NULLS = {'6', '4000', '3999', '4200'}
# tokens (1-based, in the order of transcription_442.txt) that carry two cipher words: code + spelled word, or two spelled words
WORDS = {2: 2, 10: 2, 28: 2, 32: 2, 34: 2, 36: 2, 61: 2, 70: 2, 74: 2, 83: 2, 96: 2, 109: 2, 116: 2, 118: 2,
         73: 0,    # 30.63.16.99 'ros' ends the spelled word begun by token 72 (dimissu-ros)
         112: 1}   # 3999 (null) + spelled 'mutua'
# holes: token -> (words of the token that are holes, reason). Started from the contributor's 18 (reading_442_v2.md: 12 probable,
# 5 unresolved, meam) and revised on the images in this pass (28 Dec 2026).
HOLES = {
    2: (1, 'meam: spelled 20.26.72.28 decodes meal (the 28 is written over another digit, perhaps 18 = m); original 20.16.72.18 glossed nram'),
    7: (1, 'uu before 1914: no gloss over it on 439R (Hollandiae stands over uu.1914); uu has no fixed value'),
    15: (1, '3206: no gloss of its own on 439R (milites stands over 786.79)'),
    57: (1, '2472: glossed Princeps Regensburgu(m) over 1843.2472 on 439R (read 28 Dec 2026), but 2472 is glossed cambii on 438R: conflict'),
    58: (1, '2917: not glossed on 439R'),
    88: (1, '3821 (3811 on the original): not glossed'),
}
# Settled on the images on 28 Dec 2026 and so no longer holes (the contributor's 12 probable units; codes_recheck_1228.tsv):
#   4 15?2: the third digit has the shape of this hand's 7 (as in 17, 1710 on the same page): 1572, glossed Statibus Generalibus on 439R
#   6 3230: the original has 3239 with the gloss Status, legible; the word is given by the gloss over the same element of the original
#   13 997: gloss e(a/o)rum over 997 on 439R     32 eas: 26.72.17, the 72 has this hand's 7     44 2524: gloss nihil over 2524.15
#   48 1976: gloss ab Infanta, legible          49 3222: gloss milites Hispanicos over 3222.2132, 2132 = milites, so 3222 Hispanicos
#   91 2523: gloss Neutra-/-los on 439R         95 879: the original has 579 glossed Episcopatibus (and 579 Episcopatus on 444R)
#   108 3798: gloss c(on)tra on 439L            118 3185: gloss a se over uu.3185 on 439L, uu glossed a there
#   123 156?: the original has 1561, glossed communis (proditores communis causae)


def tokens():
    t = (H / 'transcription_442.txt').read_text(encoding='utf8')
    t = '\n'.join(l for l in t.splitlines() if not l.startswith('%'))
    return [m.group(1).rstrip(',.:;)') for m in re.finditer(r'#(\S+)', t)]


def main():
    rows, total, holes = [], 0, 0
    for i, tok in enumerate(tokens(), 1):
        head = tok.split('.')[0]
        n = WORDS.get(i, 0 if head in NULLS else 1)
        h, why = HOLES.get(i, (0, ''))
        total += n; holes += h
        rows.append('\t'.join([str(i), tok, d.elem(tok, '439R'), str(n), str(h), why]))
    out = ['# Image 442: cipher-word ledger (ledger_442.py, 28 Dec 2026). token\telement\tdecode (key.tsv + gloss of the time)\tcipher_words\tholes\tnote',
           'token\telement\tdecode\tcipher_words\tholes\tnote'] + rows
    (H / 'word_ledger_442.tsv').write_text('\n'.join(out) + '\n', encoding='utf8')
    print(f'image 442: {total} cipher words, {holes} holes, {total - holes} read = {(total - holes) / total:.3f}')


if __name__ == '__main__':
    main()
