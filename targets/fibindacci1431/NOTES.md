# Bindaccio Fibindacci da Ricasoli, Florentine commissioner at Pontremoli, to the Dieci di Balìa, 4 March 1431: a two-page cipher letter read with Gabbrielli's key 5 (DECODE R3764, key R5691)

Status: in progress. Read in part: 566 of 632 cipher words by the strict count (89.6%).
Key state: P. D. Gabbrielli's 19th-century table "Fibindaccius (de) Bindaccius de Ricasolis" (key 5 of his *Chiavi delle cifre*, vol. 1), transcribed twice and applied unchanged in the decryption. The reading proposes two values the table lacks (an open S = d; the sign λ = per), both counted as holes.

## What did not go to plan (read first)
- **An open S the key lacks.** The hand writes an S-shaped sign 33 times (two doubtful); neither Gabbrielli's key nor the glyph list has it. Reader C kept it apart every time; reader B kept it apart 17 times and wrote an 8 (the key's D) at 18 others (and S for C's 8 at two); the crops show an S with both loops open. In the test it was unread (it ends a segment); in the reading it gives d wherever it stands (ricor[d]arvelo, man[d]are, mo[d]o, bonbar[d]e), and every such word is counted as a hole with the letter marked as supplied ({+d}).
- **λ is per in this letter, not l.** Gabbrielli's key gives λ as its second L (keys 6 and 7 do the same). In all 16 places in this letter l reads nowhere, and per reads everywhere: *che per altre v'ò scripto*, *la speranza che per le vostre lettere*, *chiesta per questo luogho*, *per cui virtù*, *a quelo che per più letre v'è stato scripto*, *e per tanto*, *a fare per avere questa terra*, *sia meglio per l'avenire che non s'è fato per lo passato*. Found by the cold check (11 Dec 2026), after the first reading had taken λ as l (stray l's and words such as *llo*, *el tanto*). Written {+per} and counted as holes: a value from context, not from the key. Whether the Fieschi letters use λ as l is untested.
- **A 19th-century key applied unchanged is not a held-out test of a key we built.** The frozen test checks that Gabbrielli's table fits this letter, which carries no decipherment.
- **The clear text of page 1 is not transcribed** (lines 3-19 and the clear words between cipher lines are given only as the readers' best effort); it is not counted.
- **The repository's statistical validation was underdetermined on the first run.** `docs/_validate.py` with the Renaissance Italian model (it-cinquecento, set in `validation.tsv`), on the pairs as first packaged: reading -2.077 per letter; random keys -4.613 (z 4.7, short of 5); keys annealed onto shuffled ciphertext best -2.848 (z 78.2); the annealer on the real text from random keys reached -2.061, just above the reading. The annealed keys agreed with the reading on about 97.5% of tokens. They gained on three things: doubtful signs written as separate cipher types (`4?` apart from `4`), which left singletons free to refit; λ, which they moved away from l; and the 9 sign (b), which the 16th-century model would rather read s, against *bisogni*, *bonbarde*, *balestre*. Second run, after the cold check (doubtful signs pooled with their sign; λ unread, since the reading no longer takes the key's value): reading -2.055; random keys -4.833 (z 5.4); shuffled refit best -2.970 (z 57.5); **pass**. The annealer still reaches -2.054, level with the reading, almost entirely by moving b to s on the 9 sign: a spelling preference of the later model, not a rival key. The frozen word-coverage test is the registered test.

## Document
- R3764: Archivio di Stato di Firenze, Dieci di Balìa, Responsive 8, no. 82 (old no. 75); DECODE record 3764 (`Dieci_di_Balia_Responsive_8_082`), two photographs (images 23022, 23023), seen through Andrew Beling's DECODE reader account; not included.
- Page 1: "Magnifici Signori miei", 19 clear lines, then cipher (lines 20-43, with cipher at the ends of lines 1-2); page 2: 26 cipher lines, then "alla S. V. mi racomando ... Ex Pontremulo 4 martij 1430", signed "Servitor Bindaccius de ..." (partly blotted; "de Fibindaccis" per targets/medici1425); address "Magnificis et potentibus dominis decem balie ... Florentie dominis meis singularissimis". 4 March 1430 Florentine style is 4 March 1431.
- 2,564 cipher signs (reader C; reader B 2,562), Italian.

