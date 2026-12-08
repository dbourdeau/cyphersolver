# Ludendorff → German military attaché Stockholm, 26 July 1918 (catalogue 3413; in catalogue 656 until 7 Dec 2026)

Status: read. Deciphered by Craig Vander Galien (transposition key, recovered from the ciphertext) and George Lasry
(the SBi code book and the full reading), 7 December 2026, in the military attaché code SBi. 165 of 171 code groups
have a value; six are open. Key: the transposition is recovered in full; the code book lacks the lines of the six groups.
What this project added: the transcription of 2 Nov 2026, which, with Craig's key and Lasry's seven emendations, gives
every one of Lasry's 171 code groups (below), and the filing of the result.

Until 7 Dec 2026 this folder also held five Berlin telegrams to the Legation and Consulate-General in Stockholm of 22
and 26 July 1918, kept together with w791 only because nothing told them apart statistically. The SBi key does not read
them, so under one key, one entry they were split off on 7 Dec 2026 into `targets/legation1918/`, which keeps catalogue 656
for the part still open.

## The document

NARA RG 59, M367 roll 141 frame 1264, an enclosure of Stockholm despatch 1426: a copy the US Legation in Stockholm obtained
of a German telegram, re-cabled from Christiania (roll 108 ff. 0705–09, 763.72/11668). Stockholm 2952 reports "number nine
to German Military Attache ... signed Ludendorff". `transcription.txt` has every group.

Header: "SSD GRHQU S M POL ABT BEFSTOHL 26/7", "Sehr dringend", to "DEUTSCHER MIL ATT STOCKHOLM", "5 Teile". GRHQU is the
Grosses Hauptquartier. Each part is headed "teil / urachi / n gruppen / 26 7"; the declared counts are 39, 30, 38, 31, 33
(171), and our transcription has 39, 30, 37, 31, 33 (170), with four struck groups in part 3. It ends in clear
"nr 34298 p roem 4 Ludendorff" (the copy spells it "Lundendorff"; seen on the frame 7 Dec 2026).

