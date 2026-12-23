# A Swedish cipher letter in Queen Christina's Azzolino collection, Rome, received 13 Aug 1670: two-digit simple substitution, key recovered blind (Riksarkivet K 419, R0003795 image 291)

Status: read, 176 of 184 cipher words (95.7%), 8 holes, all blocked from outside; key recovered from ciphertext-only (recount of 22 Dec 2026)

Count history: 166/184 (11 Dec 2026), 178/184 (17 Dec, 12 chains settled on the 2,528 px scan), 177/184 (review of 21 Dec), 176/184 (22 Dec,
see "22 Dec 2026" below). Earlier sections keep the figure of their day.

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
texts are, is refused by this session's network. Tomokiyo and Lasry not searched here. DECODE searched on 22 Dec 2026: the summary list of all 10,106 records, and the full record of each of the 230 from Swedish holdings, for Azzolino, Texeira, Christina, K 419, R0003795 and the years 1669-1670. Only key sheets came up (R4300, a key sheet with Christina as sender); no record of this letter.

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

Strict count after the review of 21 Dec 2026: 177 of 184 cipher words read (96.2%), 7 holes; superseded on 22 Dec 2026 (176 of 184).

## 21 Dec 2026: image comparison in the review of PR #2620

The reviewer (AI agent, for the maintainers; not a person) opened R0003795_00291 at full size (2,528 x 3,644 px) and
enlarged each of the 12 chains above and four more. All 12 agree with the scan (26.1 is faint in the middle but fits
`2161`). Of the four: `11.5` is `29533119`, a clear 5, *hwad*, so that hole closes; `20.5` is `433519`, *lid* for *wid*,
and `27.4` is `2935134357`, *hiälö* for *hiälp*, both writer's slips and now counted as holes like `12.2`; `25.3` has a
blot over the pair before the last `1`, and `71` (*ifrån*) fits, so it stays read. 178 + 1 - 2 = 177. The other chains
were not compared again. `transcription.txt` is the contributor's corpus D and keeps its old digits for these chains; the
corrected digits are in the notes of `reading.txt`.

## 22 Dec 2026: recount, volume paged, class set

- **Recount.** All 21 cipher lines were read again on the full-size scan (AI agent), and every chain that corpus D marks unsure was
  compared digit by digit. The digits agree with the reading except in two words: `10.11` ends 85 31, *giöra* (D 21, *giöre*), and
  `27.2` is 61 35 13 71 31 85 21, *tiänare* (D 21 for 31, *tiänere*). Neither changes the count.
- **`19.1` *maintinerat* becomes a hole.** In 85 3_ 61 the second digit is wholly under an ink blot. 31 (a) gives the word, but a letter
  supplied inside a word is a hole under the read bar, as for `28.1`. `10.2` (353127, the 5 and the second 3 visible beside the
  flourish) and `25.3` (the tail of the 7 shows under the blot) are legible and stay read. **176 of 184 words, 95.7%, 8 holes.**
- **Files.** `transcription_checked.txt` (corpus D with the checked digits), `decryption.txt` (unedited key output), both from
  `replay/make_checked.py`; `reading_sv.md` (running text and the clear opening). `docs/_replay.py`: 181 of 188 words exact, 7 marked, none
  unmarked (it counts the five words broken at a line end as two each and leaves out the deleted one).
- **Support from outside the solve.** The solver used 132 chains. Of the 57 others (47 with an unsure or illegible digit, 9 other dotted
  groups, 1 missing from D), 51 give Swedish words or the abbreviations of the clear text with the unchanged key. Their digits were settled
  with the sense known, so this is support, not a blind test. No held-out test was made.
- **K 419 paged to the end.** Images 229-494 opened as contact sheets (700 px downloads; 495 is the end card): Spanish, French,
  German and Italian letters and accounts, all clear. Image 291 is the only cipher page, and no page is a decipherment of it. With the sweep of
  November 2026 (images 2-228) the whole volume has been looked at. A few numbers inside a clear line could be missed at that size.
