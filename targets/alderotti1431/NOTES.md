# Tommaso Alderotti at Il Guasto (Vasto) to the Dieci di Balìa, 21 January and 17 February 1431: two cipher letters read with Gabbrielli's key 8 (DECODE R3769, R3770, key R5694)

Status: in progress. Read in part: 255 of 311 cipher words by the strict count (82.0%; R3769 58 of 71, 81.7%; R3770 197 of 240, 82.1%).
Key state: P. D. Gabbrielli's 19th-century copy "Alderotti Tommaso" (key 8 of his *Chiavi delle cifre*, vol. 1), transcribed twice and applied unchanged; nothing added or corrected.

## What did not go to plan (read first)
- **The second reading is blind for part of the text only.** Reader B (a blind AI helper) read the key and both letters first. Reader A had seen B's whole transcription of R3769 and B's lines 1-5 of R3770 in a file listing before reading them; A's reading is independent of B only for R3770 lines 6-26 (670 aligned signs, 639 identical, 0.954, several of the rest naming only). For R3769 and R3770 lines 1-5 no blind agreement is claimed. Every difference was settled on the image (`verification/settled/SETTLEMENT.md`).
- **Exposure before the freeze.** While checking that the letters use the key's signs, the agent that built this folder read about 18 signs at the start of R3770 line 2 against the key in its head ("lui andò a servigi del papa con mille ..."), before the test was written. Nothing else was decoded before the run. Stated in `verification/test/freeze/PROTOCOL.md`.
- **Two dotted crosses not separated.** The hand writes a single cross with dots and a double (#-like) cross with dots; Gabbrielli's key has a dotted cross for R (dots in the four angles) and another for H (two dots above the bar). The readers named the letters' forms inconsistently, and by the frozen rule both are read R. In the reading every such sign fits R; whether the writer used one of them for H is not settled.
- **Several letters fall on signs the key gives another value.** The key's Q sign (`a`) stands where the sense wants t (`alqri`, altri) or z (`sanqa`, sanza); `t` stands for z in `meto` (mezzo); d for i in `radsposto`; r for l in `figri`; g for s in `necegaria`. Either Gabbrielli's table lacks the writer's z (it has only `amp`) and a few variants, or these are slips. All such words are holes.
- **The repository's statistical validation is weak, not a pass.** `docs/_validate.py` with the Renaissance Italian model (it-cinquecento, set in `validation.tsv`): reading -2.257 per letter; random keys -4.179 (sd 0.424, max -3.195, z 4.5, short of the 5 sd a pass needs); keys annealed onto shuffled ciphertext best -2.674 (z 54.0); the annealer on the real text -2.410, below the reading. Verdict: weak. A first run with the default modern model (it-modern) gave reading -2.950, random keys z 4.6, shuffled refit best -3.205, annealer -2.622 (above the reading): underdetermined. The 1430s spelling (single consonants, ch for c) is far from both models.
- **A key applied unchanged is not a held-out test of a key we built.** The frozen test checks that Gabbrielli's table fits letters it carries no gloss for; it does not validate a reconstruction of ours.

## Documents
| record | ASF reference | date | cipher | file |
|---|---|---|---|---|
| R3770 | Dieci di Balìa, Responsive 8, no. 131 (old no. 119) | Al Guasto, 21 January 1430 (Florentine style; 1431) | 22 of 26 lines, 813 signs (reader B; 7 more marks above the line) | `transcription_R3770.txt` |
| R3769 | Dieci di Balìa, Responsive 8, no. 130 (old no. 118) | Al Guasto, 17 February 1430 (1431) | 7 of 12 lines, 273 signs | `transcription_R3769.txt` |

Both are signed "Tomaso Alderotti" and addressed to the Dieci di Balìa ("Magnifici etc."); Italian; one page each, cipher between clear passages. The day in R3770 is read "ad xxj di gennaio"; R3769 says "oggi sono 27 giorni ch'io mandai uno fante proprio", which fits 21 January. Images: DECODE records 3769 and 3770 (holding "Florence State Archives", names `Dieci_di_Balia_Responsive_8_130` and `_131`), photographs open to DECODE reader accounts; not included.

Il Guasto is Guasto d'Aimone, now Vasto (Abruzzo, then in the Kingdom of Naples): the sibling letter no. 127 (R3766) is dated "al guasto aimone" and its clear text R3765 "al guasto aymone" (both seen on the DECODE photographs). "Iacopuccio messer" is probably Jacopo Caldora (died 1439), the condottiere who was lord of Vasto and served Queen Joanna II of Naples and the Pope: Florentine usage called him "Jacobuccio Caldora" (a report of Leonardo Bruni from Rome, 1426, in Scipione Ammirato, *Istorie fiorentine*, ed. Ranalli, part I vol. 4, Florence 1848, book 19; archive.org `istoriefiorentin04ammiuoft`), and the letters are written at his town and say he "stays at his home" there. An inference from name, place and career; no document read here names him. In January 1431 "the Pope" is Martin V (died 20 February 1431); "the Queen of Apulia" is Joanna II.

## Cipher and key
- System: a homophonic alphabet of graphic signs (one to three signs a letter), three nulls and 18 word signs, two of them cover words written in clear (`galea` = Iacopuccio messer; `egli` = del). The writer runs letters on without word division and uses word signs as syllables (con + pagnia). See `KEY.md`, `GLYPHS.md`.
- Key: ASF, Gabbrielli, *Chiavi delle cifre delle lettere ai Dieci di Balìa*, vol. 1 (1863-64), key 8, DECODE record 5694 (`ASFi_SIVol1_8`); also frame 58-10 of the Ilardi microfilm (Yale reel 58, CC0). Gabbrielli probably rebuilt it from letter no. 127 (old 115, DECODE R3766) and its clear text R3765 (a fifteenth-century hand by its look, endorsed in pencil "Decifrato della lettera al n. 115"; it writes "egli" and corrects it to "del", the key's cover word, so it was made from the cipher). Whether the table copies a key of the time or rebuilds one is not known.

## How it was read
1. DECODE's Florence records were listed; the Dieci di Balìa letters of filza 8 (1430-31) were matched by the filza and name in each key heading of Gabbrielli's volume. Key 8 names "Alderotti Tommaso, filza 8"; letters 130 and 131 are signed by him and bare.
2. The glyph names (`GLYPHS.md`) were written from the key's shapes before any decoding. The key was read by A and by a blind B; all 57 values agree.
3. Test plan written and stamped before decoding (`verification/test/freeze/PROTOCOL.md`, DigiCert RFC 3161, 11 Dec 2026 21:58:07 GMT): decode the settled transcriptions with the key; Italian word coverage (words of four or more letters from a fixed 7,207-word list, after normalising h and doubled letters) against 1,000 keys with the values shuffled among the signs; pass mark 0.35 and above all 1,000. Calibration on reader B's files: shuffled keys mean 0.040, maximum 0.106 (200); a positive control (the letters' own clear Italian enciphered with the key) 0.616.
4. Reader A transcribed the letters after the freeze; differences settled on the image.
5. **Registered result (22:05:37 UTC): coverage 0.531 over 982 decoded letters; shuffled keys mean 0.037, 99th percentile 0.098, maximum 0.117; z 23.8; none of 1,000 at or above. Pass.** Per letter (200 keys each, reported only): R3769 0.573, R3770 0.516.
6. `docs/_validate.py` (it-cinquecento): weak, see above (`profile.json` outcome.validation).
7. The decryptions (`decryption_*.txt`, by `decrypt_lines.py`) were divided into words and read (`reading_*.md`), with English (`translation_*.md`).

## Counts
`count_words.py reading_R3769.md reading_R3770.md` (`COUNTS.json`): cipher words only, clear text not counted; a word with a doubtful sign, a supplied or changed letter, or a reader's guess is a hole; a word sign counts as its words (`Iacopuccio messer` two).
| letter | cipher words | read | holes | share |
|---|---|---|---|---|
| R3769 | 71 | 58 | 13 | 0.817 |
| R3770 | 240 | 197 | 43 | 0.821 |
| both | 311 | 255 | 56 | 0.820 |

## What the letters say
Florence's war with Lucca and Milan, winter 1430-31. Alderotti, at Il Guasto (Vasto), is negotiating to take into Florentine pay a lord whom the key calls "Iacopuccio messer" (cover word `galea`; probably Jacopo Caldora, see Documents). Square brackets mark points that rest on holes or are supplied for sense.
- 21 January (R3770): he went into the Pope's service with one thousand [two] hundred foot; [...] his state from the Pope and from the Queen of Apulia; the effect is [without] further [expense]; if it please the Dieci, as he wrote before, let it be in good time: Alderotti has the heart to hold him until [mid]-[February] so that he takes no other engagement. This lord is not driven by poverty but only [to do what pleases] them; [he could] enlist two thousand foot of the finest company of [Italy]. Take no account of the son: the road Iacopuccio takes, [both] his [sons] will take, each of them most valiant; so do not be surprised if the demand seems large. It never seemed to Alderotti that the commune could make a [more] useful and [necessary] expense. [...] is from Venice, of which he thinks they have been told; this morning [someone] mounted his horse; Alderotti goes to [...] and will be back at once.
- 17 February (R3769): twenty-seven days after that messenger, no answer has come. Iacopuccio is not [disposed] to come into Florentine service for less than first written; with great trouble Alderotti has held him from taking an engagement with [others]; Iacopuccio will not [employ] a single horse [...]; Florence could have him at any hour; please answer [outright] and quickly, for Alderotti cannot hold out any longer.

## Who read these letters before
- The Dieci di Balìa's office would have read them in 1431 with its own key; no decipherment of nos. 130 and 131 survives in the filza as photographed in DECODE (the clear text R3765 is for no. 127 only). R3765 shows the office deciphering this correspondence at the time; its wording parallels points that rest on holes here ("amenduni gli figli che ognuno per sé è sufficiente capitano"; "in Italia non à più bella compagnia"), not compared sign by sign and not used in the count.
- Pietro Domenico Gabbrielli rebuilt key 8 in 1863-64, apparently from no. 127 and its decipherment; whether he read nos. 130-131 is not known. Meister (1902) prints only a few of Gabbrielli's keys (targets/florence1414, florence1429); a web search (11 Dec 2026) found no edition of Alderotti's letters.
- DECODE (records 3769, 3770, 5694; contributors not named on the records) holds the images and marks the letters not deciphered.
- This repository: no target, catalogue entry, pull request or issue names Alderotti or these records (checked 11 Dec 2026); targets/medici1425 lists the records in its table of DECODE's Dieci holdings ("cipher slips and letters of 1430 in the same sign set as R3766").

## Transcription doubts
- R3770 L02: one sign under an ink blot after `mille` (illegible; "[d]ugento" follows). L01: four signs between two unlisted signs read only as letters.
- `tu` (R3770 L02, L12, L15, L20), and the unlisted signs listed in `KEY.md`, are unread.
- R3770 L10: the illegible sign after "chasa sua e" is heavily inked over; it may be the key's `etah` (duca di Milano). R3769 L04: a short upright with a bar may stand between `dumbbell` and `hashdots` (E, which would give "non era disposto"); both readers read none.
- R3769 L06 first sign (`target?`, a stem may be lost), L07 a sideways 8 (`8x?`) and a ringed sign (`target?`).
- Loop-on-stem signs: `qstem` (A), `4` (N), `phi` (A) and `ocross` (che) were the readers' commonest differences; `ocross` was settled as a loop with a bar through the stem on both sides, standing apart.

## Remaining gaps
- 56 holes in 311 cipher words (lists in the notes under each reading); most rest on letters the key gives another value (z, t, l, s) or on unlisted signs.
- "Iacopuccio messer" = Jacopo Caldora is probable, not shown (see Documents); the Dieci's replies would settle it.
- Sibling R3766 (no. 127, old 115, August 1430) and its clear text R3765 (dated December 1430 at its foot, as seen on the photograph) not compared with key 8 here.
- The two dotted crosses (R and H) not separated sign by sign.

## Escalation
- Siblings: R3766 with R3765 (DECODE, same filza) would show whether key 8 lacks a z sign and which dotted cross is H; workable.
- Print: Meister 1902 prints only a few Gabbrielli keys; Guasti's *Commissioni di Rinaldo degli Albizzi* covers the same war (not checked for Alderotti).
- Archive: the Dieci's outgoing letters (Missive) of January-February 1431 may answer these letters and name the condottiere; not seen.
- Print: Ammirato's *Istorie fiorentine* (1430-31, book 20) and Caldora's biography (Dizionario Biografico degli Italiani) not searched for this negotiation.

## Open avenues
- The same volume of keys matches other DECODE Dieci letters: key 5 (Bindaccio Fibindacci, filza 8) with R3764 (Pontremoli, 4 March 1430, two pages of cipher); keys 6 and 7 (the Fieschi, filza 8) with R3767 and R3768; keys 3-4 ("Johannes", "Zaninus et Conradinus", filza 7, Latin) with the 1424 Visconti letters R3758-R3762.

## Sources and credits
- Images: DECODE (de-crypt.org) records 3769, 3770 (letters), 5694 (key), 3765-3766 (sibling); Archivio di Stato di Firenze. Key transcription contributed with DECODE's permission (Beáta Megyesi, 10 Dec 2026); images not included.
- Place and probable identity: Scipione Ammirato, *Istorie fiorentine*, ed. F. Ranalli, part I vol. 4 (Florence 1848), archive.org `istoriefiorentin04ammiuoft`.
- Key: P. D. Gabbrielli (1863-64), ASF; Ilardi microfilm, Yale University Library reel 58 (doi:10.60600/YU/XKVOWE, CC0).
- Heading list of Gabbrielli's vol. 1: Brice Dudout, issue #610 (targets/florence1429/gabbrielli_vol1_headings.tsv).
- Readers: two Claude Opus 5.5 agents (A built the folder; B blind), 11 Dec 2026. No person has checked the transcriptions or the reading.
