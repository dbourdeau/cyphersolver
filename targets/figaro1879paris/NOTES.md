# Le Figaro, notice headed PARIS, 8 April 1879 (catalogue 5827)

Status: read (29 Dec 2026). 47 of 47 cipher words: 45 dictionary words read by Reinhard before us, and two spelled words (*voulant*, *oublions*) added by Tarruck Wheeler (issue #4995). Key state: recovered for this notice.

## The cipher

- **Five figures = one word** of N.-C. Louis, *Le dictionnaire français chiffré* (Paris, Jouaust, 1871). Page = first two figures less 1; line = middle two figures; column = last figure plus 4 without carrying. Reinhard found the book and the rule: [louis-1871.md](https://github.com/aureleindicia/figaro-cryptogrammes/blob/main/dechiffrements/preuves/louis-1871.md).
- **Shorter groups = letters.** Two figures make one letter: the first is the column, the second the row of an alphabet square without w.

```
      4  3  5  2  1
1     a  b  c  d  e
2     f  g  h  i  j
3     k  l  m  n  o
4     p  q  r  s  t
5     u  v  x  y  z
```

`3513 4533 4123 14` = voulant; `1345 3133 2213 2324` = oublions.

## Why the two words were open

Reinhard's copy has 1315 where the print has 1345. The third figure is a worn 4: the slanted stroke and its left foot are on Müller's crop. Daniel Navarro Leiva's copy also has 1345.

## Test

Tarruck Wheeler tried 86,400 squares (every order of rows and columns, both ways to read a pair, alphabets without w, j or k) against about 280,000 French word forms. One square gives a word in either place, and it gives both. The project's review ran the same search with another word list (43,518 forms, with *voulant* added by hand) and found the same single square; with 1315 there is none.

## Transcription doubts

- `1345` (line 2) - read: 4 (oublions); checked: image, decode, transcription. See above.

## What is not sure

- *Ne voulant de votre amitié* has no *pas* or *plus*, and it does not say who refuses the friendship.
- A dictionary cell can hold several forms (*passer, passé*); the sentence chooses. The elisions are ours.
- The pages of the dictionary were not opened by this project. The 45 words rest on Reinhard's table; `decode.py` checks only that the rule gives the page, line and column listed there.

## Remaining gaps

None.

## Escalation

- [x] print: Reinhard's reading found; Müller's index had no text for this notice (looked at by Tarruck Wheeler, 28 December 2026; his list did not answer the review's own query).
- [x] known-keys: the L. S. notices of 1880 use the same book with other settings and another letter table (Reinhard).
- [n/a] siblings: no other notice with this heading and key is known.
- [n/a] clear-pages: a newspaper notice.

## Credit

Reinhard (aureleindicia): the book, the rule and the 45 words. Tarruck Wheeler, with Claude (Anthropic): the letter square and the two spelled words, CC BY 4.0. Didier Müller: crop and index. The image is linked, not copied: [18790408-PARIS.jpg](https://www.apprendre-en-ligne.net/crypto/Figaro/1879/18790408-PARIS.jpg). All 53 groups were compared with it by an AI model. No person has checked them.
