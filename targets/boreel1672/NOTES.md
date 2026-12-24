# Johan Boreel, Dutch ambassador in London, to the States General, May-June 1672 (Nationaal Archief 1.01.02, inv. 11670)

**Status: decoded, not read. The pre-registered test failed** (margin 0.22 against the 0.30 fixed beforehand; details below). Key: proposed, not validated. The letter alphabet below turns every cipher passage of views 0154-0164 into Dutch letter strings, and two blind readers divided them into words. They agree on 359 of 454 cipher words (79.1%), plus 19 with a one-letter repair. No code number has a value, no contemporary clear copy was found, and no person has checked the transcription or the reading. Nothing here enters a reading total.

**Added 23 December 2026, after submission.** In [PR #3340](https://github.com/dbourdeau/cyphersolver/pull/3340#issuecomment-7988256401), ajbeling reports that the key is confirmed: Boreel's own letters to De Witt of October 1671 to March 1672 (Nationaal Archief 3.01.17, inv. 1723-1725) are digitised, carry decipherments of the time written over the numbers, and use both alphabets (the one from 10: inv. 1724, scan 2; the one from 78: scans 14 and 26). **We have not seen these decipherments.** The confirmation is ajbeling's. It does not change the result of our test, which failed and stays recorded as it is. ajbeling also reports values for ten of the 19 codes and is to add them and a reading to this folder; they are not used here. See the [erratum](ERRATUM-2026-12-23.md) for one corrected figure.

## Documents

Nationaal Archief, The Hague, 1.01.02 (States General), inv. 11670, register of incoming secret letters, 1672, views 0154-0164 (open viewing on the archive's site; images not included here). These are the register copies of Boreel's letters from London, headed "Ambr. Boreel." and signed "Joh: Boreel". They carry double dates, for example "London 7 Juny / 28 May 1672", received "18 Juny 1672" (view 0158, left page). They were written in the weeks around the battle of Solebay (7 June 1672 NS). The passages in cipher are on views 0154-0156 and 0158-0163. Views 0157 and 0164 are in clear.

The letters were found by our search of the archive's machine-read text (Open Archieven) for runs of two-figure numbers. That text was used only to find the pages and to build the letter model of the test. Every figure here was read from the images.

## Cipher

- **Table 1** (all passages but one): a 23-letter alphabet in order, from 10 = a, 11 = b … 31 = y, 32 = z. There is no j, k or v: i, cc and u stand for them, so "ick" is written "icc". Each number stands for one letter. There are no homophones and no word division.
- **Codes:** numbers of three figures, 19 different, 54 occurrences. They stand for names or words. Their values are not established; both readers guessed [480] = ships or fleet and [424] / [227] = the kings of England and France, but these are guesses and every code counts as a hole.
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

## Gaps

- **Code values** (54 occurrences): blocker key material in this folder. ajbeling reports values for ten codes, 37 of the 54 places, from the deciphered letters in 3.01.17; they are ajbeling's to add. For the others, Boreel's own letters are a lead. Nationaal Archief 1.01.02 inv. 12589.148 has six of them to Griffier Fagel, 1 January to 24 May 1672, in cipher, each with a duplicate "zonder cijfer" (without cipher) according to the inventory. They are listed in `research/nationaal_archief/README.md` (Boreel in London; formerly catalogue entry 374). They were not digitised when last checked (27 October 2026) and we have not seen them. If they use the same code, they could give its values. A code list or other letters in the same code would do as well.
- **The decipherments in 3.01.17, inv. 1723-1725:** reported by ajbeling, not seen by us.
- **A second test:** a pre-registered test on other letters in this cipher, with a stricter lexicon, is still possible.
- **No human has checked** the transcription or the reading.

## Provenance and licence

Images: Nationaal Archief, open viewing, not included. Transcriptions, key, readings and notes: Brice Dudout, with AI agents (Claude Opus), 23 December 2026. Confirmation of the key from period decipherments, and the plain 12 on view 0155: ajbeling (Andrew Beling, with AI agents), 23 December 2026.