- **Known keys.** All number keys in this repository with at least ten of the 25 pairs (532 key files) were compared: the best agrees on 5 of
  21 pairs, and Christina's Italian table of 1672 (`delmonte1672`) on 1 of 18. Bildt's *cifra piccola* has nulls and Italian syllables, by the
  contributor's print check, so it is another kind of key; it was not compared pair by pair.
- **Print.** Web searches for the letter, Texeira, the Governor-General and Sparre found nothing. The HCPortal AI register has no such
  item. Nygren's inventory (1923) and *Handlingar rörande Skandinaviens historia* were not seen; for DECODE see Prior art (searched 22 Dec 2026, no record).
- **Class.** Over the 95% bar, with no gap left that work on this page or volume could close: read. The people stay unidentified; that is a
  question about the letter, not a hole in the text.
- **Image rights.** The IIIF manifest of R0003795 carries the Public Domain Mark, as for `orlyk1713` and `marinus1641`, so a crop is on the page.

Close call (claims review, 22 Dec 2026): in 25.3 *ifrån* the ninth digit is overwritten; a tail below the ink shows 7, an arc above it looks like a 6
(61 would give *ifråt*). Kept as read. As a hole the count is 175 of 184, 95.1%. All digits of 10.6 *saker* are visible on the full-size scan, so
the brackets in the entry of 11 Dec no longer apply.

## Remaining gaps

- 2 words under blots or a deletion: `24.2` (six digits struck out by the writer) and `19.1` *maintinerat* (one digit under a blot) - blocker: illegible; checked on the full-size scan.
- `28.1` *contractet* (a blot on the 8 of 85) - blocker: illegible; checked on the full-size scan.
- 4 words the writer misspelled in cipher: `12.2` *radlr* for *rader*, `20.5` *lid* for *wid*, `24.8` *befodrat* for *befordrat*, `27.4` *hiälö* for *hiälp* - blocker: too-short; the digits are clear except in `12.2` (43 or 83, see the second readings of 23 Dec 2026), and there is no second copy to correct them from.
- `10.9` *excellentu*: pairs 49 and 25 occur only here - blocker: too-short; no other page of the volume uses the table.

## Open questions

- Who wrote the letter, and to whom. The writer calls the addressee in Rome "K. broder", is bound to Queen Christina by an oath, and
  answers to her Governor-General. A lead only: on images 308-310 a Texeira letter of 1676 is addressed to "Andres de Broborgen",
  the Queen's secretary in Rome, and speaks of that secretary's brothers.
- Which Governor-General and which Erik Sparre. By the contributor's print check, Arckenholtz (vol. III) says that in 1668 Christina replaced
  Seved Bååt by a senator Kruus as Governor-General. Not checked here.
- Nygren 1923, *Handlingar rörande Skandinaviens historia* and DECODE; and a check of the reading by a person.

## Escalation

- [x] siblings: K 419 images 229-494 paged on 22 Dec 2026 (2-228 in November): no other page in cipher.
- [x] clear-pages: no page of the volume is a clear copy or decipherment; the clear opening of the same page is not one.
- [x] known-keys: 532 number keys of the repository compared, best 5 of 21 pairs; `delmonte1672` 1 of 18.
- [x] print: the contributor's search (Arckenholtz I-IV, Bildt 1899 and 1906) and web searches of 22 Dec 2026: nothing. Nygren 1923 is on paper only.
- [x] key-rebuild: 23 of 25 pairs fixed; 49 (x) and 25 occur once each, both in *Excellentz* (10.9).
- [x] retry: the scan re-read on 17, 21 and 22 Dec 2026.

## Transcription doubts

- chain 10.2 (`3_127`) - read: iag (35 31 27); checked: image (11 and 22 Dec 2026, 2,528 px), decode; not in D, half
  under the flourish of the clear line above; counted as read
- chain 10.11 (`27355785?21`) - read: giöra (`2735578531`); checked: image, decode (22 Dec 2026); counted as read
- chain 19.1 (`6731357161357121853#61`) - read: maintiner_t, one digit under a blot; checked: image, decode (22 Dec 2026); counted as a hole
- chain 27.2 (`613513712?18521`) - read: tiänare (`61351371318521`); checked: image, decode (22 Dec 2026); counted as read
- chain 10.6 (`77365?92155`) - read: 7731592185, saker; checked: image, decode, the table (36 and 55 are not pairs);
  counted as read
