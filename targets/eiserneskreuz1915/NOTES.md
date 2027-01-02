# German wireless traffic intercepted at Belfort, 5–12 March 1915

**Status: no write-up** (maintainer decision, 17 December 2026). Readings of all three messages are published on ww1ciphers.com: 3131 by Vincent Johansson, 3133 and 3134 by Mark Allan (December 2026), with the same key and the same raw output as ours. Under the project's rule a reading already published elsewhere is classed **read from existing decipherment** and gets no page of its own (the Perwich precedent). Our free key search of 15 December 2026 was independent and stays recorded below and in the profile; publication by others came first or alongside (the pages give a month, not a day), so no priority is claimed. Mark Allan and Vincent Johansson are credited as prior solutions.

Extent, unchanged: read in part. 3133 opens with a remark about the weather. 3131 appears to report aircraft and submarines. 3131, the one counted reading, gives **7 of 12** estimated words or groups exactly (58.3%, 5 holes); **3133** (4 of 11) and **3134** (3 of 14) are **decoded, not read** and left out of the headline figure (3133 and 3131 together gave 11 of 23 exact and 20 of 23 with nine marked repairs).

On 16 December 2026 Daniel Bourdeau pointed out [Vincent Johansson’s modern decryption of 3131](PRIOR_ART.md), dated December 2026. We had already recovered the single-pass order with the two R ranks exchanged. We list 3131 as **read from existing decipherment**. The date on the page does not settle priority.

**17 December 2026:** the ww1ciphers.com pages for 3133 and 3134 now show a modern decryption by Mark Allan, December 2026, with the same key (EISERNES KREUZ, nulls BO and KA) and the same raw output ([PRIOR_ART.md](PRIOR_ART.md)). They showed none on 16 December. Decided on 17 December 2026: 3133 and 3134 are classed read from existing decipherment, with Mark Allan credited as prior solution (status line above).

