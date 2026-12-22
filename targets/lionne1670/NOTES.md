# lionne1670: Hugues de Lionne, Saint-Germain, 21 February 1670 (Archives départementales de l'Isère, 1 J 865): numbers transcribed, period clear text transcribed, alignment test (criterion not reached), partial key (not validated)

Status: read from existing decipherment (the clear text of the time written between the lines); key partial, not validated. Criterion not reached by the automatic test; hand alignment across the line breaks done afterwards (post hoc, not validated). The failed test speaks about the line-by-line method, not about whether the key can be recovered. The numbers (two blind model readers, consensus) and the clear text written between the lines by the period hand are transcribed. One alignment test was run on three held-out lines. It did not reach the criterion: a control that relearns the key on clear text shifted by one line scored 0.391, above the real score of 0.37. No decipherment by this project is claimed: the letter carries its own clear text and is read from it (91 of the 92 words of the clear text of the time over the cipher passage (L1-L14) are made out without doubt, 98.9%). The four numbers of L15 have no clear text of their own.

## Source and credit

Archives départementales de l'Isère (AD Isère), shelfmark **1 J 865**: one folded sheet, written on both sides. French. Dated "A St Germain le 21e feurier 1670", signed "de Lionne" with a flourish (verso). Modern pencil notes in other hands: "HUGUES DE LIONNE" (recto margin), "Mr Baluze" (foot of the recto; a collection note, nothing shows that this person was the addressee), and the number 10363 (verso). The addressee is not named in the text.