- chain 11.5 (`29833119`) - read: hwad (`29533119`, a clear 5); checked: image, decode (21 Dec 2026); counted as read
- chain 20.5 (`4?33519`) - read: lid (`433519`), a slip for wid; checked: image, decode (21 Dec 2026); counted as a hole
- chain 27.4 (`293513435?7`) - read: hiälö (`2935134357`), a slip for hiälp; checked: image, decode (21 Dec 2026); counted as a hole
- chain 25.3 (`352385179?1`) - read: ifrån (71 under a blot); checked: image, decode (21 Dec 2026); counted as read
- 12 chains re-read at 10x zoom on 2,528 px scan (17 Dec 2026, AI vision check only; no human eye-check): `12.6` (`7121675143:` = *nembl:*), `13.1` (`77612143432161` = *stellet*), `16.5` (`15837161858343215385` = *controlewr*), `17.7` (`673571198521` = *mindre*), `18.1` (`5983676731` = *komma*), `21.3` (`59.51.` = *k.b.*), `23.2` (`235785214357972185` = *förelöper*), `25.10` (`852115836797317177` = *recompans*), `26.1` (`2161` = *et*), `26.3` (`77316753216121` = *samwete*), `26.4` (`6717776121` = *måste*), `29.2` (`35272171` = *igen*) - read: as listed; checked: image (2,528 px), decode; all 12 decode cleanly via unchanged `key.tsv` (`verify_replay.py`).
- chains kept as holes after 10x zoom (`12.2` `8531194385` scribal *radlr*, `24.2` ink-cancelled, `28.1` brown smudge over `85` in *contractet*) - read: kept as holes; checked: image (2,528 px), decode.

The other unsure chains are listed in `reading.txt`. They were compared with the scan on 22 Dec 2026 (AI agent) and agree with the word read; the digits are in
`transcription_checked.txt`.

## Second readings of 23 Dec 2026

Two readers copied the cipher from the image before they opened our files. Both used AI models; no person has compared the page.

- Brice Dudout (issue #3347, 10:13 UTC): page lines 15-18, 34 of 34 groups and 342 of 342 digits as in `transcription_checked.txt`.
- Parithosh Jayanthi (issue #3385, 17:15 UTC, separate; the earlier issue was found after the copy was saved): all 21 lines, 851 of 856 pairs the same. The key was not changed.

Points from #3385, looked at again on the full-size scan (AI agent, for the maintainers):

- `12.2`: the fourth pair can be 83 and not 43. The faint sign has a closed upper loop and no long stem. 83 gives *rador* (lines), a word. Two
  earlier looks had 43. The sign is not settled, so the word stays a hole and the count stays 176 of 184.
- `13.4`, `14.2` and `30.2`: a small raised 3 stands after 29.21. It was missing in our transcription. It is probably the usual sign for a final z: *h. e(xcellent)z*.
- `21.3`: under the black blot before 59.51. there is brown ink, a bowl and an arc, as of a 6. A group is hidden there; 67. (*m.*, "min k. b.") is possible, not certain.
- `10.9`: 25 = z was proposed again. It occurs once, so the word stays a hole.

## Credits

Viktor Kvant (Precatio), with AI agents: transcription (two readers and adjudication), the blind key, the null tests, the
word test and the print search. The replay, the two image corrections, the word division and count, the summary and the
statistics were made here (Claude, AI agent, for the maintainer, 11 Dec 2026).
PR #2620 (17 Dec 2026), which settled twelve chains on the full-size scan (166 to 178), is Viktor Kvant's own. Nineteen words now read differ from
his deposited text: those twelve, and seven corrected here (*iag*, *saker*, *giöra*, *hwad*, *pwncten* 15.4, *ifrån*, *tiänare*). The key is his, unchanged.
The reviews of 21 and 22 Dec 2026 were made by AI agents for the maintainer; no person has checked the reading against the scan.
