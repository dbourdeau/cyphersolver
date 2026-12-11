# Charles XII (Bender) to Magnus Stenbock, 18 June 1712: a Swedish chancery nomenclator with period glosses, checked against the field chancery's register (Riksarkivet A0040373, A0039152)

Status: in progress (key rebuilt from the period glosses by the contributor and replayed here; the letter of 18 June 1712
found to run over 237, 238 and 239 with P.S. 241, and counted against the registry copy: 128 read of 219 cipher words
(58.4%) with the key rebuilt here from corpus D; after the sibling keys K1710 and the 1714 Stenbock key were applied where
the register confirms them, 188 read of 220 (85.5%); under the read bar, with workable gaps, so not written up)

Stockholm, Riksarkivet, Ericsbergsarkivet, *Svenska kungliga autografer, kronologiskt*, SE/RA/720266/01/Vol. 282-302/292
(IIIF `https://lbiiif.riksarkivet.se/arkis!A0040373/manifest`, 398 images), images 216-250: cipher letters of Charles XII,
at Bender in Ottoman Moldavia, to Field Marshal Magnus Stenbock about the transport of troops to Pomerania, 1712. Some
sheets carry period interlinear glosses (a decipherment written over the groups), others none. The clear copy of the
letter of 18 June 1712 is in the field chancery's register: Riksregistraturet SE/RA/1112.1/B/657 (1712), IIIF
`https://lbiiif.riksarkivet.se/arkis!A0039152/manifest`, images 341-342, countersigned "C: Feif". No images are published
here; link the Riksarkivet viewer.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1314, 5 Dec 2026**, with the Zenodo deposit
10.5281/zenodo.24869577 (CC BY 4.0). The data files are in `research/kvant_zenodo_2026-12-05/bender1712/` (corpus D,
two AI readers adjudicated; locked plan; steps 4-6 results; the registry comparison `konceptkontroll.md`; SHA-256 list).
His report (PDF), `nyckel.py`, `las.py`, `jamfor.py` and `sammanjamka.py` were downloaded from Zenodo to read on 11 Dec
2026, not kept and not run. The target folder was made on 11 Dec 2026 from an own replay of his files.

## What the contributor reports (his figures)

- A key of 226 values built only from the period glosses (majority gloss per code, both readers), tested on the held-out
  glossed letter 224-225: 317 reference groups (where his two readers agree), coverage 93.4%, exact 94.3% (gate 90%).
- The full key decodes the unglossed 238-239 (470 groups, 3.561 bits per character against a null median 4.512, z +5.0)
  and the P.S. 241 (82 groups, z +4.6), with the copies 243-244 and 246 the same; 237, 242, 230 and 222 did not pass his
  gate ("inte läst").
- Only after these were locked did a separate agent find and transcribe the register copy: 238-239 and 241 are the King's
  letter and P.S. to Stenbock of 18 June 1712. The register shows two wrong key values (615 *furage* for *hwar*, 614
  *seland* for *hwad*) and the name *Tarlou* in the cipher P.S. where the register has *Tessin*. The Bender chancery used
  at least two codes (447 = *Eder* to Funck, 499 = *Eder* to Stenbock). His step 5b compares the key with K1710
  (`targets/stade1710`): 111 of 173 shared codes equal.

Not checked here: his held-out figure as such (his A and B reader files are not in the deposit, so his reference set
cannot be rebuilt); his register transcription (not in the deposit; the register was read here instead, see below).

## Own replay (11 Dec 2026, `replay/replay_bender.py`, output `replay/replay.out`)

- **The key rebuilt from corpus D.** His majority rule (read in his `nyckel.py`, same units and tie rule) applied to the
  adjudicated corpus D gives 226 values without 224-225 and 257 with all glossed units (`key_rebuild_D.tsv`). On 224-225:
  437 glossed groups, 374 covered (0.856), 290 exact (0.775); on the 307 glosses with no `?`, 283 covered (0.922), 248
  exact (0.876). Most misses are spellings (o/ö, i/j, för/for) and clear misreadings of the gloss (*br* for *be*). Not his
  94.3%, which is measured on the groups where his two readers agree; the rebuild from D shows the same thing at a lower
  rate.
- **238 and 239 are one sheet photographed twice** (images opened here). 238 shows the left page whole and the right
  page cut at the edge; 239 shows the right page whole and only the row ends of the left page. 238 left page rows 1-16
  run on into 239 right page rows 1-14 ("... ytterligare / på det högsta ..."). His "238-239" decode joins the two images
  and so gives most of the text twice (his 470 groups); the sheet has 158 groups on the left page and 172 on the right; with 237 (66) and the P.S. 241 (82) the letter has 478 groups (475 numbers and 3 letter codes GG; `docs/_check_profile.py --measure --digits --drop-first` on `transcription_letter.txt` gives 477 with the two figures of the clear date).
  **243 and 244 are the same case** (opened at 1200 px, 11 Dec 2026): a second copy of the letter on one sheet, with other
  line breaks; 243 shows its left page whole and the right page cut, 244 the right page whole and the left row ends. His
  "243-244 (kopia)" decode (483 groups) joins them in the same way and repeats the text.
