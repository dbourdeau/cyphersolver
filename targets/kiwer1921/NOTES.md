# Kiwer · Red Army radiogram 305, possibly 27/28 March 1921

**Decoded, not read.** The words мобилизационное предписание (mobilization directive) and политработников (political workers) identify the subject. The ending gives имя (name), возраст (age), где (where), в данное время (at present) and работал (worked). It appears to request individual details. Neither the issuing office nor the exact instruction is secure.

[Transcription](tape.txt) · [Partial key](kiwer_sealed_key.json) · [Literal output by run](decryption.tsv) · [Russian words and English glosses](glosses.txt) · [Word count](words.tsv) · [Earlier readings sought](PRIOR_ART.md)

## Source and date

Centralne Archiwum Wojskowe, Warsaw, NDWP Division II, Polish Cipher Bureau, [I.301.8.665/1, PDF pp. 53–58](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=53), fols. 52–57. Page 53 is a cover marked Kiwer. The torn heading on p. 54 has `nr 305.487 gr 28.1850-`, `sekretno`, `brigu 8` and the circled indicator. The other party and the full address are uncertain. The last strip names station 24 and reports interference. The Polish relay marks give 2 and 3 April. The stamp gives 8 April at 22.55.

**[27/28 March 1921] is an inference.** The tape gives два семь ?арта, then один а?реля. Day 28 in the heading could differ from the date of the order cited. The year is absent. The conjectures [приказываю] ([prikazyvayu], “I order”) and [Политупрзапа] ([Politupzapa], possibly the Western Front Political Directorate) rest on причазывау and наиполитэпвзапа / полит?прз??а. All remain holes. The proposed deadline [1 April] also needs a repair.

Both heading and close announce 487 groups. The strips show 436 numeric fields of mixed length. Four at the end of p. 56 strip 7 seem to restart on strip 8. The transcription preserves them after `|dup:`. The decode uses the other 432 fields, including fragments. The missing extent cannot be obtained by simple subtraction. The cut remnant on p. 54 and both printed interference marks are outside the numeric stream.

## Key recovered from ciphertext-only

