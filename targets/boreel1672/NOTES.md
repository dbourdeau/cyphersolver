# Johan Boreel, Dutch ambassador in London, to the States General, May-June 1672 (Nationaal Archief 1.01.02, inv. 11670), and Johan Meerman to Johan de Witt, 5 April 1672 (3.01.17, inv. 1769)

**Status: read in part.** Boreel's four letters: 394 of 452 cipher words (87.2%). Meerman's passage: all 21. Together 415 of 473 (87.7%); without the code words 377 (79.7%). Both alphabets are confirmed by decipherments of the time on other letters. Of the 20 code numbers here, 11 have a value and nine do not. No person has checked the transcription or the reading.

**Who did what.** Brice Dudout published the letters, both alphabets and the double transcription first ([PR #3340](https://github.com/dbourdeau/cyphersolver/pull/3340), 23 December 2026). Andrew Beling (ajbeling), with AI agents, added the code words, the reading, the translation and Meerman's letter on 24 December 2026 (`addition_2026-12-24/`): next section. The sections after it are Dudout's of 23 December, in which "we" is Dudout with AI agents; they and the failed test stay as recorded.

## Addition of 24 December 2026: code words, reading, translation, Meerman's letter (ajbeling)

### What the letters say

- **Meerman, 5 April.** The King has lifted the seizure of Dutch ships "not out of a reason of justice", but because "but one single little ship" was found on the river. He hopes this will not make the States release what they hold.
- **Boreel, 3 June.** Sick men are put ashore from the English fleet daily; of 400 men brought to Harwich to serve on it, more than half have run away. The fleet is thought to be waiting for the East India ships. The Spanish ambassador says that England grows jealous of the French designs on Liège, Cologne and Maastricht, and (the same ambassador, as we read it; the code before the title, 415, is open) that wind and weather were "tricks and evasions": the English only want a prize. England means to wear out the Dutch State, and to let France wear itself out too. Colbert, the French ambassador, presses "every day and hour" for Boreel to go; Boreel finds reasons to stay.
- **10 June,** three days after the battle of Solebay. The court gives no news of it, only "very great reserve, without the least gladness". Boreel infers that the English were hit harder than they admit.
- **14 June, first letter.** The French admiral is said to have joined the English fleet and "so excused himself from the engagement". Even men from the fleet say the French did not fight well, and England is satisfied all the same: there must be "a close bond and a great design". Schenkenschans and Nijmegen need care. The French army had crossed the Rhine near Schenkenschans two days before ([Third Anglo-Dutch War](https://en.wikipedia.org/wiki/Third_Anglo-Dutch_War), read 23 December 2026).
- **14 June, second letter.** Boreel asked whether the King might now return to the old alliance. The King "says outwardly that the French have done well" and does not move.

Dates are New Style. The readings mark every hole; the translations carry the same holes.

| letter | where | reading | English | key output |
|---|---|---|---|---|
| 3 June | 1.01.02, inv. 11670, views 0154-0156 | [reading](addition_2026-12-24/reading_0603.md) | [translation](addition_2026-12-24/translation_0603.md) | [decryption](addition_2026-12-24/decryption_0603.txt) |
| 10 June | views 0158-0160 | [reading](addition_2026-12-24/reading_0610.md) | [translation](addition_2026-12-24/translation_0610.md) | [decryption](addition_2026-12-24/decryption_0610.txt) |
| 14 June, first | views 0161-0163 | [reading](addition_2026-12-24/reading_0614.md) | [translation](addition_2026-12-24/translation_0614.md) | [decryption](addition_2026-12-24/decryption_0614.txt) |
| 14 June, second | view 0163 | [reading](addition_2026-12-24/reading_0614b.md) | [translation](addition_2026-12-24/translation_0614b.md) | [decryption](addition_2026-12-24/decryption_0614b.txt) |
| Meerman, 5 April | 3.01.17, inv. 1769, scan 5, right page | [reading](addition_2026-12-24/reading_0405.md) | [translation](addition_2026-12-24/translation_0405.md) | [decryption](addition_2026-12-24/decryption_0405.txt) |

### Evidence for the key

- **Letters.** On Boreel's own letter to De Witt of 1 January 1672 (3.01.17, inv. 1724, scan 2) the words "ten huyse" stand over 27 14 21 17 28 31 26 14, and "geadmitteert" over 16 14 10 13 20 18 27 27 14 14 25 27: the alphabet from 10. In the same volume, scans 14 and 26, whole passages in the alphabet from 78 have the words of the time above them, for example "animositeyt", "equiperen" and "Compagnie". The maintainers opened scans 2 and 14 and confirm both alphabets.
- **Code words.** [key_codes.tsv](addition_2026-12-24/key_codes.tsv) gives 22 values and the letter where each decipherment stands (inv. 1723-1725, October 1671 to March 1672, and inv. 1770). Eleven occur here, 38 times. None was guessed or taken from the sense. 154 has two: "Geunieerde Provincien" on scan 26 left and "Haere Ho: Mo:" on its right page; the first is used here.
- **The same alphabet elsewhere in this repository.** The alphabet from 10 equals table A of the cipher of Adriaan Paets in Madrid, 1673-1675 (`paets1673_feb`, published by minimumnz on 8 December 2026). The code numbers are another list: 227 is England here and 307 there. The alphabet from 78 is not among the Paets tables.
- **Whose cipher.** Under his letter Meerman tells De Witt to use "het Cijffer vanden Heer Griffier", the cipher of the griffier (chief clerk) of the States General, because his own was still with his baggage aboard the yacht. The key reads his passage unchanged.

### Counts

`python3 addition_2026-12-24/count.py` applies `key.tsv` and `key_codes.tsv` to `transcription.txt`, writes the decryptions, and stops if a word counted as read is not what the key gives. Any bracket makes the whole word a hole.

| letter | cipher words | read | share | without code words | code numbers without a value | slips, cut or doubtful |
|---|---|---|---|---|---|---|
| 3 June | 248 | 217 | 0.875 | 192 (0.774) | 14 | 17 |
| 10 June | 89 | 76 | 0.854 | 71 (0.798) | 1 | 12 |
| 14 June, first | 95 | 83 | 0.874 | 79 (0.832) | 1 | 11 |
| 14 June, second | 20 | 18 | 0.900 | 15 (0.750) | 1 | 1 |
| Meerman | 21 | 21 | 1.000 | 20 (0.952) | 0 | 0 |

These replace the 454 words of the blind division below as the word count; the readers there divided a few words otherwise.

### The two transcriptions

ajbeling's transcription of the same pages ([second_transcription.txt](addition_2026-12-24/second_transcription.txt)) was made without sight of Dudout's. `compare_transcriptions.py`: of 2,575 numbers 2,564 are the same. The twelfth difference first reported, the plain 12 on view 0155, is settled (erratum). The other eleven were looked at again on the image on 24 December:

- nine are cut by the fold and one is a blot (view 0158 right, L23). The image does not settle them, so they are left open, whatever either transcription has;
- one, view 0155 right, L14, has the shape Dudout gives, 22, but with the dot of a 1 over it: also left open.

Dudout's transcription is therefore used as it stands. [doubtful_figures.tsv](addition_2026-12-24/doubtful_figures.tsv) lists all 35 figures that any of the three transcriptions doubts: 20 are left open and 15 are used. A figure is used only if it is whole on the image and all three have it first.

### What the open codes may mean

Guesses from the sense, not in the key or the count: 450 looks like *war* and 424 like *the State*. 407 and 399 may be the Resident and the Duke of Neuburg, whom the clear text just before them names.

## Transcription doubts

All 35 are in [doubtful_figures.tsv](addition_2026-12-24/doubtful_figures.tsv). Those left open, and the ones where a word depends on the choice:

- 21?, 2?, 25? (view 0154 left, L32, L35, L40) - read: not read; checked: image, decode, transcription; cut by the fold. Holes.
- 18? (view 0154 right, L08, "harwich") - read: not read; checked: image, decode, transcription; written over, 16 or 18. The sense asks for 18, but the image does not settle it. A hole.
- 26? (view 0155 left, L10) - read: not read; checked: image, decode, transcription; cut, 26 or 28. A hole.
- 22? (view 0155 right, L14, "smirna") - read: not read; checked: image, decode, transcription; 22 with the dot of a 1. A hole.
- 30? (view 0155 right, L18, "vexa") - read: not read; checked: image, decode, transcription; written over. A hole.
- 31?, 18? (view 0156 left, L26, L28) - read: not read; checked: image, decode, transcription; 30 or 31, and cut by the fold. Holes.
- 20 (view 0158 left, L38, "my") - read: not read; checked: image, decode, transcription; cut by the fold, 20 or 28. The sense asks for 20. A hole.
- 12?, 15? (view 0158 right, L23, L24) - read: not read; checked: image, decode, transcription; a blot, and 13 and 15 over each other. Holes.
- 1?, 2?, 20? (view 0160 left, L21, L29, L33) - read: not read; checked: image, decode, transcription; cut by the fold. Holes.
- 12?, 1?, 10?, 16?, 29? (view 0162 left, L12, L14, L15, L20, L23) - read: not read; checked: image, decode, transcription; cut by the fold. Holes.
- 27? (view 0154 left, L37, "reductie") - read: 27; checked: image, decode, transcription; a blotted correction, 27 in all three. Counted.
- 21? (view 0154 left, L38, "leven") - read: 21; checked: image, decode, transcription; first figure blotted, 21 in all three. Counted.
- 22? (view 0160 left, L35, "gecomen") - read: 22; checked: image, decode, transcription; gone over, with the hook and foot of a 2; 22 first in all three. Counted.
- 17? (view 0160 right, L01, "engelsche") - read: 17; checked: image, decode, transcription; blotted, with the tail of a 7; 17 in all three. Counted.
- 13 (view 0160 left, L19) - read: 13; checked: image, decode, transcription; the page has "voor 13 veertien engelsche". The cipher for "de" is 13 14, so the copyist seems to have written the second number out as a word (*veertien*, fourteen). A hole.

## Remaining gaps

- 21 words with a slip in the cipher, a letter missing, or a word cut short - blocker: needs-physical-access; the register is a copy, and no original of the four letters is known. They are not in the digitised bundle of letters from England, 1.01.02 inv. 5909 (1670-1672): looked through on 24 December, scans 480-494, it goes from April to late June, without cipher. Boreel's secret letters of 1672, inv. 12589.148, are not digitised (checked the same day); the inventory dates the six there 1 January to 24 May, so the June letters may not be among them.
- 20 words with a figure cut by the fold or not settled on the image - blocker: needs-physical-access; the register itself in the reading room, or a new photograph of the inner margins.
- Nine code numbers in 17 places (299, 381, 399, 407, 415, 424, 450, 473, 483) - blocker: no-key-material; no decipherment stands over them in Boreel's and Meerman's letters to Holland and De Witt (3.01.17, inv. 1709-1726 and 1766-1770), searched by machine text on page images. That search finds full cipher pages but can miss a line or two of cipher. The code book is not known to survive. The duplicates of inv. 12589.148, which the inventory says have copies without cipher, are the likeliest source.

## Escalation

- [x] siblings: Boreel's and Meerman's letters in 3.01.17 (inv. 1709-1726, 1766-1770) searched; decipherments of the time found in inv. 1723-1725 and 1770.
- [x] siblings, 24 December 2026: the bundle of letters from England, 1.01.02 inv. 5909, scans 480-494 and every second scan to 548, looked through for the originals; none of these letters and no cipher.
- [x] clear-pages: neighbouring views of the register opened and its machine-read text searched by Dudout (below); no clear copy.
- [x] known-keys: the Paets tables compared; table A equals the alphabet from 10, the code list differs.
- [x] print: three web searches, no print found. Not seen: Fruin and Japikse, *Brieven aan Johan de Witt* II (1922), and Colenbrander, *Bescheiden uit vreemde archieven omtrent de groote Nederlandsche zeeoorlogen* II (1919), the likeliest places.
- [x] check: `docs/_validate.py`, 24 December 2026: pass (the key scores 5.5 standard deviations above random keys and above every key fitted to shuffled text). This is a check of fit made after the reading, not a second pre-registered test, and it does not replace the failed one.
- [x] key-rebuild: 22 code words collected from the decipherments of the time; none gives the nine open numbers.
- [x] retry: every cipher line gone over on the image; the doubtful figures looked at again out of context, and again on 24 December.

## As first published, 23 December 2026 (Brice Dudout)

**Status then: decoded, not read. The pre-registered test failed** (margin 0.22 against the 0.30 fixed beforehand; details below). Key: proposed, not validated. The letter alphabet below turns every cipher passage of views 0154-0164 into Dutch letter strings, and two blind readers divided them into words. They agree on 359 of 454 cipher words (79.1%), plus 19 with a one-letter repair. No code number has a value, no contemporary clear copy was found, and no person has checked the transcription or the reading. Nothing here enters a reading total.

**Added 23 December 2026, after submission.** In [PR #3340](https://github.com/dbourdeau/cyphersolver/pull/3340#issuecomment-7988256401), ajbeling reports that the key is confirmed: Boreel's own letters to De Witt of October 1671 to March 1672 (Nationaal Archief 3.01.17, inv. 1723-1725) are digitised, carry decipherments of the time written over the numbers, and use both alphabets (the one from 10: inv. 1724, scan 2; the one from 78: scans 14 and 26). **We have not seen these decipherments.** The confirmation is ajbeling's. It does not change the result of our test, which failed and stays recorded as it is. ajbeling also reports values for ten of the 19 codes and is to add them and a reading to this folder; they are not used here. See the [erratum](ERRATUM-2026-12-23.md) for one corrected figure.

## Documents

Nationaal Archief, The Hague, 1.01.02 (States General), inv. 11670, register of incoming secret letters, 1672, views 0154-0164 (open viewing on the archive's site; images not included here). These are the register copies of Boreel's letters from London, headed "Ambr. Boreel." and signed "Joh: Boreel". They carry double dates, for example "London 7 Juny / 28 May 1672", received "18 Juny 1672" (view 0158, left page). They were written in the weeks around the battle of Solebay (7 June 1672 NS). The passages in cipher are on views 0154-0156 and 0158-0163. Views 0157 and 0164 are in clear.

The letters were found by our search of the archive's machine-read text (Open Archieven) for runs of two-figure numbers. That text was used only to find the pages and to build the letter model of the test. Every figure here was read from the images.

## Cipher

- **Table 1** (all passages but one): a 23-letter alphabet in order, from 10 = a, 11 = b … 31 = y, 32 = z. There is no j, k or v: i, cc and u stand for them, so "ick" is written "icc". Each number stands for one letter. There are no homophones and no word division.
- **Codes:** numbers of three figures, 19 different, 54 occurrences. They stand for names or words. Their values were not established (ten now are: see the addition); both readers guessed [480] = ships or fleet and [424] / [227] = the kings of England and France, but these are guesses and every code counts as a hole.
- **Table 2:** the passage introduced by "(:5:)" on view 0163 (left page, last lines, to the right page) uses the same alphabet from 78 = a (… 95 = t, 96 = u, 99 = y).
- The register marks several passages with "(:6:)" or "(:5:)" before the cipher. These marks are not counted.

[key.tsv](key.tsv) is byte for byte the key frozen before the test (SHA-256 a421082898a218f732e6f8270574cf14b4345b4339ff50fb18a9dfa0a2f61deb).

## How the key was found

The alphabet comes from the lead of our search thread, which read it off the machine-read text of views 0155-0156 (10 = a, 11 = b …). On the image transcriptions only one value was added, 32 = z ("ter zee", and "zeeslagh" twice, views 0155, 0158, 0161). The machine text had shown a value 54 = e. In both image transcriptions this is 14: the machine had misread the figure.

## Transcription

Two AI readers (Claude Opus) transcribed every number on the images, each without seeing the other's work, the machine text or any key ([transcription/reader_A](transcription/reader_A/SUMMARY.txt), [transcription/reader_B](transcription/reader_B/SUMMARY.txt)).

- Both counted 2,576 numbers, view by view the same. One of them is not cipher: on view 0155, left page, line 20, the first 12, underlined, is a plain figure ("tien a 12 daegen"). Both readers had taken it as cipher. ajbeling pointed it out; checked on the image, 23 December 2026. The merged transcription now has 2,575 cipher numbers ([erratum](ERRATUM-2026-12-23.md)); the two readers' files are left as written.
- ajbeling, who transcribed the same pages without sight of ours, reports that of 2,575 numbers 2,564 are the same. Of the twelve differences, eleven are at figures that one of us had marked doubtful and the twelfth is that 12. We have not seen ajbeling's transcription, and the eleven other places were not re-examined.
- They differ on no number. In 22 places one or both marked a doubt, mostly figures cut by the gutter at the end of a left-page line, and blots ([compare_readers.txt](transcription/compare_readers.txt)).
- [transcription.txt](transcription.txt) merges the two copies and marks every doubtful place with ?. The clear words around the figures come from reader A, read quickly, as context only. [cipher_numbers.txt](cipher_numbers.txt) gives the figures alone. [decryption.txt](decryption.txt), [reading.txt](reading.txt) and the word counts are left as the blind readers had them: there the plain 12 still appears as a letter c, inside a stretch counted as a hole.

## Measurement, 23 December 2026 (failed)

The [protocol](PREREG.md), in French, was hashed before any image was transcribed (SHA-256 46afabfac0bc02cabff40812d0d0b91324704d8a24eb8cc2d4f7253e1a63aa6a, 08:25 UTC). Its heading says "vers 10:40 UTC". That is wrong: it was written a few minutes before 08:25 UTC. The file was not changed.

- **Held-out portion:** the table-1 passages of view 0162 (278 numbers, 276 letters).
- **Score:** the share of letters covered by words of a lexicon made from the machine-read clear text of 207 other pages of the same register (18,138 forms; page ids in [measurement/lexicon_page_ids.txt](measurement/lexicon_page_ids.txt)).
- **Null distribution:** 200 keys made by permuting the frozen key's values (seed 20261223).
- **Criterion, fixed beforehand:** score ≥ 0.85 and ≥ best null + 0.30.

| | score |
|---|---|
| frozen key | 0.953 |
| 200 permuted keys | mean 0.483, best 0.728 |

The margin is 0.225, below 0.30, so the test **failed**. This is our analysis: the lexicon holds many short forms and fragments, so random letter strings are covered too easily. It was the criterion that was too blunt. But the result stands as measured. The held-out view was not measured again, and no other test was substituted.

[measurement/measure.py](measurement/measure.py), the held-out tokens and the result are included. The lexicon pages are not: they are the archive's machine-read text, which is not copied here. The seal file lists the hashes of the key, the script, the tokens and the page list (the hashed list held local paths to the same pages) taken before the run.

**What was seen before the protocol.** The machine-read text of all these views, view 0162 included, had been decoded once with the lead's alphabet before the protocol was written. The held-out view was therefore not unseen in the strict sense. The freeze was local only: no hash left the machine before the measurement.

## Reading (two blind readers)

Two further AI readers (Claude Opus) each received only [decryption.txt](decryption.txt), the letter strings with the clear words as context. Neither saw the other's reading or ours. Each divided the letters into words ([blind_readings/reader_1.txt](blind_readings/reader_1.txt), [reader_2.txt](blind_readings/reader_2.txt)). [count_words.py](count_words.py) aligns the two readings view by view and writes [reading.txt](reading.txt) and [COUNTS.json](COUNTS.json):

| | words |
|---|---|
| cipher words | 454 |
| same word in both, no repair (sure) | 359 (79.1%) |
| same word, one-letter repair in one or both (probable) | 19 |
| holes: the readers differ, or a stretch is unread | 22 |
| holes: code numbers | 54 |

The two readers agree word for word almost everywhere outside the codes. The numbers describe the text, but because the test failed they are not a claim that it is read.

### What the passages seem to say (draft, unchecked)

- The English commissioners refuse the Dutch proposal on keeping prisoners of war.
- Sick men are landed from the English fleet at Harwich.
- Ships' provisions are sent to Yarmouth, apparently to wait for the Dutch East India return ships and the Smyrna convoy.
- Colbert is named.
- Jealousy is growing between the English and the French, and there are designs on Liège, Cologne and Maastricht and on the IJssel.
- Boreel is kept in London against his will.
- After Solebay: the French "did not fight well", and the King of England dissimulates.
- The States are advised to see to Schenkenschans and Nijmegen.

## Who read it before

- **The States General's office, 1672:** no clear copy was found. We searched the machine-read text of 347 of the 987 pages of inv. 11670, including all of Boreel's letters (views 0085-0175), and ran 10 full-text searches of the archive's 1672 States General records on Open Archieven (23 Dec 2026). Neighbouring views opened by eye: 0152, 0153, 0165 and 0166; none found. Other letters of Boreel in the register are in clear, on other matters. The secret resolutions of May-June 1672 (inv. 3920-3922) record his letters but were not read. The rest of the register and the bundles (liassen) were not searched.
- **This repository** (origin/main 6680fe9, 23 Dec 2026): nothing on these register copies in catalogue.json, research/leads.json, targets, or pull requests and issues searched for Boreel, Borel and 11670 (the only hit for 11670 is crommon1672, PR #3045, a different letter in another cipher). Issue #556 is Van de Perre, 1653. `targets/crommon1672/settings_test/build_model.py` (Andrew Beling) says the "Cipher pages of the Boreel … letters were left out" of his letter model. These pages were known there, but no reading or key of them is published. research/sweep_2026-11-11_dutch_oai/na_hits.jsonl: no line for inv. 11670 or Boreel 1672. Its only Boreel lines are the deciphered letters of Willem Boreel, Paris, 1657 (inv. 12587).
- **DECODE**, public record list searched on 23 Dec 2026 for "Boreel", "Borel" and "11670": no record.
- **Print and web:** Cryptiana unsolved.htm (first 100,000 of 107,000 characters read) mentions Boreel only for 1653; its other pages were not searched. A web search found Boreel's 1672 reports only quoted in other men's letters (Nederlandse historische bronnen 9). HCPortal, Japikse's and Fruin's editions of De Witt's correspondence, Brandt's life of De Ruyter, and the English State Papers were not searched for these passages.

## Gaps as listed on 23 December 2026

- **Code values** (54 occurrences): blocker key material in this folder. ajbeling reports values for ten codes, 37 of the 54 places, from the deciphered letters in 3.01.17; they are ajbeling's to add. For the others, Boreel's own letters are a lead. Nationaal Archief 1.01.02 inv. 12589.148 has six of them to Griffier Fagel, 1 January to 24 May 1672, in cipher, each with a duplicate "zonder cijfer" (without cipher) according to the inventory. They are listed in `research/nationaal_archief/README.md` (Boreel in London; formerly catalogue entry 374). They were not digitised when last checked (27 October 2026) and we have not seen them. If they use the same code, they could give its values. A code list or other letters in the same code would do as well.
- **The decipherments in 3.01.17, inv. 1723-1725:** reported by ajbeling, not seen by us.
- **A second test:** a pre-registered test on other letters in this cipher, with a stricter lexicon, is still possible.
- **No human has checked** the transcription or the reading.

## Provenance and licence

Images: Nationaal Archief, open viewing, not included. Transcriptions, key, readings and notes: Brice Dudout, with AI agents (Claude Opus), 23 December 2026. Confirmation of the key from period decipherments, and the plain 12 on view 0155: ajbeling (Andrew Beling, with AI agents), 23 December 2026. Code words, readings, translations and Meerman's letter (`addition_2026-12-24/`, `replay.py`): the same, 24 December 2026.
