# Thomas Urquhart's Cyphral Octastich and Distich, both read

**24 Dec 2026, distich: read from existing decipherment (Vals AI, 31 Aug 2026).** This replaces every "not deciphered" and "not
reproduced" about the distich below. Those tests ran on the 1653 EEBO-TCP text. The 1834 *Works* print a different version
of the Proquiritations, and on that text the published rule gives 61 of 64 letters with no hand correction (§6a): "O God uphold King
Charls the second and / Make him the supreme ruler of this land." Rerun for issue #3604 (David Scheers, who reports the same
result from the 1834 pages): 61 of 64; 10,000 shuffles of the paragraphs give at most 17 (mean 5.6). Two of the three misses are
hyphenated compounds (church-man, parol-breaking); line 2 position 17 needs *hinc inde* counted as one word (§6a, 27 Dec 2026). Still not seen: a 1653 copy with these
Proquiritations (NLS H.32.a.39 has the distich leaf).

**23 Oct 2026, re-read (REREAD_BRIEF batch b36, Claude Opus 5.5): distich still decoded, not read.** No text of it exists: no decipherment on the 1653 leaf or in the 1834 Works, and the August claim does not reproduce. One more construction tried: the k-th number as the n-th *letter* of the k-th Proquiritation (with and without signatures, offsets 0/1, line 2 forwards or reversed): best −6.99/char against shuffled controls up to −6.22, no English (`research/reading_audit/b36_distich.py`). Blocker unchanged: no-key-material.

