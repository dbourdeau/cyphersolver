# Independent reading of Crawford's coded letter (catalogue 652), Brice Dudout

Status: read in part (Brice Dudout; recounted 5 Nov 2026 under the strict 95% rule: 1,205 of 1,371 code groups read = 87.9%; the 125 groups read by sense no longer count, 1,330 = 97.0% with them; 41 unread).

Made on 27 Oct 2026 independently of WAINUT's reading in this folder. Write-up:
https://bdudout.github.io/europe-chiffree/en/documents.html#crawford-1813

## Correction, 5 Nov 2026 (issue #203, Andrew Beling)

The date groups are **952 959 952 954**, not 932 939 932 954: on M34 roll 17 frame 0027 the second digit of the first three
is the 5 of 954, and the key sheet (M97 roll 13 frame 1057) prints 951-960 = 0-9, so 952 = 1, 959 = 8. The overlay entries
932 = 1 and 939 = 8 are replaced by 952 = 1 and 959 = 8 (grade E, the key sheet). Four values were 8/0 slips of table
values: on Despatch No. 4 (frame 0031) the groups under "will", "unless" and "for" are 1186, 482 and 981, so 1106, 402 and
901 are removed and the transcription reads 1186 (2x), 482 (1x) and 981? (3x, marked doubtful); 580 = was is removed and
the five groups read 500? (marked doubtful: on frame 0032 the middle digit is a tick-topped o that cannot be told from 0
at the size viewed). The 1,205 / 87.9% / 97.0% counts above predate this correction and were not recomputed; each
changed group already had a word, so the readings and the unread count are unchanged. Not checked group by group: the 981?
and 500? instances on frames 0028-0029.

## Same letter, but which date?

WAINUT's notes date the letter on frames 0027-0029 to 3 Sept 1813 (No. 1, private). We read it as the letter of
**15 August 1813**:

- the legation's register of despatches (image 0005) records despatch no. 3, sent to Nantes on 19 August 1813, as
  "No 1 Letter from Minister to Secretary of State Aug. 15th 1813 in cypher" with a "Secret convention with the
  French Government in cypher";
- the letter opens in code with "Paris ‹336› Au[gust] 1813" (the day group 336 is unread);
- it mentions the service at the cathedral (15 August is Napoleon's feast day) and "the Campaign, which will
  probably recommence tomorrow" (the Pläswitz armistice ran out on 16-17 August).

The despatch of 3 September 1813 (no. 4, images 0031-0032) is a different one: it carries a contemporary
interlinear decipherment, which we used only to validate the code (below).

## Reading

1,371 code groups, 1,330 read (97.0%), 125 of them by sense (without these: 87.9%); 41 remain unread and are marked. Before reading, the code was validated on two portions of another Crawford despatch (3 September 1813) that carries a contemporary interlinear decipherment: 85.8% and 91.1% of the table values agree, against 2–3% for a table with shuffled values.

Files: `transcription.txt` (all 1370 groups, page by page), `decryption.txt` (jqa table + `overlay.tsv`, each
overlay value graded and justified), `reading.md` (established text; English, so no translation).

## Notes

- 15 August 1813 was the feast of Saint Napoleon: hence the service at the cathedral and the tickets handed out by Warden. The armistice of Pläswitz expired on 16–17 August; the “Campaign” (Dresden, Leipzig) did resume the day after the letter.
- Bassano at Dresden: Bassano’s note of 1 August, dated at Dresden, and Crawford’s first letter of 15 August were printed in 1814 (American State Papers, Foreign Relations III, no. 262); the cipher letter was not. The decoded “dated at Dresden on the first” agrees with the printed note.
- David Bailie Warden, consul at Paris, had acted as chargé d’affaires after Barlow’s death (December 1812); Crawford removed him in 1814.
- The Russian mediation: Albert Gallatin and James Bayard had been at St Petersburg since July 1813 for the mediation Alexander I offered between the United States and Great Britain.
- The plan of indemnities and the “secret convention”: the legation register (image 0005) sends with this letter a “Secret convention with the French Government in cypher”, which is not beside the letter on the microfilm. (Found on 26 Dec 2026 by Joshua Farrow, issue #4124, on frames 0213-0214 of the same roll: `../enclosure6/`.) Crawford reports that Barlow had arranged with capitalists to take up the import licences and advance a percentage for the fund of indemnities for seized American ships.
- The code: one group serves as a full stop (1264); the contemporary decipherer never writes it above the other despatches. The digits of the date have their own groups (932 = 1, 939 = 8, 954 = 3). Crawford leaves single words in clear (“sapient Editors”, “silly”, “when I left Washington”) and sometimes picks the wrong syllable: readings by sense are marked.

## Method

Method: (1) protocol written before any computation; Daniel Bourdeau’s table frozen (SHA-256); (2) validation on two portions of despatch no. 4 of 3 September 1813 (images 0031–0032), whose contemporary interlinear decipherment serves as the witness: 194/226 and 224/246 values agree, against a 99th percentile of 0.027 and 0.020 for the same table with shuffled values; (3) transcription of the 1,371 groups of the letter of 15 August, then reading; a few values added from the interlinear decipherments of the same volume (1264 = full stop, 1323 = been, 580 = was…), the others by sense and marked.

## Crawford's second code (16 Nov 2026)

Crawford's other 1813 numbering (the = 285, of = 76, Emperor = 1516; frames 0035, 0056, 0070) is the JQA code with its
blocks of 100 reversed (morris1813's map), not WE025: see `second_code/README.md` (0.890 against the interlinear,
shuffles at most 0.090; WE025 0.046).
