# Alfonso to José Gracián de Zorrilla, Lisbon, 12 March [1817]: the "residual" cipher rows and their gloss (AGI Estado 100 N.113 (2); catalogue 4742)

Status: read (9 Dec 2026, round 29): 23 read of 24 total cipher words (0.958), read from the existing decipherment: the
interlinear gloss on the same page runs on to the end of the cipher, so the three rows the catalogue called unread are
glossed. The one hole is *portugueset* for *portugueses*.

Archivo General de Indias, Seville, ESTADO,100,N.113 (2), PARES 6171055 (Bicentenario) and 69380 (ParesBusquedas, the
whole N.113, 12 fols), frame 5 (cipher) and frame 6 (end of the letter, "Lisboa 12 de Marzo", signed *Alfonso*, address
*Sr. Dn. José Gracián de Zorrilla y Co.*). The year is the archive's (PARES: "Lisboa, 12 marzo /1817/"). PARES describes
N.113 as six letters of "un tal Alfonso" to José Gracián de Zorrilla, "del comercio de Madrid", 7 to 29 March 1817;
letters 1 (7 March, frames 1-2) and 2 (12 March, frames 5-6) are partly in cipher.

**Contributed by Craig Vander Galien (GitHub @CraigVG, ORCID 0009-0002-7714-2210), issue #1602, 9 Dec 2026.** Edition:
https://github.com/CraigVG/santa-cruz-1632-1634-ciphers, folder `existing-decipherments/4742/` (commit 5272839, Zenodo concept
DOI 10.5281/zenodo.24999564), copied into `vandergalien/` unchanged (text and key CC BY 4.0, code MIT, per its LICENSE). Tools
named by the contributor: OpenAI Codex (transcription, gloss collation, key alignment, replay), Anthropic Claude
(coordination). He presents it as a catalogue correction, not a new decipherment.

## The cipher

Lower-case letters for letters, written without word division, in two alphabets (`vandergalien/key.json`): alphabet A
(rows 1-2 of frame 5 and the 7 March letter; e.g. z = e, x = o, m = r) and alphabet B (from row 3 on; e.g. x = e, w = o,
c = a), each row group opening with an indicator (*fedcba* before row 1, a six-letter group before row 3, both read as
nothing). Row 1 of frame 5 opens *fedcba ñeoz gaevmx tseq* = *hace quatro dias*. Alphabet B: 21 letter values aligned
from the gloss of row 3 (*corre la voz de que 15 mil ingleses vendran*) and row 4, plus B:ñ = x from the gloss's *excto*
(`key_extensions.tsv`). The 7 March letter's alphabet A predicts 73 of 76 aligned letters of the glossed rows 1-2 of
12 March (3 unknown, none contrary; `holdout.json`), so the two letters share the table.

## The scope and the gloss

The catalogue (entry 4742) took the three bottom rows of the cipher block (rows 4-6) as unread because their interlines
are blank. The gloss is written in four lines over rows 1-4 and runs on in sense beyond them (seen here on frame 5):

> hace 4 dias q. se ha dado orden p.a poner en pie las milicias en el termino / de diez dias. Corre la voz de q. 15 mil
> Ingleses vendran a Portugal a reemplazar / igual numero de P.gueses y q. iran al excto de ocupacion / sigue la idea de
> q. Lecor no adelanta.

Its last line, *sigue la idea de q. Lecor no adelanta*, is row 6. The PARES description of letter 2 carries the gloss's
content too ("se ha dado orden para poner en pié las milicias y ... corre la voz de que llegaron 15.000 soldados
ingleses"). So the scope is read from the existing decipherment; what is added is the letter-level transcription and the
check that the cipher says what the gloss says.

Scope as filed (`vandergalien/transcription.txt`): the last five letters of row 3 (*vendr*, to complete the word) and rows
4-6, 111 letters, 24 words. Rows 1-3 are not transcribed letter by letter in the folder; their alignments with the gloss
are in `vandergalien/alignments.tsv` (word by word).

## Checked here (round 29, 9 Dec 2026)

- Frame 5 opened from PARES (69380, image 5, 802 x 988) and rows 3-6 compared letter by letter with `transcription.txt`
  at three times enlargement: rows 4, 5 and 6 agree (38, 33 and 35 letters); row 3 ends *ixkrm* as transcribed. The
  contributor's sign labels (k for the double-stemmed letter, s for the short hooked v-form, q straight against g looped)
  are consistent with the image.
- The four gloss lines read as quoted above; the last one stands above row 4 but gives the words of row 6.
- `docs/_replay.py`: the key reproduces the reading, 23 of 24 words exact, the one difference marked
  (*portugueset* against *[?portugueses]*); every difference marked.
- Frame 6: the letter closes "Lisboa 12 de Marzo", signed *Alfonso*; no year on the page.

Count: **23 read of 24 total cipher words (0.958)**; the hole is *portugueses*, whose last cipher letter gives t. The
gloss's *y* before *q. iran* has no cipher letter and is not counted.

Outcome: **read from existing decipherment**, class read; key recovered (alphabet B rebuilt from the gloss by the
contributor), codes open 0.

## Prior art

The gloss on frame 5 is the decipherment of the time, and the PARES description summarises it. The contributor's searches
(`vandergalien/PRIOR_ART.md`) and the catalogue vetting found no printed reading. The project's former catalogue entry 743
grouped this reference with other records, with no reading. Not checked against DECODE here beyond the catalogue vetting
("no DECODE reading").

## Remaining gaps

- *portugueset*: last cipher letter s-form (= t), where the gloss has *P.gueses* - blocker: too-short; one letter, read as
  a writer's slip by sense but counted as a hole

## Escalation

- [x] siblings: the 7 March letter (frames 1-2) gives alphabet A and predicts the glossed rows of 12 March (73/76).
- [x] clear-pages: the gloss on frame 5 is the decipherment.
- [n/a] known-keys: the table is rebuilt from the glosses.
- [x] print: contributor's searches and the catalogue vetting: nothing printed; the PARES description summarises the
  content.
- [n/a] key-rebuild: every letter of the scope has a value.
- [n/a] retry: one letter left, a writer's slip.

## Transcription doubts

- B:s, last letter of *portugueset* (row 5, ninth letter) - read: s (t); checked: image, decode; the short hooked form
  that is t in *exercito* and *adelanta* (the s of the word is the straight q); the gloss has *P.gueses*; kept as
  written, the word counted a hole
- B:ñ (row 5, in *exercito*) - read: ñ (x); checked: image, decode; barred n; the gloss writes *excto*
- B:k (rows 4-6) - read: k (n); checked: image, decode; the double-stemmed letter, giving *n* in *numero*, *no*,
  *adelanta*, *ocupacion*
- B:r after w (row 5, *de* before *ocupacion*) - read: r (d); checked: image, decode; a short stroke the contributor notes
  could be taken for i; d gives the glossed *de*

## Sources

- PARES, AGI ESTADO,100,N.113, description and images: https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/69380 ;
  Bicentenario record of N.113 (2): https://pares.cultura.gob.es/BicentenarioIndependencias/catalogo/description/6171055
- Craig Vander Galien, *Philip IV's Santa Cruz cipher correspondence, 1631-1635*, appendix "existing decipherments",
  GitHub CraigVG/santa-cruz-1632-1634-ciphers, Zenodo 10.5281/zenodo.24999564.
