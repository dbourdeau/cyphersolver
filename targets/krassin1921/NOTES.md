# krassin1921: Krassin's Nr 451 and Lutowinoff's Nr 523, Berlin to Moscow, 1921 (NARA M316 rolls 42–43, including a third fragment from catalogue 669)

Status: read in part (16 Nov 2026, recounted over cipher words: both messages 87.2%; was read at 0.978 of digit pairs). First written 10 Nov 2026. Contributed by Harumi-Matsuba (issue #370; repository `Harumi-Matsuba/soviet1921-public`,
commit 5aac683, documents and data CC BY 4.0 per its licence file), who worked with Anthropic Claude (Claude Fable 5.2)
and used OpenAI Codex as a blind second transcriber and Claude Sonnet as a second judge. **No person has compared the
transcription with the images**; an AI reader has, for all of Nr 523 and the first 285 digits of Nr 451 (see Transcription below),
and the project itself has not seen the images (the NARA catalogue is refused by this
machine's network proxy on 10 Nov 2026); what the project checked is the key against the contributor's transcription
(`verify.py`, `VERIFICATION.md`).

Split from `kopp1921` (one key, one entry): this digraphic table with a square transposition is a different system
from the four-figure table of Kopp and Lutovinov's Nr 417, the Karakhan table and the five-figure SWET traffic, all of
which stay unread in `kopp1921` and `karakhan1921`.

## Lower block of [M316-042-1267](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-042/M316-042-1267.jpg), added 14 December 2026

**Decoded, not read.** The clear signature is LUTOWINOFF STOMONIAKOFF. The sheet heading supplies Berlin to Moscow and 2 June 1921. Nr 459, SWET and 30 Mai belong to the separately signed message above. Dots precede 74907 29565 25716. Their number is no measure of what is missing.

Apply Harumi-Matsuba's unchanged core from issue #370 and read the surviving digit columns as for Nr 451, from right to left, reversing each resulting pair. With stride 49 the boundary advances one digit on alternate rows. The five surviving lines contain 290 slots. Of 120 entirely visible pairs, 115 give letters and one gives a full stop. Pairs 56, 28, 50 and 23 stay open. The other 50 slots include a masked pair and unpaired edges. The row ledger accounts for every slot, numbered from one. Zero secure words. No word denominator or change to the two earlier counts.

The seventh displayed row gives **[28]ии**. The ending occurs with the same pair in Nr 451 and fits the proposed комисс, but it cannot identify the stem. Likewise [50]в does not settle высл[50]ть. Even ряд may cross a word boundary. No key entry changes.

### Layout test

The OCR passage had already been probed before the transcription was fixed. There was no blind layout prediction. Using 20–60 as the stride range, all leading offsets, two directions, two pair orders and two phases gives 13,120 settings. Require at least 100 visible pairs and 90% in the core. There are 510 survivors and 14 distinct multisets of row fragments. Score within rows using Russian trigrams and half-weighted bigrams for isolated runs of two. The best score is −7.38334, the next −8.15956 and the best other stride −9.44813 (53). The 49 tied placements include pads 0 and 4. The ledger uses 4 for end alignment. The full width, absolute rows and size of the loss remain open.

Re-selecting the best layout at every permutation of the letter values gives 0/2,000 as high (best −8.68323). This controls selection on this fragment only. The general four-gram validator reports too short because gaps break all runs after at most three letters.

Run `python targets/krassin1921/replay.py`, `python targets/krassin1921/layout_test.py` and `python targets/krassin1921/validate_1267.py`. The first checks both earlier literal outputs and decryption_1267_02.tsv directly. The generic replay checks the new rows in a reversible Latin encoding because it skips Cyrillic. The latter scripts use Wikipedia text via tttzqw / Gemini 4 Carbon in the Stomoniakov target.

AI disclosure for this addition. Google Gemini located and transcribed the fragment and proposed the layout. OpenAI Codex checked the scan, repeated selection under shuffling and prepared the submission. All model reviews were internal. Credit Craig Vander Galien for this addition and Harumi-Matsuba for the table and earlier readings.

## The documents on roll 43

NARA RG 59, Central Decimal File 1910-29, 861.00, microfilm M316 roll 43 (861.00/8774-8910, NAID 604704577), typed
copies of radiograms intercepted at the US High Commission, Constantinople, and sent to State by Admiral Mark L. Bristol.
Frame headings as the contributor transcribed them (`contributor_sources.md`):

- Frames 0427-0428: "JUNE 14th 1921. FROM BERLIN TO MOSCOW", "TSCHITSCHERIN MOSKAU.", "WIEDERHOLUNG FUNKSPRUCH Nr 451
  VOM 30 MAI 1921. SOROK 76988 09086 ...", signed KRASSIN. 320 five-digit groups, 1,600 digits; the /21545/ at the head
  of frame 0428 repeats the last group of 0427 (a catchword) and is left out. `ciphertext_451.txt`.
- Frame 0432: "TSCHITSCHERIN DLJA LITWINOVA MOSKAU", "FUNKSPRUCH Nr 523 VOM 14 JUNI 1921. KOPIA TSCHITSCHERINU,
  MOLOTOWU SCHLJAPNIKOWU. DWADZAT TCHETYRE 15255 04134 ...", signed LUTOWINOFF. 115 groups, 575 digits (one short of
  24 x 24). `ciphertext_523.txt`.