- **237 is the first page of the same letter.** It opens in clear with the King's titles ("Carl med Gudz nåde ...
  Tro Man, Wår Rådh, H: grefwe och General") and its cipher decodes to the register's first sentence ("dt är [48]ss mel-t
  [48]-ki-e-r-t at för-vi-m-ma at med des anbefallte transporten så lång [samt] hie-gå-r" against the register's "Det är
  Oss mycket okiärt att förnimma att med den anbefallta Transporten så lång tid tilgår"); its last groups (va-h) run on
  into 238 (ra-s *skulle* ut-kom-ma). He left 237 and its copy 242 unread because they missed his statistical gate.
- **The register read here** (A0039152 images 341-342, at 1800 px): the entry "Till Kongl. Rådet Gr: Steenbock ang:de
  Transporten och befählet öfwer Armeen i Pommern ...", Bender 18 June 1712, countersigned C: Feif, with the P.S. "Utaf de
  bref, som Gr: Tessin har med bracht ...". *Tessin* in the register and *Tarlou* in the cipher P.S. (241, image opened
  here) confirmed.
- **The letter counted against the register** (`count_letter.tsv`; one pass, by Claude, no second reader): the cipher words
  of 237, 238 left, 239 right and the P.S. 241 (clear words of the letter left out), each marked read when
  `key_rebuild_D.tsv` gives the word, period spellings allowed: **128 read of 219 cipher words (58.4%), 91 holes**
  (237: 16 of 29; 238 left: 41 of 71; 239 right: 47 of 76; 241: 24 of 43). The holes are codes with no value in the
  glosses (48 in *Oss*, 493, 543, 884, 919 ...) and values the glosses get wrong (652 *rom* for *kom*, 587 *sestan* for
  *hafwa*, 1034 *ever* for *wara*, 997 *hie* for *till*, 1008 *ho* for *tro*, 478 *des* for *den*). His own key would do
  better on some of these (his decode has *den*, *blifv*); it is not in the deposit, so the count uses the rebuild.
- **Sibling keys** (`replay/replay.out`): the rebuilt key against K1710
  (`targets/stade1710/key.tsv`): 58 shared word codes (300 and above), 30 agree; against Kvant's 1714 Stenbock key
  (`targets/stenbock1714`): 66 shared word codes, 33 agree. Where they differ, the siblings give the register's word in
  many places where the glosses do not: 615 *hwar* (both), 652 *kom*, 587 *hafwa*, 997 *till*, 478 *den*, 1008 *tro*
  (K1710), 621 *ifrån* and 617 *hwilken* ("härifrån, hwilken"), 732 *mycket*, 707 *mera*, 334 *allenast* (1714). One family of chancery nomenclators with
  shared word codes.
- **Sibling pass** (11 Dec 2026, `count_letter.tsv`, `key_sibling_values.tsv`): every hole of the count was looked up in
  K1710 and in the 1714 Stenbock key. A hole became read when a sibling value, with the gloss values of the other groups,
  gives the register's word; a sibling value the register does not confirm left it a hole (488 *dess* for *doch*, 284
  *rat* in *landstigningen*, 1062-274-221 *ytte-lig-?* for *ytterligare*). 38 sibling values were used, each with its
  source in the note of its word. Three calls were kept as holes on purpose: 587 *hafwa* where the register has *hafwen*
  (twice; the code may stand for the stem, but the ending differs) and 732 *mycket* followed by 59 *t* (twice; an EM value
  of the 1714 key that would give *mycket-t*). 617 *hwilken*, which the first count had folded into *härifrån*, is now
  counted as its own word, so the letter has 220 cipher words, not 219. **Recount: 188 read of 220 cipher words
  (85.5%), 32 holes** (237: 23 of 29; 238 left: 62 of 72; 239 right: 68 of 76; 241: 35 of 43). The 32 holes are: unvalued
  in every key, 493 (*utdragas*, *uppdraga*, *draga*; the register points to *drag*), 884 (*försäkringar*, *försäkrade*),
  922 (*skyndesamma* twice), 919 (*skiedt*, *skier*), 543 (*flijt*), 235 (*befordran*), 678 1029 (*likwäl*), 431
  (*recommenderat*), 456 (*Conservation*), 330 (*alfwar*), 1062-274-221 (*ytterligare*), 346 (*angående*), 954-284
  (*landstigningen*), 451 (*conjungerade*), 488 (*doch*), 272, 183, 2031-14-27; spelled otherwise in every key, *giorde*
  (53 *s*), *bäst* (no *b*), *länder* (666 31 *land-a*), *nåd* (32 *ä*), *wåhr(as)*; and the four calls above.

