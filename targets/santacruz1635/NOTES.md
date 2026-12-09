# Santa Cruz 1635: Philip IV → II marqués de Santa Cruz, the 1635 general cipher (catalogue 725–727, 5441, 5442, 5443, 5445, 5448)

Status: in progress (9 Dec 2026, round 29). Five letters of July-December 1635 contributed by Craig Vander Galien
(issues #1603-#1607) are checked and deciphered with the 1635 general cipher sheet: 635 of 650 cipher words sure
(97.7%). D.194 and D.179 (issue #183, Michael Brackx) are now redone with the sheet: D.194 69/71 (97.2%), D.179
1384/1530 (90.5%). The folder stands at 2088/2251 words (92.8%), below the read bar, and the D.179 gaps on pages 5-7
are still workable from our side (see Remaining gaps), so no write-up yet.

Source: issue #183 (Michael Brackx, 28 Oct 2026). AHNOB SANTA CRUZ C.51, units D.133–215 on PARES.
His gist (key_1635.md, D.179/D.194 transcriptions and readings, dec1635.py, signs_d179.md) is copied in `brackxm/` (5 Nov 2026),
with his permission of 28 Oct 2026 (CC BY 4.0 for text and data, MIT for code), credit Michael Brackx.

## Check done here (28 Oct 2026)
- `decode.py` is our own decoder, built from the prose key in key_1635.md, not from his dec1635.py.
- D.194 (5 lines, image 59): reproduces his reading mechanically (*aunque ... sabiendo vos la necesidad ... el estado de
  Milán ... assistido ... os encargo y mando que lo hagais*).
- D.179 transcription (3,718 tokens): 90.2% of tokens have a key value (p.3 91.6, p.4 91.0, p.5 91.9, p.6 91.4, p.7 84.2).
  Pages 1–2 decode to clean Spanish. Pages 3–7 do not come out as words from the key alone: his transcription there uses
  different sign conventions (nasal l/L, r = a, m = o, 8 = u/v) that key_1635.md only describes in prose.
- Not done: the PARES images (D.176–197, images 7–13 and 59) are unchecked, so the transcriptions are his.

## Check with the D.179 sign list (5 Nov 2026)
- `decode.py` now carries the transcription signs of `brackxm/signs_d179.md` (ff = m, 1u = pu, 1c/Lc = no, ch = os, Le = me,
  7L = de, Lo = ne, Z alone = n, l = n; I, T, S marks), written from that list, not from his `dec1635.py`.
- Share of D.179 groups with a value, before -> after: p.1 93.5 -> 97.3, p.2 86.6 -> 92.4, p.3 91.6 -> 97.6, p.4 91.0 -> 96.7,
  p.5 91.9 -> 97.4, p.6 91.4 -> 96.9, p.7 84.2 -> 91.4. His own figures (dec1635.py): 94, 98, 98, 97, 97, 91. Reproduced within
  about a point, so the reading of pp. 3-7 rests on a fixed sign table, not on hand corrections.
- One difference: his list gives 22 = xe; our key table has 22 = xo (from key_1635.md). Not settled.
- Still not done: the PARES images. The catalogue split of row 727 waits for that check.

## The five letters of issues #1603-#1607 (Craig Vander Galien, 9 Dec 2026)

Contributed by Craig Vander Galien (GitHub @CraigVG, ORCID 0009-0002-7714-2210), issues #1603 (catalogue 5441),
#1604 (5442), #1605 (5443), #1606 (5445), #1607 (5448), 9 Dec 2026. Edition:
https://github.com/CraigVG/santa-cruz-1632-1634-ciphers, commit 5272839 (Zenodo concept DOI 10.5281/zenodo.24999564);
folders `5441/`, `5442/`, `5443/`, `5445/`, `5448/` and `key1635/` copied into `vandergalien/` unchanged, with the
contributor's code in `vandergalien/code/` (text and key CC BY 4.0, code MIT). Tools named: OpenAI Codex (key
alignment, transcription, readings, replay), Anthropic Claude Opus (blind transcription of D.157, D.159, D.161),
Google Gemini (blind transcription of D.170, D.215), Anthropic Claude (coordination). The 1634-key letters of the
same batch (D.99, D.107, D.118, D.143, D.145; issues #1596-#1599, #1608) are in a different cipher and are in
`targets/santacruz1634/`.

| catalogue | shelfmark | date | frames | cipher signs | cipher words | sure | issue |
|---|---|---|---|---|---|---|---|
| 5441 | C.51, D.157 (PARES 12878189) | 11 July 1635 | 8 (docket 9) | 177 | 75 | 73 | #1603 |
| 5442 | C.51, D.159 (PARES 12878189) | 13 July 1635 | 14 (docket 15) | 86 | 44 | 39 | #1604 |
| 5443 | C.51, D.161 (PARES 12878189) | 29 July 1635 | 18 (docket 19) | 233 | 93 | 91 | #1605 |
| 5445 | C.51, D.170 (PARES 12878189) | 3 Sept 1635 | 59-60 (docket 61) | 310 | 129 | 124 | #1606 |
| 5448 | C.51, D.215 (PARES 12878378) | 23 Dec 1635 | 52-53 (docket 54) | 703 | 309 | 308 | #1607 |
| | | | | 1,509 | 650 | 635 | |

Cipher signs counted here (transcription tokens without clear passages and line labels); words are the rows of each
`words.tsv`. What they say. D.157: two Genoa galleys, well reinforced with infantry, are to carry money to Genoa in
secret, touching no French port. D.159: if Cardinal Albornoz asks for men for Milan, Santa Cruz is to give them from
the fleet. D.161: answer to Santa Cruz's letter from Messina of 13 May on the shortage of officers in Sicily; all
holders of posts are ordered to them. D.170: men from the galleys (40 a galley, 60 on the flagships) to go to
Albornoz for Milan, or else a diversion on the French coast. D.215: a long answer on reinforcements, the Pope's
assurances to Albornoz, and the Marquis of los Balbases' complaints.

The key: the 1635 general cipher table, AHNOB SANTA CRUZ, C.53, D.1, item 46, fol. 90 (PARES 12742720, frame 129),
in the marquis's appointment book; transcribed by the contributor (`vandergalien/key1635/`: 522 cells and 11 derived
forms). The same general cipher system was published by J. C. Galende Díaz, "Felipe IV y la escritura cifrada en
España", Anuario del Instituto de Estudios Zamoranos Florián de Ocampo (1994), pp. 255-264 (contributor's citation,
not checked here). Each letter's `key.json` (570-582 signs) adds values aligned on the contemporary pairs D.172/173
(PARES 12878189) and D.153/154 (PARES 12878118) and from Brackx's key (`brackxm/key_1635.md`). It is the key Brackx
rebuilt (same values: `L` = n, `C` = l, `g` = e, `e` = i, `y` = o, `p`/`v` = a), so these letters belong in this folder.

