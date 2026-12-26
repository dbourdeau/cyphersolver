# Sega 1590: Filippo Sega, Bishop of Piacenza, Paris, 26 November 1590 and 16 January 1591 (AAV Francia 32, ff. 17r-v and 71r-v)

Status: read in part (the closing clause of the first letter has no established sense; 25 Dec 2026, cipher words, sure words only: 26 Nov 1590 81 of 84, 96.4%; 16 Jan 1591 50 of 52, 96.2%; together 131 of 136, 96.3%; see "Review sheet 229", also for what speaks against it). Was read in part (18 Nov 2026, recounted over cipher words, sure words only: 26 Nov 1590 79 of 84, 94.0%; 16 Jan 1591 46 of 52, 88.5%). Was read (Brice Dudout, 29 Oct 2026; two letters, 134 of 136 enciphered words read in their sense: 26 Nov 1590, 82 of 84 (79 certain, 3 probable, 2 unresolved); 16 Jan 1591, 52 of 52 (46 certain, 6 probable); Daniel Bourdeau's 95% rule).

Contributed by Brice Dudout (Europe chiffrée), 29 Oct 2026. Not in the current catalogue (it was listed as no. 881, "Sega, Francia 32", an entry since withdrawn); submitted as a new cipher with solution.
Published write-up (local, to be pushed when the GitHub account is restored): https://bdudout.github.io/europe-chiffree/en/documents.html#sega-1590

## Document

Archivio Apostolico Vaticano, Segreteria di Stato, Francia 32, f. 17r-v: letter of Filippo Sega ("il Vescovo di Piacenza"), dated "Di Parigi li 26 di Novembre 1590",
to a cardinal ("Ill.mo et R.mo Mons. Padron mio Col.mo"; other letters of the series are addressed to Cardinal Enrico Caetani). Mostly in clear; one enciphered passage
of 14 lines on f. 17r and 1 line at the top of f. 17v. Images: DECODE R5612 (views 3-4), https://de-crypt.org/decrypt-web/RecordsView/5612 - not included (DECODE terms: research use only).

Second letter (added 29 Oct 2026): Francia 32, f. 71r-v, Sega to Cardinal Caetani ("Ill.mo Caetano"), "Di Parigi li xvi di Genn.o 1591": in clear with about twenty short enciphered groups set inside the sentences. Images: DECODE R5616 (views 3 and 7), https://de-crypt.org/decrypt-web/RecordsView/5616 - not included. A faint registration note at the head of f. 71r ("... Decifrata 17 ...") shows that a contemporary decipherment once existed; it is not among the DECODE images.

Not included here: a third letter of Sega, the duplicate ("Dupp.ta") of early January 1591 in Francia 32, ff. 49v-54v (DECODE R5615, https://de-crypt.org/decrypt-web/RecordsView/5615, images not included), was transcribed and decoded with the same key 65 over its whole enciphered text, but read only in part: 1,319 enciphered words, 1,094 read in their sense (82.9%: 886 certain, 205 probable, 3 restored, 225 unresolved), below Daniel Bourdeau's 95% threshold; the copy is also incomplete (f. 54v ends in the cipher, with no subscription). It is published on our site as a partial reading with the unresolved words shown in place (https://bdudout.github.io/europe-chiffree/en/documents.html#sega1591-dupl), and is not counted here as a reading: it is submitted separately, read in part, as targets/sega1591b (10 Nov 2026).

## System and key

Meister (1906), key no. 65, "cifra servita in legatione sub Sisto V" (pp. 435-436): letters as digit pairs, vowels as signs on the pair or on a single digit,
nulls 7 8 9 0, code letters and symbols for common words, three-digit nomenclator. George Lasry identified this key for Sega's letter of 9 January 1591 (BnF fr. 3613; see targets/sega1591).
Applied here unchanged (`key.tsv`).

## Validation (held out)

Protocol written and hashed before calculation. Sega's letter of 21 December 1590 (Francia 32, ff. 228v and 231) has a contemporary decipherment on f. 230
("decifrato 26 di Marzo 1591"; DECODE R5621, https://de-crypt.org/decrypt-web/RecordsView/5621). The decifrato was transcribed and frozen first; the cipher was then decoded with key 65 unchanged:
268/287 characters (0.934) and 56/65 words (0.862) agree, against at most 0.551 / 0.492 for 200 controls with permuted letter values (word codes unchanged).
Criterion 0.85 / 0.75 met. Caveat: the transcriptions were made with the key in mind.

## Reading

(Counts of 29 Oct 2026; the current ones are in "Review sheet 229".)

26 Nov 1590: 84 enciphered words (345 signs): 82 read in their sense (97.6%) under Daniel Bourdeau's 95% rule: 79 certain (94.0%), 3 probable (3.6%), 0 restored, 2 unresolved (2.4%): <canonizatorio> (digits certain, sense not established) and <c> (22 followed by a dotted 9, a null).

16 Jan 1591: 52 enciphered words, all read in their sense (100%): 46 certain (88.5%), 6 probable (11.5%), 0 restored, 0 unresolved. Clear text of the letter in quotation marks (abridged "...").

Files: `transcription.txt`, `decryption.txt`, `reading.md`, `translation.md`, `key.tsv`.

## Notes

- Context: Paris, end of November 1590, just after the siege was lifted by Farnese. The clear text before the cipher speaks of a bishop held prisoner, of the "sacrilege" that causes a great stir and of requests for his "rilassatione"; the cipher keeps Sega's judgement (the bishop leans to the "opposite party", Navarre's) and his plan to temporise. On f. 17v, in clear, he asks that the Pope unmask those who "seguitano il partito contrario".
- Contemporary decipherment of the letter of 9 January 1591 (your targets/sega1591): AAV Francia 32 keeps it next to the cipher (DECODE R5613, https://de-crypt.org/decrypt-web/RecordsView/5613, "Decifrato", beginning "Che Lignerac è stato inviato d'ordine di Umena in Poitù et Bretagna a sollecitare l'impresa di Tours"), which agrees with Lasry's reading. The sega1591 profile says "plaintext: none known" - this is a catalogue correction.
- Sega's letter of 2 July 1591 (DECODE R5618, https://de-crypt.org/decrypt-web/RecordsView/5618) uses another system (digits without signs, many 1s, 7s, 9s): by a criterion fixed before calculation, key 65 segments only 62.5% of its pairs (threshold 85%) and was rejected.
- Letter of 16 Jan 1591: Sega says Mayenne ("Umena", 128) wrote "non so che di bono per me a Roma", that he needs no stronger intercession with the Pope than that of the Duke of Bavaria, and that he has awaited "quel pomo" for many years (hypothesis: the red hat; Sega was made cardinal by Innocent IX in December 1591).
- Prior work: no edition of Sega's 1590-1591 dispatches found (the Acta Nuntiaturae Gallicae do not cover Sega; M. Penzi 2017 is a study).

## Read share over cipher words only, sure words only (18 Nov 2026)

Rule applied as written in PR #728 (owner's decision of 16 Nov 2026, README Conventions "The read share counts cipher words only"): the share is counted over the words written in cipher, sure words only; a word marked probable {x}, restored [x] or unresolved ‹x›, or carrying one such letter, is a hole; holes are counted by words.

From the counts already in these notes, over the enciphered words only: 26 Nov 1590 **79 of 84 certain (94.0%)**, the 3
probable and 2 unresolved words (<canonizatorio>, <c>) as holes; 16 Jan 1591 **46 of 52 (88.5%)**, the 6 probable words
as holes. Both letters and the target go **read -> read in part** (was 134 of 136, 98.5%). The key is Meister's
published key no. 65; the probable words are the reader's. No image re-read (counts of 18 Nov; since 25 Dec 131 of 136, see "Review sheet 229"). `research/reading_audit/v10_relabel.py` (PR #728 branch) does not reproduce this count: it does not treat {x} or ‹x› as holes, and this reading declares no cipher or clear markup.

## Review sheet 229 (25 Dec 2026)

**Result: 125 -> 131 of 136 cipher words (96.3%)**: 26 Nov 1590 79 -> 81 of 84 (96.4%), 16 Jan 1591 46 -> 50 of 52 (96.2%).
Key unchanged. The 95% bar applies to each letter (80 of 84 and 50 of 52 needed): the second one passes with no word to spare.

**Before it: a blind re-reading on 24 Dec that went the other way.** Two readers (A and B, one AI model, so not independent of each
other) copied the signs of ff. 17r, 71r and 71v from strips that were not enlarged, without key, reading or target signs. By the
rule of that re-reading the count was **122 of 136** (80 of 84 and 42 of 52): 4 words gained (vescovo, contrario, intercesione,
rapresentata), 7 lost (partito, letura, negoti, bono, apreso, maturare, propria). It was not submitted at the time. Sheet 229 was
made because of it, on the same signs, enlarged.

**The sheet.** One person of the project, one pass, 25 Dec 2026: 29 questions, 18 signs in 13 words and 11 controls not announced as
such. For each boxed sign the reader chose among image examples in the same hand (ten digits, or six small marks) or "none /
illegible". No value or word was shown, but the line around the sign was. "Had you seen the expected reading?": no.

- Controls: 7 of 7 digits (6 needed), 4 of 4 marks (4 needed).
- **18 of 18 signs have the value the word needs with key 65**, as listed in the rule before the answers. 15 are as the ledger had them;
  3 correct it: *provinciale* is `33 35 32 6s` (the ledger had `33 35 5 9 2?`), and *causa* has one `22` (the ledger had two).
- Decision fixed beforehand: a word is sure if all its signs have that value and a hole if not, also when it was sure before.
- Sign by sign, with the values of A and B and of the other transcription in `francia32/`: `verification/sheet229-cases.tsv`.

**Where the person disagrees with A and B.** Six signs, in four words. Both copies have 3 for the 2 of *letura* and for the 2 of
*maturare*, a 6 with a circumflex for the 0 with a cross of *apreso*, 8 for the first 3 of the second `33` of *propria* (the rule
writes "38 for 33"; the copies have 8 3), and no dots on its last 2. There the person agrees with the ledger, against two readers of
the same model. The 7 of *partito* and the 2 of *negoti* were illegible to both. The cross of *bono* was counted as not seen on 24
Dec, but both copies have it on the overlapping strip; they missed it only where the strip is cut at its edge. On the signs of
*vescovo*, *contrario*, *intercesione*, *rapresentata*, *provinciale* and *causa* A and B agree with the person.

**Limits**
- The author of the rule and of the sheet was not blind: an AI agent (Claude Opus 5.6) that knew the reading, the key, the signs and
  copies A and B, and wrote beforehand that it thought the image favoured the gain in nearly all cases. It chose the boxes and the
  examples, and adjusted the frames by eye before any answer.
- The reader belongs to the project and had answered three sheets on other signs of this reading (*della*, *natura*, *quello*) on 29 Oct.
- Isolated signs read by one person: not a second transcription, and **not a `reading_review`**, which stays with the reviewer.
- Prabal Gupta's rows (`francia32/`), made independently, have 7 for the 3 of *intercesione*, 9 for the 3 of *rapresentata* and
  for the first of the two digits of *provinciale*, and 6 or 8 for the 0 of *apreso*. They have one `22` in *causa*, as here.
- A and B both read `3:` (a), not `3^` (e), at the end of L01: *da le parti* for *de le parti*. Not on the sheet; the text is unchanged.
- The rule was hashed before the sheet was built. Hashes and local file times only, no external timestamp. The rule's "at worst
  117 of 136" is corrected to 118 in its addendum, written before the answers. One sheet only, by its rule.

Files: `verification/sheet229-*` (rule, addendum, note, key and answers, byte copies in French; SHA-256 list; table of the signs). In
the answers, a = two dots, b = circumflex, c = bar, d = cross, e = small 2, f = dot. The sheet holds DECODE images and is not published.

## Remaining gaps

- {qulche} (26 Nov 1590, L02) - blocker: illegible; the writer left out the a, the digits are certain
- <canonizatorio> (26 Nov 1590, L13-L14) - blocker: no-key-material; digits certain, sense not established, so the closing clause is only translated word for word
- <c> (26 Nov 1590, f. 17v) - blocker: illegible; 22, then a sign taken as a dotted 9 (null); f. 17v was not part of the re-reading of 24 Dec or of the sheet
- {questa} (16 Jan 1591, B4) - blocker: no-key-material; Meister prints the triangle as "questi", the text wants "questa"
- {così} (16 Jan 1591, B4) - blocker: illegible; one digit too many before the null 9, copied by both blind readers too

## Escalation

Written on 26 Dec 2026 from what is recorded in these notes.

- [x] siblings: Sega's other letters in Francia 32 with key 65 (21 December 1590, 9 January 1591 and the duplicate of early January 1591, `sega1591b`) were worked on; the letter of 2 July 1591 is in another system
- [x] clear-pages: the letter of 21 December 1590 has its contemporary decipherment, used for the test. A note on f. 71r shows that the letter of 16 January was deciphered too; that sheet is not among the DECODE images
- [x] known-keys: Meister's key no. 65, applied unchanged
- [x] print: no edition of Sega's despatches of 1590-1591 found
- [n/a] key-rebuild: the key is in print and fits
- [x] retry: blind copies on 24 December and review sheet 229 on 25 December 2026

## Transcription doubts

- `9?` (f. 17v, line P4) - read: 9 with a dot, a null; checked: image, decode; f. 17v was not part of the copies of 24 December or of sheet 229

## contributed Francia 32 transcriptions

[Prabal Gupta's Francia 32 files](francia32/README.md) ([PR #823](https://github.com/dbourdeau/cyphersolver/pull/823)) contain the sign rows, the literal output and the two checks against contemporary decipherments. R5612 and R5616 ff. 71r–71v supply alternate transcriptions of the two letters read here. R5614, R5616 ff. 61v–63v, R5617 and R5621 are supplementary mechanical decodes. They need readings in sentences and have no measured word share. R5618 and R5620 remain undecoded under key 65 and belong with catalogue 881. The percentage for this target covers its two original readings.

Catalogue 881: R5618 and R5620 use a different cipher; their partial ciphertext-only key recovery is recorded separately in [francia32july1591](../francia32july1591/NOTES.md).
