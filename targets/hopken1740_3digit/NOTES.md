# Höpken and Carlson, Pera, 9 April 1740: the syllabic three-digit code (Riksarkivet, Diplomatica Turcica I/9/25)

Status: in progress. The transcription of the cipher passages is settled from two blind readings and the bare copy;
the code list rebuilt from the chancery's gloss is partial (184 groups, 19 confirmed). The registered held-out test of the
code list missed its pass mark. The gaps below are workable.

## Document

- Riksarkivet, Diplomatica Turcica, SE/RA/2119/2119.1/I/9/25 (R0003628). Carl Fredrik von Höpken and Edvard Carleson
  [Carlson], Pera (Constantinople), to the King of Sweden, 9 April 1740; the cipher passages are set in clear Swedish.
- Two copies in the volume:
  - images 93-95, the glossed copy: the chancery struck through each cipher passage and wrote the Swedish above it;
  - images 97-100, the bare copy: the same text without a gloss (image 100 left holds its last ten groups and the signature).
- Images: `https://lbiiif.riksarkivet.se/arkis!R0003628_00093/full/max/0/default.jpg` (93-100); viewer
  `https://sok.riksarkivet.se/bildvisning/R0003628_00093`. Riksarkivet images are free to use; none is committed here.
- shimakaze-maker paired the two copies (issue #2048), and Daniel Bourdeau checked the pairing on 13 Dec 2026
  (targets/hopken1740, section "Glossed and bare pairs in I/9/25").
- In the whole 1740 volume this code occurs only in this dispatch. All 463 thumbnails of I/9/25 were screened, and 36 glossed
  candidates at 2000 px. Every other cipher page uses a four-digit code (hopken1740 or hopken1740_code3), or the
  three-digit letter cipher of images 75 and 78 (values 100-163). That letter cipher is not this code, and neither is the
  hopken1739_3digit cipher. The 1739 and 1741 volumes were not searched.

## Who read it before

The chancery decipherer in Stockholm, in 1740, wrote the Swedish over every passage of images 93-95. That gloss is the
decipherment of the time. Nobody since has transcribed the groups or rebuilt the code. No key for this code is in the
repository, and none was found in the hopken siblings. Print was not searched (see Escalation).

## The code

Groups 103-885, 184 distinct in 717. The values are syllables and letters with several groups for common sounds, and a few
whole words (862 att, 404 oss, 726 wi). *negociation* = 566 456 588 401 588 422 (ne-go-ti-a-ti-on), *honom* = 614 842 814,
*uti* = 790 588, *attention* ends 588 422. The groups run on with no word division.

Marks over a group stand for vowel diacritics, as in the hopken1739_3digit cipher. A ring gives å and a double tick gives
ä, ö or y: 512° på (512 = pa), 568° så, 877° wå (in *wårt*), 243° nå (*något*), 167″ fö (*för*), 380″ mö (*möter*), 614″ hö
(*höra*), 660″ my (*mycket*), 682″ kiä (*kiärt*). The marks were noted from the bare copy only, 49 of them (24 rings,
25 double ticks), as a best effort at half scale. The glossed copy carries them too (°862 at R2-095-19). They are not in the
group columns of the transcriptions and were not used in the code list.

## Transcription and settlement

- **Reader 1** (14 Dec 2026) transcribed images 93-95 passage by passage for the registered test below:
  `transcription_reader1.tsv`, 80 passages, 683 groups. It left out runs whose gloss it could not read.
- **Reader 2** (14 Dec 2026) made a blind second reading of all 61 glossed passages: `transcription_reader2.tsv`, 717 groups.
  It had not seen reader 1's files or any key work. It checked 72 doubtful digits against the bare copy. Its notes say that,
  to find matching lines, it looked at reduced views of the bare pages, which made some bare digits legible before it had
  finished the glossed lines.
- **Agreement:** the two readings agree on 621 of 683 aligned groups. They disagree on 62 single groups, and reader 1 left
  out 34 groups that reader 2 has.
- **Bare copy** (`bare_copy.tsv`, images 97-100) was transcribed in full at half scale on 14 Dec 2026 to settle the
  disagreements. It is not a blind reading: for image 97 the reader had seen reader 2's groups for image 93 beforehand.
- **Settlement** (`settlement.tsv`): each of the 62 disagreements was decided on enlarged crops of the glossed copy (2.5-5x)
  and of the bare copy. Reader 2's reading was kept 58 times, reader 1's 3 times (300, 151, 826), and once neither:
  R2-094-15 group 11 is 588 in both copies, where reader 1 had 688 and reader 2 586. A 63rd row records a copy difference on
  which both readers agree. The settled transcription (`transcription.tsv`) differs from reader 2 at 4 groups and from reader 1
  at 59 of its 683.
- **The two copies:** the bare copy is identical to the settled glossed copy at 715 of 717 groups. The two differences:
  - R2-094-11 group 12: glossed 512 with a clear flag, bare 612. The gloss reads *part* over 512 363, and 363 = rt is
    confirmed, so the bare 612 is a copying slip.
  - R2-094-11 group 5: glossed 151, the flag of the 5 detached over the digit; bare 161. 151 = o fits *förtroende*
    (287 tr, 151 o, 612 en, 507 de), and 161 occurs nowhere else.
- **Upstream note corrected:** the hopken1740 notes report 611 against 511 and 734 against 754 at the Bonneval line. At high
  zoom both copies read 117 500 511 202 877 734 (the glossed 5 carries its flag; the bare 734 has a double tick).
- **Gloss text:** `gloss.txt` gives reader 2's gloss with one change. In R2-093-05 the first word is *Den*, not *Om*: the
  image shows a capital D, reader 1 read *den*, and 507 185 = de-n as in R2-094-13. The gloss readings of the two readers
  differ somewhere in 44 of the 61 passages (most are spelling; some are words). Those were not settled on the image, apart
  from this one. Reader 1's glosses stay in `transcription_reader1.tsv`.

## Transcription doubts

- The hand of the glossed copy writes 5 as a 6 with a small detached flag. Without the flag a 5 reads as 6, and reader 1
  read many flagged 5s as 6 (415/416, 495/496, 685/686, 865/866). Every such place was checked for the flag.
- At the start of a group the glossed hand's 3 often looks like an 8 under the strike. At 8 places (308 four times, 333,
  370, 330, 384) the bare copy's clear 3 was followed.
