# deutschlandsberg1901: picture postcard from Deutsch-Landsberg to an artist in Vienna, 29 July 1901 (catalogue 5506 and 7264)

Status: read in part. The key is recovered from the ciphertext alone and is complete: the alphabet in order, two letters to a cell, over nine cells of a grid and four wedges (a pigpen alphabet). By the strict count 21 of the 30 cipher words are sure (`read_share = 0.70`); 3 more are probable (one sign each taken in the blind readers' second reading, no person's check); 6 are not read from the signs as drawn. The sense of all four lines is continuous.

## Document

- Picture postcard "Gruß aus Deutsch-Landsberg" (Kunstverlag H. Kölz, Wien-Graz, Nr. 1440), posted at Deutsch-Landsberg in Styria on 29 July 1901 and delivered in Vienna the next day (postmarks on the address side), addressed to Herrn Henry B[...], Künstler, Wien II, Ausstellungsstraße 142. Under the picture, in clear: *sendet Ihnen Amalia Lang*. Up the right margin of the picture side, four lines in a sign script. The address side has no cipher.
- The original is private. Scans by Josef Moser on Wikimedia Commons, CC0 (public domain dedication), linked and not committed:
  - picture side, 6556 x 4150: <https://commons.wikimedia.org/wiki/File:Deutschlandsberg_um_1895_Geheimschrift_Bildseite.jpg>
  - address side, 6564 x 4172: <https://commons.wikimedia.org/wiki/File:Deutschlandsberg_um_1895_Geheimschrift_Anschriftseite.jpg>
- Catalogue 5506 ("circa 1895, undated face", signed Amalia) and 7264 (30 July 1901, to Henry, an artist in Vienna) are the same card entered twice. "Um 1895" in the file names is the date of the town view; the card was posted on 29 July 1901.
- The whole margin is transcribed: four lines, 159 signs, 30 words. Nothing is left out.

## System and key

Simple substitution, no nulls, no homophones, words divided by gaps. Thirteen cells, each without a dot and with one dot, hold the alphabet in order:

| cell | no dot | one dot |
|---|---|---|
| bottom and right (BR) | a | b |
| left, bottom, right (LBR) | c | d |
| left and bottom (LB) | e | f |
| top, bottom, right (TBR) | g | h |
| closed square (TLBR) | i | j |
| top, left, bottom (TLB) | k | l |
| top and right (TR) | m | n |
| top, left, right (TLR) | o | p |
| top and left (TL) | q | r |
| wedge, point down (VD) | s | t |
| wedge, point at the right (VR) | u | v |
| wedge, point at the left (VL) | w | x |
| wedge, point up (VU) | y | z |

Nineteen of the 26 signs occur in the transcription. The search on lines 1 to 3 valued 19 signs: 18 of them sit where the alphabet in order puts them, and the nineteenth is the two-dot sign of *schreibst* (once; the search gave it g, and it is no sign of the alphabet). z occurs once, in line 4, and has its value from the order alone. g is on the card only as the readers' second reading of one sign. j, p, q, v, x and y do not occur. `key.tsv` lists the 19 signs and g.

The position of the dot carries nothing. The two readers who recorded positions put the dot inside the sign on all 67 dotted signs but six: the dot at *Geheim* (3.28), which both put outside the sign to the right, and five wedge dots that one of the two put just above the arms.

## How the key was obtained

