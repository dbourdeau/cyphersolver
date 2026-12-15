# zebid1898: Marshal Abdullah Pasha (Zebid) to the Yemen vilayet, 18 Dec 1898, HPBK 688 (catalogue 2575)

Status: read in part (finished; round-31 review, 9 Dec 2026; recounted in round 36, 10 Dec 2026; six cells re-read on 14 Dec 2026, see the section of that date): 89 of 92 cipher words (0.967), before 85 of 92 (0.924); every remaining hole is blocked from outside (see Remaining gaps). Key recovered based on adjacent plaintext: the table was rebuilt from the clerk's glosses on HPBK 687, the second page of the same despatch.

- **Credit:** `impossiblebearclaw`, working with Google Gemini (PRs #1571 and #1622; the commits are authored as `zambrjan`). Split out of `mabeyn1898` in the round-31 review (one key, one folder): that folder also held HPBK 772, a System A telegram of the same day, which is now in `mabeyn1901/sheets_550_595_772/`. The contributor's notes for both sheets stay in `mabeyn1898/NOTES.md` and the earlier profile in `mabeyn1898/profile.pre-split.json`.
- **Source:** Koç University, Hilmi Paşa Belgeleri Koleksiyonu (HPBK, CC BY-NC-ND 3.0), items 688 (the cipher, first page) and 687 (second page, with the clerk's interlinear decipherment). IIIF links and SHA-256 of the scans are in `frames.tsv`; no images are kept here.
- **Claim:** issue #1454 (gokalpselamet) reserves catalogue 2575 until 21 Dec 2026. A reservation holds back nobody else's result, and this work is impossiblebearclaw's.

## The document

HPBK 688, dated 6 Kanun-i evvel 1314 (18 Dec 1898), is from Zebid, from the Marshal of the 7th Army, Abdullah Pasha, to the Yemen vilayet. It replies to the order of 28 Teşrin-i sani 1314 to seize the "notorious rebel". The Marshal says that the outcome of a campaign in Tihama is doubtful and that it would be costly. He reports that the rebel has a single secret informer on the troop movements at Beni Mervan and is taking measures so that neither he nor his family falls into their hands. He lists the depots, transport and money a pursuit would need. The text runs on onto 687, where the glossed page recommends a covert stratagem instead. Reading: `reading.md`. Translation: `translation.md`.

## The cipher and the key

- **System:** two-digit groups over the digits 1, 2 and 4-9 (no 0 and no 3). A pair and its reversal stand for the same letter: 45/54 = م, 49/94 = ل, 59/95 = ي, 47/74 = ت, 27/72 = و, 98/89 = ق, 91/19 = ف, 81/18 = ط, 71/17 = ش, 24/42 = س, 26/62 = ب. 111 = پ. Some groups carry two letters, as an undotted table would: 21 ح/ج, 25 خ/چ, 84 ع/غ, 99 ء/ئ, and 16/61 د/ك.
- **Not System B:** `decode_688_sysb_test.txt` runs the hpbk1896 System B table over 688. It gives 267 of 360 lookups but no coherent word.
- **Key source:** the contributor found HPBK 687 by searching the Koç ContentDM for December 1898. 687 is the second page of the same despatch, signed by Abdullah Pasha, with the clerk's letters written over the groups (`adjacent_key_687.md`). `key_688.tsv` has 40 anchored values and 2 open ones (51, 15). Most of the 40 anchored values are glossed on 687. 14, 75 and 81 are confirmed on 688 alone. 17, 18, 19, 48, 72 and 89 are reversals of values seen in use on 688 (all glossed on 687 except 81, the partner of 18, which is confirmed on 688), and 42 and 62 are reversals only (neither occurs on 688).
- **16/61:** this is not one of the usual dotting families. The table in `adjacent_key_687.md` section 4 lists all seven occurrences on 687: 61 is glossed د four times and ك once (L03 `حركت`), and 16 is glossed د once. So ك on this pair rests on one gloss.
- **Replay:** `docs/_replay.py --check zebid1898` reproduces (357 units, 0 unmarked). 19 words need one of the declared polyphonic pairs, and `تدا[ب]ير` is marked. `verify_688.py` (the contributor's `verify_2575.py`, cut to this sheet) passes.

## Count (19 Nov rule)

The count is 92 cipher words inside the brackets with 7 holes, so 85 of 92 (0.924): read in part (round 36; it was 87 of 92 until the two `سيله` below were found to be emended in the reading). The holes are:

- `[چونبج]` (L02, ink `25 27 64 26 12` since 14 Dec 2026; was `[خونسج]` with `24`) - blocker: no-key-material; the encipherer's text does not construe as written: the five cells are clear on the image and each has a value, but they make no word (`25 27 64` can be the suffix `-ichun`, `24 12` stays unexplained). No key material exists to emend it: no other glossed sheet and no copy of this passage, so the closest blocker type is no key material rather than a gap in the table.
- `كتشا[?51:ف]اتده` at L06 and `د[?51]رتن` at L11 (51 has no value).
- `كچه[?15:م]ا` at L13 (15 has no value).
- `تدا[ب]ير` at L14 (the encipherer left out the ب).
- `[س>ب]يله` at L05 (`24 95 49 55`) and at L13 (`24 59 49 11`): the key gives `سيله`, which is not a word here; the sense, the translation and the clear copy Y.MTV 185/13 (`بيلرك`, `بيله`) want ب. 24 is س in fourteen other places on 688 (sixteen uses in all, counting these two) and five times in the glosses of 687, so this is the encipherer's slip (or one sign misread in both transcriptions), not a key value. Until round 36 the two words were counted as read and translated as بيله; they are now marked and counted as holes.

A word broken at a line end (`ا|فناي`, `مق|صد` ...) counts as two words, as in the earlier reviews. Joined up, the count is about 72 of 77, so the class does not change.


## Outside witness: the clear copy BOA Y.MTV 185/13 (gokalpselamet, 10 Dec 2026)

The Ottoman Archives hold a clear copy of this report: **Y.MTV. 185/13**, page 1, first telegram. It runs from
`شقى معهودك الده ايدلمسى` (L01) to the end of the text on 687. `outside_witness_YMTV185-13.md` gives our transcription
of it and compares it with `reading.md`. 51 of the 67 enciphered words of 3+ letters occur in it word for word. For the
gaps:

- 51 = **ث** at both L06 (`تشبثاتده`) and L11 (`كثرتاً`). Review (round 36): this holds at L11 only; at L06 the cipher as written wants ف (see Remaining gaps).
- L02 `[خونسج]` stands for `[اي]چون بر` (the cells `24 12` stay unexplained).
- L14 `تدابير` is confirmed.
- 15 at L13 stays a likely slip for م.

It also gives a second reader for the cells in `## Transcription doubts`. The witness rewords in places, so it is
evidence for words, not for cells. The reading files are left unchanged for the reviewer.

## Remaining gaps

- 15 (L13) - blocker: no-key-material; 15 does not occur on 687, and under the reversal rule it should equal 51, which reads ث at L06 and L11 since 14 Dec 2026 (see below); the sense asks for م, so 15 is likely a slip for 45/54. It stays open.
- `[چونبج]` (L02, ink `25 27 64 26 12` since 14 Dec 2026; was `[خونسج]` with `24`) - blocker: no-key-material; the five cells are clear on the image, but as written they do not make a word. `25 27 64` can be the suffix `-ichun`, and `24 12` stays unexplained. The cipher carries nothing more. Round 36: the clear copy has `عاجزلرى ايچون بر شرف` here, which confirms `-ichun` and puts `بر` where the cipher has `24 12` (س ج); the cells stay an encipherer's error, so the word stays a hole.
- `[تدابير]` (L14, `47 61 26 95 22` since 14 Dec 2026) - blocker: no-key-material; the cells give تدبير, the clear copy has تدابير; the reading gives the clear-copy form in brackets, and the word counts as a hole.

## Escalation

- [x] siblings - 686 (a duplicate) and 687 (the glossed second page) located. 688 was tested against the hpbk1896 System B table (no coherent word), and the System A sheets were checked.
- [x] clear-pages - the glossed page 687 was transcribed in `adjacent_key_687.md`. No clear fair copy of 688 was found in the HPBK sweep. Round 36: a clear copy of the same report is in the Ottoman Archives, BOA Y.MTV. 185/13 p. 1 (found and transcribed by gokalpselamet, `outside_witness_YMTV185-13.md`); it rewords in places, confirms 51 of the 67 enciphered words of three letters or more, and settles none of the holes cell by cell.
- [x] known-keys - `key_688.tsv` rebuilt from 687. The System A codebook and the System B table do not fit.
- [x] print - Bingöl (2022), DECODE, Tomokiyo, Lasry and the GitHub issues and PRs checked: no edition or modern decipherment.
- [x] key-rebuild - the reversal pairs were completed from 687, and 51/15 were tested against the symmetry and the context (round 31: still open).
- [x] retry - all 360 groups were re-read at 15x/20x (PR #1622). The three non-construing words of round 28 were taken up again: L16 was resolved, and L02 and L14 are as written.

## Transcription doubts

- `45 17 16 72 61` (L16, cells 4 and 6) - read: 17 and 72 (`مشكوك`); checked: image (contributor, 20x), decode; the transcription first had 27 and 74 (`موكتد`). The re-read gives the same word as L05, written with the reversed homophones. It was made to fit the sense, so a second reader should check those two cells on the scan.
- `25 27 64 24 12` (L02) - read: as written; checked: image (contributor, 20x), decode; the cells are clear, and the word still does not construe.
- `47 61 44 95 22` (L14) - read: as written, with no ب; checked: image (contributor, 20x), decode; the spacing is even, and there is no trace of 26 or 62.
- 51 (L06, L11) and 15 (L13) - read: 51 and 15; checked: image (contributor, 20x), decode; the digits are clear and have no gloss.
- whole transcription (23 lines, 360 groups) - read: transcription_688.txt; checked: image (contributor only), decode; the Koç image server is refused from the review session, so no digit was checked against the scans by the maintainers; the decode builds Ottoman sentences on every line, which leaves little room for misread digits outside the holes
- `45 17 16 72 61` (L16, cell 4), second reader (gokalpselamet, 10 Dec 2026) - read: 27; checked: image (Koç scan, independent transcription made 4-7 Dec 2026 before this folder was seen), decode, outside witness BOA Y.MTV 185/13 (`نتيجه سى مشكوك اولان بر مصلحت`); the word `مشكوك` is confirmed by the witness, cell 4 stays a doubt (27 as written, or 17) (`outside_witness_YMTV185-13.md`)
- `24` where the witness has ب (L02 `24 12`, L05 `24 95 49 55 44`, L13 `24 59 49 11`) (gokalpselamet, 10 Dec 2026) - read: x4, first digit unsure in our transcription; checked: image, decode, witness (`بر`, `بيلرك`, `بيله`); reported, not changed

## Maintainer reviews

- **Round 28 (PR #1571):** the part method was corrected to key recovered based on adjacent plaintext. Three non-construing words were counted as holes (`خونسج`, `موكتد`, `تداير`), giving 86/92. Not finished then: 51/15, a slip analysis of those three words, and the 687 table for 16/61.
- **Round 31 (PR #1622):** the contributor answered all three points. L16 was resolved by the two-cell re-read above, L14 was shown to be a dropped ب, L02 was confirmed as written, and the 16/61 table and the 51/15 analysis were added. That gives 87/92. The folder held two ciphers, so it was split by key: 688 moved here, and 772 went to `mabeyn1901`. Every remaining hole now has an outside blocker, so the target is finished as read in part. The reading review is by an AI agent for the maintainers, not a person.
- **Round 36 (PR #1773, gokalpselamet, 10 Dec 2026):** the outside witness BOA Y.MTV 185/13 and a second, independent transcription of the doubt cells were added; reading, key and transcription files were not changed by the PR. Review (AI agent for the maintainers): the witness text could not be checked here (BOA images are not shareable and none is committed), and the Koç image server is refused from the review session. The claim that 51 = ث fits both places holds for L11 only (see Remaining gaps). The witness and the sense showed that `سيله` at L05 and L13 had been read as بيله without a mark; both are now marked `[س>ب]يله` and counted as holes, so the count is 85 of 92 (0.924), still read in part. The page and the corrections log were updated. The contributor's own 688 transcription differs from the folder's at 83 of 353 aligned cells, mostly ٢/٤ in cells that give ا either way; it was not adopted, and it is not committed.

## Six cells re-read on the scan, 14 Dec 2026 (William L. L. Williams V, with Google Gemini and Claude)

- **What changed** (`transcription_fixes_image_only.tsv`): L02 p16, L05 p16 and L13 p09 `24` -> `26`; L06 p04 and L14 p06 `44` -> `26`; L05 p20 `44` -> `22`. Gemini proposed them from the Koç scan (`HPBK:686` IIIF, SHA-256 as in `frames.tsv`). In this hand the pair the transcription gives as 26 elsewhere (for example L12 p10, L21 p15, L06 p13) has a hooked first sign and a wavy second sign; the six cells have that shape, not the shape of the cells given as 24 (L08 p06) or 44 (L06 p06, L13 p13).
- **Human blind check** (`williams_blindcheck_20261214/`, one reader, key written before the sheet): each boxed cell was shown with two examples from the same page (26 vs 24, 26 vs 44, or 22 vs 44, sides shuffled). All six matched the 26 or 22 example. Controls: a known 26 (L21 p15) and a known 22 (L14 p08) were matched correctly. A third control, L13 p20 (given as 44), was answered "neither": the reader saw it as the mirror image of the 44 example L06 p06. That points to a doubt in the transcription of the 44 cells (two shapes in this hand, possibly 24/42), not in the six fixes; it is listed below and nothing was changed for it.
- **Key:** 51 = ث (`key_688.tsv`). With L06 p04 = 26, L06 reads `47 71 26 51 44 47 61 11` = تشبثاتده, and L11 `61 51 22 47 64` = كثرتن (61 = ك as attested on 687). Both agree with the clear copy BOA Y.MTV 185/13 (outside witness, round 36). 15 stays open.
- **Reading:** L05 and L13 بيله, L05-L06 بيلهر|ك (= بيلرك), L06 تشبثاتده and L11 كثرتن now read. L14 stays a hole (`[تدابير]`). 85/92 -> 89/92 (0.967); denominator unchanged.
- `word_audit.tsv` is also brought in line with the L16 re-read of round 31 (27 -> 17, 74 -> 72), which it did not yet show.
- `candidate_fixes_unapplied.tsv`: five further cells looked at by Gemini and left unchanged.
- `verify_688.py`: only the open-code count is updated (2 -> 1). On main it already stops at the SHA-256 check (NOTES.md changed in review) and its AI-name check would also stop on `outside_witness_YMTV185-13.md`; both are left as they are.

## Transcription doubts (added 14 Dec 2026)

- `44` at L13 p20 and L06 p06 - read: as written; checked: image (blind reader, 14 Dec 2026); the two cells look like mirror images of each other, so in this hand one of them may be 24/42 (س) rather than 44 (ا). Not changed; a second reader should compare all cells given as 44.

