# Department of State code telegrams on Cuba and the Maine, 1896-1898

Thirteen telegrams sent to the Department of State in the 1876 code (*The Cipher of the Department of State*, the "Red Code") survive with their code groups on the form, in four consular and diplomatic despatch volumes now on NARA microfilm. They come from Havana (Springer, Lee), Madrid (Woodford), Kingston, Jamaica (Dent), and St Thomas (Hanna, consul for San Juan). Three of them concern the USS *Maine*: Lee's two telegrams of 25 January 1898 (the Spanish authorities' objection to the visit, then the ship's quiet arrival) and Woodford's of 27 January (Spain will return the courtesy). Eleven forms carry the Department clerk's decipherment written over the groups. Woodford's and Hanna's do not; their texts are known from Woodford's own clear confirmation and from the Department's decoded copy.

**What stays open.** Nothing in these thirteen texts. The texts themselves are not new: the Department's clerks deciphered them when they arrived, in 1896-1898, and FRUS 1898 prints three of them in clear (Lee's two of 25 January, nos. 991 and 992; Woodford's of 27 January, in his despatch No. 131, no. 1003). What is new here is the set of forms with their groups; the two office rules (below); and the check of the groups against the printed codebook (237 of the 268 groups by script, 34 by eye). The frozen test of the Madrid rule cannot tell it from one other digit order, which swaps the last two digits; the codebook pages decide between them (below). Whether Spain read any of these telegrams is not known: a warning of March 1898 (below) says Madrid had the codebook, and any claim that a Spanish office read these texts is inference. These rolls hold other cipher telegrams of 1897-1898 that are not in this folder: Lee of 1 Dec 1897, 10 Dec 1897 and 10 Jan 1898 (T20 roll 131, frames 0363, 0407, 0507) and Hanna's of 28 Apr and 22 May 1898 (M76 roll 21, frames 0048, 0079). They were transcribed once or not at all.

## Frozen test: passed

The test asked whether Woodford's groups follow the digit rearrangement that Weber describes (*Masked Dispatches*, 2013, p. ix and p. xvi n. 3), each codebook number sent with its digits in the order d1 d5 d4 d2 d3. Weber shows it on General Porter's telegram from Paris of 13 June 1898 (M34 roll 119); Woodford's telegram shows it at Madrid in January 1898. It is called the Madrid rule below for that reason only. It was planned before the printed codebook was consulted. The anchors were the one-word glosses of the Havana and Kingston telegrams only, plus six values printed by Weber. A dynamic programme aligned Woodford's 16 groups with his clear confirmation. A group fitted when one of its words sorts between the glosses of the nearest anchors to its transformed number.

- **Plan and stamp.** The plan (`verification/PLAN.md`), the script, the settled transcription and both transcription files were hashed (`verification/freeze/MANIFEST.sha256`, sha256 f1b7bd4d…f313). The hash was stamped by timestamp.digicert.com (RFC 3161) at 19:28:56 GMT on 11 Dec 2026. The test was then run once (`verification/RESULT_woodford.json`). The stamp's signature checks against DigiCert's root (DigiCert Trusted Root G4), and its imprint is the manifest's hash. The test was not run through `tools/holdout`, and the result file does not record the manifest's hash: the order "stamped, then run" rests on the local file times only (result written at 19:28:59 GMT, three seconds after the stamp).
- **Pass bar.** At least 75% of groups fit, and no permutation other than the rule and 14523 reaches the rule's score (permutations are written as the order of the sent digits that gives the codebook number; the rule is 14532). 14523 differs from the rule only in the last two digits, which the anchors could not separate in the plants, so the bar was set before the freeze to allow it to tie.
- **Result: pass.**
  - Weber's rule fits 16 of 16 groups. So does 14523 (16 of 16): the test does not separate the two.
  - The best of the 118 other digit orders fits 12 (14325).
  - The numbers as sent fit 2.
  - Two hundred shuffles of the anchors' glosses gave at most 9.
- **Plants.** Before the freeze, five of six glossed telegrams were re-enciphered by the rule and found. The miss was a four-group text.
- **Plan error.** The plan says 17 groups; Woodford's telegram has 16. The bar of 13 was met either way.
- **Order of work.** The agent worked out about ten of Woodford's groups by hand while reading the images, before the plan was written. The force of the test rests on the comparison with 118 permutations and on the gloss shuffles.

## After the freeze: the printed codebook

The codebook is online: NARA T1171 roll 1, catalog id 417267710. A group is page × 100 + entry, and the image is page − 3 up to page 368 and page − 2 from page 384. This was found for `targets/roosevelt1903` and `targets/kobe1918`.

