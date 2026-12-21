# lionne1670: Hugues de Lionne, Saint-Germain, 21 February 1670 (Archives départementales de l'Isère, 1 J 865): numbers transcribed, period clear text transcribed, alignment test (criterion not reached), partial key (not validated)

Status: criterion not reached; partial key, not validated. The numbers (two blind model readers, consensus) and the clear text written between the lines by the period hand are transcribed. One alignment test was run on three held-out lines. It did not reach the criterion: a control that relearns the key on clear text shifted by one line scored 0.391, above the real score of 0.37. No reading by this project is claimed and none is counted: the letter carries its own clear text, so the sense of the cipher passage is the period decipherer's.

## Source and credit

Archives départementales de l'Isère (AD Isère), shelfmark **1 J 865**: one folded sheet, written on both sides. French. Dated "A St Germain le 21e feurier 1670", signed "de Lionne" with a flourish (verso). Modern pencil notes in other hands: "HUGUES DE LIONNE" (recto margin), "Mr Baluze" (foot of the recto; a collection note, nothing shows that this person was the addressee), and the number 10363 (verso). The addressee is not named in the text.

**No image is in this repository, and none may be added.** The images were obtained privately for study; publication has not been requested from the archive. The shelfmark is given instead. Credit for the images: Archives départementales de l'Isère. The conditions attached to the reproductions are not recorded in these files.

## What the document is