Found by Brice Dudout (L'Europe chiffrée) on 24 November 2026 in the archive's inventory of series 1 J, which describes the letter as partly in cipher; the archive made the images at the contributor's request (received 21 December 2026). No lead row was filed before this folder.

**No image is in this repository, and none may be added.** The images were obtained privately for study; publication has not been requested from the archive. The shelfmark is given instead. Credit for the images: Archives départementales de l'Isère. The conditions attached to the reproductions are not recorded in these files.

## What the document is

An opening paragraph in clear (6 lines): the writer sends a copy of his reply to the latest letter of the abbé Fantoni, so that the addressee is informed and can work on the last two articles of the reply. Then 15 lines of numbers (recto L1-L10, verso L11-L15), ending just before the signature. Above each of L1-L14 a line of small writing in a lighter ink gives the decipherment of the time; L15 (four numbers) has none. After the signature, an autograph postscript of four lines, quickly written and only partly legible (a letter to be forwarded and the reply to be addressed to the writer's secretary; the proper name, "?achau", and the end are uncertain).

The period clear text of the cipher passage (`epoch_clear.txt`; spelling-normalised French and English translation in `clear_modernized_fr.txt` and `translation_en.txt`, prepared by model agents and not reviewed by a historian): as for the affairs and discontents or quarrels of "your country", the writer confirms what he has already written: the King exhorts his friends and servants to choose rather to keep quiet and live well with the King who was elected than to stir up new troubles in their homeland, in which His Majesty could take no part, by his own will and because the good of his service and of his other affairs does not allow it. That the "elected King" is a recent royal election (perhaps Poland, 1669) is a hypothesis, not checked here (the maintainers also suggest that "Mr Baluze" on the sheet may point to Poland; not checked either); the catalogue description of the item mentions affairs of Savoy, which the text does not show. Country and addressee are not established here.

## The system (what the transcription shows)

Numbers only, separated by spaces, 1 to 3 digits (3 to 567), no letters, no clear words among them. 222 positions (218 in L1-L14), 83 distinct numbers. A few numbers carry a mark above them (a stroke, a tilde or a circumflex): 274, 383, 405, 564, 12; the transcription writes them with `~` (274~) and the alignment ignores the mark. Very heavy repetition: 26 twelve times, 62 eleven times, 378 ten, 384 nine, 404 eight, 5 seven (L1-L15). About one number for 1.5 to 2 letters of clear text. The hand alignment below suggests single letters, syllables and a few whole words, with several numbers for some letters (s = 26, 62; u = 7, 63; e = 13, 35; p = 24, 30); it is not validated, so `system.types` stays "undetermined" in `profile.json`.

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

**The failure speaks about the method, not about whether the key can be recovered.** The method ties each line of numbers to the clear text written above that line and does not let a word run over the line break. The clear text does run over: "de ses" is written above the end of L13 but enciphered at the start of L14 (384.473.26); likewise "ce | que" (L3-L4), "serviteu | rs" (L5-L6) and "mescon | tentemens" (L1-L2). Pointed out by the maintainers in the review of the pull request. The measurement stays as recorded.

What the numbers show: the shuffled-lexicon control is beaten, but a lexicon relearned on the wrong clear text predicts almost as well, so a large part of the score probably comes from letter frequencies and from many one-letter segments, not from a line-specific correspondence of numbers to letters (a hypothesis, not tested).

How the criterion was set: the thresholds are those of the sibling folder, not readjusted. The sub-test on L1-L11 (4-fold cross-validation, parameters not tuned) gave pooled M 0.444 (92/207), C 0.75, best shuffled control 0.181, and was run before the protocol was hashed (16:40:51 to 16:41:01 UTC); the protocol was hashed at 16:41:22 UTC and the single run lasted until 16:42:16 UTC on 2026-12-21. The sub-test did not include the shifted-line control, which turned out to be the demanding one; the protocol expected the controls near 0.12 to 0.18. The final M (0.37) was below the sub-test value (0.44). No freeze was posted to the project's registry (issue #1023) before the run; the order rests on the local log and file times.

One deviation in the working procedure: while setting up the folder, a temporary duplicate file made by mistake was deleted with `rm` against the working rule; no original was touched (see `alignment/LOG.md`).

## Hand alignment across the line breaks (`hand_alignment/`, `key_hand.tsv`): post hoc, not validated

Made on 22 December 2026 by a model agent (Claude Opus 5.6), at the maintainers' suggestion, from the consensus numbers and the period clear text, with the line breaks ignored. `hand_alignment/ALIGNMENT.txt` gives a segment to each number in order; `hand_alignment/check.py` checks that the numbers are those of `transcription.txt`, in the same order, prints the text they spell and writes `key_hand.tsv`.

- 219 of the 222 places get a segment, and the segments spell the clear text from "au reste" (L1) to "pas" (L15). Not placed: 61 (first number of L1), 81 and 91 (the last two numbers of L15).
- 45 numbers occur twice or more, and each keeps one segment at every place: 26 = s (12 places), 62 = s, 378 = te, 384 = de, 404 = le, 5 = a, 7 = u. The unstable values of `key.tsv` for these numbers therefore look like an effect of the line-by-line method.
- Words found twice: 5.3.274.26 = a.f.faire.s (L1, L14), 404.183 = le.roy (L4, L8), 473.16.187 = se.r.ui (L5, L13), 504.7 = ro.u (L2, L10). In L1 the pair 567.121 stands for "sur les" (567 = sur, 121 = les), both times.
- The clear text of the time is spelled shorter or in modern form in places: the numbers give "mescontentemens" (L1-L2).
- The doubtful number of L11 (`2{4|6}`) stands for p, the value of 24 in L6 and L12, not s (26). An indication for 24; the consensus is not changed.

Limits: the segments were chosen to fit a known text, so a number seen once (38 of 83) proves nothing, and the cut between neighbouring segments is sometimes free. These are counts of a table, not a score: no threshold, no control and no held-out line. Nothing here changes the recorded result.

## The partial key of the automatic test (`key.tsv`): partial key, not validated

Post hoc, not measured: same method on L1-L14, segments deduced from the alignment, no pairs number by number. 81 numbers get a segment; 45 occur at least twice; 36 are fragile (one occurrence), 35 ambiguous (two competing segments) and **10 stable** (one segment at each of two or three occurrences): 3 = air (2), 15 = i (2), 20 = x (3), 149 = ma (2), 171 = e (2), 183 = oy (2), 198 = ne (2), 274 = e (2), 457 = sa (2), 488 = tr (2). The most frequent numbers are unstable: 26 = s (9 of 12) or x; 62 = s or c; 378 = te or ur; 384 = de or a; 5 = a or f. The hand alignment above gives one value to each of these numbers. `key.tsv` is kept as the record of the automatic method; do not read it as a cipher table.

## What this folder does not claim

- No decipherment or solution by this project, and no reading with the key; no validated key. The sense of the passage is the period decipherer's.
- No validation: the clear text is by the same hand as the numbers and some period spellings are approximate.
- M is an optimistic score on 54 letters (about +/- 0.07).
- The numbers are not checked by a person against the images.
- The criterion was not reached; the test is reported so that it is not run again unaware of this result.

## Remaining gaps

- One doubtful number (L11), one possible hidden number (L7), the meaning of the marked numbers and the postscript (blocker: workable: a person with the images).
- Three numbers without a value (61, 81, 91) and the values seen once (blocker: too-short).
- A test of the hand-aligned values: other letters in the same cipher, e.g. other letters of the same period from the same hand or chancery (blocker: no-key-material).
- The addressee and the country (blocker: not-attempted). The edition of Chevalier (1879) was searched in its machine-made text on 22 Dec 2026, without result (note at the end).

## Prior work

Searched on 21 Dec 2026 in `catalogue.json`, `research/leads.json`, `unsolved.htm`, `targets/`, `docs/` and the open pull requests (main at 3c1f9e85387; 50 open pull requests): no entry for 1 J 865; Lionne appears only in other entries (a partly encrypted letter to the comte de Comminges, 30 March 1664, BL Add MS 37999 f. 73, no key; letters from Millet to Lionne, Berlin 1667), none with a key. A key sheet naming Lionne in a Münster volume (1668-71) is a different cipher. **DECODE** (public record list, de-crypt.org, quick search, 22 Dec 2026): no record for "Lionne", "1J865", "Isère", "Isere" or "Grenoble"; "Baluze" and "Colbert" return only shelfmarks and people of other collections, none dated 1670 from this writer; "Savoie" returns one key of 1591; "1670" returns 26 records, read in the list only: none is this letter. Two of them are French keys dated 1670-1689 at the Archives départementales du Nord (R9360, R9361), not opened or compared. The search was checked with a nonsense word (no record).

**Cryptiana** (S. Tomokiyo, 22 Dec 2026): the blog search has no post for "Lionne"; the text of the articles on Louis XIV's ciphers (`louisxiv0`, `louisxiv`, `louisxiv2`, `louisxiv_villars`, `louisxiv_chaulnes`, `letellier`, `mazarin`, `fronde`, `bazeries3`, `frenchnumerical`), on Savoy (`savoy`, `savoy2`) and of `unsolved` was searched for Lionne, Baluze, Isère, Grenoble and 1670. Lionne appears only as a correspondent of others (1651, 1668); this letter and a cipher of Lionne of 1670 are not mentioned. Text search only: the key tables shown there were not compared with the values proposed here.

Web searches found no edition, reading or key of this letter. Not checked: the printed *Lettres inédites de Hugues de Lionne* (Valence, 1879), where the letter may be printed.

## Files

`transcription.txt` (consensus), `epoch_clear.txt`, `clear_modernized_fr.txt`, `translation_en.txt`, `key.tsv` (partial key of the automatic test, not validated), `key_hand.tsv` and `hand_alignment/` (hand alignment, post hoc, not validated), `readers/` (notes), `alignment/` (protocol, hashes, frozen inputs including each reader's numbers, scripts, raw outputs, replay, results, log, provenance), `scripts/consensus_nombres.py`.

## Tools

Model agents (Claude, Anthropic) for the transcriptions, the alignment and the write-up; a person obtained the images and chose the target. The scripts use the Python standard library only.

## Maintainer's note, 22 Dec 2026: the printed letters

Added while the page was written. *Lettres inédites de Hugues de Lionne*, ed. Ulysse Chevalier (Valence, 1879; archive.org lettresindites00lion and a second copy, searched in the machine-made text): no letter of 21 February 1670 and no mention of Fantoni. The French and English versions in this folder were made by AI models and have not been reviewed by a person.

HCPortal AI Decipherment Register, local copy searched on 22 Dec 2026 while the page was written: no record of this material.