1. Rules first. `work/DESIGN.md` was written on 11 Dec 2026 before any reader had reported: line 4 held out, how words are counted, what a hole is. One section was added after the first reader's file arrived and before the text was frozen; it says so and why. The file is as written; its `blind/A` to `blind/E` are `frozen/readers/` here. No freeze was posted to the registry (issue #1023) beforehand, so the order of freeze and result is shown only by this folder's own record.
2. Five blind readers (AI: Claude, each in its own session). Three read the margin as running text from five overlapping enlargements. Two read 160 numbered cut-outs, made from ink blobs and not from any reading, and recorded where each dot sits. None was told a language or anything about the content. Their files are in `frozen/readers/`, as returned.
3. Freeze. `work/consolidate.py` applied the rules: the reading most readers give is the text, every other reading is kept as an alternative. 119 signs unanimous, 40 with an alternative from at least one reader. Hashes in `frozen/FROZEN.sha256`, recorded before any value was assigned.
4. Controls before the search (`work/control.py`, output in `work/logs/`). Four German postcard messages that are in no corpus file, enciphered with a random key: at 21 words the search read 84 of 84 words, at 25 words (the length of lines 1 to 3) 100 of 100, at 30 words 120 of 120; with 4% of the signs replaced at random, every word but those hit (75 of 84).
5. Search on lines 1 to 3 only. Simulated annealing over a letter 4-gram and word model of German built from Project Gutenberg texts (`work/solver.py`, `work/solve.py`, list in `work/corpus.txt`). Four of 24 restarts reached the same best score (`work/logs/solve-folded.txt`). The values it gave are the alphabet in order over the cells.
6. Line 4 with that key. As frozen, three of its five words read (*mit*, *deine*, *malci*). *herzhafsen* is *herzhaften* with one dot missing, and its z has its value from the alphabet order. *Kutt* does not read. The test set beforehand (every word of line 4 but one) is not met by the signs as drawn. The key does not rest on line 4: it is the alphabet in order.
7. Permutation control (`work/zscore.py`): the key's letters shuffled among its signs 2,000 times; the key scores 18 standard deviations above the shuffles and no shuffle reaches it. `docs/_validate.py` with `de-modern`: pass (`validation.tsv`).
8. Independent review by Gemini (gemini-4-neon-high through Antigravity, read-only, given the folder and the counting rule): all 30 words checked against the cut-outs. It agreed with the key and the reading and with 21 of 30 for the text as frozen, and judged the dot wanted at 4.11 not to be on the card.

`work/*.py` import `cipherkit`, the solver package of <https://github.com/aaymeloglu/unsolved-ciphers>, where the same work is in `deutschlandsberg-1901/` with the enlargements and cut-outs the readers were given (`pack/`, `crops/`). `decode.py` here needs nothing but Python.

## Tools

Claude (Anthropic) in Claude Code: the segmentation of the margin into cut-outs, the five blind reading sessions, the consolidation, the annealer and controls, the reading and this write-up. Gemini (gemini-4-neon-high, Antigravity): one read-only review. **No person has compared the transcription with the image.**

## The count

The unit is the cipher word as divided on the card (gaps; median word gap 74 px, median gap inside a word 31 px on the margin at full resolution). 30 words. *wenn du*, *ein bischen* and *bitte nur* are each written as one word, *Geheim schrift* as two.

- **Sure: 21 of 30 (0.70).** The key gives the word from the frozen text, nothing chosen or supplied.
- **Probable: 3** (*lieb*, *schreibst*, *Geheim*). Each needs one sign taken in a second reading that blind readers gave. They are holes by the project's rule: an AI's choice between look-alike signs is probable until a person makes the blind shape call.
- **Not read from the signs as drawn: 6** (*schreibe*, *bitte nur*, *ohne*, the last *bitte*, *herzhaften*, *Kutt*).

The rules I wrote beforehand (`work/DESIGN.md`) let a word count when a blind reader's alternative reads it; that gives 24 of 30. The project's rule is stricter and the figure here is the project's. `python targets/deutschlandsberg1901/decode.py` prints the count from `work/words.tsv`; `work/edits.tsv` lists every departure from the frozen text.

Every departure from the key output:

| word | key output | reading | what the reading changes | counted |
|---|---|---|---|---|
| 2 | scb*reibe | sc[h]reibe | h for the b that is drawn (the sign lacks its top stroke), and the sign after it, crossed by ticks, is dropped | hole |
| 8 | fieb | [l]ieb* | l for f: the readers' second reading of the first sign (a top stroke where there is a blot) | hole (probable) |
| 19 | sc*reibst | sc[h]reibst* | h: the sign has two dots, the readers' second reading has one | hole (probable) |
| 20 | *bistenur | [mark] bi[t]te nur | the mark before the word set aside; t for s: the readers' second reading (the dot run into the arm) | hole |
| 22 | one | o[h]ne | h supplied: no sign for it is on the card | hole |
| 23 | heheim | [G]eheim* | g for h: the readers' second reading (the dot stands outside the sign) | hole (probable) |
| 25 | *bitte | [mark] bitte | the mark before the word set aside | hole |
| 27 | herzhafsen | herzhaf[t]en | t for s: the wedge has no dot | hole |
| 28 | *kutt | [mark] [?Kuss] | the mark set aside; the card has Kutt, with a clear dot on each of the last two wedges | hole |

