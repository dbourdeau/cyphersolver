# A Swedish cipher letter in Queen Christina's Azzolino collection, Rome, received 13 Aug 1670: two-digit simple substitution, key recovered blind (Riksarkivet K 419, R0003795 image 291)

Status: read in part, open avenues (key recovered ciphertext-only; 12 previously open chains settled on the 2,528 px scan on 17 Dec 2026, raising the strict count from 166/184 = 90.2% to 178/184; the review of 21 Dec 2026 compared them and four more chains with the scan and set the count at 177/184 = 96.2%, 7 holes)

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

## 17 Dec 2026 full-resolution image re-read (2,528 px scan `R0003795_00291.jpg`)

Twelve of the 18 previous holes in `reading.txt` were settled directly at 10x zoom on the 2,528 px Riksarkivet scan using the unchanged 25-pair blind key (`key.tsv`, zero key changes), verified deterministically by `verify_replay.py` and `replay/make_reading.py`:

- `12.6`: `71 21 67 51 43:` -> **nembl:** (standard abbreviation of *nembligen*; colon flourish misread as `1.7` in D)
- `12.10-13.1`: `35` + `77 61 21 43 43 21 61` -> **i stellet** (14 digits; first `43` misread as invalid `93` in D)
- `16.5`: `15 83 71 61 85 83 43 21 53 85` -> **controlewr** (20 digits, 10 valid pairs; D had 21 odd digits)
- `17.7`: `67 35 71 19 85 21` -> **mindre** (clear `8` in `85`, identical to `83` in *desto* directly left; misread as invalid `55` in D)
- `18.1`: `59 83 67 67 31` -> **komma** (*efter komma min skylligheet*; clear `59` and `67` misread as invalid `39` and `57` in D)
- `21.3`: `59.51.` -> **k.b.** (stands unobstructed to the right of a cancelled ink blot)
- `23.2`: `23 57 85 21 43 57 97 21 85` -> **förelöper** (18 digits, 9 clear pairs; *som förelöper*)
- `25.10`: `85 21 15 83 67 97 31 71 77` -> **recompans** (18 digits; clear `85` and `97` misread as invalid `55` and `99` in D)
- `26.1`: `21 61` -> **et** (4 clear digits)
- `26.3`: `77 31 67 53 21 61 21` -> **samwete** (14 clear digits; *et gåt samwete* = "a good conscience", correcting the earlier reading of *gåt* as "went")
- `26.4`: `67 17 77 61 21` -> **måste** (clear `67 = m` identical to `67` in *samwete*; `17 = å`)
- `29.2`: `35 27 21 71` -> **igen** (clear `27 = g`, identical to `30.5 igen` directly below; misread as `77 = s` in D)

