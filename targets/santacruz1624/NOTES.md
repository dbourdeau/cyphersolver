# Philip IV's key of 1624-1625 in the Santa Cruz papers: Juan de Ciriza to Santa Cruz, 17 October 1624, and Philip IV to the Duke of Feria, 11 October 1625 (catalogue 5453, 5452)

Status: read (9 Dec 2026, round 31). Two documents in one key of 1624-1625, 67 read of 70 total cipher words (0.957):
D.114 (copied chapter to Feria) 64 of 66 (0.970), D.116 (Ciriza) 3 of 4, read under the short-text floor (one hole,
the floor allows two). Key rebuilt by the contributor from two contemporary cipher/decipherment pairs of the same unit
(D.115/D.118 of 16 Oct 1624, D.112/D.113 of 11 Oct 1625); the three holes are single signs no pair values. Written up
(`docs/santacruz1624.html`).

Contributed by Craig Vander Galien (GitHub @CraigVG, ORCID 0009-0002-7714-2210), issues #1625 (catalogue 5452) and
#1626 (catalogue 5453), 9 Dec 2026; filed here by us from the issues. Edition:
https://github.com/CraigVG/santa-cruz-1632-1634-ciphers, tag v1.2.0 (commit caa8fed; Zenodo concept DOI
10.5281/zenodo.24999564), folders `5452/` and `5453/` copied into `vandergalien/` unchanged, with the edition's LICENSE
(text and key CC BY 4.0, code MIT), CITATION.cff and SOURCES_AND_RIGHTS.md. Tools named by the contributor: OpenAI Codex
(source and key alignment, transcription, initial reading, translation, replay), Google Gemini (independent blind
transcription, image adjudication, key-source review), Anthropic Claude (coordination). The contributor credits Brice
Dudout (fonds inventory, K6A) and Michael Brackx (issue #183) for the related later work on the fonds; the key here is
neither of theirs.

**One key, one folder.** The other keys of the Santa Cruz papers have their own folders: Philip IV's cipher A of
1626-1632 (`santacruz1630`, K6A), key B of 1632 (`santacruz1632`), the 1634 key (`santacruz1634`) and the 1635 general
cipher (`santacruz1635`). This key differs from all of them (compared here on the signs they share: K6A 0 of 45 agree,
key B 0 of 18, the 1635 sheet 0 of 56, the 1634 key 4 of 26, the four being ad/ed/id/od = na/ne/ni/no). Both letters
here use the same key: the two `key.json` give the same value for each of their 112 shared signs.

## Documents

Archivo Histórico de la Nobleza (AHNOB), Toledo, SANTA CRUZ, C.49, unit D.111-131 (PARES 12874471, 61 frames).

| catalogue | shelfmark | date | from → to | frames | cipher symbols | cipher words | read |
|---|---|---|---|---|---|---|---|
| 5452 | C.49, D.114 | 11 Oct 1625 | Philip IV → the Duke of Feria (copied chapter, sent to Santa Cruz) | 13 (docket 14) | 146 | 66 | 64 (0.970) |
| 5453 | C.49, D.116 | 17 Oct 1624 | Juan de Ciriza → the Marquis of Santa Cruz | 19 (docket 20) | 13 | 4 | 3 (floor) |

Symbols measured with `docs/_check_profile.py --measure` (line labels included: 136 and 11 cipher groups).

D.114 is a copy of one chapter of the King's letter to Gómez Suárez de Figueroa, Duke of Feria, governor of Milan,
headed "Copia de capitulo de carta de su Md para el Duque de Feria escrita en Md a 11 de octubre", all in cipher, with a
docket "para embiar al Sr Marques de Santa Cruz". D.116 is a clear letter of the secretary Juan de Ciriza with one short
enciphered clause.

What they say. D.114: if the cavalry expected from Naples has not arrived, Feria is to send [Santa Cruz] at once 1,500
horse of those he has, since he will need them; in their [?place] he may use those the Duke of Alba sends; and so in time
that his entry is not delayed for this or any [?other] cause (the Verrua campaign of 1625, context from the contributor's
prior-art notes). D.116: Ciriza's previous courier acknowledged Santa Cruz's letters, this one carries the answer "en la
[?materia] segreta", to which he has nothing to add; the place to beach the Real and the Patrona galleys will be answered
soon.

## Key

`vandergalien/<letter>/key.json`: 133 signs (D.114) and 112 (D.116), every value graded D (aligned on a contemporary
decipherment, with frame and phrase); `key_extensions.tsv` lists the alignments, `5453/sibling_alignments.tsv` the
phrase-by-phrase alignment of the pairs. Sources: D.115 (royal letter of 16 Oct 1624, frames 15-16) with its
decipherment D.118 (frame 22), and D.112 (royal letter to Santa Cruz of 11 Oct 1625, frames 3-5) with its decipherment
D.113 (frames 8-10). Neither pair is a decipherment of D.114 or D.116.

The system: a homophonic syllabary of numbers and two- or three-letter groups (fre/fri/fra = que, son = lo, san = la,
ha = sa, he = se, hi = si, id = ni, od = no), single letters (Cbig = n, 8 = a, 37 = s), a nomenclator of numbers and
groups (129 Duque de Alba, 207 Napoles, 205 mismo, fin caualleria, lar Argel), and marks above a group that cancel it.

Fitting. The pre-target key (`comparison/blind/key_base.json`) reads 45 of 66 words of D.114; the contributor then
aligned 21 more values on the two pairs (e.g. `fin` caualleria and `207` Napoles from D.112/D.113, `yloop` l from
D.115/D.118). None cites D.114 or D.116 as its source (checked here), but they were looked for after the target was
seen. Contamination: D.112/D.113, the same day as D.114, tells Santa Cruz that the King is writing to Feria to send him
1,500 horse if the Naples cavalry is late, "as the enclosed copy shows": the subject and the figure of D.114 were known
from the pair, and two of its codes come from that passage. The substitution of Alba's men and the wording are not in
D.113 (contributor's `PRIOR_ART.md`).

No held-out test: the key was built from all the pairs available.

## Transcriptions

Each letter by Codex, then independently blind by Gemini, disagreements ruled on the image (`TRANSCRIPTION_DOUBTS.md`
of each). D.114: 63 of 66 on the blind transcription, 64 after 13.04:2 was ruled `son` (lo), not `san` (la), from the
closed o and top join (as `son` at 13.04:12): *de los que ahí tenéis*. D.116: the blind transcription agrees on all 10
valued groups; only the unvalued final loop of *materia* differs (D against Oslash).

## Prior art

PARES describes D.114 as a copied chapter of a cipher letter to Feria and D.116 as partly in cipher; D.118 is the
decipherment of D.115, not of D.116. CCE II (1927) entries for October 1624 and October 1625 concern the Netherlands and
do not list these letters. A. Patón Roldán, *El asedio de Verrua de 1625*, pp. 276-279, documents the reinforcements of
October 1625. No continuous reading of either letter was found (contributor's `PRIOR_ART.md`; our own search not
repeated). Not in DECODE (catalogue vetting of 8 Dec 2026: no record).

## Checked here (round 31)

- Each sure word of both `words.tsv` rebuilt by script from the D values of `key.json` and `key_extensions.tsv` for its
  groups (any homophone; nulls dropped; i/y and u/v folded): D.114 64 of 64 rows, D.116 3 of 3 agree.
- Images: PARES 12874471 frames 13 (D.114) and 19 (D.116) downloaded and compared by eye with `transcription.txt`: every
  line agrees group for group (fine superscript marks not judged at this resolution).
- Key comparisons with the other keys of the fonds, and agreement of the two letters' keys, as above (our script).
- The readings (`reading_es.md`) read as Spanish: D.114 two sentences of chancery Spanish with two bracketed holes; D.116
  a four-word clause inside the clear letter.
- Not run: the contributor's `code/replay.py`.

Counts: D.114 **64 read of 66 total cipher words (0.970)**; D.116 **3 read of 4 (0.75), read under the short-text floor**
(fewer than 40 cipher words, one hole against an allowance of two); together 67 of 70 (0.957). The contributor's issue
classes D.116 "read in part" because 3/4 is under 95%; the README floor (19 Nov 2026) applies per document, so it is
read here. The nomenclator code 129 is counted as three words (*Duque de Alba*), as in the contributor's ledger; as one
word D.114 is 62 of 64 (0.969). Outcome: key recovered based on plaintext from external sources (contemporary
decipherments of other letters of the same unit), read.

## Remaining gaps

- D.114 *lugar* (13.05:13, `sun` unvalued: [sun] ga r) - blocker: open-codes; `sun` occurs in neither pair.
- D.114 *ninguna* (13.09:12-13.10:1, final `na` unvalued: ni n gu [na]) - blocker: open-codes; the sign is in neither pair.
- D.116 *materia* (19.01:4-7, final loop `Oslash` unvalued, `il` i/ri) - blocker: open-codes; the loop occurs in neither pair.

## Escalation

- [x] siblings: unit D.111-131 (PARES 12874471): the two cipher/decipherment pairs D.115/D.118 and D.112/D.113 aligned by
  the contributor; the other items of the unit not surveyed for further pairs of this key.
- [x] clear-pages: D.116's clear text read (it frames the clause); D.114 has only its clear heading and docket.
- [x] known-keys: K6A (`santacruz1630`), key B, the 1634 key and the 1635 sheet compared here: none fits (above).
- [x] print: CCE II, Patón Roldán and web searches by the contributor (`PRIOR_ART.md`): no text of either letter.
- [x] key-rebuild: 21 values aligned on the pairs after the first pass; `qu` (gu) attested at 13.09:14.
- [x] retry: the three holes retried against both pairs: the signs do not occur there.

## Transcription doubts

- D.114 13.04:2 `son` against `san` - read: son (lo); checked: image (contributor, frame 13 seen here), decode, transcription (Gemini blind gives san); with san the count is 63 of 66.
- D.114 13.09:14 `qu` against `zu` - read: qu (gu, attested in the pairs); checked: image (contributor), decode, transcription; the word stays a hole for `na`.
- D.114 13.06:10-12 cancelled `12^f 140^ot 37^ot`, 13.05:1 `ed^f` - read: cancelled groups (marks attested in D.115/D.118 and D.112/D.113); checked: image (contributor, frame 13 seen here), decode, transcription.
- D.114 the repeated *de los de los* (13.06:13-13.07:3) - read: written twice, kept and counted; checked: image (frame 13 seen here: Ycross son xu / Ycross son 37), decode.
- D.116 19.01:7 final loop (Oslash against D) - read: unvalued; checked: image (contributor, frame 19 seen here), decode, transcription (Gemini blind gives D); a hole either way.
- D.116 19.01:6 `il` - read: i or ri (both attested); checked: image, decode; *materia* is a hole.

## Files

- `vandergalien/`: the contributor's folders `5452/` and `5453/` as published (transcription, decryption, words.tsv,
  reading_es.md, translation_en.md, key.json, key_extensions.tsv, KEY_METHOD.md, PRIOR_ART.md, TRANSCRIPTION_DOUBTS.md,
  count.json, comparison/blind/), with LICENSE, CITATION.cff, SOURCES_AND_RIGHTS.md.
- Page images are not committed (PARES 12874471).
