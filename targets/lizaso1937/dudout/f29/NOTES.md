# AHE 0001/027940 f. 29: a telegram received on 1 February 1937, looked up in the lizaso1937 key

**Status: decoded with the published key, not counted as read.** The test fixed beforehand was **not met** (below). No clear text was compared, and no person has checked the copy or the result.

Archivo Histórico de Euskadi (AHE), 0001/027940 (Badator 3431671), image 29: a report of the Basque Government's delegation in Bayonne, dated 2 February 1937, copying a telegram received the day before. It has 22 five-figure groups (21 different), five strings of letters and one sentence in clear. Two blind copies, made earlier by Claude models, agree on every group.

## What the key gives

- **Fact.** 21 of the 22 groups have a value of class `key` in [key_values_used.tsv](../../key_values_used.tsv): 16 dictionary entries and 5 grammar marks (4 different). 76415 has none. No value was added or changed.
- **Fact, found after the test.** The two strings next to each other, of 10 and 5 letters, give AVIADORES and RUSOS ("Russian airmen") in the older Z alphabet of the same key. The alphabet is rebuilt by the script from 63 published rows, with no letter in conflict. The leading Z is the usual mark, and the second string runs on without one.
- **Fact.** The second alphabet, on the sheet of changes "desde primero febrero 1937", gives nothing on these strings. The protocol had named that alphabet, not the older one.
- **Analysis.** With the headwords bent as the code's clerks bent them ([differences.tsv](differences.tsv)), the groups seem to repeat an earlier request: to be sent urgently a list of names of Russian airmen held prisoner on the rebel side. One place, a person mark followed by the hole, is not explained.
- **Hypothesis.** DGEB, CEBE and PGPE give nothing in either alphabet. They stand at the start and the end, and may be initials of addressees and sender: PGPE could be *Presidente Gobierno Provisional Euzkadi*, and CEBE could name the consul.

The full text is not written out here. [groups.tsv](groups.tsv) is sorted by group number, not in the order of the message. `python3 apply_key.py read FILE` looks up groups typed from the archive's viewer.

## Agreement with the rest of the file

- The sentence in clear on the sheet says that the Spanish consul has the same request and is trying to get the data, which is hard. That fits a request for information, but it is not a clear copy of the message.
- The sweep of 6 December 2026 in this repository (`research/sweep_2026-12-06_500_americas_rah_salazar/spain_archive_coverage.md`) describes image 28, the sheet before: a clear text of 1 February marked "Clave", asking Bayonne and the consul for the names of Soviet airmen held by the other side. It had already noted that images 28 and 29 may be the same message. The decoded words agree with that summary. **We have not seen image 28**; comparing it with these groups, word by word, is the check to make next.
- The summary was known before the decoding, so the agreement in subject is not a blind result.

## The test

Protocol, scripts, key and lexicon were hashed (SHA-256, on our machine only, not posted beforehand) before any group was looked up. The hashed protocol lists what was known by then. Score: share of the 22 groups whose value is in an independent Spanish word list and which a blind judge places in a possible sentence; a hole counts as zero. Controls: 200 random reassignments, marks among marks and words among words. For f. 29 the lower of two judges counts, for the controls the higher. Pass mark: 0.85, and 0.30 above the best control.

| | f. 29 | best of 200 controls |
|---|---|---|
| Judge 1 (Claude Opus) | 19 of 22 (0.864) | 5 of 22 (0.227) |
| Judge 2 (Claude Sonnet) | 0 of 22 | 0 of 22 |
| **Score under the hashed rule** | **0.000: not met** | 0.227 |

- Judge 2 returned an empty list for all 201 lines after about 20 seconds. That is probably not a real judgement, but the rule was fixed, so the result stands and no other judge was called.
- Judge 1 is not enough either. It reported that it had been more generous with the f. 29 line than with some others, on 10 of the 20 places it accepted, by taking a related word for the headword. Without those ten places, 9 of 22 remain (0.409).
- Judge 1 accepted 20 places; the word list lacks *ver*, hence 19. By words alone, 20 of 22 pass, but that separates nothing: every entry of the key is a Spanish word, in the controls too.
- Subject words of image 28 among the dictionary entries (six themes, set beforehand): 2 for f. 29; at least 2 in 2 of the 200 controls.
- Departure: judge 2's file lacked the tab after each number and the hashed script stopped before any score. The same script was run with that tab made optional.

SHA-256 of the protocol: `881b56f9004c0b0d1143659c4943675f99096b661dc117abb62ac611db860830`; of the group copy: `d99aa4f1c044b8345011ff488e50bf80af6d069430573162144b44f6ec5d769b`.

## Prior work

- The key and the readings it rests on: [lizaso1937](../../NOTES.md), by the contributors of that target (commits by Andrew Beling and Daniel Bourdeau). Craig Vander Galien found the printed lists and the sheet of February 1937 (issue #5428).
- The sweep quoted above cited the first groups of this sheet and linked it to image 28. No reading of it was found in this repository. No network was used, so blogs and print were not searched again.
- The first description of f. 29 against this key is in our contribution on f. 51-52 (#5682). #5675, on f. 111-112, concerns the same Bayonne traffic. Both use a transposition, another system.

## Texts and images

The archive allows its images for private use only. No image, full transcription or full decoded text is included.
