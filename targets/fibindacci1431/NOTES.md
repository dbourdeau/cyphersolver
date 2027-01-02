# Bindaccio Fibindacci da Ricasoli, Florentine commissioner at Pontremoli, to the Dieci di Balìa, 4 March 1431: a two-page cipher letter read with Gabbrielli's key 5 (DECODE R3764, key R5691)

Status: read in part. By the strict count 759 of 794 cipher words (95.6%). R3764 612 of 630 (97.1%), read; R3768 49 of 52 (94.2%), read; R3767 98 of 112 (87.5%), over the 75% bar but held at read in part, because the key does not explain two of its signs (ten places) and four of its five sentences have a hole. From the image alone, without the 13 words whose sign the sentence settled: 746 of 794 (94.0%); R3764 603 (95.7%), R3767 94 (83.9%), R3768 49 (94.2%). With the seven *per* settled by the sentence as holes: 752 of 794 (94.7%).
Key state: P. D. Gabbrielli's 19th-century table "Fibindaccius (de) Bindaccius de Ricasolis" (key 5 of his *Chiavi delle cifre*, vol. 1), transcribed twice and applied unchanged: a reconstruction, not a key of the time. No value is added or changed.
Page: [cyphersolver.com/fibindacci1431.html](https://cyphersolver.com/fibindacci1431.html) (2 January 2027).

## Corrected on 2 Jan 2027: three signs that had been misnamed
The first version (Dec 2026) read 682 of 806 words and left most of the rest open on three signs "the key lacks". They are in Gabbrielli's key. Independent AI check of the shapes, repeated by a second AI agent that did not build this version (102 places, one blind helper: the open S is the 8 at 24 of 25, the flat A the key's A at 11 of 13, the other crops off centre); no person has compared the readings with the scans.
- **How it was found.** The photograph of Gabbrielli's key page (a reconstruction of 1863-64, not a key sheet of the time) was looked at again at full size beside the letters. The glyph list had described the key's *per* sign wrongly, and the hand's 8 and flat A had been given names of their own (`KEY.md`, `GLYPHS5.md`).
- **How it was tested.** 167 crops of single signs, 45 of them plain 8s as controls, were given in two shuffled orders to two AI readers with a plate of the key's 49 shapes under neutral codes: no values, no reading, no question (`verification/shapes/PLAN.md`; rules and crops hashed in `FREEZE_sha256.txt` before the readers started). A second batch of 29 signs, with a question on struck-out signs, followed by the same rules.
- **Open S = the key's 8 (d): passes, at the limit.** Both readers allowed the 8 at all 42 places and gave it as best at 38 (at least 38 were asked for). The other best shape was the 5, four times for one reader (the most allowed) and once for the other; in *denari* (R3767 P1L03) both readers put the 5 first. All 45 controls were read 8. Four words need the sentence: *ricordarvi*, *denari*, *doe*, *anderebe*.
- **λ and the key's per sign: counted as *per* in 9 of 19 places.** Gabbrielli draws two forks, per with arched legs and a second l with straight legs, and the hand does not keep them apart.
  - Two places are per by the image and the sentence (P1L31, P1L36).
  - Seven are per by the sentence only (P1L01, P1L20 second, P2L04, P2L05, P2L09, P2L15, P2L19). **Both readers put the l first at all of them**, and allowed per (one reader only at P2L04 and P2L19). l makes no sense there.
  - Five are holes because l makes sense too: *che l'altre v'ò scripto* (P1L25), *dice che l'essere sostenuto* (P1L37), *lasciano a fare l'avere questa terra* (P2L23), *sia meglio l'avenire* (P2L25), *fato llo passato* (P2L26). At P1L37, P2L25 and P2L26 every reader saw the per sign.
  - Five are holes because only the straight fork was seen (P1L20 first, P1L25 second, P1L30, R3768 L1 and L3), though *per* is wanted.
  - The second check's blind helper put the l first at 7 of the 14 places first counted as per.
