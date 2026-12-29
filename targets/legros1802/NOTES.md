# Secret notes on priests in the Limoges clergy register, after 1802

Status: read in part (29 Dec 2026). The notes in signs are read: 32 of 35 words (91.4%), 59 of 59 signs. The groups of accented letters on the same two pages are not read. Key state: recovered for the signs. Catalogue 11455.

The register of the clergy of the diocese of Limoges was begun by canon Martial Legros (Archives départementales de la Haute-Vienne, 2 JJ). Beside the career of a priest there are sometimes notes in secret signs. Daniel Tant printed pages 168 and 169 in ["L'évêque cryptographe"](https://www.arcsi.fr/doc/Tant/EvequeCryptographe.pdf) (ARCSI) and wrote that the meaning was not known, because no key survives. chikchikchak read the notes in signs from these two pages (issue #4987).

| Entry | Signs | Words | Holes | Text |
|---|---|---|---|---|
| Charel (François) | 43 | 26 | 2 | an "intruder" in two dioceses, known in 1802 only for that and for misconduct |
| Charles (Jean-Baptiste) | 6 | 5 | 1 | "not too good a character" |
| Charraing (Jean) | 10 | 4 | 0 | "apostate during the Revolution" |

*Intrus* was the word for a priest who took a parish under the Civil Constitution without the lawful bishop. The clear text says that Charel was constitutional curé of Argentat in 1792.

## The key

`key.tsv`. One sign is one spoken syllable. The upper part is the consonant, the lower part the vowel; a tail makes the vowel nasal (an, in, on), a bar adds r (tr, br), an arm on the right closes the syllable. The spelling follows the sound: *né tè ko nu* is *n'était connu*. The ending *-sion*, *-tion* is written *zon*, *son*, both times.

Three values occur only once: *io*, *br* and *b*. The words that need them (*diocèse*, *Brival*, *bon*) are counted as holes, though the sense asks for them. *Il a* is counted as one word, because the signs divide it *i-la*.

## Checks in the review

- An AI agent went through the 59 signs on Tant's facsimile with the table: each has the parts that the table asks for. The first sign of Charel is faint.
- The parts were counted from the copy by script; the counts agree with the author's table.
- `python -X utf8 decode.py --check` repeats the word count.
- The author reports a computer search from random keys that reached the same text and 25 of 27 values, with the names of the two dioceses in its word list, added after the reading. Most runs got stuck, and with the plain word list one partly nonsensical key scored slightly higher. It was not run again here. The programs and their output are in [`search/`](search/README.md).
- One web search found no earlier reading. No person has checked the reading.

"M. Brival" may be Jean-Joseph Brival, constitutional bishop of the Corrèze (the author's suggestion, not proved).

## Transcription doubts

- Charel, sign 1 - read: i; checked: image, decode; small and faint, the words are *il a*
- Charel, sign 21 - read: moj; checked: image, decode; the word is *Limoges*; dark, the filled loop of *m* and the arm of *j* can be seen

## Remaining gaps

- The groups of accented letters under Charles, Charraing and Charreyron, five short groups in another system - blocker: too-short; more pages of the register would help.
- The rest of the register (A to G) - blocker: needs-physical-access; only two pages are published.

## Escalation

- [n/a] siblings: only two pages are published
- [x] clear-pages: the clear career notes agree with the text
- [x] known-keys: the author compared shorthand tables of Coulon de Thévenot, Cossard and Ramsay: no match
- [x] print: Tant gives no reading
- [x] key-rebuild: the table was built from the signs
- [n/a] retry: all signs were gone through again with the table in the review; the accented letters are too short to try until more pages can be seen

## Credit

chikchikchak, with Claude Code (Claude Opus 5.6): key, reading and translation (text CC BY 4.0, code MIT). Daniel Tant (ARCSI): the facsimile and the report of the unread signs. Sign codes, counts and this note: the project's review (an AI agent). The facsimile is linked, not copied.