An opening paragraph in clear (6 lines): the writer sends a copy of his reply to the latest letter of the abbé Fantoni, so that the addressee is informed and can work on the last two articles of the reply. Then 15 lines of numbers (recto L1-L10, verso L11-L15), ending just before the signature. Above each of L1-L14 a line of small writing in a lighter ink gives the decipherment of the time; L15 (four numbers) has none. After the signature, an autograph postscript of four lines, quickly written and only partly legible (a letter to be forwarded and the reply to be addressed to the writer's secretary; the proper name, "?achau", and the end are uncertain).

The period clear text of the cipher passage (`epoch_clear.txt`; spelling-normalised French and English translation in `clear_modernized_fr.txt` and `translation_en.txt`, prepared by model agents and not reviewed by a historian): as for the affairs and discontents or quarrels of "your country", the writer confirms what he has already written: the King exhorts his friends and servants to choose rather to keep quiet and live well with the King who was elected than to stir up new troubles in their homeland, in which His Majesty could take no part, by his own will and because the good of his service and of his other affairs does not allow it. That the "elected King" is a recent royal election (perhaps Poland, 1669) is a hypothesis, not checked here; the catalogue description of the item mentions affairs of Savoy, which the text does not show. Country and addressee are not established here.

## The system (what the transcription shows)

Numbers only, separated by spaces, 1 to 3 digits (3 to 567), no letters, no clear words among them. 222 positions (218 in L1-L14), 83 distinct numbers. A few numbers carry a mark above them (a stroke, a tilde or a circumflex): 274, 383, 405, 564, 12; the transcription writes them with `~` (274~) and the alignment ignores the mark. Very heavy repetition: 26 twelve times, 62 eleven times, 378 ten, 384 nine, 404 eight, 5 seven (L1-L15). About one number for 1.5 to 2 letters of clear text. The partial key suggests a repertoire of short segments with many single letters, but its most frequent numbers do not keep one value (see the key), so `system.types` is "undetermined" in `profile.json`.

## Transcription

Two model readers each transcribed the numbers from the images without seeing the other's work (`alignment/frozen/lecteurA_NOMBRES.txt`, `lecteurB_NOMBRES.txt`; see `readers/READERS.md`). They agree on 221 numbers; the consensus (`transcription.txt`, identical to `alignment/frozen/consensus-strict.txt`) differs from the readers only in five bracketed places, none of them a disagreement between readers on a legible number: one joker (L11 `2{4|6}`) and four remarks. No person has checked the numbers against the images. The clear text was transcribed by a third model reader, who did not read the numbers.

## Transcription doubts

- L11 #11 - both readers `2{4|6}`: a thick 4 or 9 written over a 6; read 24 or 26; unresolved; in the alignment a joker (it teaches nothing and is not predicted).
- L7 #11 - one reader notes a round black blot or erasure before 383, possibly a struck-out number; the other reader did not note it; treated as a remark, not a number; unresolved (hypothesis not tested: the blot hides a number).
- L12 #14 - the 7 of "76" is thickened and gone over in ink; read 76 by both; unresolved but both agree.
- L14 - the mark on 12 is a circumflex, not a stroke (one reader noted it); read 12~.
- Marked numbers 274~, 383~ (the tilde of L13 sits higher and to the right, light doubt that it belongs to 383), 405~, 564~: the meaning of the marks is unknown.
- Division of some lines (L8 "378 35"; L10 "504 7 40 404") rests on the spacing; isolated single digits "7" occur twice in L10. Ambiguous 1/7, 4/9 and 3/5 shapes were read as written at x2 or x3 magnification by both readers.
- Clear text: "païs" (L2, accent or diaeresis), "ses" (L13, final letter a flourish), "permet" (L14, final t clear), "Esleu" (L8); the postscript is only partly legible.

## The alignment test (one run, three held-out lines)

Method, shared with the sibling folder `orleans1706`: each number gets one segment of 1 to 4 letters of the line's clear text, the same number always the same segment, found by iterative dynamic-programming alignment; learned on L1-L11, tested on held-out L12-L14 (41 numbers, no joker, 89 letters of clear text; L15 excluded, it has no clear text). M is the share of correct letters among the letters predicted; C the share of the 41 numbers covered by the lexicon. The score is optimistic by design. Controls: 200 shuffled lexicons and 50 full relearnings on clear text shifted by one line.

Results (`alignment/RESULT.md`, `alignment/sortie/mesure.json`): C = 32/41 = 0.78; M = 20/54 = 0.37. Shuffled lexicons: max 0.260, mean 0.119 (0 of 200 reach M). Shifted-line relearnings: **max 0.391, mean 0.247; 1 of 50 reaches or beats M, 7 of 50 exceed 0.30**. Level 1 (M >= 0.35, margin +0.15 over the best control, C >= 0.40) not reached: M and C pass, the margin is negative (0.37 - 0.39). Level 2 (M above every control) not reached. Level 0 (M >= 0.85) not reached. **Criterion not reached.**

What this means: the shuffled-lexicon control is beaten, but a lexicon relearned on the wrong clear text predicts almost as well, so a large part of the score probably comes from letter frequencies and from many one-letter segments, not from a line-specific correspondence of numbers to letters (a hypothesis, not tested).

How the criterion was set: the thresholds are those of the sibling folder, not readjusted. The sub-test on L1-L11 (4-fold cross-validation, parameters not tuned) gave pooled M 0.444 (92/207), C 0.75, best shuffled control 0.181, and was run before the protocol was hashed (16:40:51 to 16:41:01 UTC); the protocol was hashed at 16:41:22 UTC and the single run lasted until 16:42:16 UTC on 2026-12-21. The sub-test did not include the shifted-line control, which turned out to be the demanding one; the protocol expected the controls near 0.12 to 0.18. The final M (0.37) was below the sub-test value (0.44). No freeze was posted to the project's registry (issue #1023) before the run; the order rests on the local log and file times.

One deviation in the working procedure: while setting up the folder, a temporary duplicate file made by mistake was deleted with `rm` against the working rule; no original was touched (see `alignment/LOG.md`).

## The partial key (`key.tsv`): partial key, not validated

Post hoc, not measured: same method on L1-L14, segments deduced from the alignment, no pairs number by number. 81 numbers get a segment; 45 occur at least twice; 36 are fragile (one occurrence), 35 ambiguous (two competing segments) and **10 stable** (one segment at each of two or three occurrences): 3 = air (2), 15 = i (2), 20 = x (3), 149 = ma (2), 171 = e (2), 183 = oy (2), 198 = ne (2), 274 = e (2), 457 = sa (2), 488 = tr (2). The most frequent numbers are unstable: 26 = s (9 of 12) or x; 62 = s or c; 378 = te or ur; 384 = de or a; 5 = a or f. That may mean single-letter values, several values per number, nulls or an alignment that cannot be told apart here. Do not read `key.tsv` as a cipher table.

## What this folder does not claim

- No reading, decipherment or solution by this project; no key. The sense of the passage is the period decipherer's.
- No validation: the clear text is by the same hand as the numbers and some period spellings are approximate.
- M is an optimistic score on 54 letters (about +/- 0.07).
- The numbers are not checked by a person against the images.
- The criterion was not reached; the test is reported so that it is not run again unaware of this result.

## Remaining gaps

- One doubtful number (L11), one possible hidden number (L7), the meaning of the marked numbers and the postscript (blocker: workable: a person with the images).
- A key that holds: other letters in the same cipher, e.g. other letters of the same period from the same hand or chancery (blocker: no-key-material).
- The edition of Chevalier (1879), the addressee and the country (blocker: not-attempted).

## Prior work

Searched on 21 Dec 2026 in `catalogue.json`, `research/leads.json`, `unsolved.htm`, `targets/`, `docs/` and the open pull requests (main at 3c1f9e85387; 50 open pull requests): no entry for 1 J 865; Lionne appears only in other entries (a partly encrypted letter to the comte de Comminges, 30 March 1664, BL Add MS 37999 f. 73, no key; letters from Millet to Lionne, Berlin 1667), none with a key. A key sheet naming Lionne in a Münster volume (1668-71) is a different cipher. Web searches found no edition, reading or key of this letter. Not checked: the printed *Lettres inédites de Hugues de Lionne* (Valence, 1879), where the letter may be printed. See `ANTERIORITE-PR.md` in the pull request description.

## Files

`transcription.txt` (consensus), `epoch_clear.txt`, `clear_modernized_fr.txt`, `translation_en.txt`, `key.tsv` (partial key, not validated), `readers/` (notes), `alignment/` (protocol, hashes, frozen inputs including each reader's numbers, scripts, raw outputs, replay, results, log, provenance), `scripts/consensus_nombres.py`.

## Tools

Model agents (Claude, Anthropic) for the transcriptions, the alignment and the write-up; a person obtained the images and chose the target. The scripts use the Python standard library only.