- **The A of R3767 = the key's A: passes.** Both readers at 15 of 16 places; the sixteenth crop was centred on the next sign. Applied to all places in that letter.
- **Two signs of R3767 stay open.** A vertical pair of dots (six places) is the key's null for both readers, where the sentence wants a. A sign read as the key's *tra* (four places) stands where m is wanted. Both values fit every place, but they come from this letter alone: holes.
- **Single signs and word divisions** corrected with the same check: *medesimo*, *come suo signore*, *non fu a Fosdinuovo*, *a Orlando Palavecino*, *Bertone* (a 4 struck out), *dugiento* (two signs struck out), *stare*, *pericolo*, *conpagno*; *ad esecucione*, *insin in ogi*, *dire bene*, *effetuosi modi*, *far secundo* are only divided anew.
- **Words counted before that are holes now:** *ma[n]dato*, *mandate* (on the fold), *venivano* (half hidden by a patch of paper at P1L43, not noted before), and the small words *Per* (P1L20) and *e* (P1L40), now part of doubtful words. *megli o* (R3767 P1L05) is one word, *meglio*.
- **What this does not show.** No other letter in this table was found in DECODE (searched 18 Dec 2026), so the corrected names could not be tried on unused text. The agent who proposed them knew the readings; the two shape readers did not. Gabbrielli probably built his key at least in part from these letters, so the key is independent of our reading, not of the letters.

## The two letters R3767 and R3768 and their tests of 12 Dec 2026
The tests below were run on the first transcriptions, with the misnamed signs. They are kept as run.
- **The held-out test of the two readings learnt from R3764 did not support them as run.** Before these letters were decoded, lambda = "per" and open S = d were frozen as hypotheses (`verification/fieschi/freeze/PROTOCOL.md`, stamped by DigiCert, RFC 3161, 12 Dec 2026 00:23:31 GMT; run 00:23:32 UTC, `RESULT.txt`). Open S = d ranked 14 of 26 candidate values (9 occurrences; best s): not supported. Lambda = per tied for first with tra, h, et, del, come and che (2 occurrences; listed as rank 2): no decision. The misses do not rule either value out.
- **What was seen after the run.** The clerk of R3767 writes A as a small circle hanging under a stroke, which both blind readers named "otail", the key's third S sign; the run therefore read every a as s. A post-run diagnostic with a for that sign (`verification/fieschi/postrun/POSTRUN.txt`, not frozen) raises the coverage to 0.550 but still ranks d 7 of 26 for the open S and leaves lambda tied: the frozen score cannot pick a value for a sign seen 9 or 2 times, so the test was weak by design as well as hit by the A sign. By reading, the open S gives d in all 9 places (dugento, denari, da, -andole, provedeso, doe, anderebe in R3767; di, dato in R3768), and lambda gives per in both places in R3768 (Lupo *per che* è huomo utile; *per conducere* queli fanti). All of these, and every word on the clerk's A, are identifications made after the run and are counted as holes.
- **Primary test: pass.** Key 6 (DECODE R5692) unchanged on both letters: Italian word coverage 0.399 over 642 decoded letters against a maximum of 0.125 over 1,000 shuffled keys (pass mark 0.35 and above all). The stamp shows the frozen files existed at 00:23:31 GMT; that nothing was decoded before rests on the building agent's account and the local file times (the letter images were fetched on 11 Dec 2026 about 21:30 UTC and seen at preview size; the blind readings were finished at 00:02 and 00:20 UTC, 12 Dec).
- **The same key.** Gabbrielli's keys 5 (Fibindacci), 6 (Flisco Johannes Ludovicus comes) and 7 (Zenobia de Flisco comitissa), all headed 1430, filza 8, are one table: the same alphabet, nulls and word signs, except that key 5 alone gives R a second sign, key 7 lacks the third S sign, and the two B signs are drawn in the other order in key 5 (`verification/fieschi/key/KEY_COMPARE.txt`; reader A, checked against reader B's keys and by the cold check on the images).
- **Readers:** two fresh blind AI agents (B, C), neither seeing the other: R3767 457 of 475 aligned signs identical (0.962), R3768 211 of 215 (0.981); differences settled on one crop sheet before the plan (`verification/fieschi/settle/SETTLEMENT.txt`). Key 6 and 7 read by A and blind B: the same signs and values.
- **Content.** R3768 (21 April; no year in the letter, 1431 inferred from its place in the filza after no. 82 of 4 March 1431), clear opening: yesterday they wrote to the Dieci, and it seemed useful to keep the messenger until today. Cipher: that is Lupo, a useful man, and they send him to Fosdinovo with a companion of the place to bring the foot the Dieci's letters mention; they have given him full assurance of the pay he asks; he is commended. R3767 (undated, unsigned): foot and money are needed; if two hundred foot were sent, the writer believes the enemy would leave the enterprise for now, and they would fear nothing. Neither the foot there nor the writer has anything to live on. The ways to send men and money: by Fosdinovo, by the castle of Aquila (one letter missing in the cipher), by Sarzana through "these Fregosi", or by Lerici through the Catalans. Without provision for both at once the matter would go badly.
- **Relation to R3764 (inference).** R3764 (Fibindacci at Pontremoli, 4 March 1431) sends back Lupo of Villafranca, who brought foot from Fosdinovo, and asks for money and foot; R3768 keeps a messenger named Lupo and sends him to Fosdinovo for foot; R3767 asks for foot and money and names routes into the Lunigiana. That they concern the same supply of Pontremoli, and that both Lupos are one man, is an inference from the names and the business, not stated in the letters.
- **Writer not established.** Neither letter is signed in cipher, and no signature shows on the photographed leaves. R3768 writes in the plural (*parue a noi*, *mandianlo*), though once in the singular (*o dato*). The pairing with the Fieschi keys rests on the filza and year of Gabbrielli's headings only; Fibindacci himself is not ruled out.
- **Read before:** presumably by the Dieci's office at the time; DECODE marks R3768 not deciphered (record dates 1401-1500); no decipherment among DECODE's photographs; none in print or in this repository found.

