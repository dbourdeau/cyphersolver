# SWET radiogram no. 222, Kopp (Berlin) to Chicherin (Moscow), 12 April 1921

Status: decoded, not read. No write-up.

NARA RG 59, CDF 861.00, M316 roll 41, frame 0887, second message: an American typed copy of the intercept, 79 groups. It is one message of the file catalogued as no. 669. The body is addressed to Lenin through Chicherin and signed Klasson.

First read by Daniel Bourdeau, 22 December 2026 (`research/hunt_2026-12-22/nara_other/held.json`). This folder adds a transcription, a decode that can be replayed, and a word-by-word comparison of two readers.

Transcription, decode and reading were made by AI agents (Claude). **No person has checked them.** The state "decoded, not read" is our proposal.

## Why "decoded, not read"

The message failed the criterion set before the decode, and only 33 of 46 words (71.7%) are sure for both readers, under the 80% we ask.

The criterion was written and hashed before the decode and measured once. No. 222 **failed** it on both counts.

| | Required | No. 222 |
|---|---:|---:|
| Q (known four-letter runs, last 60% of the pairs) | at least 0.85 | **0.820** |
| Lead over the best of 200 random orders (best 0.660, mean 0.497) | at least 0.30 | **0.160** |

`measure.py` repeats the measurement. The threshold inside Q (a run counts when the model has it 8 times or more) was set on 124 published SWET texts before the hash. The required lead asked for a Q above the median of those texts (0.880). That is a defect of our criterion, not an excuse: the criterion was not changed, and the failure stands. The hash (SHA-256 `997e80f9bef0df189b468861606a3bdffe00de4e5d5163ead793b7aa4ecca4a0`) covers four messages (nos. 174, 182, 222 and 256) and was not published before the measurement, so the order "hashed, then measured" rests on our own record. Of the four, only no. 182 passed.

## The draft of 22 December 2026 and this folder

| Part of the text | Draft of 22 December 2026 | This folder |
|---|---|---|
| Extent | "apart from a few damaged words", with gaps; no transcription | the groups, the decode, and a class for each of the 46 words |
| To whom | летену | ленину (sure for both readers) |
| Report | оттат [отчет] | отчет, letter for letter |
| Via Riga | ключ | копю, a hole; both readers take it as "copy", not "key" |
| After "через ригу" | a gap before началась | [заказы] все даны {марте} [отправка] началась |
| Factory | заказа завода | {заказа} заводу: the order to the factory |
| Before Moscow | в москву | москву; в is not in the decode |
| "I leave" | выезд … через … десять | [выеду] днеи через десять |

We agree with the draft on the order (086), the length (356), the fill (4), and on leaving out body group 25 of the typed copy. We take that group as the counter 00025 mistyped.

The draft was not opened before the measurement. The list `messages.json` of the same hunt was, and it names the order.

## Key

- Table: Craig Vander Galien, `targets/swet1921/key.tsv`, unchanged.
- Order 086, width 19: Craig Vander Galien, `targets/swet1921/pool.tsv` (order bank, from no. 307), unchanged.
- Framing: opener dropped; third digit of the opening ten body groups and the two groups before the last are indicators; terminal fill of 4 digits dropped.
- Two service counters are taken out: 06025 and 00050. They are not text. 06025 (body group 25) is the counter 00025 mistyped: it stands in the exact place, and the length 356 is met only without it.
- Indicators: 086 and 356, twice each.

`python targets/kopp1921no222/replay.py` gives decryption.txt. The key replay against reading.md is in replay.tsv.

## Two readers

| Words | Sure for both | Probable | Restored | Holes |
|---:|---:|---:|---:|---:|
| 46 | 33 (71.7%) | 4 | 8 | 1 |

- Reader 1 alone: 34 sure, 4 probable, 8 restored. Reader 2 alone: 37 sure, 8 restored (45 words: it joins words 8 and 9). For each word the more cautious class is kept.
- A disagreement is a hole. The sense was not used to choose.
- Reader 2 had the digits, the table and the orders, not reader 1's decode or reading. The two decodes agree on all 178 pairs. Reader 2 **did not see the image** and worked from reader 1's transcription, so the comparison tests the decode and the word reading, not the digits.
- Both readers are the same model family: a shared error is possible.

## Transcription doubts

Two agents copied the image separately; 78 of 79 fields agree (counters included). The typewriter's 3 and 5 are hard to tell apart; common doubts were classed by the shape of the ink. Then 48 digits of this message were read again blind by two other agents: 7 open digits were filled.

- `?6420` (group 1) - read: open; the list of 22 December 2026 has 86420; checked: image; the opener is not enciphered text.
- `755?1` (group 14) - read 75551; `39?92` (group 29) - read 39892; `9375?` (group 32) - read 93755; `42?35` (group 39) - read 42535; `246?2` (group 44) - read 24622; `9096?` (group 47) - read 90960; `609?1` (group 73) - read 60931: open at the measurement, filled after it; checked: image, by two blind readers.
- `95?61`, `00?95` (groups 16, 31) - read: open; checked: image; the blind readers did not settle them.
- `06025` (group 26) - read: 06025, the counter 00025 mistyped; checked: image, and the length 356.

## Prior work (checked 30 December 2026)

- `held.json` (Daniel Bourdeau, 22 December 2026): the draft compared above.
- No folder or open pull request for no. 222 was found.
- The WWI Cipher Repository has a page for the message (nara-rg59-m316-r41-0887-2-unidentified); the repository's list of 24 December 2026 gives it as not deciphered there. We did not open it. A page by Oranchak of 21 December 2026 also exists; we did not open it.
- Printed editions (Документы внешней политики СССР, vols. III and IV, and others): **not verified**. We make no claim about them.

## Analysis, not reading

- Klasson, who signs in the text, is probably the engineer R. E. Klasson of the hydropeat works. This is our identification from the name and the subject. We did not check it in a source.

## Remaining gaps

- word 18 (копю) - blocker: workable; a second reception or a person's check of the image could settle it
- 8 restored and 4 probable words - blocker: workable; the same check

## Escalation

- [x] siblings: SWET table and order 086 taken from published targets
- [ ] clear-pages: no clear copy was looked for
- [x] known-keys: the printed indicators give order 086
- [ ] print: not verified
- [x] key-rebuild: not needed
- [ ] retry: after a check of the image by a person
