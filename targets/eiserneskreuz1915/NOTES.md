# German wireless traffic intercepted at Belfort, 5–12 March 1915

**Status: read in part.** A 13-column order recovers *Wetter famos* in one NA to SA message and *um sieben Uhr* in another. A message from PA to MA six days earlier gives a fragment under a closely related order. The proposed readings account for **11 of 37** estimated cipher words. The time in 3134 is the weakest passage.

French operators intercepted these German Army messages on the Western Front. George Lasry collected and transcribed them for the [X Western Front series](https://www.ww1ciphers.com/messages/double-transposition/x-western-front-1914-1915) of his [WWI Cipher Repository](https://www.ww1ciphers.com/). His transcriptions and the existing Cyphersolver cases agree on all 231 body letters. Each message has one witness. No image of the [SHD originals, Vincennes, GR 1 K 686](https://www.servicehistorique.sga.defense.gouv.fr/ark/1482950) was available.

| Catalogue and existing case | Lasry record and send time | Link and heading | Strict words | Texts |
|---|---|---|---:|---|
| [3133](../../research/ww1ciphers_full_cases/cases.jsonl#L19) | [11 March, 14:17](https://www.ww1ciphers.com/message/shd-1k686-134-19150311-sa-v-na-1417-double-transposition) | NA to SA, CHI | 4/11 | [Literal](texts/3133_decryption.txt) · [German](texts/3133_reading.md) · [English](texts/3133_translation.md) |
| [3134](../../research/ww1ciphers_full_cases/cases.jsonl#L20) | [12 March, 04:10](https://www.ww1ciphers.com/message/shd-1k686-134-19150312-sa-v-na-0410-double-transposition) | NA to SA, ZIF | 3/14 | [Literal](texts/3134_decryption.txt) · [German](texts/3134_reading.md) · [English](texts/3134_translation.md) |
| [3131](../../research/ww1ciphers_full_cases/cases.jsonl#L29) | [5 March, 15:00](https://www.ww1ciphers.com/message/shd-1k686-134-19150305-ma-v-pa-1500-double-transposition) | PA to MA, CHI | 4/12 | [Literal](texts/3131_decryption.txt) · [German](texts/3131_reading.md) · [English](texts/3131_translation.md) |

## Recovery of the order

Simulated annealing on the two full NA to SA messages searched column orders freely. The best of 77 double-transposition settings scored +14.49 nats for the pair at width 13 with two nulls. Higher scores for wide single passes initially obscured it. A later list of phrases included **EISERNES KREUZ**. Ranking its letters alphabetically, taking ties from left to right, gives exactly the earlier order. The record does not show whether those ranks suggested the phrase. No period sheet establishes the original wording.

A later search masked received positions 33–45 of 3133 and 29–39 of 3134. Both blocks had already entered the free search. Neither reserve was blind to key selection. The two nulls chosen by the search agree with the [Übchi rule](https://www.ww1ciphers.com/code/double-transposition) of one per word in the key.

A single pass on 3131 improved when the two R ranks were exchanged. A separate search on that message alone, with the width and pass count fixed, recovered exactly this variant. It started from 3,000 random orders, moving a column or swapping two ranks at each step. No phrase or starting order was supplied. This cross-check comes from a different station pair. The reason for a single pass is unknown.

## How to decipher

The [key file](key.json) gives ranks in the original column order. In each pass the sender writes rows from left to right, leaving the last row short, then reads down the columns in increasing rank. To invert a pass, divide the length by 13. Give every column the quotient in letters and the leftmost columns one extra letter each until the remainder is used up. Fill down in rank order and read across.

- **3133 and 3134** use `1 5 10 2 8 7 3 11 6 9 4 12 13` twice. After undoing the outer pass, set aside the last two letters (BO and KA respectively). Undo the inner pass on 80 and 69 letters.
- **3131** uses `1 5 10 2 9 7 3 11 6 8 4 12 13` once on 78 letters, with no nulls. The R columns are 5 and 10.

The messages headed *Uebchi* in [PR #2473](https://github.com/dbourdeau/cyphersolver/pull/2473) follow a keyless 15-column route. Testing both rank orders, one pass or two with zero to six nulls, gave no convincing reading of those three messages.

## Reading decisions

The [alignment](alignment.tsv) lists the one-based positions in the plaintext and in the received body after the heading. Each `[…]` or `[?word]` costs one estimated word. Separators, intermediate nulls and clear headings are excluded. All 26 doubtful words are masked before replay, including conjectures and words with uncertain boundaries. The spelling checks used [davidak](https://github.com/davidak/wortliste) and [enz](https://github.com/enz/german-wordlist).

- **3133** gives WETTER, FAMOS, DASS and HABE. *Schade*, *ich*, *keinen* and *Ansonsten* require changes. BRUDER lacks a secure left boundary. The final division into two words is tentative.
- **3134** gives UM, SIEBEN and UHR. O interrupts the expression between SIEBEN and UHR. It is treated as a doubtful separator and remains in the literal output. A later UM lacks a secure boundary. The opening, action and remainder are unread.
- **3131** gives UND, IN, LUEFTEN and BEI. The reading prints UE as ü. DIN would need a change to give *den*. FLUGZEUGE and SEEBOOTE are parts of damaged compounds and receive no separate credit. The fragment does not identify an event or place.

## Transcription doubts

The numbers below refer to one-based positions in the received body. The case and Lasry’s page transmit the same edition. Without a sheet or second reception, the cause of any apparent slip is unknown. The readings leave every proposed repair marked.

- 3133 (3 and 58) - read: G in both places. Checked: decode and same-edition transcription, image unavailable. C would give *Schade* and *ich*.
- 3133 (52 and 36) - read: X and D. Checked: decode and same-edition transcription, image unavailable. K and N would give *keinen*.
- 3133 (47) - read: U. Checked: decode and same-edition transcription, image unavailable. O would give *Ansonsten*.
- 3134 (65) - read: O. Checked: decode and same-edition transcription, image unavailable. The usual separator here would be X.
- 3131 (group four, 16–20) - read: the inserted group in the position given by Lasry. Checked: decode and same-edition transcription, image unavailable. Position 16 gives the I of DIN. E would give *den*.

## Tests on the full bodies

The original score was a German log likelihood relative to independent letters, using up to three preceding letters and a model of [Project Gutenberg](https://www.gutenberg.org/) prose. The internal review drew 100,000 random permutations at each width from 6 to 25 per message. Each order was tried once as a single pass and five times as a double pass with 0–4 nulls. These are **12 million correlated key trials per message**. None reached the chosen score on either 3133 (+18.93, random maximum −0.19) or 3131 (+22.33, maximum +3.87). These comparisons do not repeat the optimization. The free climb on 3131 reached +22.33, against maxima of +6.63, +7.45 and +3.63 on three shuffled copies. The same climber missed the double key on 3133.

The score on 3134 was −4.44. With that order fixed, 6 of 100,000 shuffles reached it in the internal review. Taking the best of four choices on each shuffle gave 11 of 100,000. The choices were either rank order and either one pass or two with two nulls. This conditions on the selected family. It leaves out the earlier paired search and the search across the series.

**Separate reproducible check.** [controls.py](controls.py) uses the [repository’s German lexicon](../../lang/lexicons/de.json.gz) and the four-letter scoring method from PR #2473. It adds the rounded values of 100 × log(1 + frequency) for overlapping four-letter sequences in the literal output. Frequencies count occurrences within lexicon words, weighted by word frequency. On each of 100,000 whole-body shuffles per case it tests the same four choices. The [table](controls.tsv) reports the number meeting or beating the selected score.

| Case | Fixed rule | Best of four |
|---|---:|---:|
| 3133 | 3 | 16 |
| 3134 | 19,684 | 54,013 |
| 3131 | 0 | 0 |

This score supports the order on 3133 and 3131. It does **not** corroborate 3134. Another rule even scores higher on the real 3134 under this measure. The limited time reading rests on the same-link procedure and the literal run with one doubtful separator. None of the tests verifies a repair.

## Remaining gaps

- 3133 damaged clause and ending, 3134 opening and remainder, 3131 compounds and article - blocker: needs-physical-access. Checking the apparent slips requires the SHD sheets or an independent reception.
- 3131 possible place, initials and ending, 3134 short groups and word boundaries - blocker: too-short. No identifying repetition or parallel supplies the missing context.

## Escalation

- [x] siblings: compared the March traffic on both links and the other Western Front cases. No second reception found for these three.
- [x] clear-pages: checked the headings and published notes for a contemporary reading. The physical log and adjoining sheets were unavailable.
- [x] known-keys: the March BF/ZB key, the transposition component of DO/BF and the 15-column route did not resolve these messages together.
- [x] print: searched [indexes and editions](PRIOR_ART.md) for the archive reference, key and distinctive phrases. No matching text found.
- [x] key-rebuild: tried free orders, phrases, alternative tie orders, passes, offsets, gaps and irregular last rows. Extra flexibility gave no reliable extension.
- [x] retry: checked each complete output and its inverse against the existing cases. Kept doubtful words out of the strict reading.

## Reproduction and credit

Run from the repository root with Python 3 and NumPy. The first two commands print the alignment and the separate lexicon check. The original likelihood searches are summarized above. The strict totals use `v10_relabel.measure_text` on each German reading. The file selector in `measure_detail` skips texts with fewer than five intact words. The substitution validator cannot test a permutation of positions.

```sh
python3 targets/eiserneskreuz1915/replay.py
python3 targets/eiserneskreuz1915/controls.py
python3 docs/_replay.py eiserneskreuz1915 --check
(cd targets/eiserneskreuz1915 && shasum -a 256 -c SHA256SUMS.txt)
```

Craig Vander Galien reviewed the reading. OpenAI Codex assisted with the searches, readings, translations, controls and packaging. Claude Opus 5.5 performed an internal review. The maintainer grades remain open.
