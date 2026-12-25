# undated_343R: end of a letter of Monterrey to Villahermosa of 29 April 1674 (folio 339r, image 343R): reading with key v4

Reader W4 (Claude Opus 5.5, AI agent), 20 Dec 2026. Input: `helper/w4/undated_343R_keyv4_decode.txt`, made by `scripts/decode.py` with `verification/key_v4.tsv` (frozen 20 Dec 2026; passed held-out test H5, 0.8464) applied unchanged to the same blind transcriptions as `decryption/undated_343R.txt` (R2 only: `transcription/raw/undated_343R_R2.tsv`). Started from the key v3 reading `reading/undated_343R_reading.md` (W3b, 3 Dec 2026) and changed only what key v4 changes; every other word, bracket and note is the key v3 reader's. The codes whose value differs between key v3 and key v4 were found by aligning the two decodes group for group (`helper/w4/diffdec.py`). No image opened for this re-reading; no period decipherment used.

These key v4 values fit nowhere in this letter and are not used: ~100 "seigneurpr", 153 "ince" and ~96 "so". Each such word is marked `emend`, with the key v3 value kept.

| groups | decoded strictly | nulls | not in key | disputed | illegible | strict words (mine) | words with a departure (mine) | unread stretches (mine) |
|---|---|---|---|---|---|---|---|---|
| 87 | 79 | 3 | 5 | 0 | 0 | 29 | 9 | 1 |

Group counts are from the key v4 decode header. The word counts come from `reading/W3/count2.py`, as in the key v3 table: 29 / 9 / 1 (key v3 reading: 31 / 7 / 1). `reading/W3/count_words.py` reads only the labelled lines of the uncounted f. 340v draft and gives 12 / 2 / 3, the same on both files.

Changes from the key v3 reading: plain to departure: senor (343R2; ~100 = "seigneurpr" in key v4), principe (343R4; 153 = "ince"). Supplied to emended: las (343R2; ~96 is now "so" in key v4, which gives no word). Decode: 79 decoded (+1, ~96), 5 not in key (-1). The draft continuation on f. 340v (image 344L) is copied unchanged and, as before, not counted.

## Text, line by line

Each manuscript line: the decode with key v3 as it stands (`·` between groups, `[c?]` code not in key, nulls dropped), then my reading. Plain words are strict; every departure is in square brackets attached to the word it changes; a free-standing `[?: ...]` is an unread stretch.

**343R1**  
decode: `{...y V[uestra] E[xcelencia] hara pasar luego a esta villa.}·el·marques·de·g·ra·na·ll·e·go·a·no·che·en·bi·a·do`  
reading: {...y V[uestra] E[xcelencia] hara pasar luego a esta villa.} El marques de Grana llego anoche enbiado

**343R2**  
decode: `de·l·seigneurpr·en·pe·ra·do·r·para·a·[74?]·[sg_amp?]·ta·r·so·s·o·pe`  
reading: del «senor»[emend: key v4 gives ~100 = "seigneurpr" (French "seigneur pr[ince]"); key v3 value senor kept] enperador para «ajustar»[supplied: code 74 = j or x; sign #amp = us] «las»[emend: key v4 gives ~96 = "so" ("sos operaciones"), which is no word; la kept, as in the April decode 04xx where one reader has ~96 and the other la before caualleria; "sus" (o→u) is the other possibility] operaciones

**343R3**  
decode: `ra·ci·on·es·de·es·ta·[123?]·he·de·su·pa·tu·do·co·r·re`  
reading: de esta «campaña»[supplied: code 123 = campaña] he «despachado»[emend: code 20 su to s; ~11 tu to cha] correo

**343R4**  
decode: `o·a·sa·li·na·s·[480?]·para·que·di·ga·al·ince·de·o·ra·n`  
reading: a Salinas [?: code 480] para que diga al «principe»[emend: key v4 gives 153 = "ince" (from French "prince"); "ince" makes no Spanish word here; key v3 value principe kept] de Orange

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
