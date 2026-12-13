# briggs1905 — cipher postcard to Samuel J. Briggs, Great Barrington to Canaan, 12 August 1905 (catalogue 5317, HCPortal 1092)

Status: read, 34 of 34 cipher words; written up 11 Dec 2026 (`docs/briggs1905.html`). The key and the reading are Youngwoo Yoon's (GitHub
yyw0220-rgb, with OpenAI ChatGPT (GPT-6)), issue #1737. The key replays exactly on the contributor's transcription and
the text reads as English throughout. Compared with the scan (HCPortal media 3336, picture and message side, 3468 x 2298) on 11 Dec 2026, issue #1878 (Craig Vander Galien) and the review round of that day: all ten lines agree with the transcription, and the 6 of `6h292` on line 8 is visible, so "there" is sure.

Postcard in the Tobias Schrödel collection, published on HCPortal as cryptogram 1092
(`cpc_1905-08-12_USA_Great-Barrington_USA_Canaan,-Conneticut_`): picture side with the Gardner House, South Egremont,
Massachusetts, and the message written round the photograph; address side to Samuel J. Briggs, Canaan, Connecticut,
postmarked Great Barrington, 12 August 1905. Lead: catalogue 5317 (vetted 8 Dec 2026, verdict open; HCPortal marks it
"Not solved").

## The cipher

The five vowels and four common consonants (t, n, s, r) are replaced by digits; every other letter is written in clear (a partial
monoalphabetic substitution, a common postcard device of the period). Key (`key.json`):

| digit | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|
| letter | a | e | i | o | u | t | n | s | r |

No nulls, no code groups. Word division and punctuation kept.

## Files

- `transcription.txt` — the contributor's transcription, ten lines (eight right of the photograph, two below), as
  posted in issue #1737. Spacing, capitals and punctuation normalised by the contributor.
- `key.json` — the key.
- `replay.py` — applies the key to the transcription and writes `decryption.txt`; prints 34 words, 83 digits, 48
  clear letters (the contributor's figures).
- `reading.md` — reading, translation (the text is English) and the count.

## How the key was found (contributor's account, issue #1737)

From the ciphertext alone: the repeated `1ll` and `1ll w2ll` suggested "all", "all well"; `1f6297447` = "afternoon"
fixed six values; then `8h4w298` "showers" (8 = s), `93gh6` "right" (3 = i), `F457d` "found" (5 = u). His Python
check (in the issue) holds the clear letters fixed and asks for one joint key from the four patterns over four sizes
of Peter Norvig's `count_1w.txt` list (10,000 to 333,333 words): one key each time, and the other 30 tokens are all in
the first 10,000 words. He states that the patterns were chosen after reading the card, so this is a consistency
check, not a blind test.

## Checks here (round-34 review, 10 Dec 2026)

- `replay.py`: the key gives the contributor's direct output line for line; 34 words, all with at least one digit;
  83 digits and 48 clear letters, as he states.
- `python docs/_check_profile.py --measure transcription.txt`: 34 tokens, 30 distinct.
- Contamination: the HCPortal record says "Not solved"; the catalogue vetting (8 Dec 2026) found no reading in DECODE,
  Cryptiana, Lasry or the HCPortal decipherment register; the contributor checked 2,055 entries of the HCPortal AI
  register and found none. He says the reading was shared privately with the project before the issue; no earlier
  copy is in this repository.
- Key fitted to the text it reads: yes (one card, no sibling). With nine digit values and 34 words of English that
  all come out as dictionary words, the key is far past the unicity distance; the question is the transcription, not
  the key.
- The transcription against the scan (11 Dec 2026, issue #1878, Craig Vander Galien, and the review round): all
  ten lines of HCPortal media 3336 agree with `transcription.txt`. Line 8 `6h292`: at 1:1 there is a closed bowl
  with a stroke rising right before the h, partly under the grey HCPortal stamp, the same form as the 6 of `6h2` on
  line 5. Line 3 `F457d`: the first sign has a clear crossbar, unlike the 7 of `746` on line 7. The flourish after
  "With love" (line 10, lower right) is a looped stroke running into the stamp, not readable as cipher. The record
  was found through the HCPortal API in Chrome; the image itself downloads by curl from api.hcportal.eu (the refusal
  of 10 Dec was that session's proxy only).

## Count

34 cipher words, 34 read, 0 holes: 34 of 34 = 1.000, measured. "there" on line 8 was counted as a hole until the
scan comparison of 11 Dec 2026 (issue #1878) showed the 6. The flourish after "With love" is not counted (not
readable as cipher).

## Transcription doubts

- F of `F457d` (line 3) - read: F ("Found"); checked: image (contributor, enlarged: the extra crossbar distinguishes it from the 7 of `746`), decode (7457d gives no word); checked: image here (11 Dec 2026, issue #1878)
- 6 of `6h292` (line 8) - read: 6, "there"; checked: image (contributor: a faint stroke under the watermark, compare `6h2` on line 5), image here (11 Dec 2026, issue #1878: a closed bowl and a rising stroke under the stamp, as `6h2` on line 5), decode ("down there" and "down here" both read); settled
- the flourish after "With love" (line 10) - read: not read; checked: image (contributor), decode (n/a); perhaps a signature, extent unknown, not counted

## Remaining gaps

- The flourish after "With love" - blocker: illegible; perhaps a signature; not counted

## Escalation

- [n/a] siblings: one card; no other card to or from Briggs is on HCPortal as far as the record shows (not searched further)
- [n/a] clear-pages: the message is the cipher; the address side is in clear and names the recipient and towns
- [n/a] known-keys: a digit-for-letter key of nine values, recovered from the card itself
- [x] print: catalogue 5317 vetting (DECODE, Cryptiana, Lasry, HCPortal register) and the contributor's check of the HCPortal AI register: no reading
- [x] key-rebuild: key replayed here on the transcription (replay.py), exact
- [x] retry: the transcription compared with the scan, 11 Dec 2026 (issue #1878): all ten lines agree, the 6 of `6h292` visible
