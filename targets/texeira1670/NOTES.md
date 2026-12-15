# A Swedish cipher letter in Queen Christina's Azzolino collection, Rome, received 13 Aug 1670: two-digit simple substitution, key recovered blind (Riksarkivet K 419, R0003795 image 291)

Status: in progress (key recovered from the ciphertext alone by the contributor; replayed here; the cipher cut into words
and counted: 166 of 184 cipher words read, 90.2%; read in part, with workable gaps)

Stockholm, Riksarkivet, Azzolinosamlingen, K 419 (Nr 26), *Lettres de Texeira I* (1657-1680), image series R0003795, image
291 (one page; 292 blank). Endorsed "Rom praes. 13 Augusti 1670". A Swedish letter: nine lines of clear text ("K. broder
af medfölliande twenne copier ..."; it names "H. Gen: Gouw:"), then about 21 lines of comma-separated chains of digits,
ending "à Dieu". No contemporary decipherment or gloss. Writer and addressee are not named on the page. No images are
published here; link the Riksarkivet viewer (`https://lbiiif.riksarkivet.se/arkis!R0003795_00291/full/max/0/default.jpg`).

| part | chains (measured) | pairs in the chains his solver used | words cut here |
|---|---|---|---|
| cipher, lines 10-30 of the page | 187 (+ one of six illegible digits, + one not in D) | 549 letters in 132 chains | 184 |

Chains measured with `docs/_check_profile.py --measure --digits` on `transcription.txt` (his corpus D, one line per page
line; the all-illegible chain `######` has no digit and is not counted). He gives 524 pairs; the 549 letters here are
the same 132 chains decoded by `replay/checks.py` (his 524 is not re-derived).

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1314, 5 Dec 2026**, with the Zenodo deposit
10.5281/zenodo.24869570 (CC BY 4.0). The data files are in `research/kvant_zenodo_2026-12-05/texeira1670/` (corpus D
`kedjor.tsv` with the adjudicator's notes, the locked plan, `resultat.json` with the key, his reading `komplett.txt`, and
his print search `FORKONTROLL_TRYCK.md`; SHA-256 list there). His PDF report and solver were not kept or run. The target
folder was made on 11 Dec 2026 from an own replay of his files.

## What the contributor reports (his figures)

- Plan locked 3 Dec 2026, before transcription. Rules against clues: the clear opening used only to choose the language;
  no guessed words, names or context (Christina, Texeira, Rome, the Governor-General) used.
- Two readers agreed on 83.1% of chains (gate 95% not met); 32 disputes adjudicated; D has 188 chains, 47 with an unsure
  or illegible digit.
- Each chain split into pairs from the left: 524 pairs, 25 distinct, all with an odd second digit; no odd-length chains
  among the 127 clean ones; 61 chains left out (unsure digits, dotted groups). Simple substitution with a `sv17` model:
  3.34 bits per character against 50 shuffled nulls (median 5.63, best 5.52, z +56.9); unicity distance 46 letters
  against 524; stability 100% between seeds; 85% of the decrypted words of three letters or more are in his 17th-century
  Swedish vocabulary (nulls 3%, p99 13.9%).
- The dotted groups, outside the solve, decode to *H.E.*, *H.K.M.*, *K.B.*, *K.M.*: an independent check.
- Print search (`FORKONTROLL_TRYCK.md`, 3 Dec 2026): Arckenholtz, *Mémoires concernant Christine* I-IV, and Bildt's
  editions of 1899 and 1906 opened (OCR) with no trace of the letter; Nygren's paper inventory of the collection (1923),
  *Handlingar rörande Skandinaviens historia*, Kellenbenz and DECODE not checked. His wording: "not found in print by our
  check", not "unpublished".

## Own replay (11 Dec 2026, `replay/`)

- **His decode reproduced** (`replay/decode.py`, output `decode.out`): his key on every clean chain gives his words. For
  a chain with an unsure digit (`?` marks the digit before it) or an illegible one (`#`), the digit as transcribed is
  decoded first and then every digit 0-9 is tried there; the readings whose pairs all have a key value are listed.
- **The cipher cut into words and counted** (`reading.txt`, made by `replay/make_reading.py`, one line per chain with the
  reason for each choice; output `replay/count.out`): **184 cipher words, 18 holes, 166 read (90.2%)**. A chain is one
  word, except five words broken at a line end (*wn-derstrwckne*, *cor-respondencen*, *myc-ket*, *lofwan-des*, *i-ste_let*);
  a dotted group (29.21 = *h.e.*) is one word. A chain with an unsure digit counts as read when the digit as transcribed,
  or one other digit in the marked place, gives the word in context (*wid* for transcribed *lid*, *hiälp* for *hiälö*,
  *ifrån* for *ifråe*; listed in `reading.txt`). Holes: *excellentu* (pair 25 occurs once, its value *u* is the solver's
  guess; the word is Excellentz), *hoad* (for *hwad*; D adjudicated 8 against 5), *befodrat* (r missing), *öåste*, *isen*,
  and 13 chains with no keyed reading or illegible digits.
- **Two corrections from the image** (R0003795_00291, opened here at 1,600 and 2,528 px): chain 10.2, not in D (the
  adjudicator kept "no chain"), is visible as `3_127` under the flourish of the clear line above; the only keyed fill
  35 31 27 is *iag* ("men iag seer af alla saker"). Chain 10.6, D `77365?92155` with no keyed reading, reads on the image
  as 77 3[1] 59 21 [8]5: 36 and 55 cannot be pairs of this table (every pair ends in an odd digit; 55 has no value), and
  the only keyed fill is *saker*. Both counted as read.
- **What it says** (abbreviations: *h.e.* Hans Excellens, *h.k.m.* Hennes Kongl. Maj:t, *k.m.* Kongl. Maj:t, *k.b.* käre
  broder, as in the clear opening "K. broder"; *gen goww* as the clear "Gen: Gouw:"): the writer sees from all things that
  His Excellency will make his business hard; the intention shows from the underlined lines in his letter, to have someone
  in his place who depends on His Excellency alone and not on Her Majesty, to which His Excellency is not entitled under
  the last point but one of the instruction; the writer will do his duty and hopes to be maintained by Her Majesty against
  all persecutors, and wishes a written order of Her Majesty to be obtained for him to correspond diligently with his brother; "the world is now such that
  the one whom one has promoted now seeks to push one out of his bread: it is a bad recompense"; the King has taken the
  lawman's office (*lagmansdömet*) from the Governor-General and given it to Herr Erich Sparre, promising His Excellency
  something else instead. Not identified here: the writer, the Governor-General (Christina's governor-general of her
  domains), which Erik Sparre and which lagsaga.
- **Statistics** (`replay/checks.py`, output `checks.out`): sv-modern, no-space model, per letter on the 132 clean chains:
  decode -3.64, 200 shuffled keys mean -7.27 (sd 0.45, best -6.04, z +8.0), the same letters shuffled -6.28. On the same
  a-z alphabet Swedish scores best (sv -3.64, da -3.81, nl -4.21, en -4.25). `lm.best_language` could not run (its set
  needs archive.org, refused by this session's network). Distance from chance only: the key was fitted to a Swedish
  model; the word count is the test. `docs/_validate.py` on `validation.tsv` (the 549 pairs of the clean chains, sv-modern order 4): **pass**, key -3.271
  per letter against random keys -6.839 (sd 0.506) and a key annealed onto the shuffled ciphertext -4.157 (max -4.094);
  the annealer from a random start on the real ciphertext reaches -3.316, below his key.

## Prior art

The repository: no catalogue entry, lead or target for R0003795 or K 419 image 291 before the deposit (grep, 11 Dec 2026).
The Riksarkivet papers sweep of November 2026 (`research/sweep_2026-11-11_riksarkivet_papers/README.md`) paged K 419 on
images 2-228 only and found them clear; image 291 was not reached. Catalogue entry 1172 (Texeira's partly ciphered
letters of 1672 in Montpellier H 258) is another affair. His print search was not re-run: archive.org, where his OCR
texts are, is refused by this session's network. DECODE (login), Tomokiyo and Lasry not searched here.

## Remaining gaps

- 13 chains with no keyed reading or illegible digits (12.2 *radlr*, 12.6 *nemb.*, 12.10-13.1 *i ste_let*, 16.5, 17.7 *mind_e*, 18.1, 21.3, 23.2, 24.2 `######`, 25.10, 26.1, 26.3, 28.1) - blocker: workable; the image opens at 2,528 px and 10.6 was settled that way; 24.2 is an ink blot (may stay illegible)
- *excellentu* (pair 25, one occurrence) - blocker: workable; a value for 25 from the word (z?) is a fill, not a reading, unless another letter in the same table shows it
- *hoad*, *befodrat*, *öåste*, *isen* - blocker: workable; re-read on the image
- the writer, the addressee, the Governor-General and Erik Sparre not identified - blocker: workable; the rest of K 419 and the Texeira letters around image 291 not paged
- his print search not re-run (archive.org refused by this session's network); Nygren 1923, *Handlingar rörande Skandinaviens historia*, DECODE, Tomokiyo, Lasry - blocker: not-attempted

## Escalation

- [ ] siblings: the other letters of K 419 (images 229-495 not paged by the sweep) for more letters in this table.
- [ ] clear-pages: none known; the clear opening of the same page used only for the abbreviations *k.b.* and *gen goww*.
- [ ] known-keys: none compared (Bildt's cifra piccola of 1666-1668 named by the contributor, not compared).
- [ ] print: his search only, not re-run.
- [x] key-rebuild: not needed for the 25 pairs in use; 25 has one occurrence.
- [ ] retry: after the image re-read of the open chains.

## Transcription doubts

- chain 10.2 (`3_127`) - read: iag (35 31 27); checked: image (opened here, 11 Dec 2026, 2,528 px), decode; not in D, half
  under the flourish of the clear line above; counted as read
- chain 10.6 (`77365?92155`) - read: 7731592185, saker; checked: image, decode, the table (36 and 55 are not pairs);
  counted as read
- chain 11.5 (`29833119`) - read: hoad; checked: decode only (the adjudicator's note: closed 8, no high flag of a 5);
  stays a hole
- chain 20.5 (`4?33519`) - read: wid (53 for 4?); checked: decode only; counted as read (as transcribed: lid)
- chain 27.4 (`293513435?7`) - read: hiälp (97 for 5?7); checked: decode only; counted as read
- chain 25.3 (`352385179?1`) - read: ifrån (71 for 9?1); checked: decode only; counted as read
- the other unsure chains - taken as transcribed where the transcribed digit gives the word (list in `reading.txt`)

## Credits

Viktor Kvant (Precatio), with AI agents: transcription (two readers and adjudication), the blind key, the null tests, the
word test and the print search. The replay, the two image corrections, the word division and count, the summary and the
statistics were made here (Claude, AI agent, for the maintainer, 11 Dec 2026).
