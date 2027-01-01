# briggs1905 — cipher postcard to Samuel J. Briggs, Great Barrington to Canaan, 12 August 1905 (catalogue 5317, HCPortal 1092)

Status: read in part across three postcards, 78 of 86 cipher words. The original 1905 card reads 34 of 34 cipher words and was written up 11 Dec 2026 (`docs/briggs1905.html`). The key and the reading are Youngwoo Yoon's (GitHub
yyw0220-rgb, with OpenAI ChatGPT (GPT-6)), issue #1737. The key replays exactly on the contributor's transcription and
the text reads as English throughout. Compared with the scan (HCPortal media 3336, picture and message side, 3468 x 2298) on 11 Dec 2026, issue #1878 (Craig Vander Galien) and the review round of that day: all ten lines agree with the transcription, and the 6 of `6h292` on line 8 is visible, so "there" is sure.

Postcard in the Tobias Schrödel collection, published on HCPortal as cryptogram 1092
(`cpc_1905-08-12_USA_Great-Barrington_USA_Canaan,-Conneticut_`): picture side with the Gardner House, South Egremont,
Massachusetts, and the message written round the photograph; address side to Samuel J. Briggs, Canaan, Connecticut,
postmarked Great Barrington, 12 August 1905. Lead: catalogue 5317 (vetted 8 Dec 2026, verdict open; HCPortal marks it
"Not solved").

## Two later postcards