2 Dec 2026 (decision by Daniel Bourdeau, issue #1161 follow-up): w791 is also catalogue 3413, imported from Lasry's WWI
Cipher Repository (frame 1264, then "unidentified"); counted: false as the same telegram as catalogue 656.

## How it was deciphered (7 Dec 2026)

**The code.** SBi is the variant of the German military attaché Satzbuch used from July to October 1918, described and
reconstructed by George Lasry on the WWI Cipher Repository (https://www.ww1ciphers.com/code/sbi): the pages of the main
Satzbuch are split into four interleaved groups with new page numbers, and the digits of each block go through a columnar
transposition of 16, 20, 21 or 22 columns. Five other SBi telegrams of July–October 1918, Berlin to Stockholm, are on the
repository from the Politisches Archiv (RZ 201).

**The key: Craig Vander Galien.** In an email to George Lasry of 7 Dec 2026, Craig wrote that
"urachi", the word in each part's heading, fits SBi as its indicator, and that the day's transposition is a 22-column key
read in the order 3 12 7 17 21 15 2 9 14 19 0 4 20 13 8 1 11 18 10 5 16 6. By his account he fitted it on parts 1 and 4,
checked it on parts 2, 3 and 5 (held-out groups fall mostly on known SBi pages; each part ends on Punkt, Alinea or Schluss),
and found the same order in a separate re-derivation from parts 1 and 4. With the SBi entries published on the repository
he read 66 of the 171 groups. He works with AI-assisted tools. His PDF and CSV were not sent to this project; the email reached it
quoted in Lasry's reply.

**The reading: George Lasry.** Lasry looked up the rest in the main Satzbuch and published the reading the same day, crediting
Craig as the primary solver: "Modern decryption by Craig Vander Galien and George Lasry, 7 December 2026", assignment
coverage 165 of 171 (https://www.ww1ciphers.com/message/nara-rg59-m367-r141-1264-sbi). He asked by email that cyphersolver
mark it deciphered and credit Craig.

**The check here (7 Dec 2026).** `decode.py` takes our transcription of 2 Nov 2026, applies Lasry's seven emendations and
his restored 38th group of part 3 (`key.txt`), and puts each part through Craig's key. All 171 code groups come out equal,
position by position, to the groups of Lasry's decode. Our transcription was made a month before the key, by a different
hand, so this confirms the key and the transcription together; it does not check the code book values, which are Lasry's.
`sbi_groups.tsv` carries the values as he gives them; `decryption.txt` is `decode.py`'s output, `reading.txt` the reading
as sentences, `translation.txt` our English translation.

What it says: the aim of the operation was to bleed the enemy and, by taking Reims, to achieve a second aim; the second has
failed, the first has been reached; the enemy will now break off his costly attacks, a German frontal attack would cost as
much, so to draw the enemy on the troops will let go of a position in the coming night, saving strength and shortening
communications. Lasry notes that the date is the German retreat from the Marne salient in the night of 26 to 27 July 1918.

## What was measured before the key (2 Nov 2026)

`../stockholm1918/work/kappa.py`, `addsearch.py`, `slider.py`, `family.py`; these runs covered all six telegrams of the
old folder.

- **Flat figures.** Index of coincidence per column 1.01, 1.04, 1.02, 1.06, 1.01. The transposition explains this: it moves
  the digits of the code groups across the five positions.
- **Repeats.** 71903 twice in part 1, seven apart. They are transmitted groups, cut across the transposed digits, so
  the repeat is a coincidence and says nothing about the code.
- **No reused additive** at any offset (1,575 tests across the six telegrams), and **no German code printed in Mendelsohn
  1937** fits (13040, 5950, 26040, 18470, 12444, 1777, 2310, the Verkehrsbuch, slider no. 1). Right: SBi is not in
  Mendelsohn, and there is no additive.
- **A figure bias** (digit counts 93, 79, 98, 86, 65, 67, 95, 68, 112, 67, chi-squared 28.9 on 9 degrees) was left open; it
  is the code's own digit distribution, which a transposition keeps.

The system was left undetermined; what was missed was a transposed code, which the flat columns allowed.

## Transcription doubts

Each looked at on 7 Dec 2026 in the NARA scan of frame 1264 at full resolution (M367_Roll141-1264.jpg, 4560 x 4856), with
no overlay; the decode is the check that settles them.

- 5776 (part 3, group 17) - read: 57756; checked: image, decode, transcription; four figures on the frame, clearly typed;
  Lasry's reading; with it and the others below, part 3 decodes to his groups.
- 2108 80338? (part 3, groups 31-32) - read: 21080 80388; checked: image, decode, transcription; the frame has "2108 803388",
  ten figures split 4 + 6 (our transcription had 80338?); Lasry reads 21080 80388, which is not a plain recut (that
  would be 21088 03388) but a correction of three figures; with it the part decodes to his groups, in sense. The emendation
  is his, from the decode.
- 51482 (part 4, group 19) - read: 51432; checked: image, decode, transcription; the fourth figure is a 3 and an 8 typed on
  each other; with 51432 the part's eighth code group is 36009 (und), with
  51482 it is 86009, which is not his group.
- 2632, 6730 (part 5, groups 19 and 28) - read: 22632, 67030; checked: image, decode, transcription; four figures each on
  the frame, clearly typed.
- 76612? (part 5, group 32) - read: 71612; checked: image, decode, transcription; the frame has "7w", an overtyped figure,
  then "612"; 71612 in the Christiania relay per Lasry, and it decodes.
- 38th group of part 3 - read: 44103 (restored); checked: image, decode; the frame has 37 groups before "4 teil" (preceded
  by an overtyped "42"), four more struck out; Lasry restores the last four figures from the readings Angriff-E, grösste-N,
  ver and ein-stellt, and the first from fürchten after für.

## w791: SBi, from #1446

8 Dec 2026, review of PR #1459. Craig Vander Galien (issue #1446) identified w791 as SBi (repaginated Satzbuch, indicator urachi; Lasry and Lang-Valchs, ww1ciphers.com/code/sbi) under a 22-column daily transposition, order 3 12 7 17 21 15 2 9 14 19 0 4 20 13 8 1 11 18 10 5 16 6. George Lasry's German and English reading is on ww1ciphers.com (7 Dec 2026; 165 of 171 groups assigned): the operation was to inflict bloody losses and to reach a second aim; the first succeeded, the second did not, and the troops disengage the coming night. No reading existed before 7 Dec 2026 that we found, so the reading below is taken from an existing decipherment (the reading sentences here were built from Lasry's code values). Craig's key was fitted on parts 1 and 4 and tested on parts 2, 3 and 5.

Replay (`w791_replay.tsv`, `w791_part3_alignment.tsv`, as supplied by Craig):

- On Lasry's repaired wire groups the transposition gives the transmitted digit positions of all 171 groups, and the SBi values the table gives are the digits at those positions: 171 of 171.
- On our own 170 groups, 8 wire groups differ from Lasry's (3.16 5776, 3.30 2108, 3.31 80338, 4.19 51482, 5.19 2632, 5.28 6730, 5.32 76612, and the absent 38th group of part 3, restored by Lasry as 44103). 35 values touch one of them; 6 are unassigned (1.27, 1.30, 1.37, 1.38, 3.9, 5.15). 131 of 171 (76.6%) rest on groups we hold unchanged and an assigned value.
- 165 of 171 are assigned in the table (96.5%). Replay of 8 Dec 2026 (PR #1459 review) found only 66 carrying a German gloss in the PR table; the reading built as sentences from the decode the day before (`reading.txt`, `translation.txt`) is what the read share above rests on. The 131 of 171 figure counts only values resting on groups we hold unchanged and is not the read share.
- Not checked: the SBi code values are Lasry's and are not in this repository; ww1ciphers.com was not reached. The glosses marked "prior reference match" come from published SBi entries, those marked "Lasry" from his reading.
- Open for w791: the six unassigned groups and the two doubtful values (the code book entries are not in print for them); our readings of the eight differing frame groups are settled by Lasry's emendations, checked against the frame on 7 Dec 2026.

Credit: Craig Vander Galien for the identification and the transposition; George Lasry for the reading.

## Remaining gaps

- Six code groups, 81866, 79439, 91352, 66160 (part 1), 85481 (part 3), 54678 (part 5) - blocker: no-key-material; their
  lines are not in the reconstructed Satzbuch (79439 and 54678 have no place in the page table), and each occurs once
- Two doubtful values, 87101 "entspricht" (read entsprechenden; Lasry: entstandenen) and 01785 "Nr." (read nun) - blocker: no-key-material; the code book gives these values and context does not settle a better one

## Escalation

- [x] siblings: the five other SBi telegrams on the repository (PA AA RZ 201, July–October 1918) were searched on 7 Dec 2026 (their decodes on the repository, 391 groups): none of the six open groups or the two doubtful ones occurs in them. The five Berlin telegrams once in this folder do not read with this key (legation1918)
- [x] clear-pages: despatch 1426 and the Christiania cable viewed on 2 Nov 2026; no decode or paraphrase
- [x] known-keys: the SBi code book (Lasry) and Craig's key of the day applied
- [x] print: Mendelsohn 1937 has no SBi; Lasry's repository is the only source of the code book
- [n/a] key-rebuild: the code book is Lasry's reconstruction; the six open lines need its source pages, not more of this telegram
- [n/a] retry: every group has been run through the key; the two doubtful values are context readings

## Sources

- NARA RG 59, M367: [roll 141](https://catalog.archives.gov/id/27158076) f. 1264, [roll 108](https://catalog.archives.gov/id/27128808)
  ff. 0705–09 (cable copy).
- G. Lasry, The WWI Cipher Repository: [SBi](https://www.ww1ciphers.com/code/sbi);
  [NARA, RG 59, M367, roll 141, frame 1264, July 26, 1918](https://www.ww1ciphers.com/message/nara-rg59-m367-r141-1264-sbi),
  decryption by Craig Vander Galien and George Lasry, 7 Dec 2026 (read 7 Dec 2026).
- Craig Vander Galien to George Lasry, email of 7 Dec 2026, quoted in Lasry's reply of the same day to Craig and Daniel Bourdeau.
- C. J. Mendelsohn, *Studies in German Diplomatic Codes Employed during the World War* (War Department, 1937),
  [Internet Archive](https://archive.org/details/41784749082377).

