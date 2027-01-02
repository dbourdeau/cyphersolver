# noetzlin1907: Noetzlin to Limantour, Paris code telegrams of 1907 (catalogue 1457)

Status: in progress. **Decoded in part, not read.** The 1908 telegrams of the same correspondents have contemporary decode lists in the same fund; their values, carried back to 1907, cover 234 of the 335 code words (0.699). The pre-registered bar (0.85) is not met. Class: not read (decoded, not read). Method: key recovered based on plaintext from external sources (the contemporary decode lists). No `reading_review` is recorded and none is claimed. Not a new decipherment of the 1908 telegrams, which were decoded at the time.

Credit: the Fondo CDLIV (Colección José Y. Limantour), Centro de Estudios de Historia de México (CEHM-Carso), which keeps the telegrams and the typed decode lists; the author of the lists, unknown, made at the time. Transcription of the lists and the measure: Brice Dudout with Claude agents. No image is in this folder: the viewer images are not under a licence we can pass on.

## The document

CEHM-Carso, Fondo CDLIV, CDLIV.2a.1907.18.7 (record 233854): 12 Mexican Telegraph Company forms, Paris to Limantour, May-Dec 1907. Image 0001 is a clear telegram (congratulations of Édouard Noetzlin, Banque de Paris et des Pays-Bas). Images 0002-0012 hold seven code telegrams (nos. 204, 200, 173, 278, 192, 15, 150), 337 words, 335 of them code words (two numbers, 446 and 442, left out). Signatures: frontignan, maraskino. Files 1907.18.3-6 hold four long cables of December 1907 on 32 forms (issue #4267, `telegrams_1907_dec/`).

## The code

A private one-part word code: French dictionary words (and a few invented or English words) stand for words or phrases; many common words go in clear. These are the **same telegrams' code as 1908**: CDLIV.2a.1908.18.2 (174 documents, 2 Jan - 9 Sep 1908, 306 images) holds the handwritten code telegrams and typed decode lists in both directions (Paris to Mexico: code left, clear right; Mexico to Paris: clear left, code right). Catalogue 1457 asked whether those lists translate the 1907 telegrams; they do, in part.

## How it was done

1. Prior art by script and `gh` (read only, 18-19 Dec 2026): no target, catalogue reading or open pull request on Noetzlin, 1907.18 or 1457; Limantour pull requests concern other files (nunez1899, limantour1905, limantour1909, tellez/blanquet). The 1908 telegrams have decodes of the time in the fund.
2. Protocol written and hashed before any calculation (SHA-256 `c9d4c2c3fd63489d8c8d6d8f03a28e5b6cf56483929e858ce53c29a8da264545` of the French working file, 18 Dec 2026): coverage of the 1907 code words by the frozen 1908 key; criterion "the key applies" if coverage >= 0.85 and >= best of 200 witnesses + 0.30; "same code, partial key" if only the second holds; one measure.
3. 1907 transcription: two independent blind AI readers (neither saw the other or any key): 325/337 words agree (0.964), 0.985 by character; the 12 differences are kept as variants in `transcription_1907.txt` (reader B printed, reader A in [A:...]).
4. Key: 181 list pages of 1908.18.2 transcribed by seven AI readers (batches), code then clear, built by `build_key.py` into `key_1908.tsv`: 2,857 distinct code words, values with their counts and pages (`lists_1908_raw.tsv` holds the page transcriptions). Second blind reader on 19 pages (10%): 686/693 code words found (0.990), clear value identical for 548/686 (0.799), differences mostly the alignment of multi-word lines.
5. Key and scripts frozen (SHA-256, 18 Dec 2026, 23:09 UTC; key file `eb8c7c01099a916ffbe38621447312e399059cfff1a2114d7001380fdb09b594`), then one measure (`measure.py`, `measure.json`).

## Freeze: local only

The convention of pull request #1014 (the freeze manifest must have left the machine before the measurement) was **not respected**: hashes were written to local files only, and the first public appearance is this pull request. The measure is a locally frozen protocol, not a verifiable pre-registration. `SHA256SUMS` lists the files of this folder.

## Measure (one, 19 Dec 2026)

- Coverage of the 335 code words of 1907 by the 1908 key: **0.699** (234/335; reader B alone 0.690; excluding words the lists pass in clear 0.594).
- 200 witnesses (random French vocabularies of the same size from an 1890s French text): best 0.084, mean 0.045; threshold best + 0.30 = 0.384. Same code, partial key. **The 0.85 bar is not met.**
- Trigram readability of the decode: rank 1 of 201 against 200 shuffled keys (log-p -2.066 against -2.103 at best). A descriptive check, not a validation.
- The witnesses draw words uniformly over types, so function words weigh less in them than in the key; the 0.594 figure is given for that reason. The language model is an 1890s Canadian French text with OCR noise, not a telegraphic corpus.
- Limits: readers and key transcribers are models, not checked by a human; the multi-word lines of the lists are imperfectly aligned (a value may be shifted by one word); the code is assumed unchanged between 1907 and 1908; no 1907 decode was known then to measure agreement against (found on 23 Dec 2026, see the 1904 section).

## Replay

`python3 -I targets/noetzlin1907/replay_1907.py` (standard library) applies `key_1908.tsv` to `transcription_1907.txt`, reproduces the three coverage figures of `measure.json` and every line of `decode_1907.tsv`. It does not replay the 200 witnesses or the trigram ranking (`measure.py` needs a French text that is not in the repository). It is not named `replay.py` because `docs/_replay.py` expects a reading to compare with, and there is none.

## Files

`transcription_1907.txt`, `lists_1908_raw.tsv`, `key_1908.tsv`, `build_key.py`, `decode_1907.tsv` (word by word), `reading_1907.md` (decoded words, {x} = 1908 value, <x> = open), `measure.py`, `measure.json`, `replay_1907.py`, `profile.json`, `SHA256SUMS`.

## 1900-1903 telegrams and the 1901 CLAVE (Vincent Johansson, 21 Dec 2026)

Vincent Johansson (issue #2944, PR #2961) applied `key_1908.tsv` to four earlier Noetzlin-Limantour telegrams (catalogue 10764, 25 Sept 1900; 10773, 10774, 10775, 15-19 Dec 1903) and checked it against the 29 Nov 1901 `CLAVE.` sheet (CDLIV.2a.1901.11.24246). Of the 54 body words, 30 match the key exactly (22 of them code words), 5 pass in clear, 7 match by stem and 1 by a copying slip: 43 of 54; 11 stay open. The CLAVE sheet agrees with the key on 10 of its 10 entries. Decoded in part, not read. Submitted as `targets/noetzlin1900_1903/`, folded here into `telegrams_1900_1903/` at the merge (review round 20; one key, one entry); its README, data and replay (`replay_noetzlin_1900_1903.py`, prints REPLAY_OK) are there. This section and the gap and escalation lines it changes were added by the maintainers on 21 Dec 2026, after the freeze of this folder (tools/hash_exceptions.json).

## 1904 telegrams and the 1907 decode lists (23 Dec 2026)

`telegrams_1904/` holds 29 coded cables of 1904 (CDLIV.2a.1904.13), 23 of them with a period clear, and the typed lists of 1907 (CDLIV.2a.1907.18.2). Those lists decode six of the seven telegrams above (all but no. 204), so their text was already known at the time. The telegram numbers are those of the telegraph company on the forms of 1907.18.7; the lists carry only dates, and the match is by date and words (table in telegrams_1904/README.md). "173" is sheets 5 and 6 of a longer cable, found in the list of 25 December. The key, unchanged, agrees with the 1907 lists on 174 of 183 code words (0.951, bar 0.85 met) and with the 1904 clears on 396 of 473 (0.837, bar 0.85 not met); best shuffled key 0.082. 303 of the 335 words of 1907 now have a period value. A second separate copy agrees (1907 lists: 1,433 of 1,433 codes) and a third reader settled the differences; no person has checked them, and the texts are period decipherments, so nothing is claimed as read here. A letter of 30 December 1903 (CDLIV.2a.1904.13.3) also gives the clear of catalogue 10774. Added after the freeze of this folder; the frozen files are unchanged.

## Four cables of December 1907 (issue #4267, 26 Dec 2026)

tox5tox5, with Claude (CC BY 4.0), found that files 1907.18.3 to 18.6 are four cables of Noetzlin: 206 (17 December), 173 (25 December), 48 (29 December) and 348 (31 December). Each has its typed decode list of the time in 1907.18.2, already copied in `telegrams_1904/second_copy/lists_1907.tsv`. 1,270 of the 1,338 words on the forms are the same as in the lists; the others are nearly all spellings. The texts are in `telegrams_1907_dec/`. They are read from the lists of the time; they are not documents of this profile and do not change its measure. The last sheet of 48 is not in the files.

This section and the lines on 1907.18.3-6 were changed by the maintainers after the freeze of this folder.

## The telegram forms of 1908 (issue #4337, 26 Dec 2026)

tox5tox5, with Claude (CC BY 4.0), copied the handwritten forms of 1908.18.2 and set them against the typed lists from which `key_1908.tsv` was made. 59 telegrams have both: 3,784 of 3,981 words are the same (0.951), and most of the rest are spellings. So the lists are a faithful record. Ten forms have no list; their texts, the comparison and one new value, *altesse* = amplement, are in `telegrams_1908_forms/`. The key is not changed, and the forms are not documents of this profile. Added by the maintainers after the freeze of this folder.

## The telegram of 19 December 1903 (issue #4567, 27 Dec 2026)

Vincent Johansson, with Google Gemini (MIT licence), completed catalogue 10775: "Agissez librement au sujet de prix et quantités. Supposais connaissiez intention donner dividende 20 %." The last open word, *pekin*, is worked out: *pekin pauvresse* is "21 %" in January 1904, and the alphabetical row of percentages leaves 1 % for *pauvresse*. So the split that `telegrams_1904/` calls unknown is 20 and 1. A letter of Noetzlin of 30 December 1903 repeats the sense and shows that Limantour sent it. Reading and grounds: `telegrams_1900_1903/reading_10775.md`. The key files are not changed. Added by the maintainers after the freeze of this folder.

One more short cable in this code, of 19 March 1903 (no. 18, Paris, CDLIV.2a.1903.11.113; tox5tox5, issue #4250), has its clear written below it: "fatigue calchas maree delarde frontignan" = "Me suis occupé de votre dépêche 11 Mars. Ecris". *Calchas* (votre dépêche) and *delarde* (Ecris) agree with the key. *Fatigue* (me suis occupé) and *maree* (11 Mars) are new. In 1908 *fatigué* stands in clear. Seen on the scan in the review.

## Remaining gaps

- 101 of 335 code words have no value in the 1908 lists; the 1907 lists give most of them (telegrams_1904/), 32 words still have no period value, 29 of them in no. 204 - blocker: open-codes; the code book is not in the fund.
- cable 48 of 29 December 1907: its last sheet is not in files 1907.18.3-7; the text of that part is known from the list only - blocker: illegible; the sheet is missing. (The 1901 decoder is now done: see the 1900-1903 section; 10 of its 10 entries agree with the 1908 key.)
- 5 of the 54 body words of the four 1900-1903 telegrams have no value (dynamite, Boulingrin, halali; accoler, beable); five others are given by a letter of 30 Dec 1903 (telegrams_1904/clears_in_letters.tsv), and pekin = 20 % is worked out (telegrams_1900_1903/reading_10775.md) - blocker: open-codes; the code book is not in the fund.
- multi-word lines of the lists are misaligned in places - blocker: workable; a human re-reading of the list pages would fix the values.
- telegram 204 (May 1907) has no decode list; the six others have one in CDLIV.2a.1907.18.2 (telegrams_1904/) - blocker: open-codes; George Lasry's values checked on 30 Dec 2026 give 5 more of its words (23 of 29 now), and 6 stay open (massicot, goche, hecate, cabitals, campanile, anemometre).
- images 35-49 of 1907.18.2 copied once only, and six cables of 1904 without a period clear (12 of 80 words open) - blocker: workable.

## Escalation

- [x] siblings - 1908.18.2 (the key) and 1907.18.7 read; 1907.18.3-6 read from the lists of the time (telegrams_1907_dec/).
- [x] clear-pages - the typed lists of 1908.18.2 are the decode pages used.
- [x] known-keys - the 1900-1903 Noetzlin telegrams (catalogue 10764, 10773-10775) use the same code family (magdaleon = vous); applied by Vincent Johansson on 21 Dec 2026 (telegrams_1900_1903/).
- [ ] print - no printed edition searched.
- [x] key-rebuild - key built from the lists, one value set per code word, with counts.
- [n/a] retry - the key was not re-fitted after the single measure, by protocol.

## Next

Telegram 204 of May 1907 has no list: apply the values of all the 1907 lists to it, and measure on a portion not used here, with a freeze pushed before the measure.

Prepared with Claude agents.

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts (fraction_read) are of our reading and are not raised by his.

- Telegram 204, Noetzlin, Paris, to Limantour, 21 May 1907 (CEHM-Carso CDLIV.2a.1907.18.7, image 2): https://www.ww1ciphers.com/m/4278 (Code words read: ww1ciphers 27 of 29; Cyphersolver 18 of 29 (+9 words, 31% of the telegram).). Credit asked: Brice Dudout, partial decoding with the 1908 decode lists (Cyphersolver, 19 Dec 2026); George Lasry, fuller reading (ww1ciphers, 28 Dec 2026).
- Catalogue 10773, Absalon to Noetzlin, 15 Dec 1903 (CEHM-Carso CDLIV.2a.1903.11.129): https://www.ww1ciphers.com/m/4242 (Code words read: ww1ciphers 4 of 5; Cyphersolver 3 of 5 (+1 word, 20% of the telegram; Brice Dudout's note in `telegrams_1904/README.md` already calls the telegram a proposal to buy).). Credit asked: Vincent Johansson, partial decoding (Cyphersolver issue #2944, 21 Dec 2026); George Lasry, accoler = acheter (ww1ciphers, 29 Dec 2026).

## Verification of George Lasry's readings (30 December 2026)

Checked against key_1908.tsv, telegrams_1904/key_1904.tsv and telegrams_1904/lists_1907.txt (lasry_verification.tsv, lasry_verification.md; merged decoding of 204 in reading_204_lasry.md). His transcriptions are the same as ours.

- Telegram 204 (m/4278): ours 18 of 29, his 27 of 29, verified 23 of 29. Four of his values need a one-letter correction of the code word, of a Morse kind, to meet a key entry: dofman → dolman (j'ai votre lettre du, 1904 key), defire → delire (je me), giques → gigues (questions), clumer → plumer (prendre); ressortir passes in clear in the 1907 lists. goche (préoccupé), cabitals (documents), campanile (détermination) and anemometre (avant l'arrivée de) have no key entry and occur once: plausible, not counted.
- Catalogue 10773 (m/4242): accoler = acheter rests on the alphabet only (next to acclamer = acheter) and on the sense; plausible, not counted.
- fraction_read 0.699 -> 0.713 (239 of 335 code words with a value). Class unchanged (not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Noetzlin to Limantour, No. 17, 23 July 1908 (CEHM, image 297)](https://www.ww1ciphers.com/m/3226) (his count: 17 of 17 (deciphered)). The French clear text is complete in his reading (18 words, tox5tox5 and George Lasry). It is copied; the class of the target is about its other pieces too and is kept.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [José Yves Limantour to Édouard Noetzlin, 25 September 1900](https://www.ww1ciphers.com/m/4241). 95% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
- [José Yves Limantour to Édouard Noetzlin, 15 December 1903](https://www.ww1ciphers.com/m/4242). 100% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
- [José Yves Limantour to Édouard Noetzlin, 17 December 1903](https://www.ww1ciphers.com/m/4243). 100% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