Check made here (9 Dec 2026):
- Sheet: every key value of the five letters that the sheet also gives agrees with `key1635/sheet_extensions.tsv` (0
  conflicts).
- Fitting: no key cites its own letter as the source of a value (D.215's lines name it only as where a cancel mark is
  used); the sources are the sheet, D.172/173, D.153/154 and Brackx's pairs (D.182/183, D.189/190, D.196/197).
- Replay: every sure word reproduced by joining the primary values of its groups (our own script): 73, 39, 91, 124
  and 308 (two words differ only by ñ written as nn); all values grade D.
- Images: PARES 12878189 frame 8 (D.157) compared with the transcription here: as transcribed, including the raised I
  over 30, 13 and 17. The other frames not compared here; each letter has a second blind transcription (Opus or Gemini)
  reconciled on the images by the contributor (D.170 raw blind 117/129, D.215 298/309, before reconciliation).
- Readings: the five `reading_es.md` read here as Spanish sentences: coherent, holes scattered.
- Prior art (contributor's `PRIOR_ART.md`): dockets and clear letters give the subjects (D.162 for D.157; Arriazu
  García for D.159); the 1500-men fragment of D.215 was already read in the catalogue vetting of 8 Dec 2026; no
  earlier text of any letter found.
- Outcome method: read with known key. The readings apply the surviving period sheet (C.53 D.1 fol. 90) directly:
  every value it gives is used as given (the five letters' keys agree with it with no conflict, and the D.179/D.194
  decode takes sheet values first); values it lacks come from sibling letters and contemporary pairs. The sheet was
  not used only to confirm values recovered from adjacent plaintext, so the recovery class does not apply. Brackx's
  rebuild of the same key from adjacent plaintext pairs (issue #183) is recorded in the profile as prior project work.

## D.179 and D.194 redone with the period sheet (9 Dec 2026)

Files: `d179/` and `d194/` (transcription.txt, decryption.txt, reading_es.md; the decode, beam resolver and count
scripts in `d179/tools/`). Frames: PARES 12878263, images 7-13 (D.179) and 59 (D.194), fetched by the ViewImage route.

- Sign labels are those of `vandergalien/key1635/`. On the frames the tall looped L (n) and the short L-shaped 1 (r)
  are distinct at 2-3x; Brackx wrote `1` for both, and `3` for both the numeral 3 (d) and the open o (e). His `Z`
  covers the plain hook (n) and the hook with a vowel mark (Za/Ze/Zi = ba/be/bi). Raised T/I marks over a group
  cancel it (Craig's rule from D.153/154); Brackx did not record most of them.
- D.179 pp. 1-3 (images 7-9): re-transcribed line by line from the frames. Pp. 4-7 (images 10-13): Brackx's tokens,
  with the L/1, hook-vowel and 3/o alternatives resolved by a beam decode scored with `es-golden-age`, then checked
  on the frames for all of image 10 and for 11.01-11.10, 12.17-12.25 and 13.05-13.15 (cancel marks, number marks and
  three sign corrections added). The rest of images 11-13 is not checked line by line.
- D.194: 7 cipher lines transcribed from the frame. The raised T over `h` in line 3 cancels it, which settles the
  "Han ..." Brackx left open; `cro d` decodes *caminos*.
- Counts (words of the cipher passages; a hole is a word whose decode does not spell it, or is supplied from
  context): D.194 69/71; D.179 by page 201/213, 287/306, 162/177, 210/230, 232/260, 179/209, 113/135 = 1384/1530
  (92 of the 146 holes are words not read at all). Counted with `d179/tools/count.py` on the reading files.
- Contents of D.179 (Madrid, 1 Oct 1635): after the taking of the Lérins islands (Santa Margarita) secure Milan
  first; with Leganés's 5-6,000 Spaniards enter the Piacentino or harry France through October; hold the islands
  with 16 galleys (80 men each, half Spanish), 6 ships and 2,000 men; try the Hyères islands (*jslas d'Eras*) this
  winter; Tursi to command the galleys, Miguel Pérez de Egea governor of the islands; Don Carlos Doria to support at
  sea; guard against French fire-ships. D.194 (San Lorenzo, 25 Oct 1635): Milan must be assisted by every means.
- The looped sign Brackx wrote `1c`/`Lc` (`L c` here) is not on the sheet. It gives *no* in a few places, but
  *breve*, *esperando*, *favorablemente*, *pedira*, *convento*, *bolverse*, *deve* need be/pe/ve. Words read
  through it are counted as holes.

## Remaining gaps
- D.179 pp. 5-7 (images 11-13), 80 of the 146 D.179 holes - blocker: none yet (ours); re-transcribe the lines not yet checked on the frames (strips ready), as done for pp. 1-3, then recount.
- D.179 looped sign `L c` (about 30 groups) - blocker: open-codes; not on the sheet; test be/pe/ve against every occurrence.
- D.179 pp. 1-4, 66 holes (e.g. `286`, `cacis`, `C^`, `O` before *redes*, `junta nos` for *italianos*) - blocker: open-codes / transcription doubts, scattered.
- D.194: *al* before *todavia*, *embiado* (`L g lo Zi g no`) - blocker: open-codes; scattered.
- D.157: *reforçadas* (`OvalSlash`), *destas* (joined `he`) - blocker: open-codes; the slashed oval is not the sheet's crossed D.
- D.159: *embiare*, *cumplan* (`w`), *de* (joined `he`), *que quedare* (ink blot) - blocker: open-codes / illegible (blot).
- D.161: *veedor*, *vayan* (`?Fbar`) - blocker: open-codes; Uhook = u proposed, not counted.
- D.170: *prevenir*, *salen*, *guarnicion*, *las*, *juzgar* - blocker: open-codes; ambiguous glyphs (n/m, ç/z).
- D.215: *ofrece*, written `y 12 49 29` = oprece - blocker: open-codes; a slip in the cipher, not repaired.
- D.156, D.164, D.201, D.212 (catalogue 5440, 5444, 5447): not tried.

## Escalation
- [x] known-keys: the period sheet (C.53 D.1 fol. 90) transcribed by the contributor; applied to D.157, D.159, D.161, D.170, D.215.
- [x] siblings: sheet applied to D.194 (read) and D.179 (pp. 1-3 and image 10 checked on the frames; 90.5%).
- [ ] siblings: finish D.179 images 11-13 on the frames; apply the sheet to D.156, D.164, D.201, D.212.
- [ ] key rebuild: value the looped `L c` sign from its ~30 occurrences.
- [ ] print: Galende Díaz 1994 not seen here; compare its table with `key1635/`.

## Transcription doubts
- tall `L` vs short `1` (D.179 throughout) - read: n vs r, distinct on the frames; checked: image (here, images 7-10, parts of 11-13), decode; Brackx's single `1` split.
- raised T/I over a group (D.179 9.22, 9.26, 9.27, 11.03, 12.25, 13.08, 13.15; D.194 59.03) - read: cancel marks; checked: image (here), decode.
- `OvalSlash` (D.157 8.04) - read: slashed oval, not the sheet's crossed D; checked: image (contributor), decode, transcription (Opus blind); a hole.
- raised `I` over 30, 13, 17 (D.157 8.03, 8.06, 8.10) - read: null marks cancelling the group (D.153/154 comparison); checked: image (here, frame 8), decode, transcription.
- `Qunder^` (D.157 8.04) - read: underlined Q with e-final, *infante* (Opus labels it Crunder^); checked: image (contributor), decode, transcription; sure either way.
- `w` (D.159 14.01, 14.05) - read: double-hump sign, no secure M homophone; checked: image (contributor), decode, transcription (Opus blind); holes.
- `?blot_na` (D.159 14.04) - read: ink blot over one or two groups; checked: image (contributor), decode; two words counted as holes.
- `?Fbar` (D.161 18.03, 18.11) - read: unresolved, Uhook proposed; checked: image (contributor), decode, transcription (Opus blind); holes.
- `L` read n/m (D.170 59.02-59.12) - read: unresolved where the glyph differs from the sheet's L; checked: image (contributor), decode, transcription (Gemini blind); five holes.
- margin `no` (D.215 52.03:1) - read: physically present at the left edge, completes *embiado*; checked: image (contributor), decode, transcription (Gemini blind recovered it).
- `y 12 49 29` (D.215 52.17:13-16) - read: oprece, kept literal; checked: image (contributor), decode; a hole.