Join the digits across the usual five-digit spaces. In each triplet look up the first two digits and skip the third. For example, `72025 74232` starts `720 257 423`, giving г о н. Pencil bars on the strips suggest that a Bureau analyst also tried triplets. A Bureau note for Kinżał describes a third-digit null. The structure resembles [Zara](https://github.com/dbourdeau/cyphersolver/pull/2250). The tables differ on all 17 shared pairs in both Zara comparisons. No values were borrowed.

The indicator КИВЕР failed as a keyword. On the original p. 55 transcription, 184 legible prefixes in 188 triplets give just 34 different pairs. A simulated annealing search on that page alone fitted 27 Russian letters to those pairs from random starts. It scored four-letter sequences and penalized deviations from the letter frequencies, extra homophones and fewer than 26 distinct letters. The [sealed table](kiwer_sealed_key.json) records the settings and the training output. The alphabet folds ё, й and ъ into е, и and ь. Some apparent homophones may reflect worn type.

The key stays fixed for both versions. Its SHA-256 after removing carriage returns is `3f1b6f0e257ebee985d7579470f595758e442964481bd693f1959973612ed39f`. For each run try offsets 0, 1 and 2. Take the most prefixes in the table, breaking ties in favor of the earliest offset. No language score selects an offset. The decryption lists all three hit counts, unused edge digits, triplets and literal letters. A question mark means no assignment.

## How much survives

| Tape | Opening p. 54 | Fit p. 55 | Later pp. 56–58 | Whole wire | Holes |
|---|---:|---:|---:|---:|---:|
| [Locked transcription](locked_tapes.txt) | 0/1 | 12/27 | 25/70 | **37/98 (37.8%)** | 61 |
| [Reconciled transcription](tape.txt) | 0/1 | 12/27 | 25/71 | **37/99 (37.4%)** | 62 |

Word boundaries were assigned after decoding. The denominators are minimum estimates over the surviving ciphertext. The opening of p. 56 takes two slots (т, состоя?и?) where the locked tape had one. Both counts include 12 one-letter words and leave подив unexpanded. Telegraph punctuation, list letters, the page continuation авления and the repeated го are excluded. Counting the second copy of го as a hole instead gives 37/100. The [locked division](locked_division.txt) retains the original digits but already discounts doubtful words after inspection of the images.

A different question is how many entries in the [initial list of promising strings](ledger.tsv) stand as words. On both versions **17/20 held-out entries** on pp. 56–58 and **7/11 training entries** survive, excluding punctuation. On the later pages органах and апреля depend on disputed digits. Отделение sits inside мо?отделение. On p. 55 the rejected entries are неуклонного, мобилизационных, сообращении and the семь inside a compound. The list was made after decoding. Its success rate does not measure the share read.

## Checks on the key

The order of work rests on the contributor's record. Pages 54–55 and 58 were transcribed first. A separate keyword screen had already scored p. 58 when the p. 55 key was sealed. Pages 56–57 were reserved by page number and transcribed after the seal, before the recorded transfer. The reconciled version followed inspection with the decode in view. There was no public freeze or registered holdout. [Input hashes](inputs.sha256) check the files distributed here and do not establish chronology.

The fixed key on pp. 56–58 beats each of 10,000 letter shuffles and 10,000 alphabet permutations on both tapes using the repository's Russian Wikipedia sample. This also holds for the locked pp. 56–57 alone and for the reconciled tape with internal breaks only at printed interference. The tests keep unknown positions fixed and exclude windows across breaks. They test the table given the structure. A separate internal check refitted 99 shuffled training tapes preserving masks, odd and even positions' pair frequencies and adjacent repeat count. None matched the later-page score. That historical refit used a different Wikipedia extract and is separate from the replay below.

From the repository root run

```sh
python targets/kiwer1921/replay.py
python docs/_replay.py kiwer1921 --check
python targets/kiwer1921/compare.py
python targets/kiwer1921/ru_validate.py
python targets/kiwer1921/ru_validate.py --control
```

The first command checks the hashes, reconstruction and counts. The shared replay uses reversible Latin codes for Cyrillic and checks the literal divisions, including uncertain strings. Use words.tsv for the strict count. The Russian adapter runs the repository validator on the [whole stream](validation.tsv). Of 704 triplets, 639 have assignments. Pair 47 drops out after reconciliation. The validator scores 480 four-letter windows, with 65 unknowns and 14 run boundaries excluded as gaps. It passed at −2.857 against a best shuffled refit of −3.713. The artificial control was underdetermined.

## Transcription doubts

[All 101 differences and checks](disagreements.tsv) give pixel and relative coordinates in the original images. Fields there follow the locked numbering with suffixes for insertions. The decryption numbers surviving fields in order within each strip. The worn 9 usually has an open bowl and a long right stem. The 4 has a projecting crossbar. The heading and relay figures help distinguish them. No second full reception was located.

- P. 54, field 6 and right edge. Read: 1764 and a cut trace of 1. Checked: image, decode, transcription. No fifth figure supplied.
- P. 55, strip 1. Read: 72 3253 before 72025 and 99798 in place of 94748. Checked: image, decode, transcription. This restores the repeated го and leaves не?клонного.
- P. 55, strips 2–3. Read: 237?4 and ????2. Checked: image, decode, transcription. Only the last figure of the latter is clear.
- P. 55, strip 4. Read: 49588 and 41198. Checked: image, decode, transcription. Alternative 99588 gives the same е. Alternative 91198 costs семь.
- P. 55, strips 7–9. Read: 35897, 22031 and 7256. Checked: image, decode, transcription. No final х in мобилизационны?. The short field motivates a fresh offset. The following на stays doubtful.
- P. 56, strips 4–5. Read: ?9728 and 97994. Checked: image, decode, transcription. Органа? ends with an unmapped 97. Only strip 5 explicitly marks interference here.
- P. 56, strips 7–9. Read: 3990 45046 1340 340 before the restart, 0 before 023 and 320?9. Checked: image, decode, transcription. The dot supplies no digit.
- P. 57, strips 2, 3, 5 and 8. Read: 4133?, ?4352, 35?48 and 920?5. Checked: image, decode, transcription. The trace in 35?48 cannot establish 0 for апреля.
- P. 57, strip 10. Read: 0577. Checked: image, decode, transcription. No written break follows it. Continuing without the split gives the same letters.
- P. 58, strips 1–3. Read: 73471, 43220, 20142, 56290, 13050 and 3943. Checked: image, decode, transcription. Alternative 13220 would give занимает for данимает. Restarting after 3943 preserves из and работал.
- P. 58, strip 5. Read: 91134. Checked: image, decode, transcription. A stray mark permits 91434. Only the final punctuation changes.

## Remaining gaps

- Address, interrupted strips and worn digits - blocker: illegible. The extent of the losses is unknown.
- Unmapped pairs and doubtful fitted letters - blocker: no-key-material. No matching table or parallel was found.
- Issuing office, order, dates and list items - blocker: too-short. Only one damaged wire is available in this key.
- Earlier translations - blocker: needs-physical-access. CAW I.301.8.645 and 659 have no online scans.

## Escalation

- [x] siblings — checked adjacent files and searched for matching digit runs through other volumes.
- [x] clear-pages — inspected the cover, annotated strips and the March–April translation series. The pencil bars alone cannot establish what the Bureau eventually read.
- [x] known-keys — examined the solved-cipher books and compared the Zara tables and keyword construction.
- [x] print — checked the [Russian and Polish sources and catalogues](PRIOR_ART.md).
- [x] key-rebuild — tried changing rare values and extending the table from context. Even this gave приуазываю and политупрз?па on the locked tape.
- [x] retry — kept those guesses outside the key and repeated the fixed-table test after reconciling all strips.

## Credit and AI disclosure

Craig Vander Galien. Sources include the Polish intercept staff and Cipher Bureau, CAW-WBH, Internet Archive, the WBH survey contributors, the Zara analysis, Wikipedia contributors and the Soviet diplomatic document collections. The Russian validation uses the Stomoniakov corpus assembled by tttzqw with Gemini 4 Carbon and adapts the Rewolucja, NATISK and Konsul scripts.

Google Gemini transcribed the wire, fitted the key and proposed readings. OpenAI Codex checked the images, key and controls and prepared the edition, replay and submission. All model reviews were internal.

Human review: Craig Vander Galien reviewed this reading.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.665/1, p. 53, 27–28 March 1921](https://www.ww1ciphers.com/m/15210). 88% of the words of his text stand without brackets. Our own key on our own transcription gives 40% letter for letter. State kept: the document has no text of its own in our profile.
