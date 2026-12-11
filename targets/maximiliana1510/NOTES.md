# Maximilian I's envoys in cipher, 1510-1512 (Unsolved Catalogue 495)

Status: in progress (write-up sweep, 9 Dec 2026: no write-up. The profile's fraction_read 0.99 is an estimate from line counts of how much of the ~2,100 cipher lines carries the contemporary interlinear gloss; none of that gloss and none of the glossed cipher is transcribed here, so no document can be counted against the read bar: 0 of 6 writers' documents have a reading file (de Burgo and Fürst: worksheets, not prose; de Laude and Gattinara: decoded, not read; Colla and the Modena letter: nothing transcribed). Of the unglossed residue: Fürst's 59 groups 40 read firmly, 13 in part, 6 open; the de Laude closing paragraph 17% firm; Gattinara's postscript lines 6 of 19 and 1 of 20 signs. The method is read from existing decipherment, so the next step is to transcribe the glosses and the cipher under them (AIS images, git-ignored, not in the repository).)

HHStA Wien, RK Maximiliana: 24 reports catalogued as "Teilweise chiffriert" / "Chiffriert", plus three de Burgo
siblings noted as glossed (25-2-25, 25-2-27, 25-1-36). The AIS IDs, dates, places and extents are in `items.json`;
images from the AIS viewer (`fetch_ais.py`, git-ignored `img/`). Catalogue row in
`research/central_archives/candidates.json` (Oct 2026 HHStA sweep).

## What the documents are

| writer | items | place, date | system |
|---|---|---|---|
| Andrea de Burgo | 22-2-55, 22-3-5, 22-3-18, 23-5-17, 26-5-31, 27-1-5 (+ 25-1-36, 25-2-25, 25-2-27) | Blois, Grenoble, Valencia [Valence], Milan; Jun 1510-Apr 1512 | letter signs with word signs, vowels often dropped |
| Paulus de Laude (to de Burgo / Maximilian) | 26-3-50, 26-4-6, 26-4-9, 26-4-10, 26-4-15, 26-4-24, 26-4-25 | Blois, Jan-Feb 1512 | de Burgo's cipher |
| Veit von Fürst | 22-2-51, 22-2-56, 22-3-8, 22-3-42, 23-2-62, 23-3-6, 23-5-25 | Rome, Bologna; Jun 1510-Feb 1511 | single words in glyph letters inside clear Latin, plus sign-names |
| Mercurino Gattinara | 23-5-4, 23-5-47 | Seville, Feb 1511 | digit/symbol letters with dot separators, name signs |
| Giovanni Colla | 26-5-10 | Rome, 9 Mar 1512 | own letter-sign alphabet, fully ciphered |
| N.N. | 26-5-7 | Modena, 8 Mar 1512 | rounded signs plus number codes (370, 398) |

The catalogue row's date range "Jun 1510 - Mar 1516" is wrong: the items run 25 Jun 1510 to 2 Apr 1512.

## Main finding: read at the time

