# serristori1554: Averardo Serristori, Rome, 9 April 1554 (duplicate), figure-cipher insert

Status: in progress

Catalogue 2341. Archivio di Stato di Firenze, Mediceo del Principato 425, cc. 192-195. Averardo Serristori, Florentine
ambassador at the court of Julius III, to Cosimo I, during the war of Siena. c. 192r clear despatch; c. 193r headed
"Inserto", 25 lines of continuous figures, and c. 193v, 22 lines; a clear insert from the foot of c. 193v to c. 194r,
ending "la l(ette)ra se ben mostra esser data in Siena, pero e scritta in Roma," and then three lines of figures; one
figure group on c. 195r ("Quanto a i denari, [figures] mi ha mandato a dire havere nelle l(ette)re sue ..."); signed on
c. 195v. Inventory vol. VI p. 108 note 56: "Duplicato, parzialmente in cifra. In allegato cc. 175-176, 173".

Outcome so far: **not read**. The key was not recovered: the one glossed Serristori cipher found (410 c. 1006r) does not
yield a consistent table under any unit model tried, and no sibling key fits it.

## Sessions

### 18 Dec 2026, first pass (claude-opus-5-5): access failed

curl and Chrome could not reach archiviodistatofirenze.cultura.gov.it (TCP timeouts, also cultura.gov.it and
beniculturali.it), 40 polls over 40 minutes. No images.

### 18 Dec 2026, second pass (claude-opus-5-5, the coordinator's Italian VPN): images, transcription, key tests

**Images** (img/, git-ignored; 2000 px IIIF): 425 cc. 192r-195v (`0428_C_192_R` ... `0435_C_195_V`; c. 193r =
`0430_C_193_R.ptif`); 410 cc. 1005v-1007r.

**Unit ids are not filza numbers.** The PAD unit `?id=410` is filza 377 (offset 33 for 335-380), `?id=414` is 417, and
`?id=425` happens to be 425. **Filza 410 is unit 1002** (units 990-1002 = filze 402-410, 1000 = 408 A). Its carte
listing stops at c. 995 on the unit page (2,000 entries shown), but the riproduzione ids run on: c. 1006r = id 556334
(`2026_C_1006_R.ptif`), c. 1006v = 556335.

**410 c. 1006r.** Headed "Inserto che si mandava con la l(ette)ra del ultimo d'Agosto" (so with Serristori's letter of
31 Aug 1552), three lines of figures, each under a clear interlinear line in another hand:

> Ha mandatto il S. Ascanio ch'io scriva a V. Ecc.a, et co(n) tutto ch(e) s'abbi / dato securtà, no(n) mancarà di
> romperla et servire a V. Ecc.a in quel ch(e) la giudicherà / a suo servitio, semp(re) che gli sia comandato.

English: "Signor Ascanio [della Corgna] has asked me to write to Your Excellency that, although he has given security,
he will not fail to break it and to serve Your Excellency in whatever you judge to be in your service, whenever he is
commanded." c. 1006v is blank; 1005v and 1007r are clear letters. So the key material is about 213 figures
(`transcription_1006r_own.txt`, `tx1006_nob.txt`).

**Transcription of c. 193r-v, 194r, 195r**: two Sonnet subagents from 3x line-third strips (`img/strips/`, made by
`seg2.py` / `strips.py`), raw output `tx_sonnet_A.txt` (1006r + 193r, 84 strips) and `tx_sonnet_B.txt` (193v, 194r,
195r, 76 strips), merged by `merge.py` into `transcription_raw.txt`; `transcription.txt` holds 193r/193v/194r.
Measured (`_check_profile.py --measure --drop-first --width 1`): **4,599 figures**, 10 distinct. 195r group (Sonnet):
`12203446772632015663629`. Spot check by this session: 1006r lines agree 0.90 / 0.91 / 0.96 with its own zoom reading;
the head of 193r L01 20 of 24 figures (own: `842024443308281742124810`, Sonnet `0420244433562857421240...`). Main
Sonnet faults: **the tall looped b read as 6**, 0/8, 5/9, 1/7; the thirds that did not overlap-match are marked `|`.
It is a draft, not a frozen transcription.

**Sign inventory (own reading of 1006r).** Figures 0-5 and 7-9, a tall looped **b**, commas. There is **no plain 6** in
1006r: every 6-like sign is the tall b. In 1006r the b often stands between two equal figures (`1b1`, `8b8`, `4b4`,
`9b9` in L03). This is the shape of Baldovino del Monte's 1555 Rome cipher (targets/baldovino1555: no 6 in any code,
"tall italic 6/b null inserted freely between codes", two-figure letters with one-figure vowel short forms), so the
system is very likely of the same Florentine chancery family, with a different table.

