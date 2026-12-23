# trevino1878: Gen. Gerónimo Treviño, Monterrey, to the Minister of War, 10 June 1878: part-cipher telegram on Naranjo and the lack of money (catalogue 11481) [decoded, not read; no held-out test, key proposed, not validated]

**State: decoded, not read; no held-out test, key proposed, not validated.** There is no reading_review. 36 of 38 cipher words come from the key without a slip (94.7%); counting the two words with one wrong number, as the table does, gives 38 of 38. There is **no held-out test**. No person has checked the images or the reading.

## The documents

Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, on Memórica México.

| id | PDF pages | date | route | numbers | sure | probable | open | words |
|---|---|---|---|---|---|---|---|---|
| 9920-50 | [exp. 9920, p. 50-51](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9920.pdf#page=50) | 10 Jun 1878 | Gen. Gerónimo Treviño (Monterrey) -> Minister of War (Mexico City) | 198 | 38 | 0 | 0 | 38 |

PDF of exp. XI/481.4/9920: SHA-256 `51c94668f51116acd7c3755711539f36231de2c03974db8091e4fe6757ad6cfc`, downloaded 22 Dec 2026.
Memórica serves the PDF without an account. We did not find the reuse licence of the item, so no image or crop is here, only links.

## The system and the key

**Proposed, not validated.** Homophonic substitution, numbers 1-75: vowels in 1-19 (three numbers each: a 3 6 9, e 10 12 19, i 2 4 8, o 1 5 7, u 11 13 16), consonants 18-75 in an order not recovered.

Values and their source are in `key.tsv`; `?` marks a number without a value.

## How it was solved

Solved by hand from the clear words written between the cipher runs (*De hoy a mañana espero noticias de* … *Naranjo*, *persecución*;
*llegada de* … *por lo que*).

## Test

**No validated measurement.** The whole telegram was used to find the key, so no part could be held out. Descriptive only: lexical coverage 0.773, best of 2,000 shuffled keys 0.525, mean 0.339, none at or above.

**A check from the file itself.** On PDF p. 51 the ministry's reply, in clear and dated 12 June 1878, acknowledges the cipher telegram
and, "respecto á recursos", says that the Treasury has $49,958.88 placed, of which $24,366.68 are on deposit at San Luis and $6,172.09
at Zacatecas. That answers what the decode says: no news of the funds at San Luis, and lack of money. The agent opened this page
only after the reading was made. It confirms the subject, not each word.

## Other keys of the same archive

Compared with the other keys of the series (counts in `verification/key_comparison.txt`): Canales 1878 (our PR #3082) 6 equal values in
35, Corona 1871 (PR #3116, Precatio) 6 in 25; about 2 are expected by chance. The vowels sit in the low numbers in all three, which is
one habit of design, not one table.
`verification/key_comparison.txt` has the counts.

## Prior art

- Repository, 22 Dec 2026 (main c2583d09dda, open pull requests with their files, issues, contributor branches): nothing on this telegram.
- Catalogue vetting of 21 Dec 2026 (entry 11481): no decipherment filed, no record in the DECODE dump, nothing in local copies of
  Cryptiana's unsolved.htm and GL.htm; Narváez 2015 reads other telegrams.
- **Not searched:** live DECODE, HCPortal, Cryptiana's thematic pages, the UNAM edition of the Archivo del General Porfirio Díaz.
  We therefore make no claim of priority.

## Deviations

- The freeze was not posted on #1023 before the measurement.
- The word list used for the descriptive score (29,691 Spanish words, SHA-256 a404de88...) is local and not committed.
- The second transcription and the second reading are by Claude agents, blind to the first ones but of the same model family.
- There is no pre-registered protocol for this target.

## Transcription doubts

- "conducta" the second time is spelled *conducla* (26 for 36)
- "pronto" is spelled *prpnto*: `50` with a filled blot for the 0; the blind second transcription gives 5 as the alternative, and 5 = o gives *pronto* exactly
- first number of *fondos a S. Luis*, `1` - the blind second transcription notes a paper hole before it that may hide a digit (1, 11 or 21)

## Remaining gaps

- validation - blocker: no-key-material; No second telegram of Treviño in this key was found in the pages opened; without one the key cannot be tested on unseen text.

## Credit

Catalogue entry by Daniel Bourdeau's vetting pass. dudout (Brice Dudout, with Claude agents): transcription; the key and the reading are proposals, not validated.
