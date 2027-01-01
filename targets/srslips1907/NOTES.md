# srslips1907: slips of the Socialist Revolutionary Party, December 1907

Status: in progress (read in part: 294 of 380 words of a list of names, addresses and passwords. State changed on 31 December 2026 after a comparison with George Lasry's reading. 77.4 % was under the 80 % then needed to write up a reading with workable gaps, so no page was made. Under the bar of 1 Jan 2027 it counts as read, and the write-up is still to be made.)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

IISG Amsterdam, Partija Socialistov-Revoljucionerov Archives, ARCH01038, inv. 743, images 92-97, 99-110, 130-139 (catalogue 11849). Scans: https://hdl.handle.net/10622/ARCH01038.743. No image is included here.

## Result
**Decoded, not read.** The key is recovered, but no share of the text is claimed as read. Strict agreement of two readings on a sample: 52.0 % (64 of 123 tokens). The first reader's own count, not confirmed: 85.6 % of the words sure (327 sure, 49 probable, 6 places not read, all slips). The slips list contacts by regiment, company and ship (Gaidamak, Vsadnik, Avrora, Rossiya, the yacht Shtandart), lodgings, and passwords with their answers.

## Cipher
Letters are swapped in pairs: а-я, б-в, г-х, д-т, е-о, ж-з, к-с, л-м, н-п, р-ф, ц-ч, ш-щ, ю-у. ы stands for и, і for ы. Greek letters γ, β, ζ, ω are nulls; β may also mark a final ъ. An apostrophe stands for й, a comma inside a word for ь. Full table: `key.tsv`.

## Figures (added 29 December 2026, issue #5175)
The figures are swapped in pairs like the letters: 1 = 7, 2 = 9, 3 = 5, 0 = 6, and 4 and 8 stay. Tarruck Wheeler found it. On image 131 the companies of one regiment stand as 7, 9, 5, 4, 3. If they simply run 1, 2, 3, 4, 5, the key follows. The contributor sees 0, 1, 8 on image 132, which go on with 6, 7, 8. Of all ways to write 1 to 8 with eight different figures, 1 in 208 is reciprocal (8,732 of 1,814,400; counted again in the review). 2 and 6 do not stand in the list; their values come from the pairs.

Two places were not used for the key. Image 135 has companies 5, 4, 0, 1, which become 3, 4, 6, 7. Image 108 has three days, 93 (Thursday), 57 (Wednesday), 7 (Thursday), which become 25, 31 and 1. That is right for October and November 1907, Old Style, and for a few other months. In the review 30 of the 9,496 reciprocal keys gave a possible calendar there; the contributor counts 58 by a rule that is not given in full.

So "7th regiment" on the slips is the 1st and "9th regiment" the 2nd. The figures, except list numbers and those of image 138 (blurred by the writing on the back, by the contributor), are in `figures.tsv`, as written and with the key. `decryption.txt` keeps them as written. The key was run on our transcription. The scans were not compared, because the IISG image server did not answer. **One place does not fit:** image 104, see Remaining gaps. The words do not change, and the slips stay decoded, not read.

## Test
The key was built on images 92, 93, 94 and 96 and frozen before the other slips were opened (`verification/`). On the 237 held-out words of four letters or more the mean trigram score is -2.916. The best of 2000 permuted keys gives -5.095.

## Second reading
The second reader is the same model as the first, working from the scans and `key.tsv` only (its notes quote about 15 plain words). The rule, with a random draw of images (seed 20261222), was hashed before any scan was opened. Images read: 107, 104, 131, 133, 101 (the repeat of 99), 92, 135.

| Second reading, sample | Value |
|---|---|
| Words sure and identical in both readings | 64 |
| Strict agreement, all 123 tokens (14 listed by reader 1 only) | 52.0 % |
| Same, on the 109 words both readers list | 58.7 % |
| Same, on the 72 words both call sure | 88.9 % |

This is far under the 95 % line, and the two readings support no share of the text as read: the slips are *decoded, not read*. Single names should not be quoted without a look at the scan. The 14 tokens are 13 one-letter labels, which reader 2 skipped, and one unread sign group.

Eight words are sure in both readings but differ (reader 1 / reader 2): печорин / печерин, шоссенной / шоссейной, чернышевск / чернишевск, гуревич / гурович (second place on image 131), команд / коман, бейков / бойков, активист / активисты, скатуден / скатудон. These were arbitrated after the comparison, by the second reader, on the scans. `decryption.txt` now gives the second form for these eight words and пятн. for a gap on image 104. (Чернышевский is the name meant; печерин may be Pecherin or Pechorin.) Forms still in dispute stay marked as doubtful, and count as gaps: {нет-ли} (first read петели, 104), {копысов} (копыков, 131), {заручевский} (скаручевский, 133), {тикумяки} (тискумеки) and {вержбицкий} (бержбицкий, 99). No rate or count was raised for any of this. `transcription.txt` is left as the first reader froze it. Word by word: `verification/second-reading-comparison.tsv`.

## Limits
- The freeze is local: a SHA-256 and a time on this machine, no outside time stamp.
- One reader (a model) made the full transcription and reading; the second reader, the same model, covered a sample. The transcription was made with the key known, so doubtful letters may lean towards the reading. No person has checked it.
- A first run of `decode.py` stopped on a missing corpus path before giving a score. One word on image 92, which is not held out, was then corrected in the transcription, and the measure was run once.
- After the measure: і = ы (frozen as и), comma = ь, N = null. у stands for ы in some words and for ю in others.
- The language model was trained on Wikisource texts that are not in the repository; `decode.py` takes their paths as arguments.
- The protocol's second count was not made as a separate held-out figure; the word counts above cover all slips.
- Surnames have no outside check. Ship names, streets and ordinary words carry the reading.

## Prior work
Catalogue entry 11849 had read two names. Nothing else found on 22 December 2026 (sources in `profile.json`). HCPortal cryptogram names (1,875) were searched too: nothing.

## Credit
Key of the letters and reading: Brice Dudout (PR #3176). Key of the figures: Tarruck Wheeler, with an AI model (issue #5175). The first two names: catalogue entry 11849.

## Remaining gaps
- Probable names and the 6 open places: a reader on the scans, best a person who reads Russian hands (workable).
- Image 104, "from 4-5": with the figure key it is "from 4 to 3". Either hours are in plain figures or the place is misread - blocker: workable; a look at the scan.
- Boat numbers on images 96 and 139 are not matched to known boats - blocker: workable.
- Images 132 and 139: three lines and one figure that the contributor of issue #5175 sees on the scans are not in `transcription.txt` - blocker: workable; the IISG image server did not answer on 29 December 2026, and reset every connection on 31 December 2026 (by script and in two browsers).

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [IISG, ARCH01038, inventory 743, names and addresses, December 1907](https://www.ww1ciphers.com/m/5305) (his count: 470 of 533 (deciphered)). State raised on this list: see the reading named in profile.json (words our key does not give letter for letter stay in brackets).
