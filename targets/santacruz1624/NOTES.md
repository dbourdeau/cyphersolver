# Philip IV's key of 1624-1625 in the Santa Cruz papers: Juan de Ciriza to Santa Cruz, 17 October 1624, Philip IV to the Duke of Feria, 11 October 1625, and Philip IV to Santa Cruz, 4 May and 11 August 1625 (catalogue 5453, 5452, 5451, 5485, 5450)

Status: read in part, open avenues (9 Dec 2026, round 32). Three documents read in one key of 1624-1625, 128 read of 142
total cipher words (0.901): D.114 (copied chapter to Feria) 65 of 66 (0.985), D.116 (Ciriza) 4 of 4 (1.000),
D.94 second paragraph (to Santa Cruz, 11 Aug 1625) 59 of 72 (0.819). D.94 is under the 95% bar, so the folder is read in
part; its holes are signs with two values or none in the key, which more pairs of the unit could still settle (Remaining
gaps). Two more letters in the key were found deciphered at the time: D.28 (4 May 1625) is the cipher of D.29, and D.86
(11 Aug 1625) is the letter of D.92 enciphered again, deciphered in D.93. Key rebuilt from contemporary
cipher/decipherment pairs of the same fonds, twice and independently: by Craig Vander Galien from two pairs, and by Brice
Dudout from twenty (K8). Written up (`docs/santacruz1624.html`).

**Round 32 (9 Dec 2026): merged from `santacruz1625`.** Brice Dudout's PR #1631 filed D.28, D.86 and D.94 as a new
folder `santacruz1625` with his key K8 of 1624-1626. K8 is the key of this folder (one key, one folder): its training
pairs include D.112/D.113 and D.115/D.118, the two pairs Craig Vander Galien built his key from, and the two keys give the
same value for 83 of the 98 signs they share; 10 of the other 15 differ only in spelling (y/i, h/nothing, u/v, ch/c,
reyno/reino) and five differ in value or extent (70 go/m, dor infante/te, il i/ri, G g/c, 205 mismo/mi). His files are in
`dudout/` as sent (his NOTES as `dudout/NOTES_contributed.md`, his profile as `dudout/profile_contributed.json`); the two
contributors filed different letters (5452/5453 against 5485/5450/5451), so nothing is filed twice.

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

**One more letter in this key (27 Dec 2026).** The Spanish ambassador in London to Olivares, 2 July 1624 (BNE Mss/9373, catalogue 11987) is in the
same royal cipher: Andrew Sabo, issue #4449, 75 of 88 shared signs. It is in [coloma1624](../coloma1624/NOTES.md), read in part, with its own
profile, and is not in the counts of this folder.

## Documents

Archivo Histórico de la Nobleza (AHNOB), Toledo, SANTA CRUZ, C.49: unit D.111-131 (PARES 12874471, 61 frames) for D.114
and D.116; D.28 in PARES 12820500, D.86 in 12821088, D.94 (with D.90 and D.95) in 12874290.

| catalogue | shelfmark | date | from → to | frames | cipher symbols | cipher words | read |
|---|---|---|---|---|---|---|---|
| 5452 | C.49, D.114 | 11 Oct 1625 | Philip IV → the Duke of Feria (copied chapter, sent to Santa Cruz) | 13 (docket 14) | 146 | 66 | 65 (0.985) |
| 5453 | C.49, D.116 | 17 Oct 1624 | Juan de Ciriza → the Marquis of Santa Cruz | 19 (docket 20) | 13 | 4 | 4 (1.000) |
| 5451 | C.49, D.94, second paragraph | 11 Aug 1625 | Philip IV → the Marquis of Santa Cruz | 13 (12874290) | 142 | 72 | 59 (0.819) |
| 5485 | C.49, D.28 | 4 May 1625 | Philip IV → the Marquis of Santa Cruz | 3 (12820500) | 447 | - | deciphered at the time (D.29) |
| 5450 | C.49, D.86 | 11 Aug 1625 | Philip IV → the Marquis of Santa Cruz | 51-53 (12821088) | 115 transcribed | - | deciphered at the time (D.93 of D.92) |