## What did not go to plan (read first)
- **Three signs misnamed in December.** See the section above. The open S was left unread and λ and the clerk's A were read from the sentence; the held-out test of 12 Dec missed on them. That test was run with the wrong names and could not have decided the matter.
- **A 19th-century key applied unchanged is not a held-out test of a key we built.** The frozen test checks that Gabbrielli's table fits this letter, which carries no decipherment.
- **The clear text of page 1 rests on one blind reading** (2 Jan 2027, `verification/shapes/CLEAR_H.txt`), looked over against the image by the agent who built this version; no second full reading. It is not counted.
- **The repository's statistical validation was underdetermined on the first run.** `docs/_validate.py` with the Renaissance Italian model (it-cinquecento, set in `validation.tsv`), on the pairs as first packaged: reading -2.077 per letter; random keys -4.613 (z 4.7, short of 5); keys annealed onto shuffled ciphertext best -2.848 (z 78.2); the annealer on the real text from random keys reached -2.061, just above the reading. The annealed keys agreed with the reading on about 97.5% of tokens. They gained on three things: doubtful signs written as separate cipher types (`4?` apart from `4`), which left singletons free to refit; λ, which they moved away from l; and the 9 sign (b), which the 16th-century model would rather read s, against *bisogni*, *bonbarde*, *balestre*. Second run, after the cold check (doubtful signs pooled with their sign; λ unread, since the reading no longer takes the key's value): reading -2.055; random keys -4.833 (z 5.4); shuffled refit best -2.970 (z 57.5); **pass**. The annealer still reaches -2.054, level with the reading, almost entirely by moving b to s on the 9 sign: a spelling preference of the later model, not a rival key. Third run, 2 Jan 2027, on the corrected transcription: reading -2.053; random keys best -3.629 (z 6.0); shuffled refit best -3.099 (z 111.6); annealer -2.051; **pass**. The frozen word-coverage test is the registered test.

## Document
- R3764: Archivio di Stato di Firenze, Dieci di Balìa, Responsive 8, no. 82 (old no. 75); DECODE record 3764 (`Dieci_di_Balia_Responsive_8_082`), two photographs (images 23022, 23023), seen through Andrew Beling's DECODE reader account; not included.
- Page 1: "Magnifici Signori miei", 19 clear lines, then cipher (lines 20-43, with cipher at the ends of lines 1-2); page 2: 26 cipher lines, then "alla S. V. mi racomando ... Ex Pontremulo 4 martij 1430", signed "Servitor Bindaccius de Fibindaccis" (the given name partly blotted); address "Magnificis et potentibus dominis decem balie ... Florentie dominis meis singularissimis". 4 March 1430 Florentine style is 4 March 1431.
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
`count_words.py reading_R3764.md reading_R3767.md reading_R3768.md` (`COUNTS.json`). Cipher words only. A word with a supplied letter, an illegible sign or a word the signs do not give is a hole; word signs count as words.