Every page was surveyed (`survey_batch1.md`, `survey_batch2.md`). Of about 2,100 cipher lines, nearly all carry a
contemporary decipherment written between the lines (word by word for Fürst and Gattinara, a running Latin line for
de Burgo, de Laude and Colla). There are no separate decipherment leaves. The catalogue premise ("no decipherment
noted"; only 25-2-25/25-2-27/25-1-36 glossed) is wrong: AIS simply does not record the glosses on the other items.
The two items described as fully ciphered (26-4-24, 26-5-10) are fully glossed too.

So the bulk of catalogue 495 is an existing decipherment. The open work is the residue the glossator skipped:

| piece | size | state |
|---|---|---|
| 26-4-9 img 04 (fol. 14), de Laude 5 Feb 1512, closing "Δ." paragraph | 195 signs, 6 lines | no gloss; in a water stain; read 17% firm (26% with uncertain words), fifth pass |
| 26-4-10 img 07 l. 29 | 16 signs | the gloss of l. 28 runs on into it: "sunt conformia suprascriptis" (read at the time) |
| 23-5-47 img 04 postscript ll. 4-5, Gattinara | 39 signs | l. 4 6/19 (ends "maiore [?]"), l. 5 1/20 (Maiestas) |
| 23-5-4 img 07 l. 17, three groups after "sit matrimonium" | 3 groups | "sit matrimonium principis Caroli [q̃ ?] Maiestat[-?]" (2/3) |
| Fürst's unglossed groups (22-2-51, 22-2-56, 22-3-8, 22-3-42, 23-3-6, 23-2-62) | 59 groups | 40 read firmly (18 are split-word halves of a glossed word, 17 had a gloss the survey missed), 13 in part, 6 open (`reading_veit.md`) |
| glosses lost to stains/holes (26-4-9, 26-4-10, 26-4-24, 26-4-25) | a few lines | not tried |

## Keys

- **De Burgo / de Laude** (`key_delaude.md`, `key_deburgo.md` in progress): one sign per letter with 2-3
  homophones for common letters, many dropped vowels (consonant skeletons), word signs `ro` = et,
  `g t 4 a ŧ o` = quod, `93` = Cesar / Maiestas Vestra, ⊞ = pro, `cc` (underlined) = Andreas de Burgo. De Laude
  uses de Burgo's cipher: every value checked agrees. Control on two held-out glossed lines: 31/37 letters (84%).
- **Fürst** (`key_veit.md`): substitution with glyphs, every letter that occurs has a value (all but h, k, y, z), homophones
  for u/v, s, q; words split across line ends with the gloss over one piece. Control: armata, presens, Nam, vendicare
  decipher letter for letter. 22-2-51 (25 Jun 1510) and 23-2-62 (Dec 1510) use other alphabets, only partly rebuilt.
- **Gattinara**: in progress.

## Prior art

Not printed that we found (web search 27 Oct 2026). Leads not yet checked: Andreas Zajic and Herbert Krammer
(Vienna) gave a talk on ciphers in Maximilian I's circle at the Wuppertal Geheimschriftenzoom, 24 Oct 2025; the
Regesta Imperii XIV (Wiesflecker) calendars Maximilian's correspondence and may summarise these reports from the
glosses; Penn Libraries (colenda 81431-p35718d9c) holds 1512 letters incl. 13 from de Burgo to Alberto Pio, "a few in code".

## Remaining gaps

- 26-4-9 img 04 "Δ." paragraph (195 signs, 17% firm) - blocker: open-codes; the five-sign group `ꝸ ꝑo f -u- ʒ` that opens D4 and D5 looks like a name/code word, and about 24 tokens (`ꝑo`, `-u-`, `⊐`, `ł`, `ψ`, `—2`, `bc`) have no glossed value yet. Still workable: unsearched glossed lines (25-2-27 ll. 5-12, 15; 22-3-18 img 08 ll. 19-21 and img 15; 25-2-25 img 08; 22-2-55 img 08; 22-3-5 img 04; the de Laude letters 26-4-10, 26-4-15, 26-4-24) may gloss them.
- 26-4-9 img 04 D0 and right half of D1 - blocker: illegible; water stain, crossed forms and hooks not separable on the AIS scan (needs a raking-light/UV image of fol. 14).
- 23-5-47 img 04 postscript ll. 4-5 (Gattinara) - blocker: open-codes; 11 signs with no glossed instance in the rows aligned so far; rows 23-5-4_07 y850-1000, _11 y1320-1840, _12 y1445-1550 and the 23-5-47 main text not yet aligned.
- 23-5-4 img 07 l. 17 `q̃` - blocker: open-codes; clear abbreviation or the Maiestas case group, unsettled.
- Fürst's 6 open groups (22-3-8 img 02 l. 18 `h/ d n ɏ`; 22-3-42 img 01 l. 20 cursive tail; 22-2-51 img 02 l. 18 `ɱ V`; 23-2-62 img 10 margin `θ - ꞇ 8`; 23-3-6 img 09 l. 21 `ꟿtra`; 23-3-6 img 02 `ʒ23 6`) - blocker: too-short; one to four signs each with no second occurrence, two of them in alphabets (25 Jun 1510, Dec 1510) not rebuilt; each sits beside a glossed clause. 13 further groups read in part (`reading_veit.md`).
- 32-1-4 (de Burgo, Milan, July 1514; Malcolm McBratney's blind pack, `deburgo1514_blindpack_v1/`) - blocker: not-attempted; the protocol freeze is written (`protocol_deburgo1514/`, round 37) and was posted on the registry issue #1811 on 11 Dec 2026 (binding from that post); next the run (blind readers, mapper, `agree.py`, `score.py`, judge).
- Glosses lost to stains/holes (26-4-9 imgs 01-02 lowest lines, 26-4-10 img 02 bottom 2 lines, 26-4-24 img 02 l. 1 right half and img 03 l. 1, 26-4-25 imgs 04, 06) - blocker: not-attempted; the cipher survives under most of them and can be read with the keys.

## Escalation

- [x] siblings: all 27 items in the series surveyed page by page (`survey_batch1.md`, `survey_batch2.md`); not on DECODE, so no DECODE siblings; de Laude shown to use de Burgo's cipher.
- [x] clear-pages: no separate decipherment leaves or clear copies in any item; the interlinear glosses are the decipherment and are the key source; 26-4-10 l. 29 turned out glossed via the run-on gloss of l. 28.
- [ ] known-keys: none in DECODE or print found; still to try: ask Andreas Zajic / Herbert Krammer (Vienna), who work on ciphers in Maximilian I's circle; Penn colenda 81431-p35718d9c (de Burgo to Alberto Pio, 1512, some in code).
- [ ] print: web searches (27 Oct) found no edition of these reports or their cipher; Regesta Imperii XIV printed volumes stop before 1510 and the online database was not searched; Tomokiyo has no Maximilian 1510 page found.
- [x] key-rebuild: de Burgo/de Laude table 43 rows (control 15/17 letters, 88%), Gattinara 31 signs (control 8/9 then 5/8), Fürst 15 signs; Latin LM used to rank consonant skeletons only.
- [ ] retry: write-up sweep, 9 Dec 2026: not possible from the session (no AIS images in the repository, archivinformationssystem.at refused by the session's network). Unread groups retried after each pass (five passes on the Δ. paragraph); a retry after the remaining glossed lines are aligned is still to do.

## 14 Nov 2026 full-texts audit

The profile had no `outcome.texts`. The folder holds no full transcription of any report: the work so far is the page survey, the keys, and worksheets on the unglossed residue. What exists is now listed, each file standing as both transcription and decode because each holds the signs and their values side by side:

- de Burgo: `bt_alignment.md`, state `not prose` (alignment worksheet for the key);
- de Laude: `reading_delaude.md`, state `decoded, not read` (26-4-10 l. 29 read by alignment with the gloss; the closing paragraph of 26-4-9 not read);
- Fürst: `reading_veit.md`, state `not prose` (table of the 59 unglossed groups);
- Gattinara: `reading_gattinara.md`, state `decoded, not read`.

Not listed, and still documents without texts: **Colla (26-5-10)** and **the Modena letter (26-5-7)**. Neither has a line of signs or of gloss transcribed in the folder (the survey quotes a few gloss words only). They were not transcribed in this pass: both are graphic-sign ciphers in alphabets of their own with no sign inventory here (Colla about 66 lines, Modena about 14), and the AIS images were not fetched in this session.

The target is classed "read in part" by "read from existing decipherment" with `fraction_read` 0.99, an estimate from line counts: the text that is "read" is the contemporary interlinear gloss on the images, and none of it is transcribed here. That is stated in `outcome.notes`; it means the full-texts list cannot show the reading itself until the glosses are typed.

## 3-4 Dec 2026, request for the image crops behind `key_deburgo.md` (Andrew Beling, issue #1202)

Andrew Beling (ajbeling, with AI agents) tested extensions of `key_deburgo.md` on the Grenoble letter of 25 Jun 1511 (RK Maximiliana 24-4-32) and the glossed letters 25-1-26, 25-1-36 and 30-2-5. The tests have not passed; he could match 42 of the 79 signs from the written descriptions alone, and the Austrian archive now serves him only reduced images of 22-3-18, 25-2-25 and 25-2-27. He asks for the crops, or the image references and resolution, used for each sign. Answer of 4 Dec: no crops are stored (the archive images are not ours to redistribute; `img/` is git-ignored working material). What the repository holds is the image reference per sign set in `key_deburgo.md` (b22-3-18 image 08, fol. 32v; 25-2-27 image 04, fol. 46v; g25-2-25 image 02, fol. 40v) and, in `bt_alignment.md`, the sign-by-sign alignment with line numbers and the native y of line 1 (25-2-27 l. 1 = y 1492; b22-3-18 l. 1 = y 851; the crops were made at 2x and 2.4x). Open: he has not said which of the 37 unmatched signs he cannot place; once he does, the folio, line and word of each can be given from `bt_alignment.md`.

8 Dec 2026 (round 26): on 6 Dec he corrected that the 79 and 42 count his own labels on 25-1-26 and 24-4-32, not rows of `key_deburgo.md`, and named 18 key signs he cannot place (`ʃ`, `ſc`, `Xı`, `ʃ̡`, `⊓`, `r`, `ȡ`/`ꝺ`, `4`, `q`, `2‡`, `+`, `ɑ`, `ſ`, `C`, `m`, `β`, `ω`, `⊞`) and ten unnamed shapes. **`sign_locations.md`** now gives, for each, the page, cipher line, cipher word, glossed word, position in the word and grade, from `bt_alignment.md` alone, and where the unvalued signs (`D`, `L`, `ʟ`, `M`, `u`, `f`, `b`, `ħ`, `ŀ`, `ɑ̶` ...) occur. Crops still cannot be sent: none are in the repository, the AIS host refuses this environment (403 on 8 Dec), and the earlier answer on redistribution stands. Compiling it showed four inconsistencies in the key, listed at the end of that file and left uncorrected: the control lines are 25-2-27 ll. 3-4 in the key but ll. 13-14 in `bt_alignment.md` (l. 14, cited for `Xı` and *Anglie*, has no stored transcription); `r` is aligned to i in three B-graded words (sit, consilium x2) that the key does not tally, so either `r` has a second value or two shapes were both written `r`; *congregationis* is C-graded yet counted for `q`, `ttt` = con and `ſe`; *viderent* aligns `r` = r but the key counts `r` = d? there. The variants he asks about (open or barred `4`, uncrossed 9, plain 2 with a long foot, upright a, dotted or hooked C, capital M and B) were not distinguished in the transcription and cannot be settled from the files. Open: the crops (blocked: archive images, host unreachable), and a re-check of the four inconsistencies on the images when they can be fetched.

## 5 Dec 2026, an unread de Burgo report offered as a blind test of `key_deburgo.md` (Malcolm McBratney, issue #1319)

Malcolm McBratney (mmcbratney, working with AI tools; "no person checked each record by hand") reports HHStA RK Maximiliana 32-1-4 (AIS 4608638), Andrea de Burgo to Maximilian I, Milan, 2-5 July 1514, fol. 9-24, as unread and unprinted, with several pages of de Burgo's letter signs, about 3,100 to 4,200 groups (his estimate). It is one of the 17 further de Burgo shelfmarks already in lead 889 (`research/leads.json`; AIS describes it as unannotated, not "dechiffriert"), so it is not a new lead and nothing was added to the catalogue or the leads. The project has not seen the item: the AIS host is not reachable from the project environment, and the date, folio range and group count are his, not checked here.

He offers a reading pack as a held-out test of `key_deburgo.md`, three years after the 1510-11 letters the key was built from: 15 full-resolution crops with the clear text and interlinear notes masked, and a README describing the signs by shape only, frozen before any decoding (packet stamp manifest sha256 `485562cc890ea3e986d0f1df5846a18294dedcab18188e4b249362a6be534d48`, image list sha256 `f74adb1b3b945a90ee66e5b565dda7efc585fd164f8cc4662d929b7f6499bd66`; nobody has decoded or scored it). He asks whether the maintainer wants it, or wants it run as a blind near-miss pass (independent readers, 2-of-N agreement, declared on #1023 first) with the maintainer named as key author.

State: **received 6 Dec 2026 (PR #1329), not run.** The pack is in `deburgo1514_blindpack_v1/` (24 files: C01-C15, README.md, TEMPLATE.txt, IMAGES.sha256, `stamps/`). Checked here: `sha256sum` of `stamps/MANIFEST.sha256` and `IMAGES.sha256` equal the two values above; `sha256sum -c` passes on both (3 and 15 entries); the Sectigo and FreeTSA receipts read 5 Dec 2026 15:50:56 GMT and the request carries the manifest hash (the receipts' signatures were not verified against the TSA certificates; the OpenTimestamps proof is pending); the 15 crops are 1,467-1,745 px wide, one (C09) viewed and shows only cipher lines with no clear text. Not checked: that the crops come from 32-1-4, that the masks remove all clear text and glosses (one crop viewed), and the AIS shelfmark itself. No protocol for applying the key has been frozen on #1023 for this pack, so no key was applied, nothing was transcribed or decoded here, and nothing was scored; whoever runs it must first freeze the protocol on #1023 (readings from it count as probable, never sure; no interlinear gloss exists to score against). Two cautions for whoever runs it: `key_deburgo.md` is still "in progress" (43 rows from three glossed letters; Andrew Beling's tests of extensions on other letters have not passed, see issue #1202 above), so a poor score on 32-1-4 may reflect the key, not the pack; and unlike the glossed letters of 1510-12 this item has no interlinear decipherment to score against, so the only checks are Latin sense and 2-of-N agreement between blind readers, which count as probable, never sure. If the maintainer takes it up, freeze the protocol on #1023 first. Open: the protocol freeze on #1023, then the run (blind transcription of C01-C15 by readers who have not seen the key, 2-of-N agreement, one decode with `key_deburgo.md` unchanged, one judge).

8 Dec 2026 (round 26): still not run; no freeze for this pack exists on #1023 (searched; #1023 was closed on 1 Dec, so a freeze would go on a new registry issue; #1319 was closed on 10 Dec 2026 in the issue close-out, with the pack filed and this run still open here). Two points for the protocol, found while answering #1202: (1) the blind readers use their own sign labels, and the key describes its signs in words only, which is exactly where Andrew Beling's extensions failed (#1202), so the crosswalk from reader labels to key signs must be made by a separate mapper from the readers' legends and frozen before any value is applied, with unmapped signs left unknown; (2) the key has four internal inconsistencies (`sign_locations.md`), so the protocol should name the key by its hash as it stands (`key_deburgo.md` sha256 `0506485baa08e25fdf0f44b380b8e73c823f0c0aef67c174afc512dec2c34741`, last changed in c7b23965118) and not correct it before the run. Since de Burgo drops vowels freely, `tools/holdout/measure.py`'s `lex` metric on a plain Latin lexicon would score a right key low; a skeleton lexicon (Latin words with the vowels after the first letter removed, built from `lang` `la-letters`) frozen with the protocol would suit it better. These are proposals; the decision and the freeze are the maintainer's.

10 Dec 2026 (round 37): the protocol freeze is written, **not posted and not run** (`protocol_deburgo1514/`).
`PROTOCOL.md` names `key_deburgo.md` by its sha256 (0506485b...), the pack by its two stamped hashes, and freezes with
them: `key_signs_shapes.tsv` (the key's 45 signs with their shape descriptions and no values: the mapper's sheet),
`crosswalk_TEMPLATE.tsv` (one crosswalk per reader, filled by a mapper who is not a reader and posted before any value
is opened), `agree.py` (2-of-N agreement on the mapped groups), `score.py` (the one decode with the key unchanged, the
measure M = share of groups of two or more signs whose consonant skeleton is in the lexicon, 200 value-permutation
controls, seed 1514; bar M >= best control + 0.15 and z >= 4), `lexicon_la_skeleton.tsv` (9,451 consonant skeletons
of the 16,361 word forms seen at least twice in `lang` `la-latlib-letters`), and a synthetic positive control built
from no pack material (`control_synthetic.txt`: la-letters words enciphered with the key, vowels dropped at 0.5, 15%
sign noise; 1,451 groups, M 0.473 against a best control of 0.276, z 11.7: bar met). `FREEZE.sha256` lists every file
(sha256 of `FREEZE.sha256`: bc16bf259a79614e94f5606c90d71d1a51ffb632a7f9bb62ca2c99852af84482). Readings from the run
would count as probable (M), never sure. Nothing was applied to the pack. Posting the freeze on a new registry issue
is the maintainer's decision; the run starts only after the post is public.

11 Dec 2026: **posted** on the new registry issue #1811 (2026-12-11T01:21:26Z), quoting the sha256 of `FREEZE.sha256`
(bc16bf25...4482) and of `PROTOCOL.md` (cb3b8602...c148); `sha256sum -c FREEZE.sha256` passes on main (commit dadec143c38).
The freeze is binding from that post. `PROTOCOL.md` still calls itself a draft; it is hashed, so it is left as it is. Not run:
blind readers and a mapper are asked for on #1811.