Symbols measured with `docs/_check_profile.py --measure` (line labels included: 136 and 11 cipher groups; D.94 and D.28
from `dudout/transcription_D94_par2.txt` and `dudout/transcription_D28.txt`; D.86 only its opening and closing lines are
transcribed).

D.114 is a copy of one chapter of the King's letter to Gómez Suárez de Figueroa, Duke of Feria, governor of Milan,
headed "Copia de capitulo de carta de su Md para el Duque de Feria escrita en Md a 11 de octubre", all in cipher, with a
docket "para embiar al Sr Marques de Santa Cruz". D.116 is a clear letter of the secretary Juan de Ciriza with one short
enciphered clause.

What they say. D.114: if the cavalry expected from Naples has not arrived, Feria is to send [Santa Cruz] at once 1,500
horse of those he has, since he will need them; in their place he may use those the Duke of Alba sends; and so in time
that his entry is not delayed for this or any [?other] cause (the Verrua campaign of 1625, context from the contributor's
prior-art notes). D.116: Ciriza's previous courier acknowledged Santa Cruz's letters, this one carries the answer "en la
materia segreta", to which he has nothing to add; the place to beach the Real and the Patrona galleys will be answered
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

No held-out test of this key: it was built from all the pairs available.

K8 (`dudout/key.tsv`, Brice Dudout, frozen 28 Oct 2026, SHA-256 873703cc... with its original French header): 220
groups kept from a monotone EM alignment of 20 cipher/decipherment pairs of 1624-1625 in the same fonds (D.9/10, D.11/15,
D.30/29, D.51/52, D.53/54, D.55/56, D.72/73, D.77/78, D.79/80, D.81/82, D.83/84, D.92/93, D.94 first paragraph/D.95,
D.102/103, D.106/107, D.112/113, D.115/118, D.125/127 and others), each value with at least two attestations and 60%
agreement. Held-out tests, one measurement per pair never used before (words with every letter recovered): earlier keys of
the family 0.80 (D.79/80), 0.715 (D.72/73), 0.717 (D.115/118), 0.756 (D.125/127), K8 0.537 (D.120/121, another hand), and
K8 0.781 on D.28 against D.29 (pre-registered, RFC 3161 time stamp of 9 Dec 2026 18:08:01 GMT; best of 200 shuffled keys
0.301; `dudout/validation/`). The 0.85 bar is missed and the margin over the controls is met: the key is partial, its
ceiling set by signs with two values (7 h/nothing, 9 e/i, barred p u/b) and rare nomenclator codes. D.94 was not used to
build K8 beyond its first paragraph (the D.95 pair); its second paragraph is read with values from the other pairs.

## D.28 and D.86: deciphered at the time (catalogue 5485, 5450)

D.28 (Aranjuez, 4 May 1625, wholly in cipher). PARES files D.29 as the "probable descifrado de D.30"; D.30 is a partly
enciphered duplicate. K8 decodes D.28's first line as D.29's first line ("Por la vía de Barcelona se ha tenido aviso de
vuestra llegada con las galeras de Sicilia a esa ribera"), its middle as the cipher passage of D.30, and its end as D.29's
end ("fiando de vos que será todo con mucho acierto"); the held-out measurement on D.28 against D.29 (0.781 of words, best
control 0.301) is itself the evidence that D.29 is D.28's text. D.29 is the decipherment of D.28 (`dudout/decryption.txt`
gives the decoding of all 447 transcribed tokens).