## Three marks that are not letters

Three signs fit no cell: before *bitte nur* (line 3, sign 3.10), before the last *bitte* (line 3, sign 3.41) and before *Kutt* (line 4, sign 4.14). All five readers set the second and third apart from the alphabet; three of five did so for the first, and the other two gave a blotted wedge with the same doubt.

They are not drawn alike. The first is a wedge, point down, closed across the top by a wavy bar that curls up at the right. The second is two crossing strokes with a heavy stroke down the left side. The third is a small, heavily inked triangle, point down, with a spur at the upper left. What they share is their place: each stands after a word gap (112, 74 and 132 px) and at letter distance from the first sign of the next word (20, 9 and 34 px), and no letter put there makes German of *bitte*, *bitte* or *Kutt*. The alphabet is complete without them. They may be signs the writer struck out, as she struck one out in *schreibe*; a heart, a cross for a kiss or a mark of emphasis would also fit where they stand. Each is counted with the word it stands against, which is why *bitte nur*, *bitte* and *Kutt* are holes.

## What it says

Malci (a pet form of Amalia) asks the artist not to write to her, if he is a little fond of her; she is coming back to Vienna soon; if he does write, then only cards without secret writing, please. With a hearty kiss, his Malci. The greeting in clear under the picture is formal (*sendet Ihnen Amalia Lang*); the cipher says *du*.

## Transcription doubts

Sign numbers are line.position, as in `frozen/transcription.tsv`. "transcription" below means the five blind readers against each other.

- 1.07 (word 2, *schreibe*) - read: `BR.1` then `X`; checked: image, decode, transcription; a b (bottom and right, dot) with a second sign hung on its upright, a top-and-left corner crossed by ticks. No reader gave h. The cell for h has a top stroke and this sign has none. Reader C: looks struck out; reader A read the second sign as r, and a clear r follows it. The word is a hole.
- 2.01 (word 8, *lieb*) - read: `LB.1` (f); checked: image, decode, transcription; three readers gave LB.1 first and two TLB.1 (l); the three named TLB.1 as their second reading. The upright ends at the top in a blot that leans to the right, not a drawn stroke. Kept as frozen; *lieb* is probable.
- 2.10 (word 10, *Ich*) - read: `LBR.0` (c); checked: image, decode, transcription; three readers LBR.0, two a closed square; a blot at the upper left, no top stroke across. The word reads as frozen.
- 3.03 (word 19, *schreibst*) - read: `TBR.2`; checked: image, decode, transcription; four readers gave two dots first. Two dark spots stand one above the other at the open side; the lower one lies at the end of the bottom stroke and may belong to it. Kept as frozen; *schreibst* is probable.
- 3.10 (before word 20) - read: `X`; checked: image, decode, transcription; a wedge closed across the top by a wavy bar; three readers X, two a blotted wedge. No letter there gives a word.
- 3.13 (word 20, *bitte nur*) - read: `VD.0` (s); checked: image, decode, transcription; three readers gave no dot first, two a dot, four named the dot. The left arm is thick at its upper end and no separate dot stands between the arms. Kept as frozen.
- 3.28 (word 23, *Geheim*) - read: `TBR.1` (h); checked: image, decode, transcription; all five gave the dot first, four named the sign without it. The dot is clear and stands outside the sign, to the right of its upright, where every other dot of the card is inside. Kept as frozen; *Geheim* is probable.
- 3.41 (before word 25) - read: `X`; checked: image, decode, transcription; two crossing strokes with a heavy stroke at the left; all five readers X.
- 4.07 (word 27, z of *herzhaften*) - read: `VU.1`; checked: image, decode, transcription; four readers a wedge, point up, with a dot; one without the dot. The only sign of this cell on the card; its value is from the alphabet order.
- 4.08 (word 27, first h of *-haften*) - read: `TBR.1`; checked: image, decode, transcription; three readers TBR.1, one without the dot, one a closed square. The word's hole is at 4.11, not here.
- 4.11 (word 27, t of *herzhaften*) - read: `VD.0` (s); checked: image, decode, transcription; four readers gave no dot first and one a dot; two of the four named the dot as an alternative, the two who read cut-outs did not. The left arm ends in a knob, like the undotted s of *schreibst* (3.01), and no separate dot is there. The word is a hole.
- 4.14 (before word 28) - read: `X`; checked: image, decode, transcription; a small, heavily inked triangle, point down, with a spur; all five readers X.
- 4.17 and 4.18 (word 28, *Kutt*) - read: `VD.1 VD.1`; checked: image, decode, transcription; all five readers a dot on each, and both dots are clear on the image. *Kuss* is not what is written.
- the other 27 signs where a reader's reading or alternative differs from the frozen text (`frozen/transcription.tsv`, column `alternatives`) - read: the reading most readers gave; checked: image, decode, transcription; each reads its word as frozen, and the Gemini review checked every word against the cut-outs.