Transcription: the contributor's, from the NARA catalogue OCR, one digit changed from the image (frame 0427, line 12,
group 2: an I typed above the first digit, read 1). A blind second transcription by OpenAI Codex from the images agrees
on 1,598 of 1,600 digits and 575 of 575 (his figures); one of the two differences is an overstruck digit (digit 182
of Nr 451, kept as 5, the plaintext wants 7).
An AI check against the NARA frames (ajbeling, issue #1919: all 575 digits of Nr 523 and the first 285 of Nr 451, read before
opening the files) agrees with every digit; the last digit of Nr 523 group 5 (00606) can be read 6 or 8 on the film, 6 kept
(it gives в of "вашэ"). No person has checked the images.

## The cipher

Each letter becomes a pair of digits from a 5 x 6 table (`key.tsv`), first digit 6/7/8/9/0, second digit 0-5:

```
     0  1  2  3  4  5
6    е  в  ь  э  к  щ
7    а  ф  я  з  н  р
8    б  ы  г  л  ч  ю
9    ж  ·  ш  и  д  о
0    ·  т  п  х  у  м        06 = с   10 = full stop   33 = comma   00 = filler
```

The pairs are written row by row into a square of N x N digits (N/2 letters to a row), the rest filled with 00; N is
the Russian number word before the groups (SOROK = 40, DWADZAT TCHETYRE = 24). The square is sent column by column,
columns not permuted. Nr 451: digit columns first digit / second digit, rows read right to left. Nr 523: the mirror
image (second digit / first digit, rows left to right). Plaintext is telegraphic Russian, й written и, ё written е.

## How the key was found (contributor)

From the ciphertext alone (`contributor_method.md`): the number word matches the digit count (1,600 = 40 x 40); cut
into runs of N, the digits fall into alternating columns of high and low digits; pairing neighbouring columns gives
about 30 kinds of pair with an index of coincidence of 0.0551 / 0.0490. Simulated annealing on the 764 pairs of Nr 451
alone, scored with Russian letter 4-grams, no crib; three runs ended at the same score. Three values were then changed
on reading (10 full stop, 33 comma, 71 ф) and 28 was taken out of the table. Nr 523 was then deciphered with the
same table unchanged; it was not used to build it. Contributor's control: 1,000 shuffles of the table's letter values,
none as good as the real table in either message (mean 4-gram score real -11.127 / -12.329, best shuffled -14.686 /
-14.796).

## Project check (10 Nov 2026)

`verify.py` was written here from the description in the issue, not from the contributor's `decrypt.py`. Applied to
the contributor's ciphertext files it gives both texts identical, pair for pair, to the contributor's reading
(`decryption_451.txt`, `decryption_523.txt`; compare `reading_*.tsv`). The pair counts in `reading_*.tsv`: Nr 451 764
pairs, 750 marked read; Nr 523 288 pairs, 279 marked read; together 1,029 of 1,052 (97.8%). The Russian reads as
sentences in both messages (read through here; see the reading below). The project did not compare the images (the NARA catalogue
could not be reached); an outside AI reader did for part (see Transcription).

The project's n-gram validation (`docs/_validate.py`) has no Russian model in `lang/`, so it was not run; the
contributor's shuffled-table control and the fact that Nr 523, not used to build the table, reads with it, are the
statistical evidence.

## What they say

Russian with word breaks and the contributor's emendations: `contributor_reading.md`; English: `translation.md`.

