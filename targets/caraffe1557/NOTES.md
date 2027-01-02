# Memoir in cipher from Rome, spring 1557: Carafa, Guise and the Siena marriage plan (BnF fr. 3147 no. 15, f. 35)

Status: no write-up. George Lasry broke this cipher in 2023 and Satoshi Tomokiyo published his key; this folder adds the text, the period decipherment and a translation (1 Jan 2027).

**State:** read. 639 cipher signs, 171 cipher words, 157 of them sure (0.918). **This is not the first solution.** A decipherment of the time stands in the same volume (f. 39), and George Lasry broke the cipher again in 2023.

| Document | Where | Date | Cipher |
|---|---|---|---|
| f35 | BnF Français 3147 no. 15, f. 35r-v, Gallica [view 36](https://gallica.bnf.fr/ark:/12148/btv1b90602650/f36.item) and [view 37](https://gallica.bnf.fr/ark:/12148/btv1b90602650/f37.item) | none; spring 1557 | 639 signs in 13 passages |
| period clear copy | same volume, f. 39r-v, [view 40](https://gallica.bnf.fr/ark:/12148/btv1b90602650/f40.item) and [view 41](https://gallica.bnf.fr/ark:/12148/btv1b90602650/f41.item) | | |

The writer does not sign. He is a client of the addressee ("j'estois a vous") and calls him "monseigneur"; neither is named. The date is ours, from the contents: the Duke of Guise is in Rome with his army idle, which fits March or early April 1557. The letter before it in the volume (f. 38r-v) is dated from Rome, 17 March 155[7?], and also names Selve and Carnavallet; whether the two belong together was not studied.

## What was known before

See `PRIOR_ART.md`. Lasry's key gives nearly all the letter values. It leaves open `?` or `<name>` for several word signs, and no text was printed.

## What is new here

1. **The period decipherment, f. 39r-v.** It gives every cipher passage in clear. Full transcription in `clear_copy_f39.txt`.
2. The full text of f. 35 with its clear passages, the decode, a French reading and an English translation.
3. Values for signs that Lasry's key leaves open: F = *faire*, BT = *dont*, CO = *pour*, TE = *le pape*, OO = *duc de Florence*.
4. Two values that differ from his key: QA (q with an apostrophe) is *que*, not *pour* (every use; the copy has "que" each time), and HHH is *et*, not a null (both uses).
5. Four ordinary words written in clear are **cover names**: *connect* = monsieur de Guise, *secund* = cardinal Caraffe, *bien* = duc de Palliane, *parolles* = monsieur d'Avanson. Without the copy they look like clear text.

## Content

The writer says that, from the way Guise is treated, "they" (not named) seem content to use his army only to secure the promises that King Philip may have made to Cardinal Carafa. An old gentleman of Siena told him that the Pope and the ministers of the Duke of Florence were sending to Philip: the Duke of Paliano's son would marry the Duke of Florence's daughter, if Philip put Siena and his other places there into their hands. He adds that Avanson is said to have promised Carafa the legation of Avignon and Cardinal Farnese's French benefices, and for Paliano Parma and Piacenza, the duchy of "Castres" (probably Castro, the Farnese duchy), Bourbonnais and other estates up to 40,000 crowns a year.

## System

Homophonic substitution, one to four signs a letter, with signs for common words and a few names, six nulls used mostly in the last third, and cover words in clear. No word division. `key.tsv` has 79 entries, unread signs and cover words included.

## Method and order of work

1. Cryptiana's text was read to see what is published. Lasry's key image was not opened then.
2. Views 36 and 40 were looked at shrunken to find the page. View 40 turned out to be the clear copy, and **its first lines were seen before the cipher was transcribed**. The transcription was made by shape, without values, but it is not blind in the strict sense.
3. f. 35r-v transcribed: `passes/blind_transcription.txt`, SHA-256 `cc1cc9d6c06e0b451656697cb1bd016b4c7ec87e3555eed95b208e099813c81b`.
4. f. 39r-v read in full; key worked out from it by hand.
5. Lasry's key image opened and compared.

The order rests on our own record. Changes against the hashed file, all made after step 4:

- ZF (short flat-topped 3, f) split from Z3 (long tail, l) in five places. The shapes differ on the scan, and Lasry has the same five signs for f.
- v8 TN (null) split from TO (z): the cross has a loop on its left; Lasry also has a null there.
- v10 `4?` for a cross without a dot. Lasry has o here too.
- r7 `QX?` for 4; r9 `QZ?` for "4 2"; v18 `CUT?` for a cut sign.

## How much this proves

`control.py` learns values by script from f. 35r alone (hashed signs, copy of the same passages) and applies them unchanged to f. 35v. 289 of the 311 signs there have a learned value; 279 letters match the period copy in order (the copy has 322). 2,000 shuffles of the same values give 93.8 on average and 146 at best. Limits: f. 35v had been read by hand before the test was written; f and l are one sign in the hashed file; 42 of 61 learned values equal `key.tsv`, and most of the others are word signs or rare signs that the script splits wrongly.

`docs/_validate.py`: pass (-1.962 per letter; random keys at best -4.248).

`python docs/_replay.py caraffe1557 --check`: reproduces (`replay.py` added by the maintainers, 2 Jan 2027). Two signs without a value are left out there, so it counts 169 words, not 171.

Review of PR #6029 (an AI agent, for the maintainers): `decode.py` and `control.py` run again with the same result; the reading compared with the clear copy of f. 39, the same text. The signs were not compared with the images.

## Transcription doubts

- r7 "efect", 3rd sign - read: a 4 or crossed q with two bars; now `QX?` (e); checked: image, decode, copy ("effect"). Lasry reads a separate sign, "fort". Probable.
- r7 "contente" - read: HS (s) where t is wanted; checked: image; the hash is clear, so the writer wrote "contense". Not counted as sure.
- r9 "4z" before *secund* - read: a 4 and a bold z, larger than the cipher signs; the copy has "faict au". Unread.
- v7 first sign - read: two x-like strokes, followed by three nulls; the copy has nothing for it. Unread.
- v7 end, "passa" - read: only the tail of a sign shows at the binding; taken as FL (s).
- v10 "porte" - cross without a dot, read o; checked: image, copy.
- v11 end, "legation" - the 9 is partly cut and the n is missing or hidden in the binding.
- v12 "tous" - first sign blotted, read EQ (t).
- v13 end, "France" - last sign half cut, read QX (e).
- v16 "duché" - first sign struck out or blotted; d supplied.
- v17 "d'autres" - the decode gives "dutres"; a supplied.
- v18 "jusques" - a short stroke, read q (only use). "escus" - last sign cut.
- v21 "qui" - first sign blotted, read 5 (q).
- r21 "les bailast" - the cipher has the sign for *les*; the copy has "le baillast".
- r19 "que Roy" - no sign for *le*; the copy has "que le Roy".
- r29 "soffrir" (clear) - read as *souffrir*.
- clear copy, 39v6 "bourbonois" - abbreviated, ending unsure.

## Remaining gaps

- The fourteen words not counted as sure (`words.tsv`); those at the edge of f. 35v need the original, because the ends of the lines run into the binding.
- Writer and addressee.
- Whether the text is printed somewhere.

## Files

`transcription.txt`, `key.tsv`, `words.txt` (word limits), `decode.py` (writes `decryption.txt`, `words.tsv`, `validation.tsv`; `--check` compares), `clear_copy_f39.txt`, `reading.md`, `translation.md`, `control.py`, `replay.py`, `passes/`, `PRIOR_ART.md`.

## Credit

Decipherment of the time: unnamed hand, f. 39. Modern solution and key: George Lasry, 2023. Publication and pointer: Satoshi Tomokiyo, Cryptiana. Transcription, comparison, reading and translation: KubaFracek with Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz, 1 January 2027. No human palaeographer has checked it. Images: Gallica, BnF; none are stored here.