| letter | words | read | share | image alone | per by sentence as holes | December count |
|---|---|---|---|---|---|---|
| R3764 | 630 | 612 | 97.1% | 603 (95.7%) | 605 (96.0%) | 566 of 632 |
| R3767 | 112 | 98 | 87.5% | 94 (83.9%) | 98 (87.5%) | 69 of 121 |
| R3768 | 52 | 49 | 94.2% | 49 (94.2%) | 49 (94.2%) | 47 of 53 |
| all | 794 | 759 | 95.6% | 746 (94.0%) | 752 (94.7%) | 682 of 806 |

The totals fell because runs are now divided into fewer words (*Palavecino*, *Bertone*, *dugiento*). "Image alone" leaves out the 13 words of `context_words.tsv`.

## Do the readings read as sentences?
`docs/_check_reading.py` calls all three reading files "not a reading" (R3764 26 of 64 stretches clean, R3767 2 of 12, R3768 2 of 5). `verification/reading_check/why.py` takes the causes away one at a time (`why.txt`). The control is clear text, scored the same way: page 1 of R3764 (same writer and day) is "readable" at 31 of 41, so old spelling alone does not explain a low score.

| clean stretches | R3764 | R3767 | R3768 |
|---|---|---|---|
| as the tool reads the file | 26 of 64 | 2 of 12 | 2 of 5 |
| without the line labels (P1L01 counts as an unknown word), split words joined | 43 of 58, readable | 5 of 12, not a reading | 3 of 5, marginal |
| and old spellings made modern, holes left | 44 of 58 | 9 of 12 | 5 of 5 |
| or holes filled as proposed, spelling left | 46 of 58 | 5 of 9, marginal | 4 of 5 |
| sentences by our own stops with a hole | 9 of 19 | 4 of 5 | 1 of 3 |

- R3764 reads; the labels and line ends were the cause.
- R3768 reads; spelling (*conpagno*, *mencione*, *quele*) and the labels are the cause, and its three holes stand in one sentence. The clear words of the same hand on its first line behave alike (1 of 2 with the labels, 2 of 2 without), a very short control.
- **R3767 is held at read in part.** Spelling is half the cause; the other half is real: four of its five sentences have a hole, three of them two or more. Most holes are one missing letter and the sense is plain, but that is not "scattered holes".

## What the letter says
**Clear part (page 1).** Fibindacci wrote on 18 and 21 February and has had nothing since but a letter of Bartolomeo Ridolfi from Pisa of the 24th. Niccolò Guerrieri and the others left behind pressed Pontremoli daily. On the 26th Niccolò Piccinino came back, halted by the lower gate at the church of San Lorenzo, less than a crossbow shot off, and lodged men there and at San Giorgio and San Lionardo by the upper gate. Two great bombards stand against the upper gate and three against the lower, aimed at the broken wall of the Bishop's Garden. Piccinino says he has the duke's commission not to leave before he has the town.