## Cipher and key
- System: a homophonic alphabet of figures and signs (one to three a letter: A one, the vowels and common letters two or three), six nulls and six word signs (del, et, che, come, per, tra). No word division. See `KEY.md`, `GLYPHS5.md`.
- Key: ASF, Gabbrielli, *Chiavi delle cifre delle lettere ai Dieci di Balìa*, vol. 1 (1863-64), key 5, DECODE record 5691 (`ASFi_SIVol1_5`); also Yale Ilardi reel 58, frame 58-7 (CC0). A reconstruction, not a key of the time.

## How it was read
1. DECODE's Dieci di Balìa letters of filza 8 paired with Gabbrielli's key headings: key 5 names Bindaccio Fibindacci and filza 8; R3764 is signed by him.
2. Glyph names fixed from the key's shapes before decoding (`GLYPHS5.md`). Key read by A and by a blind B: 51 of 51 signs and values agree.
3. The letter transcribed twice by two fresh blind AI readers (B and C), neither seeing the other: 2,528 of 2,600 aligned signs identical (0.972). Differences settled on a contact sheet of crops (`verification/test/settle/SETTLEMENT.txt`) before any plan.
4. Test plan written and stamped before any decoding (`verification/test/freeze/PROTOCOL.md`, DigiCert RFC 3161, 11 Dec 2026 23:37:44 GMT; the stamp shows the frozen files existed then; that nothing was decoded before rests on the building agent's account and the local file times, which agree; the result time is the measuring script's own clock): Italian word coverage (words of four or more letters, fixed 7,207-word list, h and doubled letters normalised) against 1,000 keys with values shuffled among the signs; pass mark 0.35 and above all 1,000. Calibration: shuffled keys on reader B mean 0.022, max 0.092; positive control 0.637.
5. **Registered result (23:37:46 UTC): coverage 0.593 over 2,377 decoded letters; shuffled keys mean 0.024, 99th percentile 0.085, maximum 0.105; z 29.2; none of 1,000 at or above. Pass.**
6. Decryption (`decryption_R3764.txt`, by `decrypt_lines.py`) divided into words and read (`reading_R3764.md`), with English (`translation_R3764.md`).

## Counts
`count_words.py reading_R3764.md` (`COUNTS.json`): cipher words only; clear text not counted; a word with a supplied or changed letter, a doubtful sign or a reader's guess is a hole; word signs count as words. 632 cipher words, 566 read, 66 holes: 0.896 (first count 569 of 625, 0.910; corrected by the cold check: λ as per, holes; *veduto* no hole, its d is the key's 8; *Fosdinuovo* one word, not three).

