# Cipher slip of the Florentine embassy of Niccolò Soderini, 1451-53 (Dieci di Balìa, Responsive 22, no. 243; DECODE R3788), decoded with Gabbrielli's key 12

Status: in progress. Decoded, not read: 38 of 85 cipher words by the strict count (44.7%).
Key state: P. D. Gabbrielli's 19th-century table "Soderini Niccolò" (key 12 of his *Chiavi delle cifre*, vol. 1), transcribed twice and applied unchanged; nothing added or corrected.

## What did not go to plan (read first)
- **The text does not read through.** The frozen test passed (below), and the decryption reads as Italian in many stretches, but 47 of 85 cipher words are holes: an open S sign (five times), a circle on a stem (twice), a q with a slash (twice) and three other signs are not in Gabbrielli's table, and the first five lines are faint. By the repository's rule this is decoded, not read.
- **Words in ordinary letters.** The slip has "cur" (3 times), "solet" (6), "et" (7), "ne" and "a" written in ordinary script between the signs. Gabbrielli's table does not list them; in the decryption they fall between words, so they are taken as clear nulls. Not shown.
- **Date and sender inferred.** The slip has no clear text, date or signature. It stands just before no. 244 (R3789), a clear letter of Niccolò Soderini, orator, to the Dieci, dated at Pisa "die xiiij May ... Mcccclij" (14 May 1452) and endorsed "Da Nicholo Soderini da Pisa, data 14 di maggio, addì 16 detto"; Gabbrielli's key 12 is headed "Soderini Niccolò, an. 1451-53, filza 22". The year in the folder name is the year of no. 244; that the slip belongs with no. 244, or to the same year, rests on its place in the filza and on the key's heading, not on anything written on the slip. The frozen protocol gives no. 244 as "18 May": a misreading of "xiiij", which touches neither the key nor the measurement.
- **The repository's statistical validation is weak, not a pass.** `docs/_validate.py` (it-cinquecento): reading -2.457 per letter; random keys -4.062 (sd 0.234, z 6.9); keys annealed onto shuffled ciphertext best -2.486 (z 2.9); the annealer on the real text -2.475, close to the reading. Verdict: weak; the slip is short (340 read tokens, 69 types, 4.9 tokens per type).
- **A key applied unchanged is not a held-out test of a key we built.** The test checks that Gabbrielli's table fits a text it carries no gloss for.

