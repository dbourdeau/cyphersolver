# Philip IV to the Marquis of Santa Cruz, Madrid, 8 September 1634: the 1634 key (catalogue 4401)

Status: read in part (9 Dec 2026, round 27): 89 of 94 cipher words sure (94.7%), one word under the read bar; five
code words have no value in the sibling decipherments. Key rebuilt by the contributor from contemporary decipherments of
sibling letters of 1634; written up (`docs/santacruz1634.html`).

Contributed by Craig Vander Galien (GitHub @CraigVG, ORCID 0009-0002-7714-2210), issue #1548, 9 Dec 2026. Edition:
https://github.com/CraigVG/santa-cruz-1632-1634-ciphers (commit c3084da), folder `4401/` copied into
`vandergalien/4401/` unchanged, with the 1634 decoder and counter in `vandergalien/code/` (text and key CC BY 4.0, code
MIT). The three 1632 letters of the same batch (issues #1545-#1547) are in key B, a different cipher, and are in
`targets/santacruz1632/`. Tools named by the contributor: OpenAI Codex (1634 key, edition), Google Gemini (blind
transcription, the DEL+ ruling), Anthropic Claude (coordination).

## Document

AHNOB, Toledo, SANTA CRUZ, C.51, D.113, in unit D.106-116 (PARES 12877594, frame 29; 20 Aug - 10 Sept 1634). Philip IV to Álvaro de Bazán,
II marqués de Santa Cruz ("Primo, del mi Consejo de Estado, mayordomo mayor de la Reina y mi Teniente general de la mar"),
Madrid, 8 September 1634, signed *Yo el Rey*. One page: clear address, twelve lines of cipher (217 signs, counted here
without the clear passages), clear date. The archive marks it undeciphered.

Cardinal Albornoz has written how stripped of men the State of Milan was left by the troops the Cardinal-Infante
Ferdinand took with him; Philip charges Santa Cruz to speed the passage of the levies and to succour the state.

## The cipher and the key

A syllabary of two- and three-letter groups (`tin`, `cel`, `pan`, `ton`), numbers (`13`, `16`, `42` = en) and drawn
signs (`Xeq`, `Punder` = e, `DEL`), with word codes (`Cshape` = cardenal) and marks. Not key B of 1632
(`targets/santacruz1632/`: `42` = de, `16` = y there; en and r here).

`vandergalien/4401/key.json`: 191 signs, each with its evidence, every counted value graded D (aligned with a period
decipherment): D.96 (marginal decipherment, PARES 12877555 frame 37), D.101/102, D.103/104 (frames 49-56), D.108/110,
D.111/112, D.114/115 and D.121/122 (PARES 12877672). D.113 itself is not among the sources (checked: no evidence line cites D.113 or frame 29).

Outcome method: key recovered based on plaintext from external sources (decipherments of other letters of the same
correspondence). No held-out test.

**DEL+.** In D.108 the group `42 DEL+ 16` stands where D.112 (the decipherment of D.111, a re-encipherment of the same
dispatch) reads *encargar*; but D.111's own cipher spells *encaminar* syllable by syllable (frame 22). The contributor
rejects the value *carga* and leaves DEL+ unvalued (`rejected_value.json`); *encaminar* in D.113 is a hole. We agree:
the group has two candidate values and no clean pair.

## Check made here (9 Dec 2026, maintainer review)

- Image: PARES 12877594 frame 29 downloaded (not committed); lines 29.00-29.08 compared with the transcription at
  full size: as transcribed.
- Key: every one of the 89 sure words in `words.tsv` reproduced by concatenating the primary values of its groups in
  `key.json` (our own script); all those values are grade D.
- Recount: `words.tsv` has 94 cipher words, 89 sure, 5 holes (priesa `49'`, encaminar `42 DEL+ 16`, os `han~`,
  socorráis `135+ ic`, particular `88`); matches `count.json`. 89/94 = 0.947, under 0.95.
- Reading: `reading_es.md` read as sentences: one continuous chancery paragraph, every hole inside a sentence whose
  frame is sure.
- Prior art: no published text known to the contributor or to us; catalogue 4401 (6 Dec 2026) had none; no clear copy
  identified.

## Remaining gaps

- Codes `49'` (priesa), `han~` (os), `135+` (socorráis), `88` (particular) - blocker: open-codes; never in an aligned sibling pair; the readings are from context only.
- `DEL+` (encaminar) - blocker: open-codes; the only pair contradicts itself (D.112 *encargar* against D.111's spelled *encaminar*).

## Escalation

- [x] siblings: D.96, D.101/102, D.103/104, D.108/110, D.111/112, D.114/115, D.121/122 aligned for the key. The undeciphered
  sibling letters D.99 (24 July 1634, catalogue 4399) and D.107 (20 Aug 1634, catalogue 4400) were not tried; they hold
  no decipherment, so they cannot value the five codes.
- [x] clear-pages: the letter is marked undeciphered; nothing on frame 29 but the clear address and date.
- [x] known-keys: key B of 1632 and key A of 1629-1632 differ (see above).
- [x] print: none found (contributor; catalogue entry).
- [x] key-rebuild: all aligned siblings used; DEL+ examined and left open.
- [x] retry: the five words retried against every pair in `key.json`; none values them.

## Transcription doubts

- `DEL+` (29.07) - read: a taller outline triangle with an attached +, kept apart from DEL; checked: image (here), decode, transcription (the second transcript agrees); a hole.
- `han~` / `han^` (29.08) - read: the forked mark over han; checked: image, decode, transcription (the two transcripts name the mark differently); a hole.
- `33E'`, `49'` (29.05) - read: raised marks kept, not normalised; checked: image (here), decode; `49'` is a hole, `33E'` gives a sure word.
- `puz3` (29.08, 29.10), `Lloop` (29.02, 29.04) - read: one label each, compared with the sibling instances; checked: image (contributor), decode; words sure.
- the one sign on which the two blind transcripts differ (216 of 217 agree, `vandergalien/4401/sign_comparison.json`) - read: as in the published transcription; checked: image (contributor), decode, transcription; it falls in a word that is already a hole.

## Files

- `vandergalien/4401/`: transcription, decryption, words.tsv, reading_es.md, translation_en.md, key.json,
  rejected_value.json, word_plan.txt, sign_comparison.json, TRANSCRIPTION_DOUBTS.md, count.json.
- `vandergalien/code/`: decode_1634.py, count_words.py, replay.py (the contributor's).
- `vandergalien/README.md`, `LICENSE`, `CITATION.cff`, `SOURCES_AND_RIGHTS.md`.