**22 Oct 2026, reading audit** (George Lasry's test: can sentences be built and translated?): the distich entry in profile.json carried no state; it is now *decoded, not read* with the note "not deciphered" (outcome.parts already had it not solved). Claim unchanged: the octastich reads.

Two numeric cryptograms of Sir Thomas Urquhart (1611–1660), no. 28 on Schmeh's Top 50. The **octastich**: eight
stanza-lines and a ten-number "Decagram", 285 numbers to 201, printed on the last leaf of *Ekskybalauron* / *The Jewel*
(London, 1652), dated "London, March 7, 1651 / 17, 1652", a leaf missing from every digitised copy; reprinted in the
Jack and Lyall edition (Scottish Academic Press, 1983), p. 212 and facing, whose photographs are on the HCPortal
record (`src/octastich_part1.jpg`, `src/octastich_part2.jpg`). The **distich**: 64 numbers in two lines of 32, values
to 70, headed "THE CYPHRAL DISTICH" in the Maitland Club *Works* (1834) p. 417 after the 32 Proquiritations of
*Logopandecteision* (`src/Urquhart-Cryptogram.png`). It is first printed on the last leaf of the 1653 *Logopandecteision*,
in some copies only: David Scheers photographed it in the National Library of Scotland copy H.32.a.39 (*Zealous with
Language and Ciphers*, 2021, Urquhart appendix); the EEB-filmed copy lacks the leaf.

Two cryptograms, two results (one-key review, 14 Oct 2026): the profile gives the outcome per part in `outcome.parts`
(octastich: read with known key, 274/285 = 0.961; distich: read from existing decipherment, 61/64 = 0.953, since 24 Dec 2026) and README has one row per part, as
soria1523 does. The pooled 335/349 = 0.960 is neither cryptogram's result and is kept only as a labelled total.

**Status (16 Sept 2026): octastich read.** It is a book cipher on *The Jewel* itself: the k-th number, counting straight
through the poem, is a word index into physical page k of the 1652 edition, the letter is that word's initial, and
Urquhart took the *first* word on the page beginning with the letter he needed. Decoded from the EEBO-TCP text of
*The Jewel* (A95749) and a fresh transcription of the 285 numbers from the 1983 photographs: 238 of 284 numbers are
exact first-occurrence hits (0.838) against 0.434 (max 0.491 in 200 trials) for the same numbers shuffled and 0.436
(max 0.509) for random pages. The reading:

```
Great Lord, mantaine that regal familie
Whereof King Charls the second is the head,
And grant that he may beare the supreme sweigh
Where English, Scots and Irsh are borne and bred;
And [?] overthrow his usurp'd authoritie
Reigne in his royal predecessors stead:
Let him be our sole Cesar, Artur, Hector,
Our Emperour, King, Monarch and Protector.
                              Amen, so be it.
```

A royalist prayer for Charles II in ottava rima, written in London in March 1652 by a prisoner of Worcester, hidden
in a book written to vindicate Scotland. Line 5 was re-read on 5 Oct 2026 (§5): "And [?] overthrow his usurp'd authoritie"; one letter (position 149) stays open. Measured as sense (§8): octastich 274/285 = 0.961 (read); with the unread distich, 274/349 = 0.785. The rule was
published by Vals AI on 31 Aug 2026 as a Claude Fable 5.1 result with the same plaintext; it is verified here from the
text and the numbers alone, without using their plaintext, and their two caveats (a page offset from position 159, a
missing line-5 stretch) are traced to the TCP transcription and to the page itself. The **distich** claim (i-th number
→ i-th Proquiritation, first letter) does not reproduce: 34 of 64 first-occurrence hits, chance for texts that short,
and no English; page-index variants on either book are at chance. The distich stays unread.

## 1. What the poem says about its own key

Printed under the numbers (from the 1983 page; the glosses "Aphaeresified: suppressed. Prosthesized: added" are the
editors'):

> To this *Octastick* if you will subjoyn / A *Decagram* of this same stuff of mine, / All gather'd out of my
> *Exskybalorum*, / You'll finde a Rule, by which, with great decorum, / You may most comfortably regulate / Your actions,
> thoughts and speeches; and know that / I love an *Aphaeresified* treason / Better then any *Prosthesized* Reason.

"Gather'd out of my Exskybalorum" names the key text. *Aphaeresis* is the loss of a word's initial: the cipher is made
of initials taken out of the book. The "Rule" is the prayer.

## 2. The ciphertext (`ct.py`, `OCTASTICH_1983`)

Transcribed here from the two HCPortal photographs of the 1983 edition. Each stanza-line runs over onto an indented
second line; the eight lines have 33, 35, 38, 39, 32, 33, 31 and 34 numbers, the Decagram 10: 285. Schmeh's
transcription (Cipherbrain 2015; `OCTASTICH` in `ct.py`; identical on the HCPortal record) has 272: it omits the
run-over of line 2 (`31.5.19.32.3.115.3.22`) and of line 6 (`16.69.1.44`), drops a `2` before the final `10` of line 6,
and reads `6` for `16` at the second number of line 3. Every earlier attempt on the octastich, including the previous
session here, worked on that defective text.

## 3. The text, and the printer's misnumbering (`pages.py`)

`pages.py` reads the TCP XML (`src/tcp_A95749.xml`, textcreationpartnership GitHub mirror) into word lists per page,
dropping marginal notes, running heads and catchwords, joining end-of-line hyphens, tokenising on letters. The 1652
printer numbered pages 34–35, 38–39, 42–43 and 46–47 twice and skipped 60 and 110, and numbered one page "101" for 110;
the TCP `<pb n=…>` follow the print. `numbering='physical'` counts leaves in order from p. 1, which is what a man
turning pages does, and it is the numbering that aligns; `numbering='printed'` does not. Three TCP artefacts are
removed: duplicated `<pb>` elements for re-shot images (two words each, at physical 159 and 184–185). One near-empty
TCP page remains at physical 158 (two words, printed "156" repeated): the reading needs a page slot there, so it is a
real page of the 1652 book whose text the TCP does not carry, and the one letter enciphered on it (position 158,
n = 12) cannot be read from the TCP. That is Vals' "one page used twice / k−1 from position 159".

## 4. The test, the decode and the controls (`decode_1983_full.tsv`, `reading_octastich.txt`)

Whether number n on page k points at the first word of its own initial on that page is a property of the number and
the page alone. For the right page and the right rule it should hold almost always; for a wrong page or rule it holds
at the base rate, about 0.43 in this book (small indices are frequent, and the first few words of a page are first
occurrences by construction). Straight decode, one number per physical page:

| run | first-occurrence rate |
|---|---|
| the 285 numbers, physical pages 1–285 | **0.838** (238/284; one out of range at 158) |
| same numbers shuffled, 200 trials | mean 0.434, max 0.491 |
| numbers in order, pages randomly permuted, 200 trials | mean 0.436, max 0.509 |
| Schmeh's 272 numbers, DP-aligned with skips (previous step) | 0.865 (231/267) vs 0.686 shuffled-and-realigned |

The 46 non-first positions are one to a few words off (first-index column in the table), the size of difference
between a modern tokenisation and a 1652 page: hyphenated compounds, "&", paragraph numbers, catchwords, the
untranscribed Greek. None changes a letter that matters except in line 5.

Reading as decoded (capital = first-occurrence hit, lower case = word not first of its initial, `_` = out of range):

```
wREATLORDMApTAInETHATREGtaFAMILIE          Great Lord, mantaine that regal familie
WtEREOFKINGCHARLStHaStCONtISTaEHiAD        Whereof King Charls the second is the head
ANDGRAnTTHatHEDAYBEARETHEFUPaEMESgEIGS     And grant that he may beare the supreme sweigh
WHERDENGLIsHSCoTSANDIOSoAREBORNEANDBRED    Where English, Scots and Irsh are borne and bred
AaDCOnERTHTO_aIttSUaPDApTHORIEIE           And [?] overthrow his usurp'd authoritie
REIGtEINMISnOtALPREDECESSORSSifAt          Reigne in his royal predecessors stead
SETHpLBEOURSOLtCESAtAmtaRHECBOR            Let him be our sole Cesar, Artur, Hector
OeREMPoRPUwJINGMONARCHANDPROTECTOR         Our Emperour, King, Monarch and Protector
AMsNSOwLtt                                 Amen, so be it
```

*Sweigh* is Scots *swey*, "sway" (DOST: "to bear the swey"); *mantaine*, *Charls*, *Cesar*, *Artur* are period
spellings; *Irsh* is a slip or a syllable-saving contraction. The rhyme scheme is ABABABCC. Where the TCP word is not
the first of its initial the letter is still the one the sense requires in every line but 5, which is what one
expects if Urquhart's page and the TCP page differ by a word or two.

## 5. Line 5

*16 Sept reading (superseded):* positions 149–160 decoded A-N-D, C-O-N-E-R-T-H-T-O, page 158 unreadable, then
"this"; no ten-letter word was found.

*5 Oct 2026 re-reading.* The numbers of line 5 were re-checked on `src/octastich_part1.jpg` at full resolution
(crop 200–3700 × 1580–1720): `3.58.15.2.1.4.5.56.5.5.2.4.12.20.19.14.80.37.45.34.3.95.6.38.1.18.11.27.4.13 / 7.24`,
32 numbers, identical to `ct.py`; the 1983 print is not the problem. What was wrong was the segmentation. The tail
163–177 decodes S-U-a-P-D-A-p-T-H-O-R-I-E-I-E = (u)surpd authoritie at offset 0, so 162 is U (n = 80, first U on the
page at 79). That leaves 149–161 (13 slots) for the words between "And" and "usurp'd". Decoded on its own page,
150–157 give O-n-E-R-T-H-T-O: O, E, R, T, H, O are exact first-occurrence hits for OVERTHRO, and the V (151, n = 4)
and second R (156, n = 2, first R at 1) are the two misses. 158 is the TCP slot with no text (W). 159 n = 20 → H
(first H "hand" at 19), 160 n = 19 → I (exact), 161 n = 14 → S: the TCP splits "Leopoldo's" into "Leopoldo s",
and with that phantom token removed word 14 is "said", the first S. So: **And [?] overthrow his usurp'd
authoritie**, 3 + 1 + 9 + 3 + 6 + 10 = 32 numbers, and the old "this" was a misreading of the same slots. The
en-1640s model scores the line −4.43/char against −4.77 for the old CONERTHTO string.

Position 149 (n = 2) gives C ("Colonel", also on the EEBO page images, checked by David Scheers 14 Oct 2026) and the line needs a one-letter word there, or a slip; "O" (vocative)
fits the prayer but O is word 35 on that page, so it is not read. The TCP page 158 is a duplicate-image gap in the
TCP XML although the text runs on ("to let him / know that many ward"); Urquhart's count nevertheless needs a page
there (163 onward aligns at offset 0), so his copy had a leaf the TCP filming does not carry; its letter (W) is
supplied by the word and not counted as read.

*12 Oct 2026.* The site page still showed the 16 Sept line 5 ("[conerthto?] this") in its summary, decryption block and
"What remains", with the 5 Oct reading only in one added bullet, and it never printed the numbers. A reader who
counted the 31 letters of `AaDCOnERTHTO_aIttSUaPDApTHORIEIE` took line 5 for 31 numbers; their own transcription of
the line agrees with `ct.py` (32 numbers, sum 668). The page now has the full 285 numbers as printed, with each line's
count and sum (33/710, 35/1222, 38/1298, 39/1470, 32/668, 33/867, 31/631, 34/975, Decagram 10/327), a worked example
of the first five numbers (25 → p. 1 "given" G, 11 → p. 2 "rushing" R, 39 → p. 3 "every" E, 4 → p. 4 "another" A,
4 → p. 5 "to" T; the TCP splits the drop-capital "NO", so its list has "given" at 26), and the line 5 table position
by position. The run-over layout of all nine lines was checked again on both photographs.

*20 Oct 2026 (David Scheers's photographs of printed pp. 156–159).* The 1652 pages run on without a gap: [157] ends
"(to let him" with catchword "know", [158] begins "know that many ward". So there is no missing leaf. On [158],
"when" is word 11 and "hand" word 19; Urquhart's numbers at positions 158 and 159 are 12 and 20, the same +1 on both
(one extra token in his count before word 11). Positions 158 (W of overthroW) and 159 (H of His) therefore both
come from printed page [158], and from 160 on Urquhart's page k is printed k−1 (160 n = 19 → "included", [159],
exact). Urquhart used page 158 twice; the TCP "page duplicate" slot was standing in for that. Scheers's alternative
for 159 (word 20 of [159] = "him", counting "so much" as one word and dropping "as") needs two changes against one.
Position 158 is now supported by the page (W = "when", though not the first W, which is "ward"), so the
octastich would measure 275/285 = 0.965 if it is counted.

## 6. The distich

Reticuli Labs' rebuttal of 1 Sept 2026 (`src/reticuli_*`) says the Proquiritation rule fails at ten of 64 positions
because the required letter begins no word in the target section, and that the distich is not in the 1653 edition but
in the 1834 reprint. The second point is wrong: the leaf is in the NLS 1653 copy H.32.a.39 (Scheers 2021, photograph),
only missing from the filmed copy. The 1834 OCR has it too (`src/maitland1834.txt`: heading, numbers and the
six-line verse *Of carping Zoil …* on p. 417; the 1834 reading of line 2 has `5.38.5` where Schmeh has `5.33.5`; the 1653 print also reads 38, so `ct.py` was corrected on
14 Oct 2026, sum 1078). The
first-occurrence test on Reticuli's tokenised Proquiritations gives 34 of 64 hits and the string
`NTMAMNDN_OHTISEABRPTTSGSNTAATVTD / ASOTHDOSTTTBHPBTHBIPFSWTLVWTABV_`, not the claimed prayer. Page-index variants
(k → page k or k+1…3 of *The Jewel* or of *Logopandecteision*, printed or physical, lines restarting at page 1) sit
inside the shuffled control (mean 0.50, max 0.62 of 64). The distich is another construction, or this one on a text
not tried (the six-line verse under it, the *Parva peto* couplet, the 1653 sheets), and it stays open. 20 Oct 2026, Scheers's suggestions (`distich_scheers_variants.py`): last letter of the k-th
word, n-th letter of the page, line sums |L1+L2|, differences |L1−L2|, either line alone, interleaved, on *The
Jewel* and *Logopandecteision*, every starting page: best −2.94/char (English 4-gram), five shuffled controls
−2.72 to −2.97. Chance.

## 6a. Replication and text versions (P-MASTER-01, 20 Dec 2026)

Contributed by P-MASTER-01 (Malcolm McBratney's project; work done by AI agents, Claude Fable 5.2 and Claude Opus 5.5).
AI-checked; no person has checked this by hand. Offered as a confirmation for the maintainer to weigh, not a change of outcome.

**Credit.** The reading and the rule are Vals AI's (Geby Jaff, 31 Aug 2026, Claude Fable 5.1; `src/vals.txt`): number
i of a line is a word index into Proquiritation i, take the first letter. Vals cites the 1834 *Works* pp. 412–417 as
its text. The point that the 1834 and 1653 Proquiritations are **different texts** was made before us, and the credit
for it is theirs: Vera Wren, "The key is a printing" (11 Sep 2026, 62/64 on 1834; seen through the tracker below, post not opened here);
Anand S, `github.com/sanand0/research` `cyphral-distich/README.md` (64/64 on 1834, the 1653 Proquiritation 1 "a different
petition", and the 33 → 38 reading); `github.com/aaymeloglu/unsolved-ciphers` `SHORTLIST.md` ("Reticuli's refutation ...
tested the wrong book"); David Oranchak, `doranchak.github.io/thomas-urquhart-ciphers/Proquiritations_Table.html`
(1653 against "the revised version in the Maitland Club reprint ... pp. 412–416"); summary of the debate in
`github.com/lcb931023/ai-breakthrough-tracker` `claims/2026-09-15-cyphral-distich-decipherment.md`.

**Which text the 34/64 above was counted on.** §6's first-occurrence test ran on `src/reticuli_proquiritations.json`.
Reticuli's report (`src/reticuli_replication_report.json`) gives its input as SHA-256
`a99c64baa51ab09e97118069a2dfa110dd4df2c7267f45d7c9b4322df741a3a0`, which is this folder's `src/tcp_A64608.xml`
(EEBO-TCP A64608, the 1653 text without the distich leaf). Its Proquiritation 1 begins "THat he whose good name ...";
the 1834 Proquiritation 1 begins "Seeing, from the creation of the world ...". So the 34/64 and Reticuli's "ten
infeasible places" measure the rule on the 1653 TCP version, not on the 1834 version printed with the distich.

**Replication.** Rule exactly as published; line 2 position 24 = 38 (1834 p. 417, as `ct.py`).

| Witness | Tokenisation | Exact | Source and SHA-256 |
|---|---|---|---|
| 1834 *Works* pp. 412–416, archive.org OCR | automatic, no hand edits (`distich_two_texts.py`) | **61/64**; the other 3 (line 1 pos. 19, line 2 pos. 15 and 17) are each one word off | `worksofsirthomas00mait_djvu.txt`, `334509ec5099252a5d74ab0f91faa1dc958adc233478e38d1a95445f0e570f84` (git-ignored as `src/maitland1834.txt`) |
| 1834 *Works*, NLS scan, tesseract 5.3.4 OCR (separate blind agent, images and OCR only) | automatic | **60/64**; 4 one word off: 2 hyphenated compounds counted as two, 1 OCR split, 1 open | p. 417 image `https://deriv.nls.uk/dcn30/8250/82504679.30.jpg`, `fe2dcef124466073ec72171649a864b0033042becc98c90dc735f0fb11c8c2b3` |
| control for the row above | paragraph order shuffled 10,000 times, English 4-gram score | real −617.1; controls mean −763.4, sd 26.5, best −657.4; **0 of 10,000** reach it; z 5.5 | |
| 1653, EEBO-TCP A64608 | Reticuli's (`src/reticuli_proquiritations.json`) | **6/64** | `src/tcp_A64608.xml`, `a99c64ba...a3a0` |
| 1653, EEBO-TCP A64608, VEP simple text | automatic | **6/64** | `raw.githubusercontent.com/uwgraphics/VEP2_TCP_SimpleText/master/A6/A64608.txt`, `7565d7600294ac15c75b0b6076d3481d0b5a5a249b65db8d8b36d6f75f6c1bc0` |

The blind agent also found that only 19 of the 32 TCP Proquiritations have a close counterpart in 1834, and only 4
hold the same number. On the 1834 text the rule reads; on the TCP text it must fail whatever its truth.

**Checked again on 27 December 2026** (32 lines of the 1834 text posted by David Scheers in issue #3604). A plain word count on these lines gives 63 of 64; the one miss is line 1 position 19, which needs *church-man* counted as two words. Line 2 position 17, not explained before, comes right: the OCR has *hinc hide* where the lines have *hinc-inde*, one word. So all three misses are questions of how a compound is counted (*church-man* and *parol breaking* two words, *hinc-inde* one), and with that the rule gives 64 of 64. The lines are the 1834 text, not the 1653 copy.

**Printed page opened, 27 December 2026** (scan of the 1834 *Works* at the National Library of Scotland, `https://deriv.nls.uk/dcn23/8249/82499131.23.pdf`, linked by David Scheers in issue #3604). P. 414 has *hinc inde* in italics, two words, no hyphen (no. 17); *parol-breaking* with the hyphen at the end of a line (no. 15); *church-man* with a hyphen (no. 19). So the hyphen in *hinc-inde* is not in the print: line 2 position 17 comes right only if the Latin expression counts as one word. Vals AI said this in the note to its solution of 31 August 2026. David Scheers states that his text is the 1834 edition. Its title page says "Reprinted from the original editions", and its introduction (pp. xix-xx) gives *Logopandecteision* as a quarto of 1653 that ends with the proquiritations. It names no copy as its source, and the 1653 text on EEBO-TCP is different, so the edition does not settle which 1653 copies have these paragraphs.

**Still open.** The bibliographical question:
which 1653 state carries the 1834 Proquiritations. What would settle it: the Proquiritation pages and the distich
leaf of NLS H.32.a.39 (the copy Scheers photographed). Not seen by us.

**Suggestion for the maintainer, not applied here.** On this evidence the distich could move from "not solved" to a
reading from existing decipherment (Vals AI), with the text-version note. `outcome` and the page are left unchanged.

## 8. Measuring sense (`measure_sense.py`, `measure_sense.txt`; 5 Oct 2026)

The 16 Sept figure (275/349 = 0.788) counted every position that produced a letter, right or wrong, so it did not
measure sense. `measure_sense.py` compares, for each of the 285 positions, the letter of the final reading with
word n of physical page k: *exact* (the word begins with that letter), *near* (it does not, but the first word with
that letter is within ±2 of n, the tokenisation difference seen across the book), otherwise a gap. Per line:
1.000, 0.943, 0.974, 1.000, 0.906, 0.970, 0.935, 0.971, 0.900; octastich **274/285 = 0.961** (233 exact, 41 near).
The 11 gaps (158 was resolved on 20 Oct 2026, so 275/285 = 0.965 if counted; the measure above stays 274/285): 55, 66, 106, 149, 151, 158, 207, 232, 239, 250, 283; each was re-checked on the photographs and the
1983 numbers stand, so they are Urquhart's or the 1652 compositor's slips (or 1652/TCP page differences) where the
context fixes the letter. With the distich (64 numbers, unread) the target is 274/349 = **0.785**.

## 7. Files

`ct.py` (both ciphertexts: Schmeh's, and the 1983 transcription), `pages.py` (TCP page parser), `align.py` (DP
alignment used on the defective transcription), `decode_1983_full.tsv` (k, n, word, letter, first-occurrence flag,
first index of that letter), `reading_octastich.txt`, `alignment_schmeh.tsv`, `src/` (TCP XML of A95749 and A64608,
the HCPortal record JSON and photographs, the 1834 *Works* OCR, Schmeh's posts, Vals' page, Reticuli's files, the
1653 and Wilcock OCR from the first session). The HCPortal API: `https://api.hcportal.eu/api/cryptograms/7` (the web
app refuses scripts; the API answers with an `Origin: https://crypto.hcportal.eu` header).

## Earlier sessions

*15 Sept 2026*: provenance objection checked on the 1653 EEB scan and Wilcock 1899; octastich measured on Schmeh's
numbers (272, 82 distinct, IC 0.021) and called a book cipher by shape, "not attackable without the key text". The key
text was the book it is printed in, and the poem said so.

## Remaining gaps
- octastich position 149 (one letter of line 5) - blocker: illegible; p. 149 word 2 is "Colonel" on the EEBO images too (Scheers), so 149 is a slip in the book. Position 158 resolved 20 Oct 2026 from Scheers's photographs (printed [158] used twice)
- octastich 9 other positions (55, 66, 106, 151, 207, 232, 239, 250, 283) - blocker: illegible (writer's/compositor's slips; numbers re-checked on the 1983 photographs, letter fixed by context only)
- distich, line 1 position 19 and line 2 positions 15 and 17 (they depend on how a compound word is counted in the 1834 text) - blocker: needs-physical-access (the 1653 Proquiritations of NLS H.32.a.39)

## Escalation
- [n/a] siblings: printed cryptograms in a book, no archival sibling records exist
- [x] clear-pages: the key verse printed under the octastich read and used (it names the key text)
- [x] known-keys: Proquiritation rule and page-index variants on both books tested for the distich
- [x] print: 1652 TCP, 1653 edition, 1834 Works, Wilcock 1899 and the 1983 edition checked
- [x] key-rebuild: 5 Oct 2026, 1834 Works fetched (archive.org worksofsirthomas00mait -> src/maitland1834.txt; p. 417 distich, six-line verse, Parva peto couplet and its English). `distich_verse_keys.py` (output `distich_verse_keys.txt`): the six-line verse, the Latin couplet, its English, the octastich reading and its Decagram verse, alone and concatenated in both orders, as word-index and letter-index keys, with and without wrap-around: 76 decodes, best -6.76/char (Parva peto, letter index) against -5.09 for English; none reads. Distich stays unread
- [x] retry: 5 Oct 2026, line 5 re-transcribed from the 1983 photograph at full resolution (numbers confirmed) and re-segmented: overthrow his usurp'd; the 1652 page images are still not reachable; 23 Oct 2026 (b36) distich letter-index variants on the Proquiritations, at chance