## What the letter says
Fibindacci writes from Pontremoli under siege. He would not write again of the town's needs, were it not that three things move him: the hope their letters gave, the need, and the profit and honour to the Dieci. The point is money and foot soldiers. Florence has provided very poorly: of the money sent, the men here can say whose fault it was, messer An[to]nio (the cipher gives *anthnio*), from whom the Dieci wanted surety that foot would come at his risk. In all they sent Giovanni Berto (the cipher runs *giovanibertoene*: the division is a guess), who arrived on the first of the month with twenty-five foot, badly provided: kept a month at an inn in Florence, he spent what he had; five crossbows and few other arms. If the foot had been a thousand they would have come safely; they are now fifty-five. Nothing has come from (?)Orlando. If the Dieci want the town saved they must act as he has written, with diligence and speed, or it will go with this place as with the others: since he began the letter the enemy's bombards multiply, the walls are old and poor, the enemy presses and has begun great damage; the bombards inside do great damage to the enemy, but it is like the Hydra (*come a l'idra*, doubtful). For lack of foot he sends back Lupo of Villafranca, who brought these few foot from Fosdinovo, with two other guides to bring any foot safely; he never saw a more faithful man, and commends him. Above all: money and foot, without loss of time, for the enemy leaves nothing undone to take the town. May God make the future better than the past.

## Who read this letter before
- The Dieci di Balìa's office presumably read it in 1431 with its own key. No decipherment of it is among DECODE's photographs of filza 8, which cover selected items only (R3764-R3770); the rest of the filza was not seen.
- P. D. Gabbrielli rebuilt key 5 in 1863-64 (from which letters is not stated on the page). His heading names this writer and filza 8, so he probably worked from this letter and read at least part of it; his keys 6 and 7 (the Fieschi, filza 8) carry the same alphabet, so he may have pooled their letters. No reading of his is known. No reading of this letter is printed in Meister (1902), which prints only a few of Gabbrielli's keys (targets/florence1414, florence1429), and a web search (11 Dec 2026) found none.
- DECODE (records 3764 and 5691; contributors not named on the records) holds the images.
- This repository: no target, catalogue entry, pull request or issue names Fibindacci's 1430 letter or R3764 (checked 11 Dec 2026); targets/medici1425 lists the record ("two pages, almost all cipher ... Gabbrielli's 1430 Fibindacci key"); targets/florence1429 reads a 1424 letter of another Fibindacci (Galeotto) with key 1.

## Transcription doubts
- The open S (33 places, two doubtful), unread in the test, read d.
- P1L40 lies on a fold: four signs doubtful or illegible. P1L34 and P2L18: a 4 with an extra stroke (a correction?). P2L23: a single dot. P2L26: two flourish signs before the clear closing.
- Single differences between B and C not settled by the crops kept as reader C (`verification/test/settle/SETTLEMENT.txt`).

## Remaining gaps
- 66 holes in 632 cipher words: 33 words on the open S (d), 16 on λ read per (proposed), and a few runs not read (P1L01 tail, P1L20 "vissil", P1L24-25 "medesizo", P1L30 "insininogi", P2L02 "Orlando pa alvecino", P2L06 "effetuosimodi").
- Clear text of page 1 not transcribed.
- The persons named (messer Antonio, Giovanni Berto, Lupo of Villafranca, Orlando) not identified.

## Escalation
- Siblings: keys 6-7 (the Fieschi, same alphabet) with DECODE R3767-R3768 (filza 8, 1430) are the next pair. Freeze λ = per and open S = d before decoding them: they are a held-out test of both values. Under one key per entry, if they read with this alphabet they belong in this folder.
- P1L30 *insininogi* may be *insin in ogi* (until today); P1L20 *che se del vostre* may be *per* (B and C disagreed on that sign: del or λ).
- Print: Guasti's *Commissioni di Rinaldo degli Albizzi* covers the war of 1429-33 (not checked for Pontremoli in March 1431).

## Sources and credits
- Images: DECODE (de-crypt.org) records 3764 (letter) and 5691 (key); Archivio di Stato di Firenze. Key transcription contributed with DECODE's permission (Beáta Megyesi, 10 Dec 2026); images not included.
- Key: P. D. Gabbrielli (1863-64), ASF; Ilardi microfilm, Yale University Library reel 58 (doi:10.60600/YU/XKVOWE, CC0).
- Heading list of Gabbrielli's vol. 1: Brice Dudout, issue #610.
- Readers: three Claude Opus 5.5 agents (A built the folder and read the key; B read the key and the letter blind; C read the letter blind), 11 Dec 2026. Cold check, 11 Dec 2026: a fourth Claude Opus 5.5 agent, which did not build the package, read the key and ten cipher lines of page 1 blind before opening these files, and a blind helper of it read page 2 lines 5-8. No person has checked the transcriptions or the reading.