**Anchors found by repeats** (draft data):
- `29209,` (figures + comma) stands at the place of "a V. Ecc.a" in both 1006r L01 and L02; also 3 times in c. 193.
- 1006r "il S. Ascanio" region `...4589434 0,30b2913b77` and 193v L02 `...4189433 0b28 03...`: `894[3]` + `30b2`.
  `3062` (= 30b2 in Sonnet's reading) is in c. 193 eight times, `30629123742` twice: a frequent name or title.
- Frequent c. 193 strings: `233017` x5, `901361` x4, `291245` x4, `629123` x4.

**Key tests on 1006r (all failed; scripts here, outputs in this note):**
1. `fit1006.py`: prefix-free units (a set S of one-figure units, the rest two-figure), all S up to 6 figures, hard-EM
   alignment to the clear text: no S stands out (best costs 187-190 for 159 letters).
2. `em1006.py`, `em1006_pairs.py`: hard EM with letters as 1-2 figure tokens, word codes, nulls; and pairs only with
   one-figure nulls: no consistent token table.
3. `vb1006.py`: sparse variational EM, letters 1-2 figures, word codes (che, et, V.Ecc., con, non, il, in, Ascanio ...),
   random restarts, on the Sonnet text and on the own b-free text: best log-lik -436.5; **the same model on the figures
   reversed scores -434.5**, i.e. no signal. `vb1006_chunks.py` (tokens may also be 1-3 letter syllables): best -404.1,
   tables still many-to-many.
   Reading: with 3-5 homophones per letter, about 110 tokens of glossed text cannot fix a table; and the clear-word
   positions over the figures suggest uneven units (e.g. "il S." over about 12 figures).
4. `keytest.py`: the keys of babbi1555, baldovino1555, ferrara1551, griffoli1555, pagni444, ridolfi1646, gondi1649 and
   others applied to 1006r with DP alignment: every key scores the same forwards as on the reversed figures (e.g.
   Baldovino 211 vs 203, Ferrara 224 vs 210): none fits.

**Ciphertext-only anneal on c. 193** (`anneal193.py`): 6s dropped as b nulls, two-figure units from each line start
(offset 0 or 1), homophonic unit -> letter, lang/ `it-cinquecento` order 4 without spaces plus a letter-frequency KL
penalty: -2.90 / -2.94 per character against -2.935 for the shuffled control: **no signal**. The hypothesis (fixed pairs
after dropping 6) is wrong or the draft is too noisy, or both.

**Shared-model defect found:** `lm.load('it-cinquecento', ...)` at orders 3-5 and `it-modern` order 4 score a run of
"iiii..." as well as or better than real Italian (-1.65 vs -1.78 per char at order 4 without spaces; -1.55 vs -3.13 with
the default build), probably Roman numerals in the corpora. Any homophonic anneal with these models collapses to
all-i unless a frequency term is added. (Not fixed here: lang/ is shared; reported to the coordinator.)

**Prior art**: unchanged from the vetting of 6 Nov 2026 and the first-pass web search: no printed text or decipherment
of the despatch of 9 April 1554 found. The 1552 informazione of 410 c. 1006 was not looked for in print (Canestrini's
Legazioni prints Serristori's despatches of 1552; the Ascanio "securtà" episode could be checked there).

### 18 Dec 2026, third pass (claude-opus-5-5, coordinator's five-point list)

1. **Re-transcription with the b in the legend.** Two Sonnet agents (`tx_sonnet_C.txt` 193r, `tx_sonnet_D.txt` 193v,
   194r, 195r) from the same strips; merged by `merge.py` (now keeps b) into `transcription_pass2.txt`. Pass 2 has 400
   b's and 17 6s; pass 1's 493 "6"s (1006r included) were the b. Pass 1 (6 read as b) and pass 2 agree on **85.7%** of figures over c.
   193 (difflib, 4,053 of 4,727), so about 670 places are disputed. Settled by the session on the strips: 193r L01
   only (`adjudicated.txt`); the rest stays disputed (not frozen).
2. **Grouping, with cribs and reversed controls.** `glosspos.py` maps each clear word of 1006r to the figures under
   it (ink extents, even spacing): "Ascanio" over `b2913b77 0`, "scriva" over `1b0b70802` (7 figures each without
   b), "a V. Ecc.a" over `22292092` (the `29209` anchor), "il" over 2, "S." over about 3, "Ha mandatto" over about 15.
   So the units are of mixed length (about 1.5 figures per letter), with V. Ecc.a too short to be spelt out (a code).
   `hsmm_joint.py`: joint EM, c. 193 unsupervised under an Italian letter-bigram (1-2 figure tokens, NULL state) plus
   1006r force-aligned to its gloss with word codes (che, vecc, et, con, non, il, in, ascanio): forced log-lik of
   1006r -274.7 (best of 6) against **-271.5 with the 1006r figures reversed**: no signal; decodes are Italian-like
   gibberish ("hedimofrechedequtttielgomon..."). `hsmm193.py` alone: -2.045 per figure against -2.107 shuffled
   (structure in the stream, not a reading).
3. **Anneal with a unigram KL penalty** (`anneal193.py`, own script, lang/ untouched), on pass 2: -2.904 (offset 0),
   -2.927 (offset 1) against -2.934 shuffled: no signal for fixed pairs.
4. **More glossed Serristori cipher, filze 408-430.** Inventory vols V (index only; filze 404-415) and VI (filze
   416-430, text PDF) read for Serristori and "cifra/decifr": Serristori letters at 408 cc. 82-83, 409 cc. 841-844 and
   853-855, 410 cc. 3-4, 415 cc. 128, 246, 525 (vol. V); 416 cc. 99-101, 183-184, 357, 458, 600; 416 A cc. 765, 810,
   924; 420 cc. 98-99; 425 c. 214; 428 cc. 831-834 (vol. VI). The 15 pages of 408/409/415 were opened at 600 px
   (`fetch_carte.py`): all clear. The glossed cipher items of vol. VI are other writers: Nofri Camaiani, Rome 15 Sep
   1553 (416 A cc. 896-897, decipherment c. 897), de' Rossi bishop of Pavia (422 cc. 61-62; 426 cc. 500-505), and
   Sienese letters intercepted in 1554 (421 cc. 110-111, 134-135). Unit ids: 408 = 999, 409 = 1001, 411 = 1003, 412
   = 1004, 413 = 1005, 413 A = 1006, 415 = 1009 (1007 is labelled 415 but dated 25 Mar - 26 Apr 1553).
   Not yet opened: 416 c. 357, 416 A c. 924, 420 cc. 98-99, 425 c. 214, 428 cc. 831-834 (inventory notes no cipher).
5. **The original of the duplicate.** Not in filza 425 or its neighbours on PAD. Serristori's own Rome legation
   series is elsewhere in the Mediceo del Principato (pagni444 cites his letter of 24 Oct 1555 as Mediceo 3274
   c. 460; Canestrini printed from "Legazioni di Roma"), outside PAD's filze 330-460: not online.

## Remaining gaps

- The whole cipher (c. 193r-v, the three lines on c. 194r, the group on c. 195r), about 4,600 figures: not read.
  Blocker: workable. The unit structure is not established and the transcription is a draft (b merged with 6).
- 410 c. 1006r: about 213 figures under a clear gloss, but too short alone to fix a homophonic table.
  Blocker: workable (more glossed Serristori cipher would settle it; see Escalation).
- The original of this duplicate: in Serristori's legation filze (Mediceo del Principato 3270s), not digitised.
  Blocker: needs-physical-access.
- About 670 figures disputed between the two transcription passes of c. 193. Blocker: workable (adjudication on
  crops, about 50 lines).

## Escalation

- [x] siblings: 410 c. 1006r opened and tested (glossed, 1552); inventory vols V-VI searched: no other glossed
  Serristori cipher in filze 404-430; 408/409/415 Serristori letters opened, clear
- [x] clear-pages: 425 cc. 173-176, 190-197 checked in the Nov vetting, no decipherment; 410 cc. 1005v-1007r: c. 1006v
  blank, neighbours clear letters
- [x] known-keys: babbi, baldovino, ferrara1551, griffoli, pagni444, ridolfi, gondi and other repo keys tested on 1006r:
  none fits; ASF Cifrari II serie not online
- [~] print: Canestrini (vetting) for 1554; Canestrini's 1552 despatches not yet searched for the 1006r episode (a
  printed full clear of the August 1552 informazione would add key material if its cipher is longer than the gloss)
- [~] key-rebuild: unit models tried and failed on 1006r (prefix-free, pairs, mixed, syllables, joint HSMM with
  193 and gloss-position cribs), each against a reversed control; anneals with KL penalty on both passes failed.
  Next: a clean transcription of c. 193 with b marked (re-run the Sonnet agents with b in the legend, then
  adjudicate); then repeat analysis on the 193 stream with b as unit boundary, and a Baldovino-style model (one-figure
  vowel short forms beside two-figure codes) scored with a fixed LM
- [ ] retry: after the transcription is redone