D.86 (Madrid, 11 Aug 1625, marked duplicado). The same clear opening as D.92 ("He visto vuestras cartas de 21 y 22 del
pasado que vinieron con las seys galeras que llegaron a Barcelona") and the same cipher text with other homophones: first
two cipher lines 42 of 51 tokens identical in order, last lines 51 of 64 (`dudout/scripts/duplicates.py`, rerun here,
same counts). D.93, "Descifrado de D.92", deciphers D.86 too. Only the opening and closing lines of D.86 are transcribed;
the identity rests on them.

Both are "read from existing decipherment" items, not counted in the reading above; they leave the catalogue as found
deciphered at the time.

## D.94: the second paragraph (catalogue 5451)

D.94's first paragraph is the cipher of D.90 of the same day and is deciphered in D.95 ("descifrado parcial"), which
also gives the first words of the second paragraph and stops. The rest of the second paragraph was not deciphered at the
time. Reading (`reading_D94.md`, from Brice Dudout's `dudout/reading.md`, recounted here): Feria has offered, through
Antonio Ferrer, Grand Chancellor of Milan, to give two artillery pieces for the King's ships; the King orders Feria to have
them handed to ‹the captain?› Martolosi, who is to receive them and carry them to [Spain] in the ships in his charge.
**59 read of 72 total cipher words (0.819).** The contributor counted 55: *ha*, *ofrecido* and *gran* are given by D.95
(frame 15, seen here), and *haga* is *haga* whichever value 15 has (h or nothing). The 13 holes: 7 words on signs with
two values or none (piezas, las, embío, vaya, recibir, traiga, tiene), 3 restored (dos, dar, España), 3 codes with no value
(‹tes›, ‹47›, ‹cro›).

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
decipherments of other letters of the same unit), read. (Round 32: with D.94 added the folder is read in part; see
Status.)

## Checked here (round 32)

- The two keys compared sign by sign (our script over `vandergalien/*/key.json` and `dudout/key.tsv`): 98 shared signs,
  83 equal, 10 equal up to spelling, 5 different (above).
- D.94 frame 13 (PARES 12874290) compared with `dudout/transcription_D94_par2.txt`: every line agrees group for group;
  two marks are not in the transcription, an x above the 12 of *dos* and a superscript r-like mark on 47 (Transcription
  doubts). D.95 (frame 15) read: "El Duque de feria a ofrecido por medio del gran canciller Ant.o Ferrer que daria".
- `dudout/scripts/score_heldout.py` rerun: S = 0.781 (73 words), controls max 0.301, FAIL, as filed. The time stamp
  reply's message imprint is the SHA-256 of `dudout/validation/PREREG-C10.md` (da8bf4e6...), stamped 9 Dec 2026 18:08:01
  GMT, before the PR (18:17 GMT).
- `dudout/scripts/duplicates.py` rerun: 42 of 51 and 51 of 64, as filed.
- D.94 decoded with `dudout/scripts/decode.py`: the sure words of `reading_D94.md` are the key's output, apart from
  *ha*, *ofrecido* and *gran*, which D.95 gives.
- Not checked: D.28 and D.86 on the frames (the contributor's transcriptions are used as filed).

## Remaining gaps

- D.94 *piezas*, *tiene* (9 = e or i) - blocker: workable; both values are confirmed in the pairs (30 Dec 2026, below).
- D.94 *embío*, *recibir* (barred p, u or b) - blocker: workable; the same.
- D.94 *vaya* (31 unvalued), *dar* (`f_` unvalued) - blocker: workable; signs not kept in K8 (fewer than two
  attestations); a further pair may value them.
- D.94 *traiga* (`xi_`, el or t) - blocker: workable; not a slip: `xi_` is t in 8 places of the pairs (30 Dec 2026,
  below); one sign with two values, or two signs to be told apart on the image.
- D.94 *las* (cipher *la*) - blocker: workable; to be checked on a sharper image.
- D.94 *España* (146) - blocker: workable; España in D.92/D.93, españo- in *españoles* (`146 sen 37`) in D.112/D.113
  (30 Dec 2026, below); D.137/D.139 is not transcribed and was not checked.
- D.94 ‹tes›, ‹47›, ‹cro›, *dos* (12 with an x above) - blocker: open-codes; ‹tes› is *artillería* in its
  only place in a pair (D.79/D.80), so probable; no pair values the others (‹cro› recurs in D.108, which has no decipherment).
- D.86: the middle of the letter is not transcribed - blocker: workable; not needed for the identification.

- D.114 *lugar* (13.05:13-15): resolved on 30 Dec 2026 (`sun` = lu, 3 of 3 places in three pairs; D.114 is 65 of 66; see below).
- D.114 *ninguna* (13.09:12-13.10:1, final `na` unvalued: ni n gu [na]) - blocker: open-codes; the sign is in neither pair.

## Escalation

Round 32 (D.94, D.28, D.86):
- [x] siblings: K8 from 20 pairs of 1624-1625 (Brice Dudout); D.90 (same cipher as D.94 paragraph 1) and D.95 used; D.92/D.93
  for D.86; D.29/D.30 for D.28.
- [x] clear-pages: D.95 read on frame 15; it covers the first words of the D.94 paragraph only.
- [x] known-keys: Craig Vander Galien's pair key (`vandergalien/`) applied to D.94 (it gives 15 = h, 7 = h; nothing for 9,
  31, F, X, C, 146, tes, 47, cro).
- [x] print: no edition of D.94 known (contributor; CCE II as above).
- [ ] key-rebuild: further pairs of the unit for 9, F, 31, f_, 146.
- [ ] retry: after a key rebuild.

Rounds 31 (D.114, D.116):

- [x] siblings: unit D.111-131 (PARES 12874471): the two cipher/decipherment pairs D.115/D.118 and D.112/D.113 aligned by
  the contributor; the other items of the unit not surveyed for further pairs of this key.
- [x] clear-pages: D.116's clear text read (it frames the clause); D.114 has only its clear heading and docket.
- [x] known-keys: K6A (`santacruz1630`), key B, the 1634 key and the 1635 sheet compared here: none fits (above).
- [x] print: CCE II, Patón Roldán and web searches by the contributor (`PRIOR_ART.md`): no text of either letter.
- [x] key-rebuild: 21 values aligned on the pairs after the first pass; `qu` (gu) attested at 13.09:14.
- [x] retry: the three holes retried against both pairs: the signs do not occur there.

## Transcription doubts

- 12 with an x above (D.94 13.03, before xir 9 92 37, piezas) - read: kept as a group, [dos] a hole; checked: image, decode; frame 13 seen in round 32, no second transcription; if the x cancels the group the paragraph has 71 words and 59 of 71 are read.
- 47 with a superscript r-like mark (D.94 13.04, as 65 at the end of paragraph 1) - read: unvalued either way; checked: image, decode; frame 13 seen in round 32, no second transcription.
- D.114 13.04:2 `son` against `san` - read: son (lo); checked: image (contributor, frame 13 seen here), decode, transcription (Gemini blind gives san); with san the count is 63 of 66.
- D.114 13.09:14 `qu` against `zu` - read: qu (gu, attested in the pairs); checked: image (contributor), decode, transcription; the word stays a hole for `na`.
- D.114 13.06:10-12 cancelled `12^f 140^ot 37^ot`, 13.05:1 `ed^f` - read: cancelled groups (marks attested in D.115/D.118 and D.112/D.113); checked: image (contributor, frame 13 seen here), decode, transcription.
- D.114 the repeated *de los de los* (13.06:13-13.07:3) - read: written twice, kept and counted; checked: image (frame 13 seen here: Ycross son xu / Ycross son 37), decode.
- D.116 19.01:7 final loop (`Oslash` against `D`) - read: `D` (`a`, K8 40/52); checked: image (frame 19 internal blind visual check against *Dios* on the same folio), decode, transcription.
- D.116 19.01:6 `il` - read: `ri` (Grade D, D.115/D.118 *desta materia*); checked: image, decode.

## Files

- `reading_D94.md`: the D.94 reading as recounted here, with the English translation.
- `dudout/pair_checks.tsv`, `dudout/scripts/count_words.py`: the check of 30 Dec 2026 (below).
- `dudout/`: Brice Dudout's files from PR #1631 as sent (transcriptions of D.28, D.86/D.92 opening and closing, D.94,
  key K8, decryption, reading, translation, scripts, the pre-registered held-out test), his NOTES as
  `NOTES_contributed.md` and his profile as `profile_contributed.json`; the run path in `validation/validation.txt` changed
  to this folder.

