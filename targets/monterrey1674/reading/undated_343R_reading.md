# undated_343R: fragment of a letter of Monterrey to Villahermosa (folio 339r, image 343R): reading with key v3

Reader: W3b (AI agent, Claude), 3 Dec 2026. Input: `decryption/undated_343R.txt` (key v3 decode of one blind transcription, R2, `bare_R2/undated_343R.tsv`), read starting from the key v2 reading (`reading/undated_343R_reading.md` as it stood before this commit; it is in the git history; W2, 2 Dec 2026). Aligned codes with both keys: `reading/W3/undated_343R.tsv`. Five cipher lines after the clear sentence "... y V.E. hara pasar luego a esta villa."; the cipher runs on to folio 339v, not held. Undated. No images opened. Key v3 was tested once after this reading was written: it passed held-out test H3 on the second letter of 2 Apr 1674 (0.9041 against a best control of 0.3342).

| groups | decoded strictly | nulls | not in key | disputed | illegible | strict words (mine) | words with a departure (mine) | unread stretches (mine) |
|---|---|---|---|---|---|---|---|---|
| 87 | 78 | 3 | 6 | 0 | 0 | 31 | 7 | 1 |

Changes from the v2 reading: became plain (key v3 gives the value the v2 reading supplied): anoche (~12 che), senor (~100; the v2 reading wrote "señor"), he (~b), principe (153). No word became a departure; the unread stretch (code 480) is unchanged. Codes 74, #amp, ~96 and 123 are still not in the key, so ajustar, las, campaña and fixo stay supplied.

Counted by the v2 reading's rule (a word with an attached bracket is a departure; the counting script `reading/W3/count2.py` gives 27 / 11 / 1 on the v2 text, as W2 reported): v2 27 strict, 11 departures, 1 unread; now 31, 7, 1.

## Text, line by line

Each manuscript line: the decode with key v3 as it stands (`·` between groups, `[c?]` code not in key, nulls dropped), then my reading. Plain words are strict; every departure is in square brackets attached to the word it changes; a free-standing `[?: ...]` is an unread stretch.

**343R1**  
decode: `{...y V[uestra] E[xcelencia] hara pasar luego a esta villa.}·el·marques·de·g·ra·na·ll·e·go·a·no·che·en·bi·a·do`  
reading: {...y V[uestra] E[xcelencia] hara pasar luego a esta villa.} El marques de Grana llego anoche enbiado

**343R2**  
decode: `de·l·senor·en·pe·ra·do·r·para·a·[74?]·[sg_amp?]·ta·r·[~96?]·s·o·pe`  
reading: del senor enperador para «ajustar»[supplied: code 74 = j or x; sign #amp = us] «las»[supplied: ~96 = la; in the April decode 04xx one reader has ~96 where the other has la, before caualleria] operaciones

**343R3**  
decode: `ra·ci·on·es·de·es·ta·[123?]·he·de·su·pa·tu·do·co·r·re`  
reading: de esta «campaña»[supplied: code 123 = campaña] he «despachado»[emend: code 20 su to s; ~11 tu to cha] correo

**343R4**  
decode: `o·a·sa·li·na·s·[480?]·para·que·di·ga·al·principe·de·o·ra·n`  
reading: a Salinas [?: code 480] para que diga al principe de Orange

**343R5**  
decode: `ge·ta·auiso·e·el·di·a·fi·[74?]·o·de·su·ue·ni·da·para`  
reading: «me»[emend: ~g ta to me] «auise»[emend: code 110 auiso plus 3 e read auise] el dia «fixo»[supplied: code 74 = x] de su uenida para

## English summary

The Marquis of Grana arrived last night, sent by the Lord Emperor to settle the operations of this campaign; Monterrey has sent a courier to "Salinas" (probably Malinas, Mechelen) to ask the Prince of Orange to tell him the fixed day of his coming, so that... (the text continues on a folio we do not hold). With key v3, "anoche", "señor", "he" and "principe" now rest on key values; "campaña" (code 123), "ajustar" and "las" are still supplied.

## Notes on the reading

- Key v3 confirms the values the v2 reading took from the April letter for ~12 (che), ~b (he) and 153 (principe); ~100 (señor) is new in key v3 with one agreeing alignment out of three, and fits here.
- "a sa li na s" is kept as decoded ("Salinas"); the v2 reading's note that it is probably "a Malinas" with 16 (sa) for f (ma) stands.
- R2 notes that "20?" on line 3 is a 2 with a looped top and a crossing stroke: the emendation su to s in "despachado" rests on that weak group.
- In the v2 reading the departures had no guillemets in this W2 format; I add «» so that each departure is marked on its word, as in the conventions of `0509_reading.md`.

## Continuation on image 344 left (f. 340v), added 3 Dec 2026 (follow-up)

The letter runs on to f. 340v (image 344 left, fetched 3 Dec 2026): two more cipher lines (37 groups), then clear text dated **"Bruselas a 29 de Abril 1674, a las 4 de la mañana"**, a postscript in clear in another hand and the signature "El Conde de Monterrey". So this "undated fragment" is the end of a letter of 29 April 1674. One blind reader only (reader D, `transcription/raw/0429_344L_RD.tsv`); decoded with key v3 by `scripts/decode.py`: 33 of 37 groups have a value, 3 codes are not in key v3. Draft reading by the lead agent (Claude Opus 5.5), not counted in the totals of `scripts/count.py`:

**344L l1-2** que «nos»[?: no s s] [?: un te mos] «luego»[emend: lu e lo; lo for go] que lo [?: se ma re] a V.E. para que se halle a un mismo [?: ma e m to; perhaps "momento"]

{clear: Mi S.ra la Duquesa està buena, y mi muger embia a V.E. muchos recados, y todos los dias me pregunta quando bolvera V.E. Guarde Dios a V.E. muchos años. Bruselas a 29 de Abril 1674, a las 4 de la mañana. Postscript: ya se estan haciendo bestidos para los gallegos y las armas estan prevenidas pero aora es menester que descansen unos dias.}
