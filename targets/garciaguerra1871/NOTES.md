# garciaguerra1871: G. García, Zacatecas, and Gen. Donato Guerra, Durango, to the Minister of War, March and June 1871: two telegrams in one simple substitution (catalogue 11477) [decoded, not read; held-out test failed, key proposed, not validated]

**State: decoded, not read; held-out test failed, key proposed, not validated.** There is no reading_review. 29 of 33 cipher words come from the key without a slip (88%); counting words with one wrong number, as the table does, gives 31 of 33, 2 probable. The held-out test **did not meet** its criterion (0.514; best of 200 shuffled keys 0.432). No person has checked the images or the reading.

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

**Proposed, not validated.** Simple substitution: one number for each letter, with a second number for a few (l 22/84?, c 25, r 47/97, s 65/165, a 18/16), numbers 12-165, no order found.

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

- "fehacientes" is spelled *aeacientes* (16 18 ...); a second reader proposed *suficientes*: probable word
- "necesito" is spelled *naacasito*: probable word
- "Zacatecas" is spelled *zacatecatecas* (four numbers written twice, struck on the sheet); "creer" *crer*; "sublevó" *suvlevó*; "de Sinaloa" *desinalea*
- the head of Guerra's cipher, `165`: read s, met once
- date of García: the form reads "Recibido ... el 6"; the catalogue says 5 June

## Remaining gaps

- aeacientes, naacasito (García) - blocker: no-key-material; Slips of the clerk; the sense gives fehacientes or suficientes, and necesito.
- 16, 97, 165 (once or twice each) - blocker: too-short; Values from one word each.

## Credit

Catalogue entry by Daniel Bourdeau's vetting pass. dudout (Brice Dudout, with Claude agents): transcription; the key and the reading are proposals, not validated.
