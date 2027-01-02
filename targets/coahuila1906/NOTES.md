# coahuila1906: Coahuila state code telegrams on the Mexican Kickapoo affair, Múzquiz / Saltillo, 25 Jun - 27 Jul 1906 (NARA M862 roll 342)

Status: read in part (Brice Dudout, 10 Nov 2026; partial reading explained: 82 coded words of the Guajardo/Cárdenas system, 46 certain, 31 probable, 3 restored, 2 unresolved; **46/82 = 56.1% sure words** (27 Dec 2026, see "Strict count and re-check" below; the earlier 77/82 = 93.9% counted the probable words as read); by code groups given a reading, probables included, 395/411 = 96.1%, 99.5% without T54 (2 Dec 2026, after the T35 reading of issue #1146); T54, 14 groups in another key, not read; key K1 partial by our protocol: held-out coverage 0.796 against at most 0.545 for 1,000 shuffled keys, pre-registered criterion > 0.80 not met).

Contributed by Brice Dudout (L'Europe chiffrée), with Claude Opus 5.5 agents. Catalogue entry **758** (Daniel's: found in the
slice L word-hit triage of RG 59, frame check of 30 Oct and vetting of 2 Nov 2026, verdict "open"). No target existed for it
on origin/main (10 Nov 2026); the catalogue entry is not touched in this pull request.

## What this folder is, and is not

A **partial reading explained**, published at Brice Dudout's explicit request (10 Nov 2026). The key (K1) is **ours**,
rebuilt from the copies alone with the clear context as the only help. It is **not validated by our own rule**: on the
held-out telegrams it covers 0.796 of the decoded letters with lexicon words, far above every one of 1,000 shuffled keys
(best 0.545), but **under the 0.80 we wrote down before the run** (missed by 0.004), and under the 0.85 we use elsewhere.
We say so plainly: the reading below is offered as a reading by sense, with its counts, not as a validated key.
As far as we found, the code was never read before: the Mexican Embassy told the State Department in November 1907 that it
"does not know the code", and the printed Senate hearings reproduce the numbers without a decipherment.

## Documents

NARA, RG 59, Numerical File 1906-1910, case 3706/35-45 (Kickapoo Indians), microfilm M862 roll 342 (file unit naId
19505183). Frames 0500-0504: Senator Teller's letter of 8 Nov 1907 (Douglas, Arizona) sending the telegrams for deciphering,
and the Department's memoranda. **Frames 0505-0513**: typed copies of nine telegrams made at the Múzquiz federal telegraph
office for the Senate subcommittee on the Mexican Kickapoo land frauds; the clear parts are already in the subcommittee
translator's English, the code numbers left as sent. Frames 0514-0517: Root to Teller, 14 Nov 1907 (the Embassy cannot
decipher it). The copies are numbered as filed (T35 ... T124 here):

| copy | frame | date 1906 | from → to | coded groups |
|---|---|---|---|---|
| T35 | 0505 | 25 Jun | L. A. Guajardo (Jefe Político, Múzquiz) → Governor Miguel Cárdenas (Saltillo) | 95 |
| T36 | 0506 | 25 Jun | Cárdenas → Guajardo | 84 |
| T53 | 0507 | 30 Jun | Guajardo → Cárdenas | 34 |
| T54 | 0508 | 30 Jun | Judge F. Valdés Llano → Cárdenas | 14 (another key) |
| T67 | 0509 | 2 Jul | Guajardo → Cárdenas | 72 |
| T82 | 0510 | 11 Jul | the same text as T67, another copy | (65) |
| T99 | 0511 | 17 Jul | R. C. Conine → Guajardo (at Monterrey), English | 42 |
| T104 | 0512 | 19 Jul | Guajardo → Cárdenas | 59 |
| T124 | 0513 | 27 Jul | Guajardo (Sabinas) → Ignacio E. Rivas | 11 |

411 coded groups without the second copy T82. **No images here**: the frames are on the NARA catalogue (links in
catalogue entry 758); by our own rule this folder carries text and key only. An outside AI reader (ajbeling, issue #1921) compared T35 and T36 in full with frames 0505-0506, read blind before opening the files, and agrees on every group and on the clear text (179 of 411 coded groups, including T36, on which K1 was fixed); one place: the 70 in T35 "documento" looks erased on the frame, no count changes. No person has checked the images. The reader did not check T53-T124, T54, the unknown 86 or the names read by sense.

## System and key (`key.tsv`)

A two-digit **homophonic letter substitution**. The tens come in pairs that give the same letter (1 = 9, 3 = 7, 4 = 8: 30 and
70 are both o, 35 and 75 r, 34 and 74 c, 33 and 73 a, 10 and 90 d, 19 and 99 t), and the unit gives the place in one of three
rows: A (tens 1/9) d y . a . h . x n t; B (tens 3/7) o . g a c r v . f l; C (tens 4/8) e h u i m s . . b p. The Spanish
*le* is left in clear (Bent-le-y, firmar-le). The key was fixed on two telegrams only (T36, from the governor, with the anchor
"para 40 76 43 99 73 75 quejas" = *evitar*, and T104) and frozen before the test; y (11/91), h (15/81) and q (93) were read
later by sense on the held-out telegrams and are marked "after freeze" in `key.tsv`. 86 and 28 (one occurrence each) are
unknown. Licence CC BY 4.0.

## Test of the key (`validation.txt`, `frozen/`)

One pre-registered measurement (protocol written at 07:36 CET on 28 Oct 2026, `frozen/PROTOCOL.md`, in French): lexical
coverage of the decoded letters of the six held-out telegrams (T35, T53, T67, T82, T99, T124; 319 letters), Spanish lexicon
of this repository (English for T99), against 1,000 shuffled keys of the same structure. Criterion fixed in advance:
coverage above the best control **and above 0.80**.

**Result: 0.796; best control 0.545 (p99 0.508); margin 0.251. Criterion NOT MET (0.796 < 0.80).** The key is far above
chance, but it fails the bar we set for ourselves, so we call it **partial**. Seen after the verdict: most misses are words
the translator cut into pieces (la-dron-es: only "dron" is in code), the values y/h/q that were not in the frozen key, and
86/28. No new measurement was made for this pull request.

## Reading (`transcription.txt`, `decryption.txt`, `reading.md`, `translation.md`)

Re-read word by word as sentences on 10 Nov 2026. A word is counted when at least one of its letters is in code; the
translator's English pieces are not counted. **Certain** = every coded letter by the frozen key, word as it stands;
**probable** = needs a value read after the freeze, a letter from the other copy, a missing or doubled letter, or the
translator's pieces to complete it; **restored** = a coded value contradicts the reading; **unresolved** = no reading.

80 coded words (T82 counted once with T67): **42 certain, 31 probable, 3 restored, 4 unresolved**, 73/80 = **91.3%** read by
sense. By code groups (round C01): 386/411 = 93.9%, 386/397 = 97.2% without T54. The governor's telegram T36 and Guajardo's
T104 read in full. Unresolved: a‹86› and "aomang", "any" in T35 (a second accused and a phrase after "Bought suit"),
‹28› in T67. (Since 2 Dec 2026, "aomang" and "any" are read: section "T35: Román Galán" below; 82 words, 43 certain, 34
probable, 3 restored, 2 unresolved, 77/82 = 93.9%; 395/411 groups. Since 27 Dec 2026: 46 sure words of 82 = 56.1%, section "Strict count and re-check".) Restored: *advice* in Conine's English T99 (the copy has "advil"), *quien lo* in T124 (two transmission faults).

Content: Governor Cárdenas orders the Jefe Político of Múzquiz to act with prudence and impartiality, the recommendations in
favour of the American government's commissioners being lawful; Guajardo reports that Bentley (the Kickapoo agent) and
another are accused by an Indian of having forced him, at night and with blows, to sign an unknown document; that Bentley was
arrested by the Juez de Letras; that "the ones abuse as much as the others", the commissioner is demanding and Bentley's wife
insolent; and he reports a band of mule thieves, two of them Kickapoo, heading for the Río Bravo.

## Remaining gaps

- T54 (Judge Valdés Llano, 14 groups 0x/5x/6x) - blocker: no-key-material; another key, too short alone; needs other telegrams of the judge (Archivo General del Estado de Coahuila, Saltillo, or the federal telegraph originals)
- T35 a‹86› and T67 ‹28› - blocker: open-codes; 86 and 28 occur once; the Spanish original of T35 would settle them ("aomang" and "any" read 2 Dec 2026, issue #1146)
- K1 not validated (0.796 against the 0.80 set in advance) - blocker: too-short; a new test needs fresh telegrams of Guajardo or Cárdenas in the same system
- 31 probable words, holes on the strict count - blocker: too-short; 21 need letters that only the translator's English or the reader supplies, 7 rest on a value the other words do not fix (11 in Bentley, 15, 81, 91), 2 are one-letter words beside a hole, 1 has no group of its own; the Spanish originals or fresh telegrams in this system would settle them

## Strict count and re-check (27 Dec 2026)

**The old figure.** 77/82 = 93.9% counted the 34 probable words (`{x}`) as read. The README rule "Only sure words count as
read" (19 Nov 2026) makes a probable word a hole. On the marks as they stood that gave 43/82 = 52.4%.

**The re-check.** We then went through the 34 probable words and the 43 sure ones again with one rule (`recheck/RULE.md`,
SHA-256 in `recheck/RULE.sha256`), written before its test was run (`recheck/recheck.py`). It was not written blind: the writer had read
the reading and knew which words were candidates. In short: every coded letter by the frozen key, or by a later value
that the *other* words fix without the word being judged; no letter supplied; one group for one word.

| telegram | sure before | sure now | coded words |
|---|---|---|---|
| T35 | 9 | 8 | 20 |
| T36 | 11 | 11 | 11 |
| T53 | 4 | 4 | 8 |
| T67 = T82 | 6 | 6 | 22 |
| T99 | 3 | 7 | 9 |
| T104 | 9 | 9 | 9 |
| T124 | 1 | 1 | 3 |
| **total** | **43** | **46** | **82** |

- **Gained, needed and proceeding (T99).** No new evidence: a re-sort. They were marked probable as words "completed by the
  translator's English pieces", but Conine wrote this telegram in English, so "ee" and "pro" are clear letters as sent, and the
  coded letters are all in the frozen key.
- **Gained, your and you (T99).** Group 11 taken as unknown, the other words that contain it (Bentley, haya, and the other of the two)
  leave only *y*. Random words in their place leave a single letter in 1.5% and 0.7% of 10,000 draws.
- **Lost, *a* (T35, 33).** A one-letter word whose limits depend on Román, which is probable.
- **Not gained.** Bentley (T35, twice): without Bentley itself the other words allow f, n, s or y for 11. Bentley (T53): 91 occurs only
  in that name. Haya, hasta: *h* is the only letter that fits, but random words do as well in 9% and 18% of draws, over the 5% limit
  set in advance. Farther: eight letters fit. Ahí: 81 occurs once. Words that need la, es, en, si and the like from the translator's
  English stay holes, however plain the sense.
- **Control, and what it does not show.** The same leave-one-out test on the groups of the frozen key, with sure words only, returned a
  single letter 44 times in 220 trials, right 44 times; 156 trials left several letters and 20 had too few words. The late values
  (R2) were judged with sure *and probable* words as witnesses, which this control does not test.
- **How far your and you rest on each other.** Each is a witness for the other, and all their witnesses (Bentley, haya, you, your) were
  probable words; Bentley and haya still are. With your and you barred as witnesses for each other (tried after the result),
  Bentley and haya still leave only *y*, but random words then do so in 4.6% (your) and 4.4% (you) of draws, just under the 5%
  limit. The count stays 46.
- **An error found.** T35 opens with one group 11, and our reading used it twice, for the *y* of Bentley and for a separate word
  *y*. That *y* has no group of its own. It was and stays a hole; we keep 82 as the denominator.

**The copy.** Apple Vision text recognition on the NARA frames, a reader that knew nothing of our text, and the OCR of the Senate
print (vol. 2 pp. 1006-1012), a separate typesetting, were compared with the groups of the four gained words. Vision agrees on
all of them; the print agrees except where its OCR is garbled (35 as 36, 98 as 08). An AI agent then looked at the frame: the groups are clean. That
last look was not blind. Elsewhere the print's OCR has 90 where the frames have 99 in *hasta*, in both copies (T67, T82). None of the
probable words depends on a doubtful typed figure, so another reading of the images would not raise the count.

No key value, no frozen file, no class and no `reading_review` changes. T54 stays outside the count.

## Escalation

- [x] siblings: frames 0500-0517 of the roll read (Teller's letter, the memoranda, Root's reply); no other coded telegram of the case on the roll
- [x] clear-pages: the clear parts of each copy are the translator's English of the same telegram, used as context only; no clear of the coded parts exists on the roll
- [x] known-keys: no Mexican state or governors' code of 1906 found in this repository or in print (catalogue 758 key_check, Root's reply of 14 Nov 1907)
- [x] print: the Senate hearings "Affairs of the Mexican Kickapoo Indians" (1907-08), vol. 2 pp. 1006-1008 (archive.org OCR), print the numbers with no decipherment; pp. 1004 and 1024 (exhibits 23, 25, 193) name Roman Galan with Bentley and Ludlow (checked 3 Dec 2026, OCR; HathiTrust behind a bot check); the index "cipher dispatches" refers to another affair
- [x] key-rebuild: key rebuilt by hand on T36 + T104, extended by the pairing rule of the tens and, after the freeze, y/h/q by sense
- [x] retry: every unread group re-examined with the extended key in the word-by-word re-reading of 10 Nov 2026; 86, 28, "aomang", "any" and T54 stayed open ("aomang" and "any" read on 2 Dec 2026 from Willy Nilsson's identification, issue #1146); retried again at integration (10 Nov 2026, Daniel's session): 86 sits in an empty place of row C and 28 outside the rows, single occurrences, no reading forms

## Integration check (10 Nov 2026, PR #378)

The `frozen/` hashes verify (`sha256sum -c SHA256SUMS`); `frozen/validate.py` re-run from the repository root on
`frozen/TRANSCRIPTION.txt` gives the same key hash (9e58a2ceaedd5225), coverage 0.796 on 319 letters, controls max 0.545,
p99 0.508. `key.tsv` applied mechanically to `transcription.txt` reproduces `decryption.txt`; the group counts re-measure to
411 without T82 (T35 95, T36 84, T53 34, T54 14, T67 72, T99 42, T104 59, T124 11). The NARA frames and Wikimedia were not
reachable from the integrating session, so the page carries no image or portrait.

## T35: Román Galán (issue #1146, 2 Dec 2026)

Willy Nilsson (GitHub WillyNilsson), with OpenAI Codex (GPT-6.2 Astra), proposed in
https://github.com/dbourdeau/cyphersolver/issues/1146 (1 Dec 2026) to read the T35 run 33 30 84 73 98 72 `<to>` 33 18 11
(decoded "aomang" (to) "any", before the clear "Ludlow") as "[R]omán Galán y Ludlow": *Galán* = g (72) + the translator's
"to" for Spanish *al* + *an* (33 18), *y* = 11; he took 33 as an *R* restored. By the issue, Roman Galan is named with
Bentley in exhibits 23 and 25 (21 and 23 June 1906) and Ludlow writes to him at Múzquiz in exhibit 193 (26 June) of the
Senate hearings, vol. II pp. 1004 and 1024; and the NARA copy reads "bought suit" where the Senate print reads "brought suit".

**Decision by Daniel Bourdeau, 2 Dec 2026:** applied in the form suggested in the review, which changes no sign: **a {Román}
{Galán} {y} (Ludlow)**. 33 stays the key's *a*, here the Spanish personal preposition, and the *r* of Román is missing in both
copies and supplied. Checked here: the groups are as transcribed (`transcription.txt`, T35), the key values are as he says
(`key.tsv`: 33 a, 30 o, 84 m grade C, 73 a, 98 n, 72 g, 18 n, 11 y after the freeze; r is 35 or 75, neither present), and
reading the translator's English as a Spanish piece inside a word is the convention T35 already uses (doocum `<in>` to,
comi `<if>` onado). Not checked here on 2 Dec: the Senate exhibits on pp. 1004 and 1024 (checked 3 Dec, below) and the
bought/brought variant on the images. No key value, no frozen file and no validation figure changes.

Recount by the target's convention (`reading.md`): "a" is certain (33 by the frozen key); Román (a letter missing), Galán
(the translator's piece) and y (11, after the freeze) are probable. The two unresolved items become four words: 82 coded words,
43 certain, 34 probable, 3 restored, 2 unresolved, **77/82 = 93.9%** by sense (was 73/80 = 91.3%); by groups **395/411 =
96.1%**, 395/397 = 99.5% without T54 (was 386/411). The issue's own figures (75/81 words, 394/411 groups) count Román as
restored and 33 as unread; this target's convention counts a supplied letter as probable. The class stays **read in part**:
the word figure, the one this target and its profile use, stays under the 95% bar (the group figure is now over it). Credit:
"OpenAI Codex (GPT-6.2 Astra, Ultra), archival comparison and proposed reading. Willy Nilsson (@WillyNilsson), project
initiator and submission coordinator" (his words). Brice Dudout, whose key and reading this is, is to be told.

**Senate exhibits checked (3 Dec 2026, one AI reader: Claude, AI agent, for Daniel Bourdeau).** HathiTrust
(`babel.hathitrust.org/cgi/ls`, a full-text search for the volume) answered with a Cloudflare bot check ("Just a moment...",
HTTP 403), so it was not used; no CAPTCHA was touched. The archive.org copy the issue cites, `affairsmexicank01affagoog`
(Senate Committee on Indian Affairs, *Affairs of the Mexican Kickapoo Indians*, vol. 2, Google scan), was reached through its
OCR text (`archive.org/stream/.../affairsmexicank01affagoog_djvu.txt`; the page images on the dn*.archive.org servers were refused
by the session's proxy), so this is the OCR, not the page image. What it gives (obvious OCR slips such as "Bbown", "Naclmlento" corrected):
- **p. 1004**, exhibit (23), "C. P. Diaz, June 21, 1906. R. C. Conine, Musquiz: My Indians brought a Nacimiento named Shekithat for
  Spanish interpreter. Roman Galan is making him trouble for coming without permit from Mexican Government ... A. T. Brown"; exhibit
  (25), "C. P. Diaz, June 23, 1906. L. A. Guajardo, Musquiz: Think there is arrangements being made to take Indians from camp by
  Galan and Bentley. Place policeman in camp ... R. C. Conine".
- **p. 1024**, exhibit (193), "Esperanzas, June 26, 1906. Roman Galan, Musquiz: Advise if Bentley is in jail and charge against him.
  Edwin Ludlow."
- **p. 1006**, T35 in print: "... 18 70 brought suit 88 80 18 19 le 11 work 33 30 84 73 98 72 to 33 18 11. Ludlow for removing all
  the ...": the same groups as `transcription.txt`, and "brought suit" (the NARA copy's "bought suit" was not looked at: the NARA
  image host did not answer from this session).
So the issue's citations are right: in the days of T35 (25 June) Roman Galán at Múzquiz is linked with Bentley (planning with him, by
Conine's telegram) and is Ludlow's correspondent. That supports the identification; it does not prove the reading (the Spanish
original of T35 is still not known), so Román, Galán and y stay probable and the counts and class do not change.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Guajardo to Cárdenas, 19 July 1906](https://www.ww1ciphers.com/m/3968). 100% of the words of his text stand without brackets. Our own key on our own transcription gives 100% letter for letter. State kept: our document holds nine telegrams and is counted as a whole.
- [Guajardo to Rivas, 27 July 1906](https://www.ww1ciphers.com/m/3969). 91% of the words of his text stand without brackets. Our own key on our own transcription gives 91% letter for letter. State kept: our document holds nine telegrams and is counted as a whole.
- [Guajardo to Cárdenas, 25 June 1906](https://www.ww1ciphers.com/m/3970). 100% of the words of his text stand without brackets. Our own key on our own transcription gives 41% letter for letter. State kept: our document holds nine telegrams and is counted as a whole.
- [Cárdenas to Guajardo, 25 June 1906](https://www.ww1ciphers.com/m/3971). 100% of the words of his text stand without brackets. Our own key on our own transcription gives 97% letter for letter. State kept: our document holds nine telegrams and is counted as a whole.
- [Guajardo to Cárdenas, 30 June 1906](https://www.ww1ciphers.com/m/3972). 97% of the words of his text stand without brackets. Our own key on our own transcription gives 89% letter for letter. State kept: our document holds nine telegrams and is counted as a whole.
- [Guajardo to Cárdenas, 2 July 1906](https://www.ww1ciphers.com/m/3974). 100% of the words of his text stand without brackets. Our own key on our own transcription gives 84% letter for letter. State kept: our document holds nine telegrams and is counted as a whole.
- [Conine to Guajardo, 17 July 1906](https://www.ww1ciphers.com/m/3975). 92% of the words of his text stand without brackets. Our own key on our own transcription gives 92% letter for letter. State kept: our document holds nine telegrams and is counted as a whole.