- Nr 451, Krassin to Chicherin, 30 May 1921 (repeated 14 June): the Berlin trade representation works normally and is
  well spoken of by business circles and the Auswärtiges Amt; from talks with Lutovinov and Stomonyakov, the auditing
  commission has found rich material that shows the previous period of the Berlin representation in a very bad light;
  send Kulyabko to Berlin at once, the visa to be given by Stähler under the agreement; take no decisions before the
  commission's report, or the traces will be covered; Lutovinov and Stomonyakov will report in Moscow after the audit.
- Nr 523, Lutovinov to Chicherin for Litvinov, copies to Chicherin, Molotov and Shlyapnikov, 14 June 1921: he finds
  the position given to Kopp in Berlin inadmissible; Kopp says the Narkomindel has decided to keep him in Berlin as
  polpred; if so, Lutovinov protests against the appointment before the audit ends, asks to whom he should hand over,
  and will hand over to Brodovsky in a number of hours.

## Prior work

None found by the contributor (`contributor_prior_check.md`, 10 Nov 2026: this ledger at c59841baa, its issues and
pull requests, GitHub code search, Cryptiana, wenmi, Tiltman's "Experiences 1920-1939", Chernoperov's article on Kopp,
web searches in Russian and English). Not read by him or here: Sovetsko-germanskie otnosheniya vol. 2 (1971), DVP SSSR
vol. IV, Bol'shevistskoe rukovodstvo. Perepiska 1912-1927, TNA HW 12, NARA RG 457 6707N. The plaintext may be in print
there. The project's own notes on the file (`kopp1921`) had not read any figure message.

## Read share over cipher words only (16 Nov 2026)

README Conventions now count the read share over words, holes by words, sure words only, and a letter corrected in a
rebuilt key is a hole. Both messages are wholly cipher, so nothing had to be separated. The old figures (0.982 for
Nr 451, 0.969 for Nr 523, 0.978 together) were the contributor's counts of digit pairs, which are letters, not words.
Counted by hand on the contributor's word breaks in `translation.md` (the Russian of each message; the [ ] marks are
the holes):

- Nr 451: 109 words, 14 holes, **95 read, 0.982 -> 0.872**. Holes: seven words on the off-table pairs ([28] three
  times, [77] twice, [91], [14]) and seven with a wrong, empty or unknown letter (то[ф]гого, все[м], бога[]ыи,
  ревизионо[з], ревизионо[н], высл[50]ть, до[54]лада).
- Nr 523: 47 words, 6 holes, **41 read, 0.969 -> 0.872**. Holes: the numbers [16] and [76][53][18] (one word) and four
  words with a wrong letter (опре[о]эленоэ, п[д]ложениэ, окон[ю]ания, ко[у]у).
- Both documents are under 95%, so the class goes **read -> read in part** (extent partial); fraction_read 0.978 ->
  0.872 (136 of 156 words). The key stays recovered; the text builds sentences throughout (grade A, unchanged).
- Measure declaration: none possible. `translation.md` holds both messages and the English translation in one file, and
  the tool counts it whole (0.913, not split); the hand count is the figure of record.

## 11 Nov 2026: the contributor's follow-up on the open points (issue #370, after close)

