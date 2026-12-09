# 1862 code words from the Official Records (6 Dec 2026)

Contributed by Brandon Murphy - zoomequipd, working with Claude. Nothing in the earlier files of this
target is changed; this folder stands beside them.

## What this is

The 1862 ledgers give the telegrams with the code words left in, and the key for 1862 is not in the Eckert
papers. Many of the same telegrams are printed in clear in the Official Records. `or_align.py` finds each
ledger telegram in the printed volumes, aligns the two texts word by word, and collects the places where a
single ledger word stands against other printed words between two stretches that agree. Those places give
"code word = meaning", with a count of the telegrams behind each. A telegram is counted by its place in
print, so that a telegram copied into two ledgers counts once.

William Echols did this by hand for eleven words (`../key_1862_echols.tsv`). This is the same method run
over mssEC 01, 02, 03 and 15. His eleven values were not fed in; all eleven come out again.

## Files

| file | what it holds |
|---|---|
| `or_align.py` | matching, key building, scoring; standard library only |
| `key_1862_build_frozen.tsv` | the key built from the build days only, frozen before testing and kept as tested: 124 entries, 60 of them on two or more telegrams. Its counts are by ledger entry and so include copies; counted by place in print, 56 |
| `key_1862_all_days.tsv` | the same with the test telegrams added afterwards, counted by place in print: 156 entries, 68 on two or more telegrams (37 in A, 31 in E), 88 on one. The additions are not tested |
| `key_1862_with_mssEC24.tsv` | **the fullest table**: all of the above plus mssEC 24, added after test 3: 212 entries, 88 on two or more telegrams (37 in A, 51 in E), 124 on one. Here two witnesses that share the words around the place are one telegram, so a telegram copied into two ledgers or printed in two volumes counts once |
| `decoded/mssEC15_applied.txt` | mssEC 15 (War Department, Sent, Feb-Jul 1862) with the fullest table's meanings in square brackets after the code words; 306 telegrams, 1,115 words marked |
| `round2.py` | test 3, the addition of mssEC 24, the stricter count, and the applied text; imports `or_align.py` |
| `test1_*.txt`, `test2_*.txt`, `test3_mssEC24.txt` | output of the three tests, with the places that did not agree |
| `SHA256SUMS` | checksums of the files above |

Columns of the key tables: filling (A or E, below); code word; meaning as printed; number of telegrams; number of places; how often the same word stands unchanged in the print (an ordinary word, not a
code word, if high); other printed words found against it; ledgers and months.

## Two fillings

One word can have two meanings. Alden is Halleck in fourteen telegrams of filling A and Banks in eight of
filling E; Camden is Thomas, then Banks; widow is reinforcements, then telegraph. On the build days the
division is this, and the rule was fixed before testing:

- **A**: every telegram of February and March 1862, and after March the telegrams printed in the western
  volumes (series I vols 7, 8, 10, 16, 17, 52).
- **E**: telegrams from April 1862 on printed in the eastern volumes (5, 11, 12, 51) or in series III.

This agrees with Plum, *The Military Telegraph during the Civil War* (1882), vol. 1, pp. 47-48: ciphers
No. 6 and 7 carried Buell's and Halleck's operations up to Corinth, and "in the East, department ciphers
were used which ... differed mainly in routes and arbitraries". Plum does not print the lists.

A and E are labels of this folder, not names from the sources. E may hold more than one department cipher:
Arno and Camden have two meanings inside it. That is not resolved.

## How far it is checked

The telegrams were divided before any text was read: ledger date on a day of the month divisible by 5 =
held out; other dated telegrams = build; undated = neither. The key was frozen and hashed, then scored.

| test | telegrams found in print | entries used | places | agree | shuffled keys, best of 100 | bar 0.85 |
|---|---|---|---|---|---|---|
| 1, held-out days | 143 of 210 | all 124 | 293 | 0.669 | 0.078 | not met |
| 1, held-out days | 143 of 210 | 60 on two or more telegrams | 262 | 0.706 | 0.156 | not met |
| 2, undated telegrams | 12 of 21 | 60 on two or more telegrams | 17 | 0.706 | 0.235 | too few places (under 20); not met |
| 2, undated telegrams | 12 of 21 | all 124 | 33 | 0.818 | 0.242 | not met |
| 3, mssEC 24, copies removed | 36 of 163 units | 25 E entries on two or more | 47 | 0.830 | 0.319 | not met (39 hits; 40 needed) |
| 3, mssEC 24, copies removed | 36 of 163 units | all 55 E entries | 65 | 0.677 | 0.200 | not met |