- **Woodford.** All 16 groups, under the Madrid rule, were read on the page images (`verification/codebook_check.tsv`): Spanish government, appreciate, friendly, character, visit, of the, Maine (38459), Havana, and will return, courtesy, sending, Spanish, ships, principal, ports, the United States. The codebook decides against 14523, which gives other entries: 36709 would be 30967, "On Friday", not 30976 "Friendly"; 39584 would be 38495, "Is maintaining", not 38459 "Maine".
- **Hanna.** All 16 groups read as sent. The five digits the transcribers doubted resolve to the decoded copy's words; the alternatives give unrelated entries.
- **Every meaning.** For each glossed or aligned group, a script looks for its meaning in NARA's OCR of the codebook page the group names (`verification/codebook_pagecheck.py`, output `codebook_pagecheck_v1.txt`). The meaning is found on its own page for 235 of 237 groups, and on a control page (page + 7) for 11. The two misses are QUIETLY, not found in the OCR, and SOMETIME, which the book files under TIME.

## Office rules seen on the forms

- **Havana, February 1898; Kingston; St Thomas.** Codebook numbers are sent as they are. Hanna's groups fit as sent (16 of 16) and not under the Madrid rule (3), in a post-hoc copy of the test (`verification/posthoc/`).
- **Havana, 8 April 1898.** Each number has 450 added. The clerk subtracted it under every group, and the nine subtractions are consistent (`check.py`). This is not one of the codebook's printed additive rules, which range from 33 to 322 (Weber, p. 182).
- **Madrid, January 1898.** The digit rearrangement above. In March 1898 H. R. Newberry warned, through Porter in Paris, that Madrid knew the Department's cipher; in Weber's words, "it was known that the series of five figures had their order often changed" (Weber, pp. 184-185). Woodford went on using the 1876 code. Nothing in this folder shows that a Spanish office read any of these telegrams; that would be inference from the warning.

## Counting

- **The count.** 268 code groups in 13 texts; 243 distinct numbers. All 268 have a meaning from a clerk's decipherment or a clear copy, so the read share is 268 of 268.
- **How the meanings were checked.** Woodford's and Hanna's 32 groups were read with the codebook. The other 236 rest on the clerks' glosses; the codebook page of 207 of them was checked, and 205 agree.
- **Clear words.** Words sent in clear between groups are not counted.

## Independent check

A separate AI agent of ours (Claude Opus 5.5, 11 Dec 2026), which did not build this folder, checked it before posting. It read the groups of Woodford's, Springer's, Lee's 24 and 25 January and 8 April telegrams on the images before opening the transcriptions, and found them as in the ciphertext files; a helper agent transcribed Dent's of 20 April blind and agreed at all 35 tokens. It looked up 28 groups on the codebook images itself, all 16 of Woodford's among them (all agree; the three doubtful digits of Lee's 24 and 25 January telegrams are settled above), verified the timestamp, and reran `check.py`, both tests and the page check, which reproduce the stored results. No person has checked the images.

## Prior readers

The Department of State clerks deciphered eleven of the forms in 1896-1898 on the forms themselves. Chief Clerk W. H. Michael deciphered Hanna's telegram on a separate sheet. Woodford confirmed his own text in despatch No. 131. FRUS 1898 prints Lee's two telegrams of 25 January (nos. 991 and 992; no. 991 begins "At an interview", without "Yesterday") and Woodford's despatch No. 131 (no. 1003). A phrase search of FRUS 1898 on history.state.gov found none of the other ten; that search is not proof that they are absent. Ralph E. Weber described the Red Code and the digit rearrangement (from Porter's Paris telegram of June 1898). Brice Dudout identified the Red Code in `targets/kobe1918` and found the codebook on T1171. William Echols read `targets/roosevelt1903` with the same book.

## Transcription doubts

