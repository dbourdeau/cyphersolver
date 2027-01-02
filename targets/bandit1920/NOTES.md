# Bandit, radiogram no. 11, 29 November 1920 (CAW I.301.8.655 part 4, pp. 29-30)

Status: in progress.

A Russian radiogram of 216 announced groups (226 written) from the deputy chairman of a field commission for
combating desertion to its chairman, intercepted by Polish radio station no. 24 ("Polowa") and copied by hand. The cipher is a
two-digit-pair substitution (29 pair values for the Russian letters) with a six-digit additive that alternates group by
group. Maksym Sniezhko (@ragEWHeG) transcribed it, matched the table and the additive from the Polish book of solved
keys, and read it (issue #2187, 13 Dec 2026). The decode below reproduces; the reading is coherent in Russian but most
words carry a restored letter, so it is not yet counted as a reading. No page: the word share is under the bar.

## The document

- Archive: Centralne Archiwum Wojskowe, Wojskowe Biuro Historyczne (CAW-WBH), I.301.8.655 part 4, PDF pp. 29-30.
  Copy used: `I_301_8_655_4.pdf` (Wayback copy of the WBH file, SHA-256 `5d755440bbf48d50fdcf5709bc779b71b51562975faa112f054ce579e6141661`).
- p. 29, top: "Nr 204, 2/XII 14.00", "Dow. II Armji sekcja szyfrowa" (handwritten Hughes relay copy); heading in the
  sender's form `9af do 0lh = 31 82 nr 11 216 gr 3011 1320 bandit`. The last word names the key.
- p. 30, foot: "Polowa 24 stop dnia 1/XII godz. 12.11 stop st. szer. Liekierski stop nr. dz. 1796 stop" and a stamp of the
  radio platoon section of the Supreme Command, "Stacja Nr 24". So: sent 30 Nov 1920 (13:20 in the heading), received 1 Dec 1920
  12:11, copied to the cipher section 2 Dec 14:00. The text is dated 29 Nov 1920 and signed Anikeev (the contributor's
  reading of a damaged group run; not verified here).
- 226 groups: 121 on p. 29, 105 on p. 30 (`transcription.tsv`, from the contributor's list, which gives the same groups
  line by line). The heading announces 216. Ten groups (167-176 and 177-186) are written twice; the two passes differ in
  groups 167, 169, 171 and 175 (436?37 / 536437, 335072 / 355072, 286529 / 286329, 196232 / 186232). 216 + 10 = 226.
- Two digits are unreadable in the contributor's list: groups 139 (19644?) and 167 (436?37). Group 167 is written over on the scan.

## The key

- Table: 29 pair values 01-29 for the Russian letters, rebuilt by the contributor from the key word БАНДИТ by the
  route recorded in the Polish book of solved keys (CAW I.301.8.631 part 1, p. 80, N = 6): `key.tsv`. He reports that
  the book's own "Bandit" sheet (p. 35 of the same volume) agrees in 26 of 29 cells and that the text decides the other
  three (15 = я, 24 = ы and one more). Not checked here: the volume was not opened.
- Additive: 164320 on odd groups, 023461 on even groups, from the first group, subtracted pair by pair mod 100
  (`additive.tsv`). The contributor takes it from the book's entry for Bandit. The same two numbers, alternating, are
  recorded on the Slonim relays of part 5 in `research/audit_2026-12-13_wbh655_relays/README.md` (p. 45 of that file),
  which is independent support that the pair is a period additive.
- Method: an existing key, newly matched to this document (`outcome.method`).

## Checks made at intake (13 Dec 2026, AI agent for the maintainers)

- p. 29 and p. 30 viewed on the scan. The heading, the first three rows of p. 29, rows 9 and 10 of p. 29 (groups 57-73),
  and the last rows and closing lines of p. 30 agree with the transcription. The rest was not re-read digit by digit.
- `python targets/bandit1920/decode.py` applies the table and the additive to `transcription.tsv`: 226 groups, 678 pair
  slots, 676 readable, 646 inside the table (95.6%). A random pair lands in 01-29 29% of the time, so the fit is far
  beyond chance. All 226 group decodes equal the contributor's per-group list. 30 pairs fall outside the table.
- The contributor's account of the 30 pairs is that they are one-digit slips of the radio operator or of the copy, most
  restored from the sense; nothing in the file lets us tell a copy slip from a transmission slip.
- Words: not counted by the repository. By the contributor's own marks, 53 of the 115 words of his Russian reading carry
  a restored letter or a `{ }` stretch and 62 do not, about 54% unmarked; some restorations are not marked at all, so the
  strict share is not higher. This is under the 60% line at which a text is "decoded, not read" (README Conventions), so
  the document is recorded as decoded, not read until the words are recounted.
- Not checked: the book of solved keys (CAW I.301.8.631 part 1, pp. 35 and 80), which would confirm the table and the
  additive; the place names Zamostye, Zabinye and Ubibachi; the historical frame the contributor gives (the area of
  Bułak-Bałachowicz's raid on Mozyr in November 1920).

## Prior solution

No decipherment was found on pp. 29-30 (no pencil, no interlinear). The audit file for this PDF
(`research/audit_2026-12-13_wbh655_relays/README.md`) does not list Bandit. p. 28 (Znamae, "Nr 215") is a different
message; pp. 31-32 are other traffic. No print search was made.

## Transcription doubts

- groups 139 and 167 (p. 30) - read: `19644?` and `436?37`; checked: decode, transcription; one digit is unreadable in each (group 167 is written over on the scan), so the pair is left unread.
- groups 167-168 (p. 30, row 8) - read: 126080 after the written-over 436?37; checked: image, decode; bold figures written over a first attempt, the table accepts it, the first attempt is not legible.
- the 30 pairs outside the table - read: as transcribed; checked: decode; whether each is a slip of the sender, of the copyist or a misreading in the transcription was not separated (see Remaining gaps).

## Remaining gaps

- the 30 pairs outside the table (e.g. [72] at group 12, [64] at group 17) - blocker: workable; test each against the scan for a transcription error, then against the sense, and separate sender slips from misreadings.
- word count of the reading - blocker: workable; recount strictly with every restored letter marked, then decide read, read in part or decoded, not read.
- {ZARM}, {EZD}, Ubibachi, the number and the signature group - blocker: workable; the stretches are not understood; the place names need a gazetteer of the Petrikov district.
- table and additive from the book of solved keys - blocker: workable; CAW I.301.8.631 part 1 pp. 35 and 80 not opened here; the contributor was asked for the page text or his script.
- a reader of Russian has not graded the reading - blocker: workable; no `reading_review` is recorded.

## Escalation

- [x] siblings - pp. 28 and 31-32 of the same PDF are different traffic; the Slonim relays of part 5 use the same additive pair (audit file) but another message; no second copy of Bandit found
- [x] clear-pages - pp. 29-30 have no pencil or interlinear decipherment
- [x] known-keys - the BANDIT table by the book's route and the book's additive: the contributor's route, reproduced on the text
- [ ] print - not searched
- [n/a] key-rebuild - the table is rebuilt by the book's rule from the key word, not fitted to this text (three cells were decided by the text)
- [ ] retry - the outside-table pairs and the word count are open

## Sources

- Issue #2187, https://github.com/dbourdeau/cyphersolver/issues/2187 (transcription, table, additive, reading, translation).
- Scan: https://web.archive.org/web/20200703143502id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_655_4.pdf#page=29 (and page 30).
- Not opened: CAW I.301.8.631 part 1, the Polish book of solved keys (p. 35 "Bandit" sheet, p. 80 route).

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Deputy chairman of a field commission for combating desertion to chairman of the commission, 29 November 1920](https://www.ww1ciphers.com/m/3932) (his count: 219 of 226 (deciphered)). 70% of his words stand without brackets; our key on our transcription gives 34% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Deputy chairman of a field commission for combating desertion to chairman of the commission, 29 November 1920](https://www.ww1ciphers.com/m/3932). 68% of the words of his text stand without brackets. Our own key on our own transcription gives 36% letter for letter. State kept: no higher state by our count.