- Two 8 forms: a normal 8 and an e-shaped 8. The e-shaped one is easy to take for a looped 2 (468, 268, 837).
- The bare hand's final 8 can look like a 6: 588 at R2-094-15 was first taken as 586 on the bare copy as well.
- Decisions that stay doubtful:
  - R2-093-21 group 4: the glossed first digit looks like 8 (reader 2: 800). Settled 300 from the bare copy and reader 1.
  - R2-094-11 group 5: 151, against the bare 161 (above).
  - R2-094-13 group 7: the glossed first two digits are similar loops (826 or 886). Settled 826 from the bare copy and reader 1.
  - R2-095-02 group 5: the glossed middle digit shows no clear flag (160). Settled 150 from the bare copy and reader 2.
  - R2-095-21 group 9: 745, the last digit crossed by a gloss stroke. Settled from the bare copy.
- About 42 gloss words are marked uncertain by reader 2 (its doubt column).

## Code list

`build_key.py` (the frozen script of the held-out test, unchanged) divides each gloss among its groups by dynamic
programming and re-estimates the values until the division stops changing. It was run on the settled transcription with
`seeds.tsv`: the 30 hand-read anchors of the test, less three whose digits were misread in reader 1's transcription (861,
416, 808). `key.tsv` counts passage sightings only; seeds are not counted as sightings.

- 184 groups: 19 confirmed (seen at least twice, every sighting the same value), 97 mixed, 68 seen once.
- 68 groups have the same value at least twice. They cover 518 of the 717 groups of the text (the common ones: 185 n 30 of
  34, 751 r 26 of 28, 507 de 24 of 26, 726 wi 13 of 14).
- Built separately from each raw reading (`key_reader1_build.tsv`, `key_reader2_build.tsv`), the two code lists share 156
  groups and give the same value for 92. The settled value equals both builds for 84 groups (13 of them confirmed); this is
  the `both_builds_agree` column.
