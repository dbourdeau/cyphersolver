# John J. Appleton to John Quincy Adams, Cadiz, 6 Aug 1823: 18 code groups and a coded leaf in the JQA code

Status: in progress. Next step: look for more coded despatches on M31 reels 24-27 and read them with the same table (the retry step). The second coded leaf (93 groups) was
read in part from a scan of the original on 3 Dec 2026 (last section).
Contributed by WAINUT (27 Oct 2026). Read in part with the JQA code table (`../jqa/code_table.tsv`, applied
unchanged): 15 of the 18 groups read, two more (1088, 794) from the alphabetical slot only, one group (192) open. The
site page and the ledger rows are left to the maintainer.

Catalogue 637. Contributed by WAINUT (https://github.com/WAINUTAI), a Dutch AI company; the work was done with AI
language-model agents, and every group was checked against the NARA frame twice, the second time independently.

## 1. The document

- **Source.** NARA RG 59, Despatches from US Ministers to Spain vol. 22, microfilm M31 reel 24
  ([naId 188609418](https://catalog.archives.gov/id/188609418)), frame 0134, foot of the left page
  ([frame](https://catalog.archives.gov/medialz/dc-metro/rg-059/603720/M31/M31-024/M31-024-0134.jpg)).
  Manning, *Diplomatic Correspondence of the United States concerning the Independence of the Latin-American Nations*
  III (1925), doc. 1124, p. 2041, prints the 18 groups (with OCR noise) and "[no decodification]".
- **Context.** The finance minister Yandiola tells Appleton that the constitutional government has sent two
  commissioners to England to liquidate an account; "the success of their mission depended upon its remaining
  secret -- that if this liquidation was effected it would produce" [code]. The two blanks in the clear sentence
  before ("an account which they had with ---- amounting to ----") are plain dashes in the MS, not code.
- **Second coded leaf, not transcribed.** Frame 0150 of the same reel is a separate leaf headed "with Mr Appleton's
  Despatch of 6 & 8th Aug. 1823": about 10 lines of numbers in the same code (1385, 1576 and 1290 occur), then plain
  text signed by Appleton; frames 0140 and 0143 are its dockets. Manning does not print it. The film is badly
  degraded by bleed-through. Transcribed and read in part from the original on 3 Dec 2026 (last section).

## 2. The code and the key

The 18 groups are in John Quincy Adams's St Petersburg code of 1811-1812 (the = 1385, of = 1576, that = 1384,
and = 668, I = 1401), whose table was rebuilt in [`../jqa`](../jqa/NOTES.md). This folder has no key of its own:
`profile.json` names `../jqa/code_table.tsv` as its key file, as other entries use a sibling folder's key
(`../feuquieres/grand_chiffre_1691.tsv`, `../balbases1677/key.json`). Nothing in `../jqa` is changed. Three more
letters in the same code have their own folders: [`../crawford1813`](../crawford1813/NOTES.md) (Paris 1813,
catalogue 652), [`../everett1825`](../everett1825/NOTES.md) (Madrid 1825, catalogue 638) and
[`../ellis1839`](../ellis1839/NOTES.md) (Mexico 1839, catalogue 653). The code was evidently still in use at the
Madrid legation in 1823-1825.

The shared decoding script for the four letters is `decode.py` in this folder; the other three folders call it
through a small `decode.py` of their own.

## 3. Transcription and decryption

- **Transcription** (`appleton1823_transcription.txt`): `1088 648<> 1576 794<> 1384 1453 347 1372 500 /
  192: 668 1384 169 1244 1501 1110 1426 1290`. All 18 numbers agree with Manning. Diamonds after 648 and 794
  (plural); a small raised double dot after 192, meaning unclear.
- **Decryption** (`appleton1823_decryption.txt`, `python decode.py appleton1823_transcription.txt`):
  16 of 18 groups have a table value; 14 of them give the English directly: "... of [794] that La-fit-te was [192]
  and that he had a part in England".
- **Groups read from the slot.** The table's numbers run alphabetically in short stretches: among H-graded entries
  3 or fewer apart, 226 of 261 neighbouring pairs are in order. So a slot is evidence, not proof.
  - 648 = **millions**. The table has April (M, 1x), but `../jqa/code_conflicts.txt` (line 177) records a clerk
    decode of 648 as "millions"/"million" on 0210R3, and the slot is 646 might < 648 < 649 min. April fits neither
    slot nor sense.
  - 1088 = **seven [?]**. The table has sa (H, but a single clerk reading, in con-ver-sa-tions), which does not fit
    the slot 1087 set < 1088 < 1091 sever. Seven fits; so do settle, seventh and seventy.
  - 794 = **dollars [?]**. No value in the table; the slot 792 by < 794 < 796 don and the sense fit.
  - 192: **open**. Slot 191 hon < 192 < 193 hon/honor, 194 hood: a hon- word (honest, honour, honourable ...).

## 4. The reading

`appleton1823_reading.md`: "(... it would produce) [?seven] millions of [?dollars]; that Lafitte was [192], and that
he had a part in England." Lafitte is probably the Paris banker Jacques Laffitte; that identification is an
interpretation and was not checked.

## 5. Controls (`python decode.py appleton1823_transcription.txt --controls`)

The true decode has a function-word rate of 0.50; every group shifted by 1, 2, 3, 7, 50 or 100 either way gives
0.00-0.17 and syllable salad ("9th min offer ? the ri ? ted e hon to the"); three random permutations of the table
give 0.00-0.06. Hits alone prove little: 18 random numbers in 1-1600 hit a table value 9.2 times on average, because
the table is dense. What separates the true reading is the grammar and the syllable chain la-fit-te.

## 6. Prior work

Manning prints the passage undecoded. One web search found no decipherment.

## Proposed table changes (for `../jqa/code_table.tsv`, not applied)

`../jqa/code_table.tsv` was used as it is. Proposals, with the evidence above: 648 millions (clerk 0210R3, slot)
instead of April; 1088 seven [?] (slot) instead of sa; 794 dollar(s) [?] (slot; no value now).

Queued as a `jqa` follow-up for the maintainer (not applied here). The most important is 1264 = full stop, attested
41 times (Crawford 1813 30x, Ellis 1839 11x, fixed by Ellis's clear copy), which conflicts with the table's grade-H
"gar".

## Remaining gaps

- group 192 (hon-) and the slot-only values of 1088 and 794 - blocker: open-codes; each occurs once in this text and has no clerk decode; Appleton's other despatches on M31 reels 24-27 may repeat them (retry not done).
- second coded leaf, groups 3447 and 530 (the verb of "those who ... the resolutions") - blocker: open-codes; 3447 lies outside the table's numbering and 530 has no value (slot 529 ed < 530 < 533 either); the Cortes' debate of 4 Aug 1823 (Diario de Sesiones) or Manning vol. 3 may give the wording (not consulted).
- second coded leaf, grade-M and support-column values (resolutions 97, Ultramar, Spanish, point, treat, set, aside, basis, unsuitable 383) - blocker: open-codes; each is fixed by the sense here but stays a hole under the read bar until the table grades it.

## Escalation

- [x] siblings: read with the JQA table (`../jqa`); Appleton's second leaf (frame 0150) found
- [x] clear-pages: the clear text around the passage used for the sense; Manning's extract checked
- [x] known-keys: the JQA table applies directly (the = 1385, of = 1576)
- [x] print: Manning III doc. 1124 prints the code undecoded
- [x] key-rebuild: slot inferences for 648, 1088, 794, 192 with the alphabetical-run check
- [ ] retry: other Appleton despatches on M31 reels 24-27 may repeat the open groups (the second leaf, read from the
  original on 3 Dec 2026, repeats none of 1088, 794, 192)

## Files

- `appleton1823_transcription.txt`, `appleton1823_decryption.txt`, `appleton1823_reading.md`
- `appleton1823_leaf2_transcription.txt`, `appleton1823_leaf2_decryption.txt`, `appleton1823_leaf2_reading.md`: the
  second coded leaf (section below)
- `prereg-leaf2/`: the pre-registered test of the table on the second leaf (plan, stamp, measure, result)
- `decode.py`: applies `../jqa/code_table.tsv` to any of the four letters in this code; `--controls` runs the
  wrong-key controls (standard library)

## 14 Nov 2026: reading review recorded

The reading was read as a sentence against `appleton1823_decryption.txt`, group by group (Claude, session of 14 Nov 2026).
It is one coherent clause continuing the clear text; the three holes (seven?, dollars?, 192) are marked. `reading_review` grade A
recorded in `profile.json`; the state stays read in part (read_share 0.8). No file of the reading was changed and the
frame was not re-opened.

## 3 Dec 2026: the second coded leaf, read in part from a scan of the original (Brice Dudout)

Contributed by Brice Dudout (dudout), with Claude Opus 5.5 agents. **Source:** NARA RG 59, Despatches from US Ministers
to Spain vol. 22, the leaf endorsed "with Mr Appleton's Despatch of 6 & 8th Aug. 1823" (microfilm M31 reel 24 frames
0149-0150, unreadable there through the show-through). Scan of the original: NARA, RG 59, Despatches from Spain vol. 22,
made by NARA on request 27-13981 and delivered 3 Dec 2026 (Spainv22-002.tif, recto, sha256 2eb02a6c…0c3). The scan is
for research use; no image or derivative is included. The verso's line of figures is show-through of recto line 1; the
verso otherwise holds a letter in clear (blockade of Cadiz, passports, Nelson, the Buenos Aires congress), no cipher.

**Transcription** (`appleton1823_leaf2_transcription.txt`): 10 lines, 93 groups, 9 plural diamonds, all on expected
plurals (resolutions x3, governments, Ministers, Cortes). Against the microfilm reading: 970<> is 97<> (x3), 1048 is 1042,
126 is 136, 620 is 520, 1239 is 1259, 1381 is 1361, 1324 is 1394, 1505 is 1503; lines 2-5, three-quarters illegible on
the film, are read whole. Version 1 was made from the image before decoding (one declared exception, `prereg-leaf2/`).
Version 2 settles seven doubtful places by a blind letter-by-letter review sheet answered by Brice Dudout on 3 Dec 2026
(10 target questions, 3 known-answer controls, all 3 right; a model wrote the rule, cut the thumbnails from the same
page, built the sheet and scored it). The sheet's rule was not hashed and published before the answers, so no
`sign_check` record is made; it is recorded here and as a solution step.

**Pre-registered test** (`prereg-leaf2/README.md`): the table alone scores 0.596 against a best shuffled control of 0.213
(+0.383); the plan required 0.85 as well, so by the plan it is a **miss**. The plan stated beforehand that the same
measure gives 0.47-0.68 on everett1825, crawford1813 and ellis1839. The measure ran once, on version 1, and was not
re-run after the review.

**Reading** (`appleton1823_leaf2_reading.md`): "The Commission of {Ultramar} has reported {resolutions} to {invite} the
{Spanish} {American} governments to send Ministers to Spain, or to any neutra[l] {point} of Europe, to {treat} with Spain,
even upon the {basis} of independence. The Cortes have {set} {aside} these {resolutions}, {thinking} that the moment was
{unsuitable}. The plan of those who ‹3447› ‹530› the {resolutions} was to {submit} the whole to the medi[a]tion of
England." 67 cipher words: 48 sure by the read bar (read_share 0.716), 19 holes; by the contributor's count, which takes
a grade-M or support-column value as sure when the sense fixes it, 61 sure (0.910), 4 probable, 2 open; it was 56 sure
(0.836) before the review. Read in part either way.

**Context.** Cadiz, summer 1823: the constitutional government and the Cortes are besieged by the French. The *Gaceta
Española* of 5 Aug 1823 reports the extraordinary sitting of 4 Aug on the Ultramar commission's report, which proposed
to negotiate with the American governments on a basis of independence; deputies objected that the Cortes could not
dismember the monarchy. The leaf reports that the Cortes set the resolutions aside as untimely, and that their authors
had meant to submit the whole question to British mediation. Not found printed in clear (Manning vol. 3 not consulted).

## Transcription doubts

- 65 (L02 g8) - read: 65 (v1 63); checked: image (review sheet), decode; amer, Amer-ican.
- 1190 (L04 g7) - read: 1190 (v1 19?, blot); checked: image (review sheet), decode; with.
- 488 (L04 g10) - read: 488 (v1 468); checked: image (review sheet), decode; upon.
- 551 (L08 g7) - read: 551 (v1 ?5?, blot); checked: image (review sheet), decode; those.
- 1179 (L08 g8) - read: 1179 (v1 1479); checked: image (review sheet), decode; who.
- 3447 (L08 g9) - read: 3447, one group (v1 347); checked: image (review sheet: a clear 4 after "34", no dot), decode; no value.
- 137~<> (L09 g7) - read: 137, fourth sign struck out, a small ring after the group (v1 1378); checked: image (review sheet and Brice Dudout's remark: "the ring may be a plural, but it is not under the group, it is after it"), decode; 137 mit (sub-mit). The plural mark does not fit "was to submit", so submit stays probable.
- 565 (L10 g4, control) - read: 565; checked: image (review sheet), decode; the middle digit looks like a 6 written over an 8, the 6 the clearer (585 has no value); tion, medi-a-tion.
- 97<> (L01, L06, L09) - read: 97 + diamond; checked: image (same form three times), decode; the microfilm's 970<> is wrong.
- 448, 1229, 801, 674, 435, 287, 1392, 1394, 479, 383, 1576 (L08) - read: as transcribed (alternatives 48, 1228/1220, 802, a stroke after 674, 433, 281, 1390, 1324, 474, 385, 1596); checked: image, decode; unresolved on the scan, kept as read, values from the table.

## Points for `../jqa/code_table.tsv` (proposals, not applied)

- 3447: a four-digit group outside the numbering (regular values stop near 1599; isolated 1635-1895 and 7003).
- 1378 here is 137 with a struck-out fourth sign and a plural ring: not evidence for 1378 "tentions".
- 383 "tive" (M, 1x) must be su here (un-su-it-able); slot 382 str < 383 < 384 sub.
- 1264 "gar" (H, 1x) stands twice at a sentence end: supports 1264 = full stop (crawford1813, ellis1839).
- 469 "views" used for vi (in-vi-te); 448 nish, 477 ult, 714 ra, 401 -ican/-n already in the support column.
- New independent support for existing values: 65 amer, 488 upon, 1179 who, 551 those, 1190 with. Nothing here
  contradicts a value in the table.