**Cipher.** He would not write again of the town's needs, were it not that three things move him: the hope their letters gave, the need, and the profit and honour to the Dieci. The point is money and foot soldiers. Florence has provided very poorly up to now; of the money sent, the men here can say whose fault it was, messer An[to]nio (the cipher gives *anthnio*), from whom the Dieci wanted surety that foot would come at his risk. In all they sent Giovanni Bertone, who arrived on the first of the month with twenty-five foot and a florin and a half: kept a month at an inn in Florence, he had spent what he had; five crossbows and few other arms. There was no constable at Fosdinovo willing to send even four companions. If the foot had been a thousand they would have come safely; they are now fifty-five. Word was sent to Orlando Pallavicino, and nothing has been had from him. If the Dieci want the town saved they must act as he has written, with diligence and speed, or it will go with this place as with the others: since he began the letter the enemy's bombards multiply, the walls are old and poor, the enemy presses and has begun great damage; the bombards inside do great damage too, but it is like the Hydra (*come a l'idra*). For lack of foot he sends back Lupo of Villafranca, who brought these few foot from Fosdinovo, with two other guides; he never saw a more faithful man, and commends him. Above all: money and foot, without loss of time. May God make the future better than the past.

**Persons and places.** Bindaccio had been sent to Pontremoli before: a Florentine council of 13 May 1430 put off any decision about Piccinino until "Bindaccio, ambasciadore mandato a Pontriemoli" was back or had written (Guasti, *Commissioni di Rinaldo degli Albizzi*, vol. 3, 1873, p. 508; his index takes him for Bindaccio Ricasoli). The rest is from web searches only. Piccinino's recovery of Pontremoli for the duke of Milan in 1431 is known. Orlando (Rolando) Pallavicino, a lord near Parma, is said to have broken with the duke in 1431, which fits an appeal to him. Vigholone may be Vigolone by Calestano (Parma), where a castle is recorded; the castle of Aquila may be the one at Gragnola in the Lunigiana (Guasti's index names a Malaspina marquis of Castel dell'Aquila). Neither is proved by the letters.

## Who read this letter before
- The Dieci di Balìa's office presumably read it in 1431 with its own key. No decipherment of it is among DECODE's photographs of filza 8, which cover selected items only (R3764-R3770); the rest of the filza was not seen.
- P. D. Gabbrielli rebuilt key 5 in 1863-64 (from which letters is not stated on the page). His heading names this writer and filza 8, so he probably worked from this letter and read at least part of it; his keys 6 and 7 (the Fieschi, filza 8) carry the same alphabet, so he may have pooled their letters. No reading of his is known. No reading of this letter is printed in Meister (1902), which prints only a few of Gabbrielli's keys (targets/florence1414, florence1429), and a web search (11 Dec 2026) found none.
- DECODE (records 3764 and 5691; contributors not named on the records) holds the images.
- This repository: no target, catalogue entry, pull request or issue names Fibindacci's 1430 letter or R3764 (checked 11 Dec 2026); targets/medici1425 lists the record ("two pages, almost all cipher ... Gabbrielli's 1430 Fibindacci key"); targets/florence1429 reads a 1424 letter of another Fibindacci (Galeotto) with key 1.

## Transcription doubts
"Transcription" here means the blind readings B and C of December and the blind shape readers X and Y of January; every look at an image was by an AI agent.
- The 8 with a gap (42 places). read: d, the key's 8; four words also need the sentence (*ricordarvi*, *denari*, *doe*, *anderebe*; `context_words.tsv`). checked: image, decode, transcription
- λ and the key's per sign (19 places). read: *per* at nine, two by the image and seven by the sentence; ten left open. checked: image, decode, transcription
- P2L18 *potrebe*: the second 4 has a dark extra stroke, struck for one reader and perhaps for the other. read: e, because *potrbe* is no word. checked: image, decode, transcription
- R3767 L2 *credo*: one stroke of the 11 is perhaps struck. read: e, because *crdo* is no word. checked: image, decode, transcription
- P1L20, first sign: both shape readers see the key's 5, which gives *fuissi* (fossi, "had I"). read: open, by the rule fixed beforehand. checked: image, decode, transcription
- P1L40, on a fold: the t of *mandate* and the sign before *e mise*. read: open. checked: image, decode, transcription
- P1L41: the third sign of *solo* is damaged. read: open. checked: image, decode, transcription
- P1L43: a patch of paper hides about five signs at the line start and half of the next. read: open. checked: image, decode, transcription
- P2L26: two signs after *passato*, by the key z and a null, perhaps a flourish. read: open. checked: image, decode, transcription
- P2L23: a single dot. read: not a sign. checked: image, decode, transcription
- R3767 L8: a blot inside *mancando*. read: open. checked: image, decode, transcription
- R3767: the vertical dots (six places) and the sign like the key's *tra* (four). read: open; a and m are proposals. checked: image, decode, transcription
- R3768 L2: the sign after *a d* looks like the key's *come*, which gives no sense. read: open. checked: image, decode, transcription
- Single differences between B and C not settled by the crops (`verification/test/settle/SETTLEMENT.txt`, `verification/fieschi/settle/SETTLEMENT.txt`). read: as reader C. checked: image, decode, transcription
- R3768 clear words: the settled copy has "volle ritornare". read: "vtile ritenire", seen on the image by the cold check. checked: image, decode (clear text, no cipher), transcription

## Remaining gaps
- R3764, eight words, and R3768, two, on λ or the per sign: either the sign looks like the key's l where *per* is wanted, or both give sense - blocker: no-key-material; another letter in this table or the office's own key would settle how the writer used the two forms, and none is known
- R3764, five words on damage: *mandate* and the next word on a fold (P1L40), *solo* (P1L41), a word under a patch and *venivano* beside it (P1L43) - blocker: needs-physical-access; only the leaf in Florence, seen from the back or in raking light, could give more
- R3764, three words the cipher writes short (*madato*, *firino*, *anthnio*) - blocker: no-key-material; the letter is not in the cipher, so they stay holes
- R3764, P1L20 *fuissi* and the two signs closing P2L26 - blocker: no-key-material; as for λ
- R3767, nine words on the vertical dots (a?) and the sign like the key's *tra* (m?) - blocker: no-key-material; a second letter by this clerk would settle them, and none is known
- R3767, four words the cipher writes short or wrongly (*aqula*, *subitamete*, *bisgna*, *metiaie*) - blocker: no-key-material; they stay holes
- R3767, *mancando* under a blot - blocker: needs-physical-access; the leaf itself
- R3768, the sign after *a d* - blocker: no-key-material; the key's value gives no sense
- R3767 and R3768: the writer is not named and the year 1431 is inferred from the filza order - blocker: needs-physical-access; the rest of filza 8 in Florence is not photographed in DECODE
- Messer Antonio, Giovanni Bertone and Lupo of Villafranca not identified - blocker: needs-physical-access; the Dieci's own registers in Florence are the place to look

## Escalation
- [x] siblings: the DECODE records of the Dieci di Balìa series R3753-R3789 were searched on 18 Dec 2026; of filza 8 only nos. 82, 111 and 127-131 are photographed, and no other letter is in this table
- [x] clear-pages: page 1's clear lines read (one blind reading), the clear words of R3768 too; none is a decipherment
- [x] known-keys: keys 5, 6 and 7 are one table and fit; Gabbrielli's keys 2-4 and 8-12 are other tables
- [x] print: Meister 1902 prints only a few of Gabbrielli's keys; Guasti, *Commissioni di Rinaldo degli Albizzi*, vol. 3, 1426-1433 (Internet Archive bub_gb_ZsSBc8CtYB8C), machine-read text searched on 2 Jan 2027 for Pontremoli, Bindaccio, Fibindacci, Ricasoli, Fosdinovo, Pallavicino and Villafranca: no text of these letters found (the scan is poorly read, so a miss is possible); web searches found none
- [x] key-rebuild: no value had to be added: the open S and the flat A are in the key; the two signs of R3767 used outside it stay proposals
- [x] retry: every hole looked at again on the image on 1-2 Jan 2027, with two blind shape readers and a second check

## Sources and credits
- Images: DECODE (de-crypt.org) records 3764, 3767, 3768 (letters) and 5691, 5692, 5693 (keys); Archivio di Stato di Firenze. Key transcription contributed with DECODE's permission (Beáta Megyesi, 10 Dec 2026); images not included.
- Key: P. D. Gabbrielli (1863-64), ASF; Ilardi microfilm, Yale University Library reel 58 (doi:10.60600/YU/XKVOWE, CC0).
- Heading list of Gabbrielli's vol. 1: Brice Dudout, issue #610.
- Readers: three Claude Opus 5.5 agents (A built the folder and read the key; B read the key and the letter blind; C read the letter blind), 11 Dec 2026. Cold check, 11 Dec 2026: a fourth Claude Opus 5.5 agent, which did not build the package, read the key and ten cipher lines of page 1 blind before opening these files, and a blind helper of it read page 2 lines 5-8. No person has checked the transcriptions or the reading.
- R3767-R3768 (12 Dec 2026): Claude Opus 5.5 agents again (A built the addition and read keys 6-7; B read the keys and both letters blind; C read both letters blind). Cold check of the addition, 12 Dec 2026: a further Claude Opus 5.5 agent that did not build it read keys 5-7, nine lines of R3767, its verso and all of R3768 on the images before opening the addition's files; a blind helper of it read R3767 lines 1-4 and decided, from the words, that the "otail" sign is a (15 of 15 places). It reran the frozen test, the held-out test and the count, corrected the R3768 reading (lambda as {+per} in two places, *conducere*, the clear words *vtile ritenire*) and the date wording, and added the post-run diagnostic. No person has checked these transcriptions or readings.
- Correction of 2 Jan 2027: an AI agent that did not build the first version looked at Gabbrielli's key page and the letters again, two AI readers named the shapes blind, and a third read the clear text of page 1. A further AI agent that built none of it checked the signs with its own blind helper and recounted every word; its corrections are in. No person has compared the readings with the scans.
