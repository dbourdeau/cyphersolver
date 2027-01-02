# Henri IV to Maisse (Venice), 29 January to 27 April 1593, in Maisse's Cipher (1592-1593) — BnF fr. 16093 ff. 398, 401, 406, 410

Status: already solved; key recovered from the copy. **Who read it before us:** all four letters were put into clear at the time, and a clerk copied them in full into Brienne 13 (BnF NAF 6984 fol. 156r-159v, 171r-173v and 193v-196r). The letter of 29 January 1593 (f. 398) has also been in print since 1846 (Berger de Xivrey, *Lettres missives* III, pp. 719-722). Arya Sanketbhai Patel found the copies of ff. 406 and 410 (PR #7), WAINUT transcribed most of them (PR #106), and Satoshi Tomokiyo had published the key from other letters. So nothing unknown is read here. What is new is the key as extended, every leaf transcribed sign by sign (two encipherments each of the February and April letters), the letter of 31 January in full, and the places where the King's own words differ from the copy.

**Count.** The key gives every letter of 3,140 of 3,336 cipher words (94.1%) in the four letters: 29 Jan 1593, 750 of 840 (89.3%); 31 Jan 1593, 522 of 556 (93.9%); 8 Feb 1593, 697 of 734 (95.0%); 27/28 Apr 1593, 1,171 of 1,206 (97.1%). The words counted are those on the leaves, not those of the copy, and all four letters are counted in the same way. Without the values read off the copies for these same lines it is 3,041 (91.2%): 1,781 of 1,940 in the February and April letters, which stand on two leaves each (one leaf alone gives 85.2% or 87.3%), and 1,260 of 1,396 in the January letters, which stand on one. Method: key recovered from external plaintext. The 196 holes are listed under Remaining gaps. Independent AI check of all four letters; no person has compared the readings with the scans.

Before this (25 Dec 2026): partial, 0.930 of the letters of the first leaves equal to the copy's letters, no word count (0.908 on 12 Nov 2026).

History: 22 Oct 2026 reading audit, both letters decoded, not read (no text in the repository). 27 Oct 2026 (WAINUT): the Brienne copies transcribed except fol. 173r and most of fol. 194v, Tomokiyo's key applied to six stretches (128 signs), read in part.

**22 Oct 2026, reading audit** (George Lasry's test): no text of f. 406 or f. 410 is in the repository, only links to the cipher leaves and to the Brienne 13 copies. Both are *decoded, not read*; class read -> not read, method read from existing decipherment -> not solved until the copies are transcribed; fraction_read 1.0 -> 0.

Earlier status (before the 22 Oct 2026 reading audit): read from the contemporary clear copies (Brienne 13); the cipher itself not deciphered on these leaves. Written up as docs/maisse1593.html.

Split on 14 Oct 2026 from `maisse1592` under the one-key rule (George Lasry, 14 Oct 2026): one entry per key. The old
entry (catalogue 17) joined four leaves of fr. 16093 that Tomokiyo assigns to two different ciphers. ff. 370 and 373
(November 1592) are in Maisse's Cipher (1592), a numerical cipher, which is a different cipher, with its own page
([`targets/maisse1592/`](../maisse1592/), docs/maisse1592.html). This folder keeps **ff. 406 and 410** in
**Maisse's Cipher (1592-1593)**, with their twins f. 404 and f. 412. The full
working record of the catalogue item (folio and canvas maps, the pièce-number route, the scripts) stays in
`../maisse1592/NOTES.md`; the fetch scripts (`fetch.py`, `fetchr.py`, `fetchb.py`) and the git-ignored images are there.
Tomokiyo's key image for this cipher is `src/henryiv_Maisse2.png` (moved here).

This entry was contributed (Arya Sanketbhai Patel, PR #7) as part of maisse1592.

## How the cipher works

Each letter of the alphabet has several signs, some of them figures (27 is *e*, 10 is *s*), some letter-like shapes, and the clerk took a different one each time. Common words and some names have one sign of their own: *vous*, *que*, *comme*, *le grand duc*, *le roy d'Espagne*. There are no spaces. The letters of February and April were written twice and sent by two roads, each time with freshly chosen signs. So where a word of these is blotted or wrong on one leaf, it is usually right on the other. Of the two January letters one leaf each is known.

## What was happening

Early in 1593 Henri IV was still a Protestant king fighting the Catholic League, which held Paris and had called an assembly there to choose another king. Maisse was his ambassador in Venice, the first Italian state to recognise him. The February letter tells him of Pisany's mission to Italy, of help for Lesdiguières in Piedmont, and of a plan to starve Paris by paying the garrisons around it for a year. The April letter is about the Pope, who had not yet received the King's envoys; about Lancosme, the ambassador in Constantinople who had gone over to the League and had been carried off from there; about money for Piedmont; and about the talks with the Paris assembly that were to open within days. Three months later the King became a Catholic.

## The leaves

| target | date on the original | pièce | Brienne 13 (NAF 6984) | canvas / page | confirmed by |
|---|---|---|---|---|---|
| **f. 398r-399r** (canvases 449-450) | Chartres, 29 Jan 1593 | 244 | fol. **156r** | 161 right | heading *"Coppie de lettre du Roy du vingt neuf Janvier, Audict sieur de Maisse de Chartres receue le xiii.e mars"*; the clear opening is identical; printed in *Lettres missives* III, pp. 719-722 |
| **f. 401r** (canvas 452) | Chartres, 31 Jan 1593 | 245 bis | fol. **158r** | 163 right | heading *"Autre coppie de lettre du Roy du dernier Janvier 1593 audict sieur, de Chartres"*, received on 18 March; the deciphered text and the clear close agree |
| **f. 406** (canvas 457) | Chartres, 8 Feb 1593 | 247 | fol. **171r** | 176 right | heading *"Coppie de lettre du Roy audict sieur de Maisse de Chartres le huictiesme febvrier 1593, receue le viii.e d'Avril"*; preamble identical |
| **f. 410** (canvas 461) | Mantes, 27 Apr 1593 | 251 | fol. **193v** | 199 left | heading *"Mante le vingt huictiesme Avril 1593, receue le vingt douxiesme May"* |

Twins: **f. 404** (canvas 455) is the same despatch of 8 Feb 1593 as f. 406, sent by the other route ("double voye"),
Brienne 13 copies the letter once, at fol. 171r, under pièce 247. Tomokiyo lists f. 404 as partly deciphered between the lines. We see no such writing over the cipher of ff. 404r, 404v and 405r on the Gallica images (1 January 2027, two looks by different agents). In the left margin of f. 404r, beside the ten cipher words inside the clear text, stand two or three small words, cut by the binding and not read; he may mean those. **f. 412**
is the duplicate of f. 410 (Tomokiyo). The four leaves of catalogue 17 are four despatches in two ciphers; f. 404 is
not one of the four (corrected 22 Sept 2026 in the maisse1592 notes).

## The cipher

Observed on f. 404 at native resolution: letter-shaped symbols (w, d, l, p, b, y, g, z, long-s and others) carry the
letters, two-digit figures carry the nomenclator; 27, 10, 26, 23, 19, 21, 22, 24 and 8 are the commonest figures on
f. 404. Tomokiyo's key, *"Maisse' Cipher 2 (BnF fr.16093, f.344 etc.)"* (`src/henryiv_Maisse2.png`), is homophonic and
carries word codes (*vous, ceulx, est, faict, de, des, fort, par, pour, que, qui, advis, ces, comme, bon, avec, et,
jay, les, luy, moy*). This is the key Henri IV calls "le double du chiffre que j'ay envoyé aud. de Brèves" in the clear
text of f. 404 itself, which is why Tomokiyo finds the same cipher in the Savary de Brèves correspondence of
1593-1596 and again between Brèves and Beaumont in 1602.

## What the letters say

- **ff. 398r-399r** (29 Jan 1593, Chartres). In clear: the King is getting ready to meet the army that has entered France again under Count Charles of Mansfeld. In cipher: Mayenne's assembly at Paris was opened three days ago; his declaration against the King; the Pope's refusal to hear the embassy of the King's Catholics; the King's letters patent and the counter-summons of his Catholic lords; what Maisse is to say of it in Venice; why no parlement was to act against the Pope's bull, and why the King will touch neither that nor the benefices before Pisany's embassy has an outcome; help for Lesdiguières.
- **f. 401r** (31 Jan 1593, Chartres). All in cipher: Venice had promised to help Lesdiguières in Piedmont against the duke of Savoy once he had made a good start; Maisse is to press for it, and the letter goes by one of Lesdiguières' own men. If he is driven back, the duke will be bolder, and his father-in-law, the King of Spain, will use him against his neighbours.
- **f. 406 / f. 404** (8 Feb 1593, Chartres). In clear: the King has answered every despatch and noted its date, and has written to the Grand Seigneur. In cipher: Rome and Pisany's arrival in Italy; the war in Piedmont and Lesdiguières; Gondi at Nancy with a passport; the King's journey to Tours and Saumur; a fund to keep the garrisons round Paris for a year; the duc de Mayenne gone to meet the foreign army while the Paris assembly waits. (Until 1 January 2027 this line described the end of Maisse's own letter of 10 April; WAINUT had pointed that out, finding 1 below.)
- **f. 410** (27/28 Apr 1593, Mantes). Acknowledges Maisse's letters of 20 Feb, 7 and 23 Mar; the duc de Nevers held
  one courier in Champagne; warm assurance that Maisse's absence will cost him nothing in the King's favour; and that
  experience has proved Maisse's long-standing judgement of "les affaires de Rome" right.

## What is not done

No person has compared the readings with the scans.

## Log

- 2026-09-19: Brienne copies located through the pièce numbers (PR #7, as part of maisse1592); f. 406 = f. 404.
- 2026-10-14: split from `maisse1592`.
- 2026-11-11/12: both cipher blocks transcribed and tested; copies finished and read twice (Andrew Beling, `beling/`).

## Assumptions for George's review

- 12 Nov 2026 (`beling/`): the cipher itself is now deciphered sign by sign, so the read bar can be judged on the
  leaves: 99% of the 6,238 cipher signs take a value (0.989 by the mechanical rule alone), and the decrypted text
  matches the clear copies (0.908 of letters; most of the rest are single-sign misreadings and real wording variants).
  Decided at the integration check (12 Nov 2026): class partial (profile: read in part), by the README rule as written. The contributor
  proposed class read, counting 0.989 (signs that take a value); the strict figure is 0.908 (letters equal to the
  copy). The whole-letter readings and translations exist (`beling/reading_f406.md`, `reading_f410.md`,
  `translation_f406.md`, `translation_f410.md`); the French of the part that is in cipher is the clear copy, not a
  reading made from the cipher alone.

## 11-12 Nov 2026: both cipher blocks transcribed, Tomokiyo's key tested, a key rebuilt and passed, the copies read twice (Andrew Beling, `beling/`)

- The cipher is far longer than this file says: f. 406 has 54 cipher lines (leaf ll. 23-43 of the recto and ll. 1-33
  of the verso), ff. 410-411 have 93 (410r ll. 10-31, all of 410v and 411r, 411v ll. 1-3). WAINUT's f. 406 line
  numbers are 7 lower than the leaf's. Both blocks run from the copy's "Le surplus" / "L'experience" to the end of the
  letter; the clear closes follow. All 6,238 cipher signs are transcribed, blind to the copies, by six readers (one per
  part), with one shared sign catalogue (`beling/catalogue/`).
- Round 1 (`beling/PREREG.md`): Tomokiyo's key, frozen from his image, on 58 lines (2,501 signs): 0.818 against a bar
  of 0.85, margin 0.589 over 200 shuffled keys. A fail by the rule; the cause was sign naming and one key value.
- Round 2 (`beling/PREREG_round2.md`): a key rebuilt mechanically from the round-1 lines by a fixed rule, frozen, then
  tested on the 84 lines nobody had transcribed (3,543 signs, three new blind readers): 0.894, best of 200 shuffled
  keys 0.149, margin 0.745. Pass. Tomokiyo's key on the same signs: 0.801.
- Full construction (after the test): `beling/key/key_full.tsv`. Tomokiyo's key is right for 43 signs; `pi` is o
  (not r, 269 places), which settles the "rrme" hole (Rome); the ζ-sign is "et" (not y); 13 signs not in his key get
  values from the copies (`k` a, 238 places; `6~` ss; `La` faire; `va` ll; `Cloop` g; and others), and nine
  judged values [I] (`III a~` rr, `III` moy, `H` bien, `tt` grand ...). 99% of signs get a value; 0.908 of the decrypted
  letters match the copies (`beling/results/full_decryption.txt`, line by line).
- The cipher is not word for word the copy: e.g. f. 411v "il est possible que Dieu pourra amener" against the copy's
  "peut estre que Dieu amenera". The short run on f. 406r l. 13 reads "pour [le] regard des presens", where the copy
  has "pour le regard du pape" [I].
- Brienne 13 fol. 173r-v and 194v-196r transcribed; fol. 172r-173v and 193v-196r read a second time, blind
  (`beling/transcription/second_reading/`): 66 disagreements, 63 settled on the image. Corrections that change the
  sense: fol. 195r "aux presens de Leuant" (not "pensions de Pisani") and "secours" (not "service"); fol. 194v "Je
  croy ... d'en faire enleuer Lancosme"; fol. 195v "Gien-ne" (not "bien-tost"); fol. 194r "luy veullent persuader",
  "le grand duc luy enuoiera", "Au moings"; fol. 172v "Aiant neantm."; fol. 173r "le terme", "Orez que"; fol. 173v
  "Apres l'ouuerture". WAINUT's `f406_brienne_copy.txt` and `f410_brienne_copy.txt` are not edited; the settled
  readings are in `beling/transcription/second_reading/collation.tsv`.

## Integration check (12 Nov 2026)

- Re-run: both hash lists check; `test_key.py` 0.8184 (fail), `test_key_v2.py` 0.8939 (best shuffled 0.1492, margin
  0.7448), `build_key_v2.py` (with and without `--all`), `make_copy_round2.py` and `full_decrypt.py` give the
  committed outputs byte for byte. An independent decoder written from `key/key_v2.tsv` and the round-2 transcription
  files gives 0.8939 (f. 406 0.9048, ff. 410-411 0.8923, 63 unknown tokens).
- Images (Gallica `openapi.bnf.fr` IIIF, canvas 462): f. 410v ll. 5-6 and f. 411r ll. 20-21, about 100 groups, compared
  with the transcription: no clear disagreement (the doubtful `4?` is marked as such). The sign names were not
  re-derived from the catalogue exemplars (not committed).
- Round 1 is a failed pre-registered test and stays published as failed. That key v2 was frozen before round 2 was
  transcribed is by the contributor's record (hashes and self-declared times in `beling/CHECKS.txt`).
- Corrections made here: the Status line (it mixed three states) and the Assumptions item that still carried
  `fraction_read` 1.0; class stays partial with the strict figure 0.908; method changed from "read from existing
  decipherment" to key recovered from external plaintext (the key was rebuilt against the copy in another volume);
  `beling/README.md` section 7 says 6,223 signs where 6,238 is right (`build_key_v2.tokens`); the PR text's "no
  translation of the whole letters" is out of date (the translations were added in its second commit).
- `validation.tsv` (written here from `key/key_full.tsv` plus the overrides applied to the 6,238 signs) and `python docs/_validate.py maisse1593 --write`: reading score -2.119 against random keys -4.660 (max -3.775, z 7.1) and the shuffled-text refit -2.835: verdict pass. The key was fitted to these same signs, so this shows that the letters read as French, not that the key is held-out.
- Overlap: no other target holds ff. 406 or 410; `mayenne1586*` and `matignon1586*` are different ciphers.

## The word count of 1 January 2027 (Andrew Beling, `beling/twins/`)

The four leaves ff. 404r-405r and 412r-413r were read sign by sign by three AI readers who had only the sign catalogue, before any key was applied. They are a complete second encipherment of both cipher blocks. Two tests were written down first:

- **The second leaves, key unchanged** (key of 25 December 2026): 0.936 of the letters are the copy's letters (ff. 404-405 0.929, ff. 412-413 0.940), against at most 0.361 for 200 keys with shuffled values. Pass (0.85 and a margin of 0.3 were asked). The text is the one the key was built on; the enciphering and the leaves are not.
- **Another letter, f. 398r** (Chartres, 29 January 1593). Its text is in print (*Lettres missives* III, pp. 719-722, as the maisse1592 notes say); nobody who made the key or the test had opened it, and the plan wrongly took it as unknown: -4.149 per letter under the French model of 1600, against -4.829 for the best of 200 shuffled keys; with the new values frozen beforehand -4.099 against -4.495. Pass. It reads as French: *grand fondement des asseurances qui luy sont donnees de Rome*. Tomokiyo notes a partial decipherment between the lines of this leaf; a few pale letters stand over its fifth cipher line. The reader wrote down none, but the leaf is not wholly without help.

| | 8 Feb 1593 | 27/28 Apr 1593 | both |
|---|---|---|---|
| words in cipher, on the leaves | 734 | 1,206 | 1,940 |
| **read** | **697 (95.0%)** | **1,171 (97.1%)** | **1,868 (96.3%)** |
| of these, exactly the copy's word | 621 | 1,011 | 1,632 |
| the clerk's own spelling or abbreviation | 60 | 103 | 163 |
| another word or form than the copy, given in full | 16 | 57 | 73 |
| holes | 37 | 35 | 72 |
| read by the same rule, first leaf alone | 598 (81.5%) | 1,054 (87.4%) | 1,652 (85.2%) |
| same rule, second leaf alone | 601 (81.9%) | 1,092 (90.5%) | 1,693 (87.3%) |
| same rule, either leaf, without the values of 1 January 2027 taken from the copy | 661 (90.1%) | 1,120 (92.9%) | 1,781 (91.8%) |
| same rule, either leaf, without any value or sign name of 1 January 2027 | 655 (89.2%) | 1,115 (92.5%) | 1,770 (91.2%) |

A word is read when one leaf gives every letter of it by the key; one letter missing on both leaves makes a hole. Until the evening of 2 January the words of the copy were counted (1,851 of 1,922); now it is the words of the leaves: where these have other words, ours are counted (`own_wording.tsv`, `leaf_words.tsv`). Two places where the plural *s* of *leur[s]* is missing on both leaves are holes now. The script, the tables and how a second agent checked them are in [`beling/twins/`](beling/twins/README.md). The running text with the holes in brackets is in `beling/reading_f406.md` and `reading_f410.md`.

The ten words *pour le regard des presens que vous y aurez faict*, which stand in cipher inside the clear part (f. 406r l. 13 the first five, f. 404r all ten), are counted with the February letter. An earlier reading had *du pape* there; the copy too has *des pñs*.

**New in the key** (19 signs under 25 names, `beling/twins/key_added.tsv`; three of them are printed by Tomokiyo for the same shape, 16 are taken from the copy): word signs for *comme*, *fort*, *mais*, *aussi*, *beaucoup*, *donner*, *dict*, *leur*, *fault*, *Italie*, *le grand duc*, *le pape*, *le roy d'Espagne*, *duc du Mayne*, *Espagnols*, and signs for *u*, *tt*, *ee*, *nn*. Five of them (the values of `Gam`, `ck`, `lam`, `part`, `L`) also stand where they should on f. 398r.

**What the leaves settle where the copy was doubtful.** Fol. 172v l. 24: *j'ay besoing d'en faire ung a Tours* (a journey; the copyist left a gap). Fol. 193v l. 24: one *estes*; the copyist wrote it twice. Fol. 194v l. 24: *qui a grandement merité de leur roy et de la cause qu'il soustient*. The *ambar* of fol. 194v is *l'Ambert* (Lambert), whose arrival at Venice both leaves and the copy give in clear (*de Lambert*); he was taken for the ambassador before. Fol. 195v: "Gien-ne" is *Geneve*, spelled out letter by letter on both leaves. The sign `1` is *o*. `4` is not settled: the key keeps Tomokiyo's *q*, but none of its 12 places gives *q*, and most want *a* (see `beling/twins/README.md`). `a~` alone is *aduis* at a few places.

**Where the King's text differs from the copy**, 42 places are listed at the end of the two reading files. The ones that change the sense: *leur en donnera* (not *luy envoiera*), *secours* (not *services*), *les exciter* (not *assister*), *seigneurs catholiques* (not *seigneurs*), *possible que Dieu pourra amener*.

## The two January letters (2 January 2027, Andrew Beling, `beling/january/`)

ff. 398r-399r (94 cipher lines, 3,303 signs) and f. 401r (36 lines and one added above the line, 1,957 signs) were read sign by sign by three AI readers with the sign catalogue only, every line twice. The key of the later letters was not changed. We then wrote our own reading of both letters, froze it (`beling/january/FREEZE.txt`), and only after that opened the edition and Brienne 13. Our reading and the copies agree almost word for word.

| | 29 Jan 1593 | 31 Jan 1593 | both |
|---|---|---|---|
| words in cipher, on the leaf | 840 | 556 | 1,396 |
| key of the later letters alone, on the blind copies as written | 617 (73.5%) | 453 (81.5%) | 1,070 (76.6%) |
| with shapes looked at again, nulls and values worked out before the copy was opened | 748 (89.0%) | 512 (92.1%) | 1,260 (90.3%) |
| **read**, with the values taken from the copy | **750 (89.3%)** | **522 (93.9%)** | **1,272 (91.1%)** |
| exactly the copy's word / own spelling / other wording | 623 / 77 / 50 | 423 / 55 / 44 | 1,046 / 132 / 94 |
| holes | 90 | 34 | 124 |

Each letter stands on one leaf, so a word is read when one of the two blind copies of that leaf gives every letter of it. New signs: *o*, *u*, *g*, *celluy*, *assez*, *le duc de Savoye*. The clerk of f. 401r writes for *p* what Tomokiyo lists under *q*. On f. 399r ll. 4-6 meaningless signs are strewn between the letters, and a reader of the time struck out about 10 of these 40 signs, all figures, and put no letter over the rest. So the cipher has nulls. The values *duc du Mayne*, *le pape*, *leur*, *dict*, *donner*, *aussi*, *mais* and *fort*, which had been taken from the copies of the later letters, fit here in a text they were not taken from.

Where the leaves differ from the copy in sense: f. 398r, the duke's declaration came out *avant* the opening (copy *apres*); f. 398v, his own people *n'ont encores* the poison of Spain in their hearts (the manuscript copy drops the *not*; the print of 1846 has it); f. 401r, a clause the copy lacks, *qu'il ne fault douter qui n'en face son faict propre* (of the duke's father-in-law), and *pierr[e]s*, stones to be turned (the clerk left out an *e*, so the word counts as a hole), where the copy has *prieres*.

**Check (2 January 2027).** Another AI agent had 21 lines read blind by two helpers: 931 signs, 4 unlike both earlier copies, none against the settled text. Its own script, over the words of the leaf, gives 1,275 of 1,393 (91.5%). Ours gives 1,272 of 1,396. The difference is six places. F. 399r l. 2: we count the *n'* of *l'on n'ait veu* (read). Ff. 398v ll. 14 and 35: where the binding has taken signs we keep the copy's *De laquelle* and *a faute* as holes, and the checker has *quelle* (read) and *faulte*. F. 401r ll. 3, 10 and 15: *comme*, *es* and *m'est* are whole on the leaf, but make no sense as they stand, so we count them as holes.

## Transcription doubts

- `6b`, `s5`, `II`, `H`, `tri` and other names that covered two shapes - read: split by shape in `beling/twins/shape_splits.tsv`; checked: image, decode, transcription; a second agent confirmed 83 of 86 places and three were withdrawn.
- `mm` at 406v.28, 411r.33 and 413r.23 - read: three plain minims, not the tied form for *my*; checked: image, decode, transcription.
- `yu` / `y` at 410v.17 and 412v.6 (*roy*) - read: v-headed, y, at 410v.17; cannot be told at 412v.6, where the edge cuts the sign; checked: image, decode, transcription; the word rests on the first leaf.
- `qq` (*Sa Saincteté*, 410r.20) and `oo~` (*le roy d'Espagne*, 410v.21 and 412v.10) - read: as given; checked: image, decode, transcription; too few places to confirm.
- `LL` (404r.25) - read: no value; checked: image, decode, transcription; the word is counted as a hole.

## Remaining gaps

- 90 words of the letter of 29 January and 34 of that of 31 January that the leaf does not give in full (in brackets in the reading files; each with both blind copies in `beling/results/january_words.tsv`) - blocker: illegible. On ff. 398v and 399r most of them stand in the binding, where the photograph loses one or more signs at the end or the beginning of each line; on ff. 398r and 401r the clerk left out or mistook a letter. The copy gives every word. A photograph of the opened volume would settle the first kind. No second encipherment of either letter is known: Tomokiyo lists none.
- 72 words that neither leaf gives in full (37 in the February letter, 35 in the April letter; in brackets in the reading files, each with both readings in `beling/results/two_witness_words.tsv`). Most lack one letter, where both leaves are blotted or the clerk slipped; the copy gives the word - blocker: illegible. Each was looked at on all three witnesses. A sharper photograph of the leaves would settle some.
- Three signs rest on one or two places (`qq`, `oo~`, `LL`), and two in the January letters on one (*assez*, *le duc de Savoye*) - blocker: no-key-material. The office's own key sheet is not known.

## Escalation

- [x] siblings: f. 404 (twin of f. 406) and f. 412 (twin of f. 410) identified
- [x] clear-pages: Brienne 13 fol. 171r and 193v located
- [x] known-keys: Tomokiyo's key for this cipher (src/henryiv_Maisse2.png) applied unchanged to six stretches (128 signs) of ff. 404, 406, 410 on 27 Oct 2026; it matches the copies on all six, at 0.79 to 1.00 of signs per stretch (wainut/decode_check.py). The rest of the cipher is not yet transcribed; 11-12 Nov 2026 tested on both whole blocks (`beling/`)
- [x] print: Berger de Xivrey used to locate the copies
- [x] siblings (1-2 January 2027): ff. 404-405 and 412-413 read in full as second witnesses; ff. 398r-399r and 401r read in full
- [x] clear-pages (2 January 2027): Brienne 13 fol. 156r-159v, the copies of both January letters, transcribed
- [x] print (1-2 January 2027): f. 398 is printed in *Lettres missives* III, pp. 719-722; no printed text of the other three found in that volume or by web search; supplement VIII has neither January letter; supplement IX, searched in its machine-read text, prints none of the four
- [n/a] key-rebuild: the key exists (Tomokiyo); corrected and extended from the leaves (`beling/key/key_full.tsv`, 12 Nov 2026)
- [x] retry: 11-12 Nov 2026, both blocks transcribed; Tomokiyo's key 0.818 (fail); rebuilt key 0.894 on held-out lines (pass)

## Contribution by WAINUT (27 Oct 2026)

Contributed by WAINUT (https://github.com/WAINUTAI), a Dutch AI company. The work was done with AI language-model
agents, and the key lines were checked against the Gallica images a second time, independently; what rests on one
reading only is said below. The target and the Brienne 13 copies were found by Arya Sanketbhai Patel (PR #7); this
section builds on that. The text above is unchanged except the Status line, Remaining gaps and Escalation (review of PR #106). The new files are in
`wainut/`. In `profile.json` the two WAINUT `outcome.texts` entries replace the earlier f406/f410 entries (images only, decoded,
not read; the image links are kept in their notes), and `documents[].read`, class, method, gaps, credits and dated solution steps
are brought in line. The texts carry no `reading_review` grade: grading is left to a reviewer.

**Outcome: read in part, work in progress** (not a stopping point: the remaining pieces have no outside blocker). The two clear copies in Brienne 13 are transcribed through the enciphered passages, and
the start of each cipher block is decrypted with Tomokiyo's key against them. The cipher itself is not transcribed
in full: only six stretches (128 signs) of ff. 404, 406 and 410.

### Files

- `wainut/f406_brienne_copy.txt`, `wainut/f410_brienne_copy.txt`: the contemporary clear copies, line by line
  (Brienne 13 = NAF 6984 fol. 171r lower part to 172v; fol. 193v, 194r and the first lines of 194v).
- `wainut/cipher_lines.txt`: the cipher stretches, sign by sign, with the sign names.
- `wainut/f406_decryption.md`, `wainut/f410_decryption.md`: line-by-line decryption against the copies.
- `wainut/f406_reading.md`, `wainut/f410_reading.md`: the letters as running French text (from the copies), with
  the clear and the enciphered parts marked. `wainut/f406_translation.md`, `wainut/f410_translation.md`: English.
- `wainut/decode_check.py` (standard library) and `wainut/decode_check_output.txt`: decryption and controls.

### Findings

1. **The summary of f. 406 above describes the wrong letter.** "The Spanish insolence and the Pope; Pisany and
   Cardinal Gondi should not leave Rome ...; their entry among those of the League could breed division" is the top
   of Brienne 13 fol. 171r. That text is the end of **Maisse's own letter "Au Roy du dixiesme Avril 1593"**, whose
   heading is on fol. 170v ("Sire, J'escrivay d'aujourd'huy en huict iours ..."). Fol. 170v ends "il pourroit bien
   advenir que cette" and fol. 171r goes on "insollence des Espagnolz fist resoudre Sa Saincteté ...". The King's
   letter of 8 Feb begins lower on fol. 171r, under "Coppie de lettre du Roy audict sieur de Maisse de Chartres le
   huictiesme febvrier 1593 receue le viii.e Avril", with "Monsieur de Maisse j'ay tousiours faict responce a voz
   depesches ...".
2. **Where the cipher is.** f. 406 is mostly in clear. Its cipher block starts right after "faire des bons advis
   que vous y pouvez apporter", on the same line of the leaf, with "Le surplus de voz lettres est sur le subiect des affaires de Rome du
   voiage ..." (copy fol. 172r); this was checked on f. 406 itself and on its twin f. 404. A short run of cipher
   groups also stands on an earlier line of f. 406, inside the clear part; it is not decrypted. From the start of the
   block on, the copy of 8 Feb covers the following (where the cipher ends is not fixed, so not all of it need be in
   cipher): Rome; Pisany's journey and his arrival in Italy; the war in Piedmont and the new means Maisse found to
   help it; a letter sent through Lesdiguières' men and a further charge for Lesdiguières; Gondi at Nancy
   with the King's passport; the King going down to Saumur, where his sister is. On f. 410 the cipher starts right
   after "de ma bonne grace et faveur", with "L'experience a faict cognoistre ..." (fol. 193v). It covers the affairs
   of Rome; the advice not yet to let Cardinal de Gondi and the marquis de Pisany come back, so as to keep the Pope
   from extremes; leaving their moves to the Grand Duke's advice; Gondi's promises; and probably more (see below).
   The repository's summary of f. 410 covers only the part in clear.
3. **Tomokiyo's key reads these leaves.** Applied unchanged, it matches the copy on all six stretches (0.79 to 1.00 of signs per stretch; a short test, not whole blocks): f. 410 cipher
   ll. 1-2 (ratio 0.94 and 0.93 against the copy), f. 404 l. 3 (1.00), f. 406 cipher l. 1 (0.91) and two pieces of
   l. 2 (1.00 and 0.79). With 2000 random permutations of the key values no stretch gets above 0.67, and none of the
   four longest (13 to 39 signs) above 0.53. Values confirmed include 27/e, 29/x, 14/p, to/r, 19/i, 23/c, 24/g, 26/n,
   10/s, 8/r, 7/l, 16/m, 25/d, 5/u, 6/u, 1/o, y/o, the x-like sign = p, the omega-like sign = s, the d-shaped sign = t, the
   crossed 2 = i, the T-like sign = f, the z-like sign = a, and the word signs **15 = faict, 17 = vous, 18 = est**,
   *que* (a 9 with a straight tail), *des* (p with a stroke) and *de* (looped sign). The hooked q-like sign that
   opens both blocks is Tomokiyo's l (l column, row 2), not a new homophone.
4. **Variants between cipher and copy.** The cipher spells *cougnoistre* and has *que vous en avez* and the
   abbreviation *l[ett]res*; the copy has *cognoistre*, *que vous avez*, *lettres*, and repeats *estes* ("vous ne
   vous estes estes en rien trompé").

### Corrections made on the second look

The first sign-level alignment had errors, corrected before writing: on f. 404 the sign first read "9" is the uy
sign (u) and the "+" the theta-like d; on f. 410 "9t" is c (not n), what looked like one long-s sign is two signs
(e, n), and the z-like sign is a; the middle of *cognoistre* reads with the uy sign and the crossed 2. The short
cipher run in the clear part of f. 406 was first placed near "pour le regard du pape" and on the second look near
"... & puissance ..."; its place in the copy text is open.

### Still open

- In f. 410 l. 1, the three signs where the copy has *vous ne* decode as r u e: misread, or a word sign missing from
  the key. In f. 406 l. 2 the pi-like sign in *Rome* is r by the key (*rrme*), and the `+` in *voiage* is a by the
  key but i by the copy. All marked as holes.
- The rest of both cipher blocks (about 18 lines on f. 406, and the verso, canvas 458, if it carries cipher; about
  23 lines on f. 410) is not transcribed, so the decryption covers the first lines only.
- The copies: fol. 173r (end of the 8 Feb letter) and fol. 194v after its first lines are not transcribed; on
  fol. 194v the right edge was cut off in the view used. Where each cipher block ends is not fixed. Only the
  headings and the first cipher lines of the copies were checked a second time.

### Prior art

The contemporary clear copies in Brienne 13 are in effect the decipherment of the time; they were located by Arya
Sanketbhai Patel through Berger de Xivrey's citations (PR #7). Berger de Xivrey, t. III (1846), was not re-checked
here. We know of no printed decipherment of ff. 406 and 410; Tomokiyo published the key, not readings of these leaves.

## Blind human shape check of 28 Nov 2026 (issue #1061, Brice Dudout with Claude)

Source: one of five plates, each showing only the framed sign and reference shapes with no reading or gloss and 3 hidden controls (all controls passed on all five plates). The selection rule and what each answer would change were hashed before the thumbnails were made; the answers are kept unedited with their SHA-256 (the hashes are with the contributor, not in the repo). The plates were made by Claude; the shape answers are by Brice Dudout. This only settles what the sign looks like. It is not a validation of a key, and whether to change a reading is the maintainers' decision, so the reading, key and counts below were NOT changed by this entry.

- Transcription `beling/transcription/round2/f410v_cipher.tsv` (Gallica, BnF fr. 16093, f. 410v). Confirmed: l.12 rank 6 and l.16 rank 11 are **a~**; l.29 rank 41, at the binding, is **uy**.
- Not settled: both '4?' of l.5 (ranks 23 and 37) match none of 4, a~ or +; the struck one may be a deletion stroke.
- The gain is marginal (3 signs of 6,238). The point is that a human eye can separate a~ from c and 4, and uy from y and yy, on this page. The transcription file was not edited here.

**Decision by Daniel Bourdeau, 1 Dec 2026 (issue #1061): no change.** The three confirmed signs agree with the transcription as it
stands; the two "4?" of l.5 stay open. Transcription, reading and counts unchanged. Recorded by Claude (AI agent) for Daniel
Bourdeau.

## Second blind reading of the cipher lines, 24 Dec 2026

Done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No human palaeographer took part. Files are in `verification_kubafracek/`; no image is in the repository. It builds on Andrew Beling's transcription, catalogue, key and copy text (`beling/`) and on Tomokiyo's key. Both readings were made by AI models with the same sign names, so errors common to such readers would not show.

**Blind step.** All 148 cipher lines (f. 406r l. 13 and ll. 23-43, f. 406v, ff. 410r l. 10 to 411v l. 3) were read from the Gallica images (canvases 457, 458, 461-463). The file is `blind_transcription.txt`, SHA-256 `44b4134ad18321e8144f3704224bed5baf3d8ebe56648df7fe7ed83ee6181e39`. Seen by then: the sign catalogue (shapes only), the comment lines of the existing transcription files, one clear-text sentence of f. 406 and the length of the f. 410 block; no cipher row, key value, decryption or printed edition. That it came first rests on our own record.

**Comparison** (`compare.py`): 6,267 aligned signs, 5,840 with the same name (0.932). Of 379 places that differ, 265 change the value under the key (f. 406r l. 13 not counted). Each was looked at again at higher zoom (`corrections.tsv`): the blind reading is kept in 102, the existing one in 98, a third in 11, and 54 stay open (blots, the binding, faint strokes; the existing sign is kept there). `settled_transcription.tsv` is the result. The two "4?" of f. 410v l. 5 are still not settled.

**Match with the clear copies** (`settle_and_test.py`, letters of the decryption that equal the copy):

| reading | key | f. 406 | ff. 410-411 |
|---|---|---|---|
| existing | unchanged | 2,509/2,768 (0.906) | 4,526/4,983 (0.908) |
| blind | unchanged | 2,566/2,773 (0.925) | 4,538/4,941 (0.918) |
| settled | unchanged | 2,543/2,761 (0.921) | 4,585/4,972 (0.922) |
| settled | with the three values below | 2,565/2,763 (0.928) | 4,630/4,974 (0.931) |

These are in-sample: the key was built on these lines and this copy, and the copy was open when the differences were settled. "Unchanged" gives the new shape names the value of the sign they were filed under (`yu`, `y` = o; `yy+` = et; `6b+` = a).

**Which shapes can be told apart.** The copy letter was taken with the sign itself masked. The y, yy and 6b groups were then sorted a second time from crops in shuffled order, without name, line or copy on the crop (`shape_sort.tsv`); the sorter had already seen the first alignments, so this is a consistency check and not a blind test. The chances quoted are for shuffled labels within each group. There are no held-out lines to test on.

- **`y` is two signs.** With a head like u (`yu`, 66 places) the copy has o in 52 and y or i alone in none. With a head like v (`y`, 59 places) the copy has y in 39, i in 11 and o alone in none (chance 5e-26). This is Tomokiyo's own distinction: he draws the first under o and the second under y. The u-headed form is found on f. 406 and f. 410r only.
- **A crossed `yy` is mm.** The copy has mm at all 7 places (f. 406v ll. 12, 22; f. 410v l. 24; f. 411r ll. 4, 26, 27, 29: commerce, hommes, commandemens, commencer, nommer, commung, nommez) and at none of the 41 plain `yy`, which are et (chance 1.4e-8). New value; the earlier files have it as `yy`, `Y`, `eps` and `x s5`.
- **`6b` with a bar on top is nn.** The copy has nn at all 4 places (f. 406v ll. 6, 16; f. 410v l. 31; f. 411r l. 21: ennemis, annee, personne, honneur) and at none of the 8 without the bar, which are a (chance 0.002). Tomokiyo has the barred sign under n.
- `ſı` at f. 411r ll. 4 and 16, drawn alike, stands where the copy has "donner" both times. Proposed only: two places.
- `eps` is not found: of the two places with that name in the existing files, f. 406r l. 31 is the dotted C (luy, as in the copy) and f. 410v l. 24 is the crossed `yy`. `curl` (leur) and `Dot` (les) differ by the dot; six signs named `Dot` have none, and the copy has leur at three of them.
- `1`: a free-standing full stroke is o (f. 406: 7 clear places). Many `1`s of the existing files are a dot or the entry stroke of the next letter and stand for nothing in the copy.
- `a~` alone: aduis at f. 410r ll. 18 and 25; the other two places are doubtful. `4`: only 2 places are left and neither gives q. Neither sign can be settled from these leaves.

**What changes in the text.** `copy_letters_changed.tsv` lists every run of copy letters gained or lost (178 letters newly matched, 18 no longer). Words that now come out include commerce, commandemens, commencer, nommez, ennemis, honneur, personne, "qu'il y a desia", "leurs despeches", "des diguieres". The French of the readings is that of the copy, so it does not change. The decryption is unspaced, so sure, probable and unread words cannot be counted from a file and no word count is given.

The transcriptions, key, readings and `fraction_read` in the main files were left as they are. The first gap above (one blind reading) is now covered by a second reading, and of the second gap the `y` part is settled. Still open: the 54 places, `4`, `a~` alone, and the three copy readings of Brienne 13, which were not looked at.

## Settled signs put into the main files, 25 Dec 2026

Proposed by Daniel Bourdeau (PR #3522). Done by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). No human palaeographer took part. The transcription, key method, scripts and copy text are Andrew Beling's, the key was first published by Tomokiyo, and the first copies are WAINUT's.

**What changed.** The six cipher files of ff. 406 and 410-411 (`beling/transcription/round1_catalogue/`, `round2/`) now have the settled signs, and `beling/key/key_full.tsv` has `yu` = o, `y` = y, `yy+` = mm and `6b+` = nn. Its counts were made again; all other values are as they were. `beling/transcription/changes_2026-12-25.tsv` lists every changed token. The old files are in `beling_2026-11-12/`, with the scripts that use them. `verification_kubafracek/update_main.py` makes the new files from the old ones.

**Count**, by the same unchanged script (`full_decrypt.py`) in the two folders:

| | f. 406 | ff. 410-411 | both |
|---|---|---|---|
| old files (`beling_2026-11-12/`) | 2,509/2,768 (0.9064) | 4,526/4,983 (0.9083) | 7,035/7,751 (0.908) |
| main files now (`beling/`) | 2,565/2,763 (0.9283) | 4,629/4,972 (0.9310) | 7,194/7,735 (0.930) |

These are in-sample: the key was built on these lines and this copy, and the copy was open when the signs were settled. Tomokiyo's key and the held-out test of round 2 (0.894) are not touched by this. `fraction_read` in `profile.json` is set to 0.930, because it is defined as this count.

**Sample of the settled places** (`sample_check.tsv`). 48 of the 265 places were drawn at random and looked at again, with the two readings shown as A and B in random order and without the earlier decision. The judgements were saved before the decisions were opened. The checker was again an AI model of the same kind, with the neighbouring signs on the crop. Two places are left out because their decision had been seen. Of the other 46:

- 38 had been settled: 32 judged the same, 5 not decided this time, 1 judged the other way.
- 8 had been open: this time one reading was preferred in each, but one look is not enough, and they stay open.

The one judged the other way is f. 410v l. 13, three equal separate strokes: `mm` (the first reading), not `III`. It is open again with the first reading, so ff. 410-411 have 4,629/4,972 and not the 4,630/4,974 of 24 Dec. The five undecided ones keep their sign with a `?`. If the sample is fair, about one settled place in six is not firm.

**Open places.** 55 (54 and the one above) keep the first reading and are marked `?`; at four of them the first reading has no sign, and the last column says so.

**A check on the new values.** The mechanical rule of 12 Nov 2026, run on the new files, gives `yu` = o, `y` = y and `6b+` = nn by itself. For `yy+` it gives m, not mm; the copy has mm at all seven places, and mm is kept.

**The text.** The French of the readings is that of the copy, so it does not change. One word of the cipher does: f. 411v l. 1 has "ne leur laisser prendre", not "ne les". This is noted in `beling/reading_f410.md` and `translation_f410.md`.

`settle_and_test.py` now reads `beling_2026-11-12/` and still gives the figures of 24 Dec. `validation.tsv` was written again from the new files; `python docs/_validate.py maisse1593 --write` gives a reading score of -1.993 (was -2.119) against random keys -4.736 (max -3.835, z 7.4) and the shuffled-text refit -2.851: verdict pass. The key was fitted to these same signs, so this shows only that the letters read as French.