In test 3 copies were removed by their place in print (58 of 94). Checked afterwards by the text itself,
2 of the 36 units kept still overlap a telegram of the four ledgers. Not rescored.

**None of the three tests met the bar set beforehand.** The freezes were made locally (hashes in
`../WORKLOG.md`) and were not posted to the project's freeze registry (issue #1023) before the runs, so by
CONTRIBUTING.md they are notices, not verified freezes. Test 3 was run on a ledger not used before
(mssEC 24, Fort Monroe), with its rule written down first and a stricter way of scoring: the key's meanings
are put into the telegram and must then line up with the print. What can be said:

- **Entries on two or more telegrams agree with the print in 0.71 to 0.83 of places; entries on one
  telegram in about one place in three** (11 of 31 in test 1, 5 of 18 in test 3). A single-telegram entry
  is a candidate, no more.
- Of the eight misses of test 3, seen afterwards: two are the key's meaning broken by OCR ("McDow ell",
  "Eich mond"), two are Eagle against "Fortress Monroe" where the key has "Fort Monroe", three are in
  address lines the print does not give, and one is a real disagreement (Merlin = Virginia in the key,
  "New York" in the print, mssEC 24 p. [80]).

- The key agrees with the print far more often than a shuffled key does, in both tests.
- All 41 entries (of the 60) that occur in the held-out telegrams agree with the print at least once there.
- Most misses of test 1 are the scoring rule, seen afterwards: 61 of the 77 are places where the printed
  stretch is longer than the 12 words the rule searches and does hold the key's meaning, 54 of them in the
  address or the signature, where the print has a heading and a signature block in another order. Counting
  them would give 0.94. That figure is from a rule chosen after the result and is not a test result.
- Test 2 searched 40 words and still fell short, on few places. One of its misses is a telegram to Halleck
  at Corinth that is printed in an eastern volume: the rule put it in E (Alden = Banks) though it is western
  traffic, where Alden = Halleck fits. The volume is an imperfect guide to the filling. The other Alden miss
  (21 July) and the Lather miss (the printed stretch found is "James") are not explained.
- **The split leaks.** The 643 ledger telegrams found in print are 518 different printed telegrams: some
  were copied into two ledgers. 16 of the 143 held-out telegrams found in print, and 4 of the 12 undated
  ones, are copies of a telegram that is also in the build part. The tests are to that extent not
  independent of the key.
- Coverage, promised in the test plan, cannot be measured without knowing every code word. As a stand-in:
  of 147 held-out places where one ledger word stands against other printed words, 99 (0.67) have a value
  in the frozen key.
- Places that look like real disagreements are listed in the test files and are not explained.

So an entry stands on its own count of telegrams, and that count is of printed telegrams. Entries on one telegram are candidates only. No entry is
offered as certain.

## The applied text