Independent verification (issue #2924, 21 Dec 2026): an AI reader (Claude Opus 5.5) working for Brice Dudout transcribed all four lines blind from the Commons scan, seeing only `key.tsv`, and decoded them with the published key unchanged. 151 of 158 signs agree (the 158 against 159 here is the pair BR.1 + X, 1.07b1-b2 in `frozen/transcription.tsv`, 1.08-1.09 in the issue, taken as one sign) and 24 of 30 words. On re-check at x4, five of the seven differences go to the repository, one (3.03) was a coding slip, and 4.08 (first h of *-haften*, g or h) stays open, as listed above. The reading, the counts and the key are unchanged; no person checked the image.

## Remaining gaps

- Three probable words, *lieb* (2.01), *schreibst* (3.03) and *Geheim* (3.28) - blocker: illegible; a blot, a second spot and a dot outside the sign: the scan (6556 x 4150) does not settle them, AI readers split, and by the project's rule only a person's blind shape call can move them. The original card is private.
- Three marks outside the alphabet (3.10, 3.41, 4.14), which keep *bitte nur*, *bitte* and *Kutt* as holes - blocker: illegible; no cell of the alphabet fits, no second copy exists, and what the writer meant by them cannot be shown.
- *schreibe* (1.07: b drawn for h, a struck sign), *ohne* (written *one*), *herzhaften* (4.11: no dot) and *Kutt* (4.17, 4.18: two dots where *Kuss* wants none) - blocker: illegible; the writer's slips, clear on the scan; there is no second copy, so the intended sign cannot be shown, and a rebuilt key does not qualify for the one-digit rule.
- The addressee's surname on the address side, and whether an Amalia Lang and an artist Henry B. at Ausstellungsstraße 142 are in Lehmann's Vienna address book for 1901 - blocker: illegible; the surname is not legible to the AI readers on the scan; outside the cipher text and its count.

## Escalation

- [x] siblings: the address side was read (postmarks, address, no cipher). A Commons search on 11 Dec 2026 for files with Geheimschrift in the title (29 files) and for "Geheimschrift Postkarte" found no second card from this uploader, only the two faces of this one. The catalogue's other cipher postcards (7263, 7265, 7266, 7269, 5505) are other cards by other writers and were not compared.
- [n/a] clear-pages: the card has no clear version of the message; the clear greeting under the picture is a different text.
- [x] known-keys: a pigpen alphabet in plain alphabet order, grid cells for a to r and wedges for s to z; the key was recovered from the text, and no printed alphabet was used or looked for.
- [x] print: no edition. Web searches on 11 Dec 2026 for the sentences and the names found nothing; not in Klaus Schmeh's postcard posts as far as a web search shows; the Commons pages have no talk page and the image is used on no wiki. The catalogue vetting of 8 Dec 2026 found no reading either.
- [x] key-rebuild: the alphabet is complete; the six letters not on the card have their cells from the order.
- [x] retry: every hole was looked at again on the cut-outs with the complete key (Transcription doubts); none reads with another value of the key.

## Independent verification (31 December 2026)

(Maintainers' note, 1 Jan 2027: this section is the contributor's account. The blind copy itself was not submitted, so the comparison cannot be repeated from the folder. The reading and the transcription were made by an AI model. In the review `decode.py` gave 159 signs and 21 of 30 words; the scan was not opened. This copy has 156 signs, not 159, and no number of agreements is stated.)

Performed an independent blind verification (kubafracek, with Google Gemini in Antigravity) from the full-resolution Wikimedia Commons master scans before opening any repository transcription, key, reading, or notes files:

- Scans downloaded directly via the Wikimedia Commons API: `bildseite.jpg` (`6556 × 4150`, grayscale `L`, 14,830,401 bytes) and `anschriftseite.jpg` (`6564 × 4172`, RGB, 16,114,998 bytes).
- The right margin of `bildseite.jpg` was extracted at full native resolution, rotated 90° CW (`4150 × 576` px), and split into individual line strips. A frozen geometric blind transcription (`blind_transcription.txt`, 156 glyphs across 4 lines) was saved prior to opening any repository file.
- Notable blind-pass observations:
  - The blind pass independently flagged all three non-alphabet marks (`3.10`, `3.41`, `4.14`), the struck-out correction in `1.07–1.08` (`schreibe`), the double-spotted `3.03` (`schreibst*`), the exterior right-side dot on `3.28` (`[G]eheim*`), and the bold dots on `4.17–4.18` (`Kutt`).
  - The dot inside `LBR.1` (`d`) is drawn as a short vertical stroke rather than a round dot, so the blind pass initially tagged it as a separate `T|.1` glyph (and merged the tightly spaced `TR.1 LBR.1` pair in L2 `du`); once mapped, all line counts match `[42, 43, 46, 28]` = **159 signs, 21 distinct types**.
- Targeted 2× verification crops from the native `6556 × 4150` scan confirmed every disputed position:
  - **`1.07–1.08` (`schreibe`):** `BR.1` (`b`, no top stroke, clear dot) plus a struck-out corner (`X`, crossed by two diagonal ticks) before `TL.1 LB.0`.
  - **`2.01` (`lieb*`) and `2.10` (`ich`):** `2.01` has a blot leaning right at the top without a drawn top stroke (`LB.1` as frozen); `2.10` is `LBR.0` with a faint upper-left smudge.
  - **`3.03` (`schreibst*`), `3.10`, `3.13` (`bi[t]te nur`), `3.28` (`[G]eheim*`), `3.41`:** Confirmed `TBR.2` (two dark spots at open left, lower touching bottom stroke), `X` (wavy-barred down wedge), `VD.0` (knob at top-left arm end, no separate dot), `TBR.1` with dot clearly **outside to the right** of the upright, and `X` (crossing strokes with heavy left stroke).
  - **`4.07` (`z`), `4.08` (`h`), `4.11` (`t`), `4.14`, `4.17–4.18` (`Kutt`):** Confirmed `VU.1` (clear dot in upward wedge); `4.08` shows a clear, round dark dot centered in the open-left cell (`TBR.1`); `4.11` has no interior dot (`VD.0`, only a knob on top-left arm); `4.14` is a heavy inked down-triangle with upper-left spur (`X`); and `4.17–4.18` both carry large, unmistakable dots above the downward wedges (`VD.1 VD.1`).
- Address side (`anschriftseite.jpg`): Postmarks read `DEUTS[CHLANDS]BERG` (5 Heller blue Austrian stamp), `WIEN 37 / BESTELLT / 30.7.01 / 10.V`, and `18 WIEN 18[?] / BESTELLT / 30.7.01 / 2.N`. On a 2× crop the addressee's surname appears to read `Becker` or `Beiker` (ambiguous Kurrent/Latin `c` vs `i` without a clear dot), `Künstler, Wien, II/8., Prater, Ausstellungsstr. 142.`
- Checks and integrity:
  - All 7 hashes in `frozen/FROZEN.sha256` pass SHA-256 with LF normalization (Windows checkout adds CRLF, which is why `decode.py`'s raw-byte assertion triggered on `frozen/readers/A.txt`).
  - Direct verification confirms `transcription_1901-07-29.txt` has **159 signs** (`[42, 43, 46, 28]`), **21 distinct types**, every `key.tsv` `count` matches exactly, and only `TBR.2` (1) and `X` (4) are unmapped. `python -B targets/deutschlandsberg1901/replay.py` exited 0.
- Outcome: **Verified** — 159/159 signs, key (20 entries; 19 attested in transcription + `TBR.0` as 2nd reading), and strict 21/30 (`0.70`) count confirmed; no edits required to contributor, frozen, key, reading, translation, or replay files.
