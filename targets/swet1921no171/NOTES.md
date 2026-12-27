# SWET radiogram no. 171, Kopp (Berlin) to Chicherin (Moscow), 2 April 1921: read in part

NARA RG 59, CDF 861.00, M316 roll 41, frame 0788 (third message on the frame). Transcription: George Lasry, The WWI Cipher Repository (page linked in sources.tsv; not copied into this folder). Table: Craig Vander Galien (targets/swet1921/key.tsv). Order 077: Feng-Yi (Hamilton) Wang, PR #3097 (targets/lutovinov1921no349), matching David Oranchak's orders.

Status: in progress. Read in part, 40 of 55 words sure.

## Prior work (checked 26 Dec 2026)
- research/hunt_2026-12-22/nara_other: indicators read 077/077, 489/489; "not read" because order 077 was not yet in the bank.
- No folder, issue or PR on no. 171 (searches: 171, 0788, Kopp 171, Petliura, SWET). No. 170 on the same frame is in targets/swet1921 (order 091, read in part): no. 171 is its continuation.

## Method
Written and hashed before the page was opened: one measurement M1 (order 077 as given by the indicators, no free parameter) against 1,999 random orders, 1,999 shuffled streams and every other order in the bank; if M1 fails, M2 = one copy fault (-10..+10 digits) against the same search on 39 random orders; success = 0.30 above the best control.

## Results
- M1 (copy as it stands): -1.912 against -1.456 for the best control. **Failed.**
- M2 (one copy fault): -0.667, one digit lost near digit 270 of the stream; best of 39 random orders under the same search -1.360. **Passed** (margin 0.69). The first ten rows read ("... установлено мною, что здесь имеются значительные суммы ..."); the rest stays garbled.
- Descriptive, outside the protocol: a second fault on the plaintext side (one digit too many in the clerk's grid at digit 179, near "выда[ла в]"), with the copy fault refined to digit 277. Score +1.090; best of 30 random orders under the same search -1.352. The whole message then reads. Searches that did not work: free length 470-500 with greedy faults, two transposition blocks, two copy faults (best +0.091, beginning lost).
- Blind second reader (a separate model given only decryption.txt): Russian text, coherent over about 90% of its letters. Weak points: the number at the head, the name of the organisation, the adjective before "финанцминистру", the end.

## Share read
55 words in reading.md: 40 sure, 9 probable, 6 restored or unresolved. Sure + probable = 89%, under 95%: **read in part**.

## Remaining gaps

- nine words with one or two wrong letters - blocker: workable; the transcription can be compared with the film frame
- six restored or open words, among them the end - blocker: workable; the same comparison

## Escalation

- [x] siblings: no. 170 on the same frame is in `targets/swet1921`
- [ ] clear-pages: no clear copy was looked for
- [x] known-keys: the SWET table and order 077 fit
- [ ] print: not searched
- [x] key-rebuild: not needed; the SWET table is used unchanged
- [ ] retry: after a comparison with the film frame

## Limits
- No image was checked: the copy fault rests on George Lasry's transcription only.
- "Вуко спилки" = Vukoopspilka and "Барановскому" = Khrystofor Baranovsky (finance minister of the Central Rada) are identifications, not verified here.
- Prepared with Claude agents for Brice Dudout. No claim of a first reading.
