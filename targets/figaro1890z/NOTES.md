# Z. in Le Figaro, 24 July 1890

Status: read. 5 of 5 words in cipher.
Method: read after matching with key from external sources (Didier Müller's key Z139).
Catalogue: 8417.

[Didier Müller's crop](https://www.apprendre-en-ligne.net/crypto/Figaro/1890/18900724-Z.jpg) · [Müller's key table, Z139](https://www.apprendre-en-ligne.net/crypto/Figaro/codes.php) · [Le Figaro on Gallica](https://gallica.bnf.fr/ark:/12148/cb34355551z/date18900724)

[Transcription](transcription.txt) · [key](key.tsv) · [key output](decryption.tsv) · [French](reading.txt) · [English](english.txt) · [check](verify.py)

## Reading
Z. Peux pas vivre sans toi. M.

The writer leaves out *je ne*, as in a telegram. *Z.* and *m.* are printed in clear.

## The key
The letters a to z without w are numbered from l: l = 1, m = 2 ... z = 14, a = 15 ... k = 25. The writer leaves some letters as they are (e, a, v, a).

Müller published this key for the later notices headed "Z 139", the first of them on 5 October 1890. He lists the notice of 24 July, headed only "Z.", as not deciphered. The later notices mix figures and letters in the same way: on 11 October, `915d47e1999423c22723e` gives *t'adore et toi ch[é]rie*.

## Check
`python verify.py`: the five words come from the key with no error. The figures are printed without a mark between numbers, so a group can be cut in more than one way; `decryption.tsv` gives the number of possible cuts. The text is too short for a statistical test. The key was fixed beforehand by other notices, which is the main support.

## Transcription doubts
- none: the notice is printed, and the review found the text on the crop exactly as in the issue

## Limits
- Read on Müller's crop. The page on Gallica was not opened.
- All readers are AI models. No person has compared the figures with the print.

## Remaining gaps
None.

## Escalation
- [x] siblings - the Z 139 notices of October and November 1890, read by Müller
- [n/a] clear-pages
- [x] known-keys - Müller's Z139 fits
- [x] print - no earlier reading found; also listed as unsolved in Daniel Navarro Leiva's collection (6 December 2026)
- [n/a] key-rebuild
- [n/a] retry

## Credit
Vincent Johansson (OrjanLax345), issue #3480, 24 December 2026: match with the key, transcription and reading, made with Google Gemini, MIT licence. Key: Didier Müller. Lead: catalogue 8417.