Harumi-Matsuba, comment of 11 Nov 2026 on https://github.com/dbourdeau/cyphersolver/issues/370 (`docs/OPEN.en.md` of
`soviet1921-public`; `contributor_open.md` here refreshed from it on 1 Dec 2026, taken from the repository's main branch
because the comment cites no commit; the change is two additions, the note on [16] and the section "Printed editions")
[contributor's report, not checked here]:

- The numbers in Nr 523: the heading is "FUNKSPRUCH Nr 523 VOM 14 JUNI 1921" (frame 0432), so "письмо [16] июня" cannot be
  the plain number 16. Reading 1x as the digit x gives "letter of 6 June", which fits, but the only other pair of that form
  is [18] in "через [76][53][18] часов", so it cannot be checked. Not settled.
- Pairs outside the table (28, 77, 91, 14): no new material.
- Soviet editions: *Dokumenty vneshnei politiki SSSR* vol. 4 (1921; 1960) is held on paper by the National Diet Library,
  Japan; no digitised copy was found, so whether these texts are printed is not known. *Bol'shevistskoe rukovodstvo.
  Perepiska 1912-1927* (1996): catalogue record only; *Sovetsko-germanskie otnosheniia* (1971): no holding found. Lenin's
  letter to Lutovinov of 30 May 1921 ("Kopp was removed, Stomonyakov has remained") and his note of June 1921 fit the
  persons and the dispute of both messages, but they are not the plaintext.
- Human check of the images: not done; it needs a person. An AI reader checked Nr 523 in full and 285 digits of Nr 451 (issue #1919).

## Transcription doubts

- 006?039303 (1267 lower block, line 5) - read: 006?0 39303, checked: image, decode, transcription. A heavy overstrike joins the groups. No digit supplied. Typed I in the numeric runs is taken as 1.
- Nr 451 digit 182 and Nr 523 group 5 - read: 5 and 00606 as published, checked: image, decode, transcription. See the original reports above and issue #1919 for the extent of the image checks. No new transcription of either message here.

## Remaining gaps

- Extent of the opening and row positions in 1267_02 - blocker: too-short. Neither adjacent frame completes the dotted start.
- Fourth digit of 006?0 - blocker: illegible. The stroke is obscured.
- 56, 28, 50 and 23 in 1267_02 - blocker: open-codes. No context long enough to value them.

- Pairs 16 (Nr 523, the day of the letter) and 76 53 18 (Nr 523, a number of hours) - blocker: too-short; numbers occur once each in two messages, no way to fix how digits are written (the contributor, 11 Nov 2026: 1x = digit x would give "letter of 6 June", which fits the heading of 14 June, but no second pair can test it)
- Pairs 28 (three times, read комисс from context), 77 (twice, раб), 91 (once, ц) and 14 (once, taken as an error for 94 д) in Nr 451 - blocker: too-short; outside the 5 x 6 table, values from context only, the third fragment repeats [28]ии without establishing a stem
- Eleven single wrong letters (Nr 451: то[ф]гого, все[м], бога[]ыи, ревизионо[з], ревизионо[н], высл[50]ть, до[54]лада; Nr 523: опре[о]эленоэ, п[д]ложениэ, окон[ю]ания, ко[у]у) - blocker: illegible; sending or interception errors on the typed sheet, two readers agree on the digits, one (высл[50]ть) is overstruck
- A human check of the transcription against the NARA frame images (the remaining 1,315 digits of Nr 451; Nr 523 and the first 285 digits of Nr 451 were checked by an AI reader, no person) - blocker: needs-physical-access; the NARA catalogue is not reachable from the project
- Printed Soviet editions (Sovetsko-germanskie otnosheniya vol. 2, DVP SSSR IV) and HW 12 / RG 457 for a calibration text - blocker: needs-physical-access; the other editions and archival parallels remain unchecked. DVP IV documents 109–111 checked for 1267_02

## Escalation

For 1267_02 the search included adjacent frames, OCR runs of three groups in rolls 40–48, the cover and signatures, the published table, DVP IV for 2 June and all surviving row arrangements in the stated range. See PRIOR_ART.md for print limits. The earlier checklist below concerns the two roll 43 messages.

- [x] siblings: the contributor checked the OCR of M316 rolls 40-48 for a number word before the groups and alternating high/low columns; only these two messages were found. Kopp's Nr 417 table and the SWET traffic are other systems (kopp1921)
- [x] clear-pages: Bristol's covering despatch No. 153 (041-0871/0872) read for kopp1921; no decipherment in the file
- [x] known-keys: not needed, the table reads both messages; it is not one of the transposition keys of lejava1921 or voikov1921
- [x] print: contributor's search (`contributor_prior_check.md`); the Soviet document editions could not be read, recorded above
- [x] key-rebuild: the table was recovered by annealing on Nr 451 and confirmed on Nr 523; the off-table pairs were tried from context
- [n/a] retry: the whole of both texts has been decrypted with the full table; what is open is numbers, off-table pairs seen once or twice, and single garbled letters

## Files

| File | Content |
|---|---|
| `ciphertext_451.txt`, `ciphertext_523.txt` | the contributor's transcriptions, five-digit groups |
| `key.tsv` | the table, with the off-table pairs and their context values |
| `reading_451.tsv`, `reading_523.tsv` | the contributor's reading pair by pair, read/open |
| `decryption_451.txt`, `decryption_523.txt` | the project's re-decryption (`verify.py --write`) |
| `translation.md` | Russian reading and English translation of both messages |
| `contributor_*.md` | the contributor's README, method, reading, open points, prior-art search and sources |
| `verify.py`, `VERIFICATION.md` | the project's re-check |
| `profile.json` | the target profile |
