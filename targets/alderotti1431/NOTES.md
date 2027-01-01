# Tommaso Alderotti at Il Guasto (Vasto) to the Dieci di Balìa, 1430 (month not settled) to February 1431: three cipher letters read with Gabbrielli's key 8 (DECODE R3766, R3769, R3770, key R5694)

Status: in progress. Read in part: 436 of 505 cipher words by the strict count (86.3%; R3766 181 of 194, 93.3%; R3769 58 of 71, 81.7%; R3770 197 of 240, 82.1%).
Addition of 12 Dec 2026: R3766 (no. 127), the letter of which the filza also keeps a decipherment of the time (R3765), read with the same frozen key under its own stamped test (passed); sections marked R3766 below.
Key state: P. D. Gabbrielli's 19th-century copy "Alderotti Tommaso" (key 8 of his *Chiavi delle cifre*, vol. 1), transcribed twice and applied unchanged; nothing added or corrected.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## What did not go to plan (read first)
- **R3766 is not a held-out letter.** Gabbrielli probably built key 8 from R3766 and its decipherment R3765, so the R3766 test (`verification/r3766/test/`) is a consistency check of the frozen key on the letter it was probably made from. It passed (coverage 0.586 against a shuffled-key maximum of 0.134; stamped by DigiCert 12 Dec 2026 03:31:39 GMT). The agent that ran it had glanced at R3765 at preview size before the run (opening words and date only), as its protocol states. Two slips in that frozen protocol, which touch neither the key nor the measurement: its heading dates R3766 "30 August 1430", and its exposure note says the date "xxx d'agosto 1430" was read on R3765. R3765 is dated December 1430 ("adi xxij dicembre 1430" as read in the cold check), and the day on R3766 is not settled ("xxx" is a placeholder, not a numeral).
- **R3766 and R3765 disagree on the date.** R3766's clear close was read "al guasto aimone ad[i] ... d'agosto(?) 1430"; R3765 closes "Data al guasto aymone adi ... dicembre 1430" (both seen on the photographs, the day not settled). The texts agree nearly word for word, so either R3765 deciphers a later duplicate (R3766 mentions a "duplicato" in its clear close) or one date is misread here.
- **The second reading is blind for part of the text only.** Reader B (a blind AI helper) read the key and both letters first. Reader A had seen B's whole transcription of R3769 and B's lines 1-5 of R3770 in a file listing before reading them; A's reading is independent of B only for R3770 lines 6-26 (670 aligned signs, 639 identical, 0.954, several of the rest naming only). For R3769 and R3770 lines 1-5 no blind agreement is claimed. Every difference was settled on the image (`verification/settled/SETTLEMENT.md`).
- **Exposure before the freeze.** While checking that the letters use the key's signs, the agent that built this folder read about 18 signs at the start of R3770 line 2 against the key in its head ("lui andò a servigi del papa con mille ..."), before the test was written. Nothing else was decoded before the run. Stated in `verification/test/freeze/PROTOCOL.md`.
- **Two dotted crosses not separated.** The hand writes a single cross with dots and a double (#-like) cross with dots; Gabbrielli's key has a dotted cross for R (dots in the four angles) and another for H (two dots above the bar). The readers named the letters' forms inconsistently, and by the frozen rule both are read R. In the reading every such sign fits R; whether the writer used one of them for H is not settled.
- **Several letters fall on signs the key gives another value.** The key's Q sign (`a`) stands where the sense wants t (`alqri`, altri) or z (`sanqa`, sanza); `t` stands for z in `meto` (mezzo); d for i in `radsposto`; r for l in `figri`; g for s in `necegaria`. Either Gabbrielli's table lacks the writer's z (it has only `amp`) and a few variants, or these are slips. All such words are holes.
- **The repository's statistical validation is weak, not a pass.** Rerun 12 Dec 2026 on all three letters (1,792 read tokens, 68 types): reading -2.203 per letter; random keys -4.007 (sd 0.365, max -3.243, z 4.9, short of 5); keys annealed onto shuffled ciphertext best -2.660 (z 68.7); the annealer on the real text -2.314, below the reading. Verdict: weak. On R3769-R3770 alone (11 Dec): `docs/_validate.py` with the Renaissance Italian model (it-cinquecento, set in `validation.tsv`): reading -2.257 per letter; random keys -4.179 (sd 0.424, max -3.195, z 4.5, short of the 5 sd a pass needs); keys annealed onto shuffled ciphertext best -2.674 (z 54.0); the annealer on the real text -2.410, below the reading. Verdict: weak. A first run with the default modern model (it-modern) gave reading -2.950, random keys z 4.6, shuffled refit best -3.205, annealer -2.622 (above the reading): underdetermined. The 1430s spelling (single consonants, ch for c) is far from both models.
- **A key applied unchanged is not a held-out test of a key we built.** The frozen test checks that Gabbrielli's table fits letters it carries no gloss for; it does not validate a reconstruction of ours.

## Documents
| record | ASF reference | date | cipher | file |
|---|---|---|---|---|
| R3770 | Dieci di Balìa, Responsive 8, no. 131 (old no. 119) | Al Guasto, 21 January 1430 (Florentine style; 1431) | 22 of 26 lines, 813 signs (reader B; 7 more marks above the line) | `transcription_R3770.txt` |
| R3769 | Dieci di Balìa, Responsive 8, no. 130 (old no. 118) | Al Guasto, 17 February 1430 (1431) | 7 of 12 lines, 273 signs | `transcription_R3769.txt` |
| R3766 | Dieci di Balìa, Responsive 8, no. 127 (old no. 115) | Al Guasto d'Aimone, 1430 (month not settled) | 25 of 35 lines, 735 signs (reader C) | `transcription_R3766.txt` |

R3766 is signed in cipher ("tom[.]so alderoti", L35). Its decipherment of the time, R3765 (no. 111, old 102), is a separate sheet in a fifteenth-century hand, later endorsed "Decifrato della lettera al n. 115".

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
6. `docs/_validate.py` (it-cinquecento): weak, see above (`profile.json` outcome.validation, rerun with R3766 on 12 Dec 2026).
7. The decryptions (`decryption_*.txt`, by `decrypt_lines.py`) were divided into words and read (`reading_*.md`), with English (`translation_*.md`).
8. R3766 (12 Dec 2026): two fresh blind AI readers, B and C, transcribed it one after the other, neither seeing the other or R3765: 707 of 737 aligned cipher signs identical (0.959); differences settled on crops (`verification/r3766/SETTLEMENT.md`; the commonest, C's bar-topped loop on a stem, is the `ocross` already settled for R3770). Test plan stamped before decoding (`verification/r3766/test/PROTOCOL.md`, DigiCert RFC 3161, 12 Dec 2026 03:31:39 GMT): same key, decoder (single dots and commas ignored), word list, measure and pass mark as above. **Registered result (03:31:40 UTC): coverage 0.586 over 645 decoded letters; shuffled keys mean 0.038, 99th percentile 0.113, maximum 0.134; none of 1,000 at or above. Pass.** The decryption was then read and checked word by word against R3765.

## Counts
`count_words.py reading_R3769.md reading_R3770.md` (`COUNTS.json`): cipher words only, clear text not counted; a word with a doubtful sign, a supplied or changed letter, or a reader's guess is a hole; a word sign counts as its words (`Iacopuccio messer` two).
| letter | cipher words | read | holes | share |
|---|---|---|---|---|
| R3769 | 71 | 58 | 13 | 0.817 |
| R3770 | 240 | 197 | 43 | 0.821 |
| R3766 | 194 | 181 | 13 | 0.933 |
| all | 505 | 436 | 69 | 0.863 |

R3766 is counted from the key's decryption; R3765 confirms the words and is not used in the counts, but the translation uses it for some words resting on holes, marked (?) (the 13 holes are listed under its reading).

## What the letters say
- 1430 (month not settled) (R3766): the ambassador of the Pope and of the Duke of Milan [are courting Iacopuccio]; in Italy there is no finer company, nor one better equipped; he could field six hundred lances and four hundred foot. Iacopuccio has resolved to serve the Commune of Florence wholeheartedly with both his sons, each a sufficient captain by himself. His last terms: for the safety of his state, two hundred lances paid in his lands in the Kingdom; himself and his sons made captain general of the Commune of Florence with the customary honours and a thousand florins a month, and a condotta of at least seven hundred lances and five hundred foot. The others who were courting him offered the licence of the Queen of Apulia; Alderotti answered that Florence keeps good friendship with the Queen and will ask for it too. Do not be surprised at the size of the condotta: he need not look for men, and if he does not have it from you he will take it from others, and you will regret it.
Florence's war with Lucca and Milan, winter 1430-31. Alderotti, at Il Guasto (Vasto), is negotiating to take into Florentine pay a lord whom the key calls "Iacopuccio messer" (cover word `galea`; probably Jacopo Caldora, see Documents). Square brackets mark points that rest on holes or are supplied for sense.
- 21 January (R3770): he went into the Pope's service with one thousand [two] hundred foot; [...] his state from the Pope and from the Queen of Apulia; the effect is [without] further [expense]; if it please the Dieci, as he wrote before, let it be in good time: Alderotti has the heart to hold him until [mid]-[February] so that he takes no other engagement. This lord is not driven by poverty but only [to do what pleases] them; [he could] enlist two thousand foot of the finest company of [Italy]. Take no account of the son: the road Iacopuccio takes, [both] his [sons] will take, each of them most valiant; so do not be surprised if the demand seems large. It never seemed to Alderotti that the commune could make a [more] useful and [necessary] expense. [...] is from Venice, of which he thinks they have been told; this morning [someone] mounted his horse; Alderotti goes to [...] and will be back at once.
- 17 February (R3769): twenty-seven days after that messenger, no answer has come. Iacopuccio is not [disposed] to come into Florentine service for less than first written; with great trouble Alderotti has held him from taking an engagement with [others]; Iacopuccio will not [employ] a single horse [...]; Florence could have him at any hour; please answer [outright] and quickly, for Alderotti cannot hold out any longer.

## Who read these letters before
- R3766 (no. 127) was read at the time: R3765 is the office's decipherment, which agrees with the reading here nearly word for word. Our contribution for R3766 is the sign transcription, the check of Gabbrielli's key against that decipherment, and the finding below on z.
- The Dieci di Balìa's office would have read nos. 130 and 131 in 1431 with its own key; no decipherment of them survives in the filza as photographed in DECODE (the clear text R3765 is for no. 127 only). R3765 shows the office deciphering this correspondence at the time; its wording parallels points that rest on holes here ("amenduni gli figli che ognuno per sé è sufficiente capitano"; "in Italia non à più bella compagnia"), not compared sign by sign and not used in the count.
- Pietro Domenico Gabbrielli rebuilt key 8 in 1863-64, apparently from no. 127 and its decipherment; whether he read nos. 130-131 is not known. Meister (1902) prints only a few of Gabbrielli's keys (targets/florence1414, florence1429); a web search (11 Dec 2026) found no edition of Alderotti's letters.
- DECODE (records 3769, 3770, 5694; contributors not named on the records) holds the images and marks the letters not deciphered.
- This repository: no target, catalogue entry, pull request or issue names Alderotti or these records (checked 11 Dec 2026); targets/medici1425 lists the records in its table of DECODE's Dieci holdings ("cipher slips and letters of 1430 in the same sign set as R3766") and had already identified R3765 as the decipherment of R3766 (Daniel Bourdeau's session of 24 Sept 2026).

## Transcription doubts
- R3770 L02: one sign under an ink blot after `mille` (illegible; "[d]ugento" follows). L01: four signs between two unlisted signs read only as letters.
- `tu` (R3770 L02, L12, L15, L20), and the unlisted signs listed in `KEY.md`, are unread.
- R3770 L10: the illegible sign after "chasa sua e" is heavily inked over; it may be the key's `etah` (duca di Milano). R3769 L04: a short upright with a bar may stand between `dumbbell` and `hashdots` (E, which would give "non era disposto"); both readers read none.
- R3769 L06 first sign (`target?`, a stem may be lost), L07 a sideways 8 (`8x?`) and a ringed sign (`target?`).
- Loop-on-stem signs: `qstem` (A), `4` (N), `phi` (A) and `ocross` (che) were the readers' commonest differences; `ocross` was settled as a loop with a bar through the stem on both sides, standing apart.

## Remaining gaps
- 56 holes in 311 cipher words (lists in the notes under each reading); most rest on letters the key gives another value (z, t, l, s) or on unlisted signs.
- "Iacopuccio messer" = Jacopo Caldora is probable, not shown (see Documents); the Dieci's replies would settle it.
- R3766: 13 holes in 194 cipher words. The key reads the writer's z as `a i` ("amiciaia" where R3765 has amicizia, "licenaia" for licenza): this fits the finding that Gabbrielli's table lacks the writer's z sign (see the z holes of R3769-R3770). Three unlisted signs (an alpha joined to a circle, a dumbbell crossed by a stem, a ct-like pair) stand where R3765 has v, n/m and part of cinquecento. The date of R3766 against R3765 (August or December 1430) is not settled.
- The two dotted crosses (R and H) not separated sign by sign.

## Escalation
- Siblings: R3766 with R3765 done (12 Dec 2026): key 8 lacks the z sign; the dotted crosses of R3766 were read R by the frozen rule and not examined sign by sign, so H is still not shown.
- Print: Meister 1902 prints only a few Gabbrielli keys; Guasti's *Commissioni di Rinaldo degli Albizzi* covers the same war (not checked for Alderotti).
- Archive: the Dieci's outgoing letters (Missive) of January-February 1431 may answer these letters and name the condottiere; not seen.
- Print: Ammirato's *Istorie fiorentine* (1430-31, book 20) and Caldora's biography (Dizionario Biografico degli Italiani) not searched for this negotiation.

## Open avenues
- The same volume of keys matches other DECODE Dieci letters: key 5 (Bindaccio Fibindacci, filza 8) with R3764 (Pontremoli, 4 March 1430, two pages of cipher); keys 6 and 7 (the Fieschi, filza 8) with R3767 and R3768; keys 3-4 ("Johannes", "Zaninus et Conradinus", filza 7, Latin) with the 1424 Visconti letters R3758-R3762.

## Sources and credits
- Images: DECODE (de-crypt.org) records 3769, 3770 (letters), 5694 (key), 3765-3766 (sibling); Archivio di Stato di Firenze. Images are not included. This addition uses the existing key 8 unchanged. The correspondence about R5075 concerned a different record and does not establish clearance here.
- Place and probable identity: Scipione Ammirato, *Istorie fiorentine*, ed. F. Ranalli, part I vol. 4 (Florence 1848), archive.org `istoriefiorentin04ammiuoft`.
- Key: P. D. Gabbrielli (1863-64), ASF; Ilardi microfilm, Yale University Library reel 58 (doi:10.60600/YU/XKVOWE, CC0).
- Heading list of Gabbrielli's vol. 1: Brice Dudout, issue #610 (targets/florence1429/gabbrielli_vol1_headings.tsv).
- Readers: two Claude Opus 5.5 agents (A built the folder; B blind), 11 Dec 2026; for R3766 two further blind Claude Opus 5.5 agents (B and C) and the agent that settled and read it, 12 Dec 2026. No person has checked the transcriptions or the reading.
- Images for R3766: DECODE records 3766 (letter) and 3765 (decipherment of the time), Archivio di Stato di Firenze; not included.