Seven holes remain (kept strictly as holes in `reading.txt` and `replay/count.out`), after the review of 21 Dec 2026 (next section):
- `10.9` *excellentu* (`25` occurs once; value `z` not attested elsewhere in this table)
- `12.2` *radlr* (10x crop confirms the writer actually penned `85 31 19 43 85`, a genuine scribal slip `43` for `21` in *rader*)
- `20.5` *lid* (`43 35 19`, a writer's slip for *wid*, `53`)
- `24.2` `######` (heavily cancelled/struck through in original ink; genuinely illegible)
- `24.8` *befodrat* (period spelling without `r`; kept conservatively as hole per prior count rule)
- `27.4` *hiälö* (`29 35 13 43 57`, a writer's slip for *hiälp*, `97`)
- `28.1` *con_actet* (brown ink smudge covers `85` (`r`) in *contractet*; kept conservatively as hole)

Strict count (`replay/count.out`, `verify_replay.py`): **177 of 184 cipher words read (96.2%), 7 holes**.

## 21 Dec 2026: image comparison in the review of PR #2620

The reviewer (AI agent, for the maintainers; not a person) opened R0003795_00291 at full size (2,528 x 3,644 px) and
enlarged each of the 12 chains above and four more. All 12 agree with the scan (26.1 is faint in the middle but fits
`2161`). Of the four: `11.5` is `29533119`, a clear 5, *hwad*, so that hole closes; `20.5` is `433519`, *lid* for *wid*,
and `27.4` is `2935134357`, *hiälö* for *hiälp*, both writer's slips and now counted as holes like `12.2`; `25.3` has a
blot over the pair before the last `1`, and `71` (*ifrån*) fits, so it stays read. 178 + 1 - 2 = 177. The other chains
were not compared again. `transcription.txt` is the contributor's corpus D and keeps its old digits for these chains; the
corrected digits are in the notes of `reading.txt`.

## Remaining gaps

- 5 illegible, smudged or miswritten words (`24.2` ink-cancelled chain, `28.1` brown smudge over `85` in *contractet*, and the writer's slips `12.2` *radlr* for *rader*, `20.5` *lid* for *wid*, `27.4` *hiälö* for *hiälp*) - blocker: illegible; checked on the 2,528 px scan.
- 2 remaining minor word holes (`10.9` single-occurrence pair `25` in *excellentu*, `24.8` *befodrat*) - blocker: workable; pair `25` needs a second letter in the same table.
- Writer, addressee, Governor-General, and Erik Sparre identification, plus print search (Nygren 1923, *Handlingar rörande Skandinaviens historia*, DECODE) - blocker: workable; remaining K 419 images `229-495` not yet swept for siblings.
- Human palaeographic confirmation of the 177/184 (96.2%) reading - blocker: workable; the re-read of 17 Dec 2026 and the review of 21 Dec 2026 were both made by AI agents (no human eye-check).

## Open avenues

- Page through the remaining images of Riksarkivet K 419 (`229-495`) to locate sibling cipher letters in the same two-digit table (which can also confirm pair `25` in *excellentu* and identify writer and addressee).
- Compare the 25-pair odd-second-digit table against Bildt's *cifra piccola* (1666-1668) and check Nygren (1923), *Handlingar rörande Skandinaviens historia*, and DECODE for prior publication or archival keys.
- Complete a human eye-check of the 12 newly settled chains and of `11.5` *hwad*, `20.5`, `27.4` and `28.1` *contractet* (the maintainers' `reading_review` of 21 Dec 2026 is by an AI agent).

## Escalation

- [ ] siblings: the other letters of K 419 (images 229-495 not paged by the sweep) for more letters in this table.
- [ ] clear-pages: none known; the clear opening of the same page used only for the abbreviations *k.b.* and *gen goww*.
- [ ] known-keys: none compared (Bildt's cifra piccola of 1666-1668 named by the contributor, not compared).
- [ ] print: his search only, not re-run.
- [x] key-rebuild: not needed for the 25 pairs in use; 25 has one occurrence.
- [x] retry: 17 Dec 2026 10x zoom image re-read settled 12 of the 18 holes (`12.6, 12.10-13.1, 16.5, 17.7, 18.1, 21.3, 23.2, 25.10, 26.1, 26.3, 26.4, 29.2`) and gave 178/184 via `replay/make_reading.py` and `verify_replay.py`; 177/184 (96.2%) after the review of 21 Dec 2026.

## Transcription doubts

- chain 10.2 (`3_127`) - read: iag (35 31 27); checked: image (opened here, 11 Dec 2026, 2,528 px), decode; not in D, half
  under the flourish of the clear line above; counted as read
- chain 10.6 (`77365?92155`) - read: 7731592185, saker; checked: image, decode, the table (36 and 55 are not pairs);
  counted as read
- chain 11.5 (`29833119`) - read: hwad (`29533119`, a clear 5); checked: image, decode (21 Dec 2026); counted as read
- chain 20.5 (`4?33519`) - read: lid (`433519`), a slip for wid; checked: image, decode (21 Dec 2026); counted as a hole
- chain 27.4 (`293513435?7`) - read: hiälö (`2935134357`), a slip for hiälp; checked: image, decode (21 Dec 2026); counted as a hole
- chain 25.3 (`352385179?1`) - read: ifrån (71 under a blot); checked: image, decode (21 Dec 2026); counted as read
- 12 chains re-read at 10x zoom on 2,528 px scan (17 Dec 2026, AI vision check only; no human eye-check): `12.6` (`7121675143:` = *nembl:*), `13.1` (`77612143432161` = *stellet*), `16.5` (`15837161858343215385` = *controlewr*), `17.7` (`673571198521` = *mindre*), `18.1` (`5983676731` = *komma*), `21.3` (`59.51.` = *k.b.*), `23.2` (`235785214357972185` = *förelöper*), `25.10` (`852115836797317177` = *recompans*), `26.1` (`2161` = *et*), `26.3` (`77316753216121` = *samwete*), `26.4` (`6717776121` = *måste*), `29.2` (`35272171` = *igen*) - read: as listed; checked: image (2,528 px), decode; all 12 decode cleanly via unchanged `key.tsv` (`verify_replay.py`).
- chains kept as holes after 10x zoom (`12.2` `8531194385` scribal *radlr*, `24.2` ink-cancelled, `28.1` brown smudge over `85` in *contractet*) - read: kept as holes; checked: image (2,528 px), decode.

The other unsure chains are listed in `reading.txt`; they are taken as transcribed where the transcribed digit gives the word (decode only, not compared again with the scan).

## Credits

Viktor Kvant (Precatio), with AI agents: transcription (two readers and adjudication), the blind key, the null tests, the
word test and the print search. The replay, the two image corrections, the word division and count, the summary and the
statistics were made here (Claude, AI agent, for the maintainer, 11 Dec 2026).