`decoded/mssEC15_applied.txt` is the ledger text (the Huntington volunteers' transcription, line for line) with
the meaning added after each code word the table knows. It is not an edited reading: code words the table
does not know stand unmarked, and so do the commencement and null words.

- `Word[meaning]`: entry on two or more telegrams (930 marks).
- `Word[meaning ?]`: entry on one telegram (185 marks with a question mark of any kind). Some of these
  are ordinary words taken for code words, for example "posted".
- A telegram of February or March is filling A (210 telegrams with those decided by the next rule). Later
  telegrams take the filling whose own words occur more often in them (E: 64). Where that does not decide
  (32 telegrams), a word with two meanings is given as `Word[A: x / E: y ?]`.
- That choice was checked on the 69 telegrams of mssEC 15 after March that are in print, where the printed
  volume gives the filling independently: the two agree in 50, differ in 3, and 16 are undecided.

A sample, 16 February 1862, Lincoln to Halleck: "Alden[halleck] you have fort Donelson safe unless
Borman[grant ?] shall be overwhelmed from outside ... energy and skill of yourself and Alvord[buell] acting
in full cooperation Saffron[columbus] will not get at Bormen[grant ?] but the force from Sermon[bowling
green] will".

## Not done

- mssEC 22 and the ledgers from August 1862 on (mssEC 04, 05) were harvested but not read or matched.
- mssEC 24 was matched (test 3, then added to the key) but no applied text was made for it, and whether
  Fort Monroe used filling E throughout is not shown.
- Rampant and Rampart both stand for "enemy" in the table. On the image the two places of mssEC 24 that
  were looked at read "rampant" (see "Transcription doubts" in `../NOTES.md`), so they are one code word.
  The table is left as the script wrote it from the transcription.
- The first words (commencement words) and the null words are not looked at.
- Code words that stand next to another unknown code word, or at the edge of a telegram, are mostly missed.
- The printed texts are OCR; a meaning such as "re-enforcements" is given in modern spelling, and the
  printed variants are in the table.
- About a third of the telegrams were not found in the volumes used.
- Print searched for a list of the 1862 arbitraries: Plum 1882 (both volumes; none, and the words occur
  in his lists only with other meanings) and Bates, *Lincoln in the Telegraph Office*, 1907 (none of 17
  of the words occurs). Not searched: Cryptiana, O'Brien, manuscript keys outside the Eckert papers. So
  "not in Plum or Bates" is what is established, not "never printed".

## Running it

    python ../harvest.py 6796 3820 2129 5126        # the four ledgers into ../data/items (git-ignored)
    python or_align.py match ../data/items PRINT build > m1.json
    python or_align.py key m1.json > key1.tsv
    python or_align.py match ../data/items PRINT build key1.tsv > m2.json
    python or_align.py key m1.json m2.json > key2.tsv
    python or_align.py match ../data/items PRINT build key2.tsv > m3.json
    python or_align.py key m1.json m2.json m3.json > key.tsv
    python or_align.py match ../data/items PRINT held > held.json
    python or_align.py score held.json key_1862_build_frozen.tsv 2
    python or_align.py match ../data/items PRINT undated > undated.json
    python or_align.py score undated.json key_1862_build_frozen.tsv 2 40
    python ../harvest.py 2230                       # mssEC 24
    python round2.py test3 ../data/items PRINT key_1862_build_frozen.tsv m1.json held.json undated.json
    python round2.py match24 ../data/items PRINT > m24.json
    python round2.py key m1.json m2.json m3.json held.json undated.json m24.json > key_1862_with_mssEC24.tsv
    python round2.py apply ../data/items key_1862_with_mssEC24.tsv > decoded/mssEC15_applied.txt

PRINT is a folder of the plain-text files (`_djvu.txt`) of these archive.org scans, saved under these names:

| name | archive.org item | volume |
|---|---|---|
| OR_I_05.txt | warofrebellionco0005vari | ser. I vol. 5 |
| OR_I_07.txt | warofrebellionco0007vari | ser. I vol. 7 |
| OR_I_08.txt | warofrebellion08unit | ser. I vol. 8 |
| OR_I_10_1.txt | warofrebellion101unit | ser. I vol. 10 part 1 |
| OR_I_10_2.txt | warofrebellionco0010robe | ser. I vol. 10 part 2 |
| OR_I_11_1.txt | warofrebellion111unit | ser. I vol. 11 part 1 |
| OR_I_11_2.txt | warofrebellionco0011unit_d1c1 | ser. I vol. 11 part 2 |
| OR_I_11_3.txt | warofrebellionco0011robe_d1h1 | ser. I vol. 11 part 3 |
| OR_I_12_1.txt | warofrebellionco0012robe | ser. I vol. 12 part 1 |
| OR_I_12_3.txt | warofrebellion123unit | ser. I vol. 12 part 3 |
| OR_I_16_2.txt | warofrebellion011602rootrich | ser. I vol. 16 part 2 |
| OR_I_17_2.txt | warofrebellion011702rootrich | ser. I vol. 17 part 2 |
| OR_I_51_1.txt | warofrebellion511unit | ser. I vol. 51 part 1 |
| OR_I_52_1.txt | warofrebellion015201rootrich | ser. I vol. 52 part 1 |
| OR_III_02.txt | warofrebellion0302rootrich | ser. III vol. 2 |
| OR_I_18.txt | warofrebellion0118rootrich | ser. I vol. 18 (added for test 3) |

The frozen key was written by the script as it stood before three changes made after the tests: the span
cap made a parameter and the "undated" part added (for test 2); a doubled word removed from the display
of meanings; telegrams counted by place in print. Run today, the build steps give the same 124 entries
with the same meanings but for the doubled word in two lines, and lower counts where a telegram has a copy.

No images are committed here. `decoded/mssEC15_applied.txt` carries the Huntington Library volunteers'
transcription of mssEC 15 (also in `../transcription/mssEC15.txt`); the printed texts are not committed.
