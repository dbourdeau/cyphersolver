# The book's other exercises (pp. 54-56)

The exercises come with their keys printed. They check our reading of the method and of Delastelle's conventions;
they are not new decipherments of unknown keys. AI agents transcribed them from the page images; no person has
checked them.

- Exercises 1, 2, 6, 7 (28 Nov): transcriptions in `frozen/transcription.txt`, decoded by
  `python targets/delastelle1893/scripts/delastelle.py exercises`.
- Exercises 3, 4, 5, 8 (29 Nov): transcriptions and pre-registration in `exercises/frozen/` (French, SHA-256 in
  `MANIFEST.sha256`, frozen before decoding 3-5), decoded by `python targets/delastelle1893/scripts/exercises.py`.

| Ex. | Key printed | Decryption | Reading | Words |
|---|---|---|---|---|
| 1 (p. 54) | trifid, decimation by 7 from +, blocks 5, 4, 7 | CROIRE+TOUT+DECOUVERT+EST+UNE+ERREUR+PROFONDE++C+EST+PRENDRE+L+HORIZON+POUR+LES+BORNES+DU+MONDE+++ | Croire tout découvert est une erreur profonde, c'est prendre l'horizon pour les bornes du monde. | 18/18 |
| 2 (p. 54) | trifid, alphabet of p. 28, blocks 8 | A+T+ON+ASSEZ+ECRIT+SUR+L+HOMME+PREHISTORIQUE++ | A-t-on assez écrit sur l'homme préhistorique, | 9/9 |
| 3 (p. 54-55) | bifid, letters decimated by 2 and 5 in turn from Q, blocks 5, 4 | ATOUSLESCOEURSBIENNESQUELAPATRIEESTCHERE | À tous les cœurs bien nés que la patrie est chère. | 11/11 |
| 4 (p. 55) | bifid, numbers decimated by 3 from 31, blocks 11 | LACRYPTOGRAPHIEESTUNARTDIFFICILE | La cryptographie est un art difficile. | 6/6 |
| 5 (p. 55) | same alphabet, two rounds of blocks 5 | LECHIENESTLESEULANIMALDONTLAFIDELITESOITALEPREUVE | Le chien est le seul animal dont la fidélité soit à l'épreuve. | 13/13 |
| 6 (p. 55) | trifid, decimation by 4 from P; rounds blocks 2, 5 then 4 | AMI+LECTEUR+QUE+PENSEZ+VOUS+DE+CE+SYSTEME+++ | Ami lecteur, que pensez-vous de ce système ? | 9/9 |
| 7 (p. 55) | same, one stop moved | +AMI+LECTEUR+QUE+PENSEZ+VOUS+DE+CE+SYSTEME++ | same sentence | 9/9 |
| 8 (p. 56) | trifid, numbers decimated by 4 from 121; rounds blocks 8 then 10 | CE+QUE+NOUS+RESERVE+LE+VINGTIEME+SIECLE++NUL+NE+LE+SAIT+++ (with the 26th sign removed) | Ce que nous réserve le vingtième siècle, nul ne le sait. | 11/11, one emendation |

Translations:
1. "To believe everything discovered is a deep error: it is taking the horizon for the bounds of the world."
2. "Has enough been written on prehistoric man,"
3. "How dear is the fatherland to all well-born hearts!"
4. "Cryptography is a difficult art."
5. "The dog is the only animal whose faithfulness is proof against everything."
6. "Friend reader, what do you think of this system?"
7. Same as 6.
8. "What the twentieth century holds for us, no one knows."

The bifid alphabet has 25 letters (no W, no `+`), so exercises 3-5 carry no word division. Their words are counted on
the reading.

**Delastelle's conventions, confirmed by exercises 4 and 5.**
- Decimating the numbers (p. 40) means counting 1 on the starting number and taking out every D-th number. The numbers
  taken out go to A, B, C … in turn (+, A, B … for the trifid).
- Decimating by "2 and 5" alternates the two counts.

**Exercise 8: one sign too many.**
- As printed, it decodes only to « Ce que nous réserve » and then breaks. The pre-registered hypotheses all failed:
  convention, round order, counting from 0, one substituted or swapped sign, and a misprinted key (decimation 2-9,
  any start, blocks 1-20).
- We then extended the search, which the pre-registration did not foresee, to one sign added or left out. Candidates
  were ranked by letter trigrams learnt from the book's own OCR.
- Removing the 26th sign, the L in `…JPEK[L]ENU…` (first line), makes the whole text read. That L is clearly printed
  (`images/p56_exercise8.jpg`), so the extra sign goes back to the 1893 enciphering or typesetting, not to our
  transcription.