- `vandergalien/`: the contributor's folders `5452/` and `5453/` as published (transcription, decryption, words.tsv,
  reading_es.md, translation_en.md, key.json, key_extensions.tsv, KEY_METHOD.md, PRIOR_ART.md, TRANSCRIPTION_DOUBTS.md,
  count.json, comparison/blind/), with LICENSE, CITATION.cff, SOURCES_AND_RIGHTS.md.
- Page images are not committed (PARES 12874471).

## D.116 blind visual check (24 Dec 2026)

- `19.01:7` (*materia*): internal blind visual check of PARES 12874471 frame 19 confirms italic capital `D` (high confidence, matching Ciriza's own capital `D` in *Dios* on the same page and agreeing with the earlier internal blind transcription). With K8 `D = a` (40/52 in `dudout/key.tsv`) and Grade D `ta = ma`, `len = te`, `il = ri` (`5453/key_extensions.tsv`), *materia* reads mechanically, bringing D.116 to **4 of 4 (100%)** and the folder to **127 of 142 (89.4%)**.

## Open signs checked against the pairs (30 Dec 2026)

By Brice Dudout, with Claude Opus 5.6 agents. The rule and the list of values were written and hashed (SHA-256 2a474b59...)
before the measurement, on this machine only (no outside time stamp). Rule: a value counts when at least two places in two
pairs give it and no place gives another; one place is probable; a sign with two values stays a hole. 22 texts
were searched: 19 of the 20 that K8 was built from (the short second piece of D.9/D.10 was left out), D.120/D.121 and
D.140/D.142 (outside K8), and the held-out part of D.28/D.29. Each place is found by the K8 values of its neighbours, the tested sign left out. Every place cited is in
`dudout/pair_checks.tsv`; `dudout/scripts/count_words.py` recounts the 142 words.

| sign | word | places found | outcome |
|---|---|---|---|
| `sun` | D.114 *lugar* | lu 3 of 3: *Luys* de Morales (D.11/D.15), Cata*lu*ña (D.125/D.127), des*lu*cida (D.120/D.121, another hand, outside K8) | read |
| 146 | D.94 *España* | *España* (D.92/D.93); *españo*-les (D.112/D.113, `146 sen 37`, placed by hand) | probable: the two endings differ |
| `tes` | D.94 ‹tes› | *artillería*, one place (D.79/D.80) | probable; it would give *piezas de artillería de la que hay* |
| `xi_` | D.94 *traiga* | t in 8 places, 7 of them before `al` or `ol`; el in most others | two values, hole |
| 9 | D.94 *piezas*, *tiene* | e and i both frequent; e in 3 of 3 after `lin` | two values, hole |
| barred p | D.94 *embío*, *recibir* | b and u both frequent; b in 18 of 18 between 80 and an i sign (*embi-*, *imbierno*), but u after 80 in *convendrá*; after 94, u 4 and b 1 | two values, hole |
| 31, `f_`, `na`, 47, `cro` | five words | no usable place in a pair | hole |

Limits: the pairs are Brice Dudout's transcriptions and were not looked at again on the images, so that `sun` in D.114 is
the same drawn sign as `sun` in the pairs rests on the two transcribers' labels. One family of models did the work and no
person has read the places. `sun` is entered in `vandergalien/5452/key_extensions.tsv`, not in `key.json`. For the maintainers: if every two-valued sign above were accepted from its context, with 146,
the count would be 134 of 142, still one word under 95%.