French operators intercepted these German Army messages on the Western Front. George Lasry collected and transcribed them for the [X Western Front series](https://www.ww1ciphers.com/messages/double-transposition/x-western-front-1914-1915) of his [WWI Cipher Repository](https://www.ww1ciphers.com/). His transcriptions and the existing Cyphersolver cases agree on all 231 body letters. Each message has one witness. No image of the [SHD originals, Vincennes, GR 1 K 686](https://www.servicehistorique.sga.defense.gouv.fr/ark/1482950) was available.

| Catalogue and existing case | Lasry record and send time | Link and heading | Exact / total (including repairs) | Texts |
|---|---|---|---:|---|
| [3133](../../research/ww1ciphers_full_cases/cases.jsonl#L19) | [11 March, 14:17](https://www.ww1ciphers.com/message/shd-1k686-134-19150311-sa-v-na-1417-double-transposition) | NA to SA, CHI | 4/11 (8/11) | [Literal](texts/3133_decryption.txt) · [German](texts/3133_reading.md) · [English](texts/3133_translation.md) |
| [3134](../../research/ww1ciphers_full_cases/cases.jsonl#L20) | [12 March, 04:10](https://www.ww1ciphers.com/message/shd-1k686-134-19150312-sa-v-na-0410-double-transposition) | NA to SA, ZIF | 3/14, decoded only | [Literal](texts/3134_decryption.txt) · [German](texts/3134_reading.md) · [English](texts/3134_translation.md) |
| [3131](../../research/ww1ciphers_full_cases/cases.jsonl#L29) | [5 March, 15:00](https://www.ww1ciphers.com/message/shd-1k686-134-19150305-ma-v-pa-1500-double-transposition) | PA to MA, CHI | 7/12 (12/12) | [Literal](texts/3131_decryption.txt) · [German](texts/3131_reading.md) · [English](texts/3131_translation.md) |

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

The [alignment](alignment.tsv) maps each word to one-based positions in the received body. The [literal outputs](texts/) are unchanged. Square brackets identify letters restored in place. For two separate changes the brackets cover the whole word. Each repair costs one word in the strict count. Replay compares the marked repairs with the key and masks only unresolved slots. It includes 3134 for comparison, giving 14 exact, nine marked and 14 unread across all three messages. Separators, clear headings and nulls are excluded.

- **3133** has four intact words. Two instances of G where C makes sense support the same repair in *Schade* and *ich*. Compare the same substitution in 3135 and 3136. *Keinen* requires two changes and *Ansonsten* one. The key gives BRUDER at the end of a longer group. The X separators enclose the whole compound, so its visible ending earns no separate word. The last 15 letters are divided into two slots tentatively, extent unknown.
- **3131** has five proposed repairs. HADORL, LT and Q are literal, bounded by X or the end of the message. They count as transmitted groups only. The spelling, identity of a place and expansion of the sign-off remain open. The odd reference to the air stays in its original position.
- **3134** gives a possible time if O separates SIEBEN from UHR. The lexicon test below does not corroborate the transfer. We retain the fragment for checking.

## Transcription doubts

The numbers below refer to one-based positions in the received body. The case and Lasry’s page transmit the same edition. Without a sheet or second reception, the cause of any apparent slip is unknown. The readings leave every proposed repair marked.

- 3133 (3 and 58) - read: G in both places. Checked: decode and same-edition transcription, image unavailable. C would give *Schade* and *ich*.
- 3133 (52 and 36) - read: X and D. Checked: decode and same-edition transcription, image unavailable. K and N would give *keinen*.
- 3133 (47) - read: U. Checked: decode and same-edition transcription, image unavailable. O would give *Ansonsten*.
- 3134 (65) - read: O. Checked: decode and same-edition transcription, image unavailable. The usual separator here would be X.
- 3131 (31 and 67) - read: O and N. Checked: decode and same-edition transcription, image unavailable. The proposed adjective needs C and the next noun begins with W in the reading.
- 3131 (51 and 39) - read: E and L. Checked: decode and same-edition transcription, image unavailable. The second noun requires N and T.
- 3131 (6 and 18) - read: S and I. Checked: decode and same-edition transcription, image unavailable. The proposed reporting verb requires G and E.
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

- 3133 unresolved first element before BRUDER and final two slots - blocker: too-short. Neither has a repeat or parallel that fixes the sense or the division.
- 3131 identification of HADORL, LT and Q and scope of the phrase about the air - blocker: too-short. The groups are legible in the output. The message alone does not identify them or explain the odd wording.
- 3134 before and after the possible time - blocker: no-key-material. Neither a key sheet nor a parallel confirms the transfer, and the lexicon test gives no support.

## Escalation

- [x] siblings: compared the March traffic on both links and the other Western Front cases. No second reception found for these three.
- [x] clear-pages: checked the headings and published notes for a contemporary reading. The physical log and adjoining sheets were unavailable.
- [x] known-keys: the March BF/ZB key, the transposition component of DO/BF and the 15-column route did not resolve these messages together.
- [x] print: searched [indexes and editions](PRIOR_ART.md) for the archive reference, key and distinctive phrases. The 15 December search found no match. The 16 December check located Johansson’s decryption of 3131.
- [x] key-rebuild: tried free orders, phrases, alternative tie orders, passes, offsets, gaps and irregular last rows. Extra flexibility gave no reliable extension.
- [x] retry: checked each complete output and its inverse against the existing cases. Compared the bracketed repairs against the literal output. They remain outside the strict count.

## Reproduction and credit

Run from the repository root with Python 3 and NumPy. The first two commands print the alignment and the separate lexicon check. The original likelihood searches are summarized above. The strict totals use `v10_relabel.measure_text` on each German reading. The file selector in `measure_detail` skips texts with fewer than five intact words. The substitution validator cannot test a permutation of positions.

```sh
python3 targets/eiserneskreuz1915/replay.py
python3 targets/eiserneskreuz1915/controls.py
python3 docs/_replay.py eiserneskreuz1915 --check
(cd targets/eiserneskreuz1915 && shasum -a 256 -c SHA256SUMS.txt)
```

Craig Vander Galien’s review is pending. OpenAI Codex assisted with the searches, readings, translations, controls and packaging. Claude Opus 5.5 performed an internal review. The maintainer grades remain open.