- The values are machine divisions of a gloss that is sometimes abbreviated (*hoo* for *honom*, dashes in place of words) or
  uncertain, so a "mixed" group is often a right value with one bad division. Nothing was tuned against the old test.

Bare copy as a second witness (the same text, not a test): 716 of its 717 groups are in the code list (161 is not), and 82 fall
on confirmed values.

## Registered held-out test of 14 Dec 2026: a miss

`heldout_2026-12-14/`. The protocol (PROTOCOL.md) was written before any transcription: train on images 93-94, hold out
image 95, pass at 60% or more of valued groups decoding to the gloss (exactly or as a spelling variant) and above every
shuffled-key control. The code list and scripts were frozen at 00:25:28 UTC (FREEZE.sha256). The hash file carries an
RFC 3161 DigiCert timestamp (FREEZE_digicert.tsr, 00:25:59 GMT). Image 95 was transcribed after the freeze.

**Result: 81 of 142 valued groups = 57.0%, against the 60% pass mark: a miss.** The best of 1,000 controls reached 23.2%
(mean 15.0%). After the run, as exploration and not a test: values confirmed in training were right on the held-out page 26
times in 28, and values seen once 8 times in 36. The training reading was reader 1's, which the settlement shows misread
about one group in eleven. The test was not rerun on the settled transcription; any new test needs fresh text in this code,
and none exists in the 1740 volume.

## Files

| File | What |
|---|---|
| transcription.tsv | settled transcription: 61 passages, groups, gloss, doubts (settlement notes appended) |
| transcription_reader1.tsv, transcription_reader2.tsv | the two raw readings |
| settlement.tsv | the 63 decisions: reader 1, reader 2, bare copy, settled value, basis |
| bare_copy.tsv | the bare copy, images 97-100, line by line, with the diacritic marks |
| gloss.txt | the chancery's gloss, passage by passage |
| key.tsv, segmentation.tsv | code list and the division of each gloss among its groups |
| key_reader1_build.tsv, key_reader2_build.tsv | code lists built from each raw reading (with seeds_original.tsv) |
| build_key.py, seeds.tsv, seeds_original.tsv | the builder and its anchors |
| heldout_2026-12-14/ | the registered test: protocol, frozen files, hashes, timestamp, result |
| replay.py | recomputes every figure above from these files: `python3 -IB replay.py` |

## Remaining gaps

- Gloss words not settled between the readers in 44 of 61 passages. Blocker: workable. Settle them on the image (reader 2's
  doubt column and `transcription_reader1.tsv` list the places), then rebuild the code list.
- 165 of 184 groups not confirmed (97 mixed, 68 single). Blocker: workable. Divide the passages by hand where the gloss is
  abbreviated, and record the diacritic marks in the transcription.
- The five doubtful digits listed above. Blocker: illegible; both copies were used.
- No fresh text in this code for a new registered test: the 1740 volume has none. Blocker: workable. Search the 1739 (I/9/23,
  I/9/24) and 1741 volumes, and the King's side of the correspondence, for other passages in this code.
- A Swedish reading of the dispatch (clear text with the gloss in place) and an English translation are not made. Blocker:
  workable.

## Escalation

- [x] siblings: all of I/9/25 screened (thumbnails, then 36 glossed candidates at 2000 px); this code occurs only in this
  dispatch. [ ] the 1739 and 1741 volumes are not searched.
- [x] clear-pages: the gloss is the decipherment on the despatch itself; the bare copy collated in full (715 of 717 groups
  identical).
- [x] known-keys: not the four-digit codes of hopken1740 and hopken1740_code3, not the hopken1739_3digit letter cipher, not
  the 100-163 letter cipher of images 75 and 78.
- [ ] print: no search for an edition of this dispatch or of the code was made.
- [x] key-rebuild: code list rebuilt from the gloss; the registered held-out test missed (57.0% against 60%).
- [x] retry: every reader disagreement decided on 2.5-5x crops of both copies; five decisions stay doubtful.

## Credits

- The chancery decipherer of 1740: the gloss (key or decipherment used).
- shimakaze-maker: the pairing of the glossed and bare copies (issue #2048); checked by Daniel Bourdeau.
- Andrew Beling (ajbeling), with AI agents: the two readings, the settlement, the collation with the bare copy, the code list
  and the registered test.