## Prior art

- This repository: no record of A0040373 or A0039152 as a target (they appear only in sweep unit lists). `targets/stade1710`
  (Charles XII to the Council, Bender 26 April 1710, Brice Dudout) is a sibling key of the same chancery (above).
  `targets/stenbock1713` concerns the Stenbock - Malmberg captivity letters of 1714, not this volume. `research/leads.json`
  and `catalogue.json`: no entry for these volumes.
- Tomokiyo's cryptiana: the index page searched, no Swedish 1712 entry. Lasry: not searched. DECODE: needs a login, not
  searched (his report says no record). Printed editions of Charles XII's letters to Stenbock (e.g. Loenbom's
  *Magni Stenbocks lefwerne*): not searched.
- The register copy is itself a period clear text of the letter: the content was never lost. What the cipher adds is the
  check of the key and the variant *Tarlou*/*Tessin*.

## Remaining gaps

- the letter of 18 June 1712: 32 of 220 cipher words are holes after the sibling pass (codes 493, 884, 922, 919, 543, 235,
  678, 1029, 431, 456, 330, 1062, 274, 221, 346, 954, 284, 451, 488, 272, 183, 2031-14-27; five words spelled otherwise by
  every key; four calls on 587 and 732) - blocker: workable; value these codes from the register (key recovered from
  external plaintext) and test the values on another unglossed letter (230, 222) or on the copy 243-244
- the other unglossed pieces (230, 222, 228 P.S.) and the copies 242, 243-244 (one sheet photographed twice, like
  238-239), 246 not decoded or compared word by word here - blocker: workable
- the glossed letters (216-228, 231-236, 247-250): period decipherments, not counted or transcribed against the key here -
  blocker: workable
- the register's other letters to Stenbock (23 February, A0039152 127-130; 7 March, 166-167) not compared with their
  cipher letters 224-227 and 232/236 - blocker: workable
- his held-out score (94.3%) rests on his plan's date and his reader files; not frozen in the repository - blocker:
  workable; a new held-out test needs a fresh passage frozen with `tools/holdout/`
- prior art: DECODE (login), Lasry, print (Loenbom, editions of the King's letters) - blocker: not-attempted

## Escalation

- [x] siblings: 237 found to be the first page of the letter; 238/239 and 243/244 found to be one sheet each photographed
  twice; copies 242 and 246 not opened.
- [x] clear-pages: the register copy (A0039152 341-342) read here and used for the count.
- [x] known-keys: K1710 (stade1710) and the 1714 Stenbock key (stenbock1714) applied where the register confirms them:
  128 to 188 read of 220 cipher words (`key_sibling_values.tsv`).
- [ ] print: not searched.
- [ ] key-rebuild: values from the register for the codes no key gives not yet made (they would need a test on another
  letter).
- [ ] retry: after the key rebuild.

## Transcription doubts

- 241 (P.S., all 81 groups) - read: as in corpus D; checked: image (A0040373_00241 opened here, 11 Dec 2026), decode;
  every group agrees with the image; 109 carries a superscript 59 (read 109 59, as he has it); 2031 is legible
- 239 right page rows 1-14 - read: as in corpus D; checked: image (A0040373_00239 opened here), decode; rows 2, 3, 6 and
  9 compared group by group, all agree
- 239 left-page row ends `8?`, `2?`, `7?`, `5?` and 238 row ends `139?`, `587?`, `120?`, `6?`, `179?`, `1?`, `7?`, `39?`,
  `531?`, `149?` - read: from the other image of the same sheet (238 for the left page, 239 for the right); checked: decode;
  in the merged transcription the left page is taken from 238 and the right page from 239, where these groups are whole
- 238 left row 3 `652 144 52` - read: 652 144 52; checked: image (A0040373_00238, crop at full resolution, 11 Dec 2026:
  the 5 has the flat top of the 5 in 652, unlike the curled 3 of 32 in row 2), decode (*kommer* wants 52 *r*), independent
  transcription (the second copy, 243 row 3, also has 652.144.52); settled as 52
- the other doubtful groups of corpus D (his `?` marks) - none checked here

## Credits

Viktor Kvant (Precatio), with AI agents: transcription (two readers and adjudication), the key from the period glosses,
the held-out test, the blind decode, and the finding of the register copy with the *Tarlou*/*Tessin* variant. The replay,
the key rebuilt from corpus D, the reading of the register, the finding that 237 opens the letter and that 238 and 239
are one sheet (and 243 and 244), the word count, the sibling-key comparison and the sibling pass were made here (Claude, AI agent, for the maintainer,
11 Dec 2026).