## Document
| record | ASF reference | date | cipher | file |
|---|---|---|---|---|
| R3788 | Dieci di Balìa, Responsive 22, no. 243 | undated (1451-53 by the key's heading) | 9 lines, 390 signs (reader B; 37 single dots) | `transcription_R3788.txt` |

One small sheet, photographed upside down in DECODE (holding "Florence State Archives", name `Dieci_di_Balia_Responsive_22_243`); a later folio number 243. The neighbouring letter no. 244 (R3789, two pages, clear Italian) is signed "V. D. Nicholaus Soderinus orator"; its dateline reads "Datum Pisis die xiiij May hora prima noctis Mcccclij" and its endorsement "Da Nicholo Soderini da Pisa, data 14 di maggio, addì 16 detto" (14 May 1452, received on the 16th). Images: DECODE records 3788, 3789 (Florence State Archives), photographs open to DECODE reader accounts; not included.

## Cipher and key
- System: a homophonic alphabet of graphic signs (one to four signs a letter; two dots side by side are E), seven nulls, 19 word signs and five clear cover words (Prato, Multum, Fuoco, Sale, Magro). The writer runs letters on without word division and puts nulls inside words. See `KEY.md`, `GLYPHS.md`.
- Key: ASF, Gabbrielli, *Chiavi delle cifre delle lettere ai Dieci di Balìa*, vol. 1 (1863-64), key 12, DECODE record 5699 (`ASFi_SIVol1_13`); also on the Ilardi microfilm (Yale reel 58, CC0; frame 58-15 by the heading list of issue #610). The names in its word list (Doge of Genoa, Spinetta da Campofregoso, G. Giustiniani, Carrara, Lavenza, Re d'Aragona, Marchese di Monferrato) point to an embassy concerned with Genoa.

## How it was read
1. DECODE's Florence records were listed; the slip in filza 22 was matched to key 12 ("Soderini Niccolò, filza 22"), the only key of the volume for that filza.
2. The glyph names (`GLYPHS.md`) were written from the key's shapes before any decoding. The key was read by A and by a blind B (`verification/key/KEY12_A.tsv`, `verification/readers/KEY12_B.tsv`): all values agree.
3. Two fresh blind AI readers, B and C, transcribed the slip one after the other, neither seeing the other: 343 of 390 aligned signs identical (0.879, with B's "dot dot" written as the E sign). The 33 differences were settled on enhanced crops (`verification/SETTLEMENT.md`).
4. Test plan written and stamped before decoding (`verification/test/PROTOCOL.md`, DigiCert RFC 3161, 12 Dec 2026 01:17:27 GMT): Italian word coverage (words of four or more letters from a fixed 7,207-word list, after normalising h and doubled letters) against 1,000 keys with the values shuffled among the signs; pass mark 0.35 and above all 1,000. Calibration: shuffled keys on B's and C's files mean 0.036-0.037, maximum 0.143; positive control (320 letters of clear Italian of 1430 from another letter, enciphered with the key) 0.604.
5. **Registered result (01:17:30 UTC): coverage 0.569 over 297 decoded letters; shuffled keys mean 0.040, 99th percentile 0.113, maximum 0.133; z 21.2; none of 1,000 at or above. Pass.**
6. `docs/_validate.py` (it-cinquecento): weak, see above (`profile.json` outcome.validation).
7. The decryption (`decryption_R3788.txt`, by `decrypt_lines.py`) was divided into words and read (`reading_R3788.md`), with English (`translation_R3788.md`).

## Counts
`count_words.py reading_R3788.md` (`COUNTS.json`): cipher words only; the words in ordinary letters are not counted; a word with a doubtful sign, a supplied or changed letter, a sign not in the key or a reader's guess is a hole; a word sign counts as its words.
| letter | cipher words | read | holes | share |
|---|---|---|---|---|
| R3788 | 85 | 38 | 47 | 0.447 |

## What the slip says (read words only; brackets mark gaps)
War, the writer holds it certain, must come to these Rivieras (of Genoa); [...] that they go "a fuoco" (up in flames; or to "Fuoco", the key's cover name for Spinetta da Campofregoso: not settled); war [...]; [...] city [...]; war soon [...]; [...] it seems to me rather [...] to keep up the enterprise [...] the contrary; [...] foreigners [...] great [expense]; war [...] great burden of taxes, a load [...] the Duke of Milan(?) [...]; they are all desperate [...].

## Who read this slip before
- The Dieci di Balìa's office presumably read it in the 1450s; no decipherment is in the filza as photographed in DECODE.
- P. D. Gabbrielli rebuilt key 12 in 1863-64 from letters of filza 22; which ones is not stated on the key page. Whether he read this slip is not known.
- DECODE (records 3788, 3789, 5699; contributors not named on the records) holds the images and marks the slip not deciphered.
- This repository: no target, catalogue entry, pull request or issue names R3788, R3789 or Niccolò Soderini's embassy of 1451-53 (checked 12 Dec 2026); targets/medici1425 lists R3788 as "cipher slip, graphic signs, no clear text".

## Transcription doubts
- Lines 1-5 are faint; the settled file marks 25 doubtful signs (`name?`), most in their left halves.
- B and C named some pairs differently where the shapes are close (drt / oasc, six / curl6, inf / oo_amp, cap / n); the settled choices are in `verification/SETTLEMENT.md`.

## Remaining gaps
- 47 holes in 85 cipher words. The open S (`NEW:S`, five times) may be the key's Genova sign (`NEW:S8`): workable, not yet tested.
- The other signs not in Gabbrielli's table (`NEW:phi`, `NEW:qslash`, `NEW:eback`, `NEW:ezh`) and the faint start of lines 2-5: needs-physical-access (more of Soderini's cipher in filza 22).
- The role of the words in ordinary letters (cur, solet, et, ne, a) is not shown.
- Date and sender inferred from the neighbouring letter (Pisa, 14 May 1452) and the key's heading, not from the slip.
- "vadino a fvoco" (L02): literal ("go up in flames") or the key's cover word Fuoco (Spinetta da Campofregoso); not settled.

## Escalation
- Siblings: other cipher passages of Soderini's embassy in filza 22 (only nos. 243-244 are in DECODE); the ASF filza itself would give more text for the unlisted signs.
- Print: Soderini's embassy of 1451-53 not searched in print (Buser, *Die Beziehungen der Mediceer zu Frankreich*; the Genoese and Florentine diplomatic editions).
- Key: the open S may be the key's Genova sign (an S-like 8); not assigned before the test and not tested.

## Sources and credits
- Images: DECODE (de-crypt.org) records 3788 (slip), 3789 (Soderini's letter), 5699 (key); Archivio di Stato di Firenze; images not included.
- Key: P. D. Gabbrielli (1863-64), ASF; Ilardi microfilm, Yale University Library reel 58 (doi:10.60600/YU/XKVOWE, CC0).
- Heading list of Gabbrielli's vol. 1: Brice Dudout, issue #610 (targets/florence1429/gabbrielli_vol1_headings.tsv).
- First listing of R3788 and R3789 among DECODE's Dieci records: Daniel Bourdeau, targets/medici1425 (session of 24 Sept 2026).
- Readers: three Claude Opus 5.5 agents (A read the key, settled and read; B and C blind), 12 Dec 2026. No person has checked the transcriptions or the reading.
- Our own model check (a fourth Claude Opus 5.5 agent, 12 Dec 2026, which read the key page and the slip blind from the photographs, without these files): 9 lines; 81 cipher words, 33 sure, 29 probable, 19 unread. It agrees on the stretches read here ("guerra tengo certo convenga cveste riviere", "vadino a fvoco", "parmi piv tosto", "la impresa sva", "forestieri", "grande graveza et carico", "tvti disperati") and reads some holes further ("debba stradare et ottenere", the open S once as the Genova sign, "Duca di Milano"); none of that is counted here.