Nicholas Gessler's Duke-hosted collection includes two later postcards to Mrs S. J. Briggs, Box 275, Canaan, Connecticut. Yoon's 1905 key gives connected English on the Ormond Beach card of 24 January 1907 and the Paso Robles card of 31 May 1908. Andrew Beling, with AI agents, applied the published key to these two cards. Each was transcribed twice from the images. [Site article](later_cards/WRITEUP.md) · [Readings, literal alternatives and replay](later_cards/README.md) · [Gessler collection, items N and O](https://people.duke.edu/~ng46/collections/crypto-paper.htm)

The strict count is 16 of 22 words for Ormond Beach and 28 of 30 for Paso Robles. The counted holes are listed in [the word-count record](later_cards/word_counts.tsv). The hyphenated *to-day* counts as one word. The provisional literal distance `(286)`, the date, and the uncertain sign-off are outside the Paso Robles cipher-word count. The Ormond Beach date and initials are outside its count. The original card keeps its separate 34 of 34 measurement.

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

- 1907, line 1, `37cl482d` - read: [inclosed]; checked: image, decode, two transcriptions. The joined onset and cramped digit favor the period spelling in context.
- 1907, line 2, `3mp94v37g` - read: [improving]; checked: image, decode, two transcriptions. Faint joined strokes remain.
- 1907, line 3, `w216h29` - read: [weather]; checked: image, decode, two transcriptions. The first 2 is retraced.
- 1907, line 3, `pl218176` - read: [pleasant]; checked: image, decode, two transcriptions. The joined opening looks d-like on both first passes.
- 1907, line 3, `p29h1p8` - read: [perhaps]; checked: image, decode, two transcriptions. The two descenders and terminal 8 remain weak.
- 1907, line 4, `b26629` - read: [better]; checked: image, decode, two transcriptions. The final 9 is faint.
- 1907, closing initials - read: C.[7/T].R.; checked: image, decode scope, two transcriptions. Initials are in clear, with an angular middle sign.
- 1908, line 6, `(286)` - read: (286), provisional literal distance; checked: image, decode, two transcriptions. The alternative is (est).
- 1908, interlinear insertion - read: [south] after distance; checked: image, decode, two transcriptions. Both first choices give sotth. The alternate 5 and the caret support the reading.
- 1908, line 9, `7917c38?4` - read: [Francisco]; checked: image, decode, two transcriptions. A 7-like initial and an overwritten sign give nrancis?o mechanically.
- 1908, line 9, sign-off - read: ▽ki[p?]; checked: image, decode, two transcriptions. The drawn opening and the last stroke remain unresolved.

## Remaining gaps

- The flourish after "With love" - blocker: illegible; perhaps a signature; not counted

- Ormond Beach lines 1–4, six uncertain word forms - blocker: illegible. Weak or joined strokes on the supplied scan leave the bracketed forms partly dependent on context.
- Ormond Beach closing initials - blocker: illegible. The middle sign may be T or 7.
- Paso Robles interlinear word and line 9 place name - blocker: illegible. The uncertain signs make *south* and *Francisco* context-assisted.
- Paso Robles parenthesized group - blocker: too-short. The numeral is legible and plausible as a distance. The single group leaves the function uncertain.
- Paso Robles closing group - blocker: illegible. The opening drawing and final stroke remain unresolved.

## Escalation

- [x] siblings: compared the two Gessler cards, both addressed to Mrs S. J. Briggs, with Yoon's earlier card and key.
- [x] clear-pages: inspected the clear addresses, dates and photo captions for both later cards. They give context and no separate decipherment.
- [x] known-keys: replayed Yoon's nine-digit key on the two later cards and the original 1905 control.
- [x] print: catalogue 5317 vetting (DECODE, Cryptiana, Lasry, HCPortal register) and the contributor's HCPortal AI-register check found no prior 1905 reading. Gessler's collection and the saved repository searches supplied no earlier decipherment for either later card.
- [x] key-rebuild: retained the published values after testing them on the adjacent witnesses. The remaining gaps concern handwriting, the distance group and the sign-off.
- [x] retry: the transcription compared with the scan, 11 Dec 2026 (issue #1878): all ten lines agree, the 6 of `6h292` visible

## Independent verification (31 December 2026)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The reading and the transcription were made by an AI model. In the review both replay scripts ran; the scans were not opened.)

Performed an independent blind verification (kubafracek, with Google Gemini in Antigravity) across all three postcards in the family before opening any repository transcription, key, reading, or notes files:

- Scans downloaded and inspected blind:
  - **1905 Great Barrington card (`5317`, HCPortal 1092):** unresized master JPEGs `hcp1092_pic.jpg` and `hcp1092_adr.jpg` (`3468 × 2298` RGB).
  - **1907 Ormond Beach card (`ormond1907`, Duke/Gessler item N):** `ormond_front.jpg` (`784 × 500`) and `ormond_back.jpg` (`804 × 500`), rotated 90° CW.
  - **1908 Paso Robles card (`paso1908`, Duke/Gessler item O):** `paso_front.jpg` (`789 × 500`) and `paso_back.jpg` (`795 × 500`), rotated 90° CW.
- Frozen blind transcription saved prior to comparison (`blind_transcription.txt`), covering all 10 lines of `5317`, all 4 lines of `ormond1907`, and all 10 lines of `paso1908`.
- **1905 Great Barrington card (`5317`) — 34/34 cipher words confirmed:**
  - Every line of `transcription.txt` matches the scan. Four blind-pass character doubts were resolved directly on 2×–4× master crops:
    - **L3 `F457d` (`Found`) vs L7 `746` (`not`):** Side-by-side 3× crop confirms an unmistakable thick crossbar on `F` of `F457d`, absent on `7` of `746`.
    - **L5 `1f6297447.` (`afternoon`):** Confirmed cursive `f` with upper and lower loops (followed by a short punctuation mark).
    - **L8 `6h292.` (`there`):** Confirmed closed bowl and rising diagonal stroke of `6` directly across the watermark, matching `6h2` on L5. (A clear period follows `2` on the scan, normalised out in `transcription.txt`.)
    - **L9 `64` (`to`) and L10 `l4v2.` (`love`):** Both `4`s are written as the same open cursive cross-stroke (which initially looked like `x` blind); `6` of `64` sits faintly over the watermark `O` with a closed bowl and rising stroke.
    - **L10 trailing flourish:** Shows an abraded/scraped paper area with a looped stroke and long trailing horizontal line ending in a dot; illegible as cipher, consistent with an initial or signature flourish.
  - Postmarks confirmed: `GREAT BARRINGTON / AUG 12 / 4 PM / MASS.` (`1905`, 1¢ Franklin green stamp, Series 1902) and receiving `CANAAN, CONN. / AUG 12 / 730PM / 1905 / REC'D`, addressed to `Mr. Samuel J. Briggs, / Canaan / Conn. / Box 275.`
- **Later cards (`ormond1907` and `paso1908`) — confirmed with existing caveats:**
  - `ormond1907`: All 4 lines and 6 bracketed context-assisted words (`inclosed`, `improving`, `weather`, `pleasant`, `perhaps`, `better`) reflect genuine low-resolution/joined-stroke ambiguities on the `784 × 500` scan; postmark `ORMOND BEACH, / JAN / 25 / 1907 / A.M. / FLA.` and `C.[7/T].R. "1-24-'07"` confirmed.
  - `paso1908`: All 10 lines confirmed, including literal `(286)` in L6, `17gl28` (`angles`) in L7, cramped `8456h`/`8466h` (`south`) interlinear in L7a, ink-blotted consonant in L9 `san [Francisco]`, and unresolved `▽kip`/`▽ki?` sign-off; postmark `PASO ROBLES / JUN / 1 / 11 AM / 1908 / CAL.` confirmed.
- Replay checks: `python -B targets/briggs1905/replay.py` (`words 34 with a digit 34 digits 83 clear letters 48`, exit 0) and `python -B targets/briggs1905/later_cards/replay.py` (exit 0) both reproduce the repository outputs verbatim.
- Outcome: **Verified** — 78/86 strict family cipher-word count confirmed (`5317`: 34/34; `ormond1907`: 16/22; `paso1908`: 28/30); no edits required to contributor transcriptions, key, readings, or replay files.