The 13 texts were transcribed twice by AI agents (Claude Opus 5.5, 11 Dec 2026). The second agent worked blind, from the images only. All 180 number and clear tokens of batch one agree. Batch two differed at six tokens. Each doubt below is listed with its reading and what settled it. Woodford's 22 tokens: both readers agree, and each group was checked in the codebook.
- 52851 (lee_1898-01-25a, pos 5; first digit 5 or 3, a blot over a detached top stroke, as in this hand's 5s) - read: 52851; checked: image, decode; 52851 is "To think" on codebook page 528, the gloss; 32851 would be "We could not have" (page 328).
- 19963 (lee_1898-01-24, pos 20; last digit overwritten, 3 or 5) - read: 19963; checked: image, decode, transcription; 19963 is "Chief" (page 199), the gloss; 19965 would be "Chief justices".
- 53825 (lee_1898-01-24, pos 34; last digit overwritten, 5 or 6) - read: 53825; checked: image, decode, transcription; 53825 is "Twenty" (page 538), the gloss "twenty"; 53826 would be "Twenty-one".
- gloss over 43119 (lee_1898-01-24, pos 6; "person" or "Ruiz") - read: person; checked: image, decode, transcription; the codebook page of 43119 has PERSON.
- 39?55, 22?18 (hanna_1898-04-21, pos 4 and 8; one digit blotted each) - read: as in the ciphertext file; checked: image, decode, transcription; the image does not settle them; each was settled by the codebook against the Department's decoded copy (`verification/codebook_check.tsv`), so these digits rest on the key, not on the image.
- 12647 or 12847, 52436 or 52486, 34348 or 34548 (hanna_1898-04-21, pos 12, 15, 16) - read: as in the ciphertext file; checked: image, decode, transcription; settled by the codebook against the decoded copy, as above; the alternatives give unrelated entries.
- five faint glosses (lee_1898-02-10, pos 3, 6, 16, 20, 26) - read: as in the decryption file; checked: image, decode, transcription; settled with the Department's fair copy (frame 0067). Pos 20 stays doubtful: "[I] think" in one reading, "not think" in the other.
- 41662, first occurrence (dent_1898-04-20, pos 26) - read: 41662 "office"; checked: image, decode, transcription; the group sits raised above the line between two bracket strokes over an erased patch, apparently a later insertion (seen by the blind helper of the independent check); the number is clear, and 41662 is "Office" on page 416.

## Remaining gaps

- none: every group of the 13 texts has a meaning; the other telegrams on these rolls are listed above as untried material, not as gaps of this target.

## Files

| File | What |
|---|---|
| `ciphertext_<text>.txt`, `decryption_<text>.txt` | groups as transmitted; the clerk's gloss per group, or the clear copy |
| `reading.md` | the thirteen readings |
| `key.md` | 213 codebook values with their period glosses (the codebook itself is on NARA T1171) |
| `check.py` | additive arithmetic, alphabetical order of glosses, reruns of both tests (`python3 -I check.py`) |
| `verification/PLAN.md`, `test_woodford.py`, `RESULT_woodford.json`, `freeze/` | the frozen test |
| `verification/codebook_check.tsv`, `codebook_pagecheck.py`, `codebook_pagecheck_v1.txt` | the codebook checks |
| `verification/transcriptions/` | transcription A and the blind transcription B, with B's doubts. B also holds the blind reader's transcriptions of material outside this target (Lee's untried telegrams listed above, Roosevelt to Dewey of 25 Feb 1898 in a Navy code, and a consular cipher table); they are kept because `B_blind.tsv` is hashed in the freeze. A record of work: no result here depends on them |

## Sources

- NARA, RG 59, Despatches from U.S. Consuls in Havana, T20 roll 127 (NAID 211377469), frame 0272; roll 131 (NAID 211379826), frames 0602-0604; roll 132 (NAID 211380465), frames 0067-0068, 0225-0226. [Roll 127](https://catalog.archives.gov/id/211377469), [roll 131](https://catalog.archives.gov/id/211379826), [roll 132](https://catalog.archives.gov/id/211380465)
- NARA, RG 59, Despatches from U.S. Ministers to Spain, M31 roll 124 (NAID 188661323), frames 0063-0064. [Roll 124](https://catalog.archives.gov/id/188661323)
- NARA, RG 59, Despatches from U.S. Consuls in Kingston, Jamaica, T31 roll 35 (NAID 211419618), frames 0297, 0365, 0369, 0372. [Roll 35](https://catalog.archives.gov/id/211419618)
- NARA, RG 59, Despatches from U.S. Consular Representatives in Puerto Rico, M76 roll 21 (NAID 210882940), frames 0041, 0046. [Roll 21](https://catalog.archives.gov/id/210882940)
- *The Cipher of the Department of State* (Washington, 1876), NARA T1171 roll 1. [Catalog](https://catalog.archives.gov/id/417267710)
- FRUS 1898, nos. 991, 992 and 1003. [No. 991](https://history.state.gov/historicaldocuments/frus1898/d991), [no. 992](https://history.state.gov/historicaldocuments/frus1898/d992), [no. 1003](https://history.state.gov/historicaldocuments/frus1898/d1003)
- Ralph E. Weber, *Masked Dispatches: Cryptograms and Cryptology in American History, 1775-1900* (NSA, 2013), pp. ix, xvi, 173-186.

Andrew Beling (ajbeling), with AI agents. The AI agents were Claude Opus 5.5; the blind second transcriber was a separate agent of the same model.
