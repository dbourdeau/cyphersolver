# garciaguerra1871: G. García, Zacatecas, and Gen. Donato Guerra, May 1870 to June 1871: four telegrams in one simple substitution (catalogue 11477)

Status: read. Four telegrams. Since 1 January 2027 the key rests on a clear text of the time: the telegram of 8 May 1870 has one in its margin (issue #5896). It corrects two values (16 = f, 76 = b), and with them the two telegrams of 1871 were counted again: 23 of 27 cipher words on 6 June and 4 of 6 on 17-18 March 1871 (floor for short texts). [Reading](reading_1871.md) · [English](translation_1871.md) · [word by word](words_1871.tsv) · [check](decode_1871.py). No person has checked the images or the reading.

Published first: Mark Vladimir Prizmic put two telegrams of this folder (9875 p. 25 and p. 50) on Zenodo on 29 December 2026 (*Twenty-two cipher telegrams of the Mexican War Ministry, 1868-1880*, nos. 10 and 11, https://doi.org/10.5281/zenodo.25750149). They came here on 1 January 2027; his paper was found on 2 January.

1 January 2027: 2 more telegrams (issue #5896; 2 read), in the section "Two more telegrams in this key, May 1870: a clear copy". All 4 texts of the folder: 4 read; 62 of 68 cipher words (91.2%).

The state until then (22 December 2026), kept for the record: decoded, not read; held-out test failed, key proposed, not validated. There is no reading_review. 29 of 33 cipher words come from the key without a slip (88%); counting words with one wrong number, as the table does, gives 31 of 33, 2 probable. The held-out test **did not meet** its criterion (0.514; best of 200 shuffled keys 0.432). No person has checked the images or the reading. The files in `texts/` and the tables below are of that state.

## The documents

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, on Memórica México.

| id | PDF pages | date | route | numbers | sure | probable | open | words |
|---|---|---|---|---|---|---|---|---|
| 9288-20 | [exp. 9288, p. 20](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9288.pdf#page=20) | 6 Jun 1871 | G. García (Zacatecas) -> Minister of War (Mexico City) | 136 | 25 | 2 | 0 | 27 |
| 10846-27 | [exp. 10846, p. 27](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10846.pdf#page=27) | 17-18 Mar 1871 | Gen. Donato Guerra (Durango) -> Minister of War (Mexico City) | 37 | 6 | 0 | 0 | 6 |

PDF of exp. XI/481.4/10846: SHA-256 `28dba66a5a2d36ea466abc87b739a84f790c783c637d60168d3808030f85f56c`, downloaded 22 Dec 2026.
PDF of exp. XI/481.4/9288: SHA-256 `637dc55f5ad8cef8098fa91ebd9f18bb612dc9262a2a17485259782b1c332ad0`, downloaded 22 Dec 2026.
Memórica serves the PDF without an account. We did not find the reuse licence of the item, so no image or crop is here, only links.

## The system and the key

Simple substitution: one number for each letter, with a second number for a few (r 47/97, s 65/165). Until 1 January 2027 the key was proposed, not validated, and had 16 = a and 76 = v; the clear copy of 8 May 1870 gives 16 = f and 76 = b (76 stands for *v* in *van* and *sublevó*), numbers 12-165, no order found.

Values and their source are in `key.tsv`; `?` marks a number without a value.

## How it was solved

1. Simulated annealing on García's telegram alone gave `verification/11477/key_machine.tsv`.
2. The key was then corrected by hand to `key.tsv`.
3. **Breach of our protocol.** While correcting the key by hand, the agent looked at the decode of Guerra's telegram, the held-out
   text, before the freeze. The hand key is therefore not a blind key. The single measurement was made with the machine key only.

## Held-out test (`verification/`)

Trained on García's telegram (136 numbers); held out: Guerra's telegram, with the machine key (37 numbers). Protocol `11477/PREREG.md` and transcriptions hashed in
`GEL-1.sha256`; key hashed in `GEL-2.sha256` before the held-out part was decoded. The key was hashed locally before the measurement; there is no outside timestamp.

Result, measured once: lexical coverage 0.514; 200 keys with shuffled values: best 0.432, mean 0.194, none at or above. Criterion (at least 0.80 and at least the best shuffled key + 0.30): NOT MET.

Descriptive only, not evidence: the hand key scores 0.818 on García (best of 2,000 shuffled keys 0.648) and 0.622 on Guerra (best 0.605).

## Other keys of the same archive

Corona's telegrams of 1871-72 (Precatio, PR #3116, catalogue 11475) use **another key**: 7 numbers in common, 1 equal value.
Corella's (catalogue 11476, `corella1872`) is another again.
`verification/key_comparison.txt` has the counts.

## Prior art

- Repository, 22 Dec 2026 (main c2583d09dda, open pull requests with their files, issues, contributor branches): nothing on this telegram.
- Catalogue vetting of 21 Dec 2026 (entry 11477): no decipherment filed, no record in the DECODE dump, nothing in local copies of
  Cryptiana's unsolved.htm and GL.htm; Narváez 2015 reads other telegrams.
- **Not searched:** live DECODE, HCPortal, Cryptiana's thematic pages, the UNAM edition of the Archivo del General Porfirio Díaz.
  We therefore make no claim of priority.

## Deviations

- The freeze was not posted on #1023 before the measurement; it rests on local hashes only.
- The word list used by `measure.py` (29,691 Spanish words, SHA-256 a404de88...) is local and not committed; the freeze lists name it as `lex/`.
- The second transcription and the second reading are by Claude agents, blind to the first ones but of the same model family.
- The protocols are in French.

## Transcription doubts

- "fehacientes" (García) - read: *feacientes* (16 12 18 ...), with 16 = f; checked: image (two blind copies), decode; the word is certain since 1 January 2027; before, with 16 = a, it read *aeacientes*
- 16 in *van* and *insurreccionada* - read: 16, where the word wants 18 (a); checked: image (two blind copies), decode; both words are holes
- "ha alterado" - read: one *a* only; checked: image (two blind copies), decode; *alterado* is a hole
- "necesito" - read: *naacasito*; checked: image (two blind copies), decode; the word is probable and counts as a hole
- "Zacatecas" - read: *zacatecatecas* (four numbers written twice, struck on the sheet); checked: image (two blind copies), decode; "creer" *crer*; "sublevó" *suvlevó*; "de Sinaloa" *desinalea*
- the head of Guerra's cipher, `165` - read: 165, s; met once; checked: image (two blind copies), decode
- date of García - read: "Recibido ... el 6"; checked: image (two blind copies), decode does not apply; the catalogue says 5 June

## Two more telegrams in this key, May 1870: a clear copy (issue #5896)

Added on 1 January 2027 from issue #5896 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5896.md) · [English](translation_5896.md) · [transcription](transcription_5896.txt) · [word by word](words_5896.tsv) · [check](decode_5896.py) · [new signs](key_5896.tsv)

General Donato Guerra at Zacatecas wrote the second of them, and the clear text stands in the margin. So the key has evidence from outside. 17 of its letters agree. It changes two values: 16 is *f*, not *a*, and 76 is *b* (*v* in one place), and it adds 74 = m and 96 = ñ. The clear text differs a little from the cipher ("me mande").

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [9875 p. 25](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9875.pdf#page=25) | Gen. Donato Guerra to the Minister of War | San Luis Potosí, 2 May 1870 | none | 9 | 1 | 1 | 0 | 0 | read |
| [9875 p. 50](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9875.pdf#page=50) | Gen. Donato Guerra to the Minister of War | Zacatecas, 8 May 1870 | in the margin | 151 | 34 | 24 | 10 | 0 | read |

Together: 160 signs, 35 cipher words, 25 from the key, 10 more from a clear text of the time, 0 holes (35 of 35, 100.0%).

Words that the signs do not give exactly (in brackets what the key gives):

- 9875 p. 50: *inferiores* (?nferiords), *a* (f), *del* (lel), *que* (qde), *dificultad* (lific?ltah), *que* (q?e), *Escobedo* (eslo?edo), *me* (?e), *dragones* (dra?ones), *general* (gral)

Checks:

- The key was run over all the signs by script (decode_5896.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issue #5896): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## Remaining gaps

- *alterado*, *van*, *Zacatecas*, *necesito* (6 June 1871) and *insurreccionada*, *Sinaloa* (March 1871) - blocker: illegible; slips on the only copy known.
- 97, 165 (once each) - blocker: too-short; values from one word each.

## Escalation

- [x] siblings: two telegrams of May 1870 in the key (issue #5896); [garcia1873](../garcia1873/NOTES.md) is in the same key and has 16 = f too.
- [x] clear-pages: the clear text in the margin of 9875 p. 50.
- [x] known-keys: compared with the other keys of the archive (verification/key_comparison.txt).
- [x] print: Narváez 2015 reads other telegrams; see Prior art for what was not searched.
- [x] key-rebuild: done on 1 January 2027 from the clear copy.
- [x] retry: both telegrams of 1871 run again with the corrected key.

## Credit

Catalogue entry by Daniel Bourdeau's vetting pass. dudout (Brice Dudout, with Claude agents): transcription; the key, from the cipher alone, and the first reading. tox5tox5, with Claude (Anthropic) (issue #5896): the telegrams of May 1870, the clear copy and the corrected values.
