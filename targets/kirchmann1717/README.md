# Kirchmann and Manteuffel, The Hague and Berlin, December 1716 to January 1717: the cipher of Loc. 00695/05 is Flemming's key with Kirchmann (DECODE R5075)

The letters of "131" in Flemming's correspondence with Manteuffel are in the key catalogued in DECODE as record R5075
(Hauptstaatsarchiv Dresden, 10026 Geheimes Kabinett, Loc. 03233/02, about f. 135). Its title page reads *Chiffre de
Monsr. Pultenay et Loss, Kirchmann, Watzdorff*; in it 131 is Kirchmann and 126 is Loss. The same key is used in
Manteuffel's answers to Kirchmann and in his *Pro memoria* for Loss. A note on the key explains the many numbers that
are struck through in these copies:

> *Un chiffre raié d'une seule ligne p.e. [12, struck] est signifiant, et annulle le precedent.*

A struck number is a real sign, read from a separate table of struck numbers, and it cancels the number written before
it. An earlier trial that dropped the struck numbers as nulls found no French.

Method: read with a period key identified in DECODE (R5075), applied unchanged with the key's own cancel rule. These
are tests of a key identification, not held-out tests of a recovered key.

Five ground-truth tests were run against the clear versions that the Saxon office kept. **One misses: G2, Manteuffel to
Kirchmann, 5 January 1717, scores 0.658 against the pass mark of 0.80** (its clear is a free version, below). The other
four pass. Five of the six items tested have clear versions kept by the Saxon cabinet office. Kirchmann's letter
from The Hague of 3 January 1717 (N1) has none in full, only period glosses over some of its words. It passes two
language tests; the whole letter is in `letters/N1.md`, in English in `letters/N1_en.md`. That reading is new.

Eight more papers of the volume in the same key are given whole, clear text and cipher, in French and English, in
`letters/` (21 December 2026). For most of them the office kept a decipherment or a clear text, and their readings lean
on it. Of the 1,699 cipher words of all nine papers the key alone gives 1,487 (0.875); with the clerk's one-digit slips and the
office's close texts (decipherment, clear column, glosses) 1,602 (0.943) are read; with its freer clear texts 1,656 (0.975).
43 stay holes. The last step matters for three papers, G2b, P41 and L68: without the freer texts they are read in part. Each class is
marked in the text. See NOTES.md, section of 21 December 2026.

On 22 December 2026 four more letters in this key (0026R-0036L, 0070R-0079L: Manteuffel to Flemming, 2 and 5 January 1717, and Loss to
Manteuffel, 27 December 1716) and the papers G1, G2, G4 and G5 were read the same way and given whole in French and English. Over all
seventeen papers, 2,395 of 2,531 cipher words are read with the plain texts of the time (0.946), and 2,045 by the key alone (0.808).
See NOTES.md, sections of 22 December 2026.

Andrew Beling (ajbeling), with AI agents. Nothing here has been checked by a person.

## Manuscripts

Sächsisches Staatsarchiv, Hauptstaatsarchiv Dresden, 10026 Geheimes Kabinett, Loc. 00695/05 (Flemming and Manteuffel,
1717, vol. 1). The frame numbers are those of the archive's digital copy. Example frame:
https://www.archiv.sachsen.de/digitalisate/0df87c58-2e33-4bd0-957d-31250bfd8d9b/fullsize/0046.jpg
Other frames follow the same pattern. Each frame shows two pages; L and R below are the left and right page. No image is
included here.

| Item | Cipher (frames) | Clear of the time | Test | Score | Null max (1,000) | Verdict |
|---|---|---|---|---|---|---|
| G1 Kirchmann to Manteuffel, [The Hague], 26 Dec 1716, copy, items 1-2 | 0046R from "d'abord en sorte, que" (the first stretch excluded), 0047L | 0048R-0049L, items 1-2 (office decipherment) | ground truth | **0.842** (373/443) | 0.069 | pass |
| G2 Manteuffel to Kirchmann, 5 Jan 1717, copy | 0052R (first stretch excluded) | 0054R | ground truth | 0.658 (96/146) | 0.127 | **miss** |
| G3 the same letter of 26 Dec, items 3-10 and P.S. | 0050R, 0051L, 0051R | 0049L-0049R (summary decipherment, keyed by item numbers, each item ending "etc.") | ground truth | **0.806** (290/360) | 0.101 | pass |
| G4 Manteuffel to Kirchmann, mid-Jan 1717 ("L'ordinaire de Hambourg ...") | 0063R, 0064L (crossed through as a whole) | 0065R-0067R | ground truth | **0.805** (488/606) | 0.083 | pass |
| G5 Manteuffel, *Pro memoria pour 126* [Loss] | 0080R, right column | 0080R, left column (*Pro Memoria pour Loss*) | ground truth | **0.821** (101/123) | 0.128 | pass |
| N1 Kirchmann to Manteuffel, The Hague, 3 Jan 1717, copy, p. 42 | 0059R | none found | language | **0.862** (193/224) | 0.642 (shuffled key) / 0.713 (shuffled order) | pass |
| N1 continued, pp. 42v-45 | 0060L-0062R | none (short interlinear glosses of the time over some words, not used) | language | **0.894** (1402/1569) | 0.645 / 0.678 | pass |

**Ground-truth score:** the decoded letters (names and holes act as separators) are aligned with the clear text, letters
only. The score is the share of decoded letters that fall inside matching blocks of three or more. The null keys shuffle
the letter values among the plain letter numbers and, separately, among the struck ones; names are kept.

**Language score:** the strict word cover of the decoded letters against a French lexicon, as used for the 1716 letters
of `targets/flemming1716`. The two null tests are shuffled keys and the groups shuffled within each run.

**Pass marks**, fixed before decoding: 0.80 and above every null.

With the struck numbers dropped instead of applied, the same letters score 0.611 (G1), 0.378 (G2), 0.598 (G3), 0.209
(G4) and 0.558 (G5).

**G2 is a miss.** Its decode is French: the language test gives 0.829 against null maxima of 0.710 and 0.699, but that
is reported for information only. The clear 0054R is a free version, not a letter-for-letter decipherment. For example,
the cipher has "un nouveau projet … n'y ait pas été goûté" where the clear has "un autre projet … n'ayant pas été au
goût de S.M.", and the cipher names 126 after "Havelberg" where the clear does not. G3's clear is a summary decipherment
that gives each item's opening and ends it with "etc.". G4's clear 0065-0067 is the same letter, matching closely
throughout. G5's left column is the same memorandum.

## The system, in words

The key table is in `keys/R5075_key.tsv` (our transcription, included since 11 Dec 2026 with DECODE's agreement; see NOTES). Cite DECODE record R5075 and the Dresden shelfmark.
- Letters are numbers of two digits, three or four homophones each, in alphabetical blocks. A fourth series repeats the
  alphabet. ch and st have their own numbers.
- Codes of three digits stand for names, places, months, numbers and terms of business. Example: 131 Kirchmann, 126 Mr
  de Loos, 339 le B. de Görtz, 239 le Roi de Suède, 198 la Cour de Prusse, 218 le Czaar.
- A second table, *Chiffres raiez*, gives values to numbers written struck through: 200 to 225 are the letters a to st
  in order, and some numbers stand for names. A struck number cancels the number before it, so the encipherer can follow
  any number with a struck one and the reader discards the first.
- Worked line (0046R, the excluded first stretch, given only to show the rule): `339 230 x204 47 24 38 x219 100 82`.
  Here x marks a struck number. 339 is Görtz. Struck 204 is e and cancels 230. 47 is n and 24 is e. Struck 219 is u and
  cancels 38. 100 is t and 82 is a. The line reads "[Görtz] en eut a…", and the office's clear has "Goerz en eut avis par
  la troisième main".
- The copyists sometimes write a clear syllable inside a cipher word: "t-Roi-s-ième" (0046R), "accommo-de-ment" and
  "par-ticulier" (0059R).

## What the letters say (summaries; readings in the READING files)

- **26 Dec 1716 (G1, G3).** Kirchmann has met Görtz, through a third party, at a house at the edge of The Hague, for
  five hours at night. Görtz sees no point in Sweden negotiating with Prussia. If the Tsar offered acceptable conditions,
  Charles XII might lend a hand, and the approach should go to Flemming by way of the Emperor or France. Sparr is
  recalled, and three provincial governors, Bourenschild in Scania among them, are dismissed for not obeying Görtz.
  P.S.: Görtz goes to Paris for three weeks and expects the congress to be renewed.
- **5 Jan 1717 (G2).** Manteuffel replies. There must be a secret negotiation between the King of Sweden and the Tsar,
  and the Saxon side should be brought into it.
- **3 Jan 1717 (N1, read here).** Kirchmann gives Görtz's reasoning of 27-28 December:
  - Prussia, having Stettin, would not fight for Sweden.
  - A descent on Scania with 100,000 men could not be supplied.
  - The King of Poland can do Sweden neither good nor harm.
  - Sweden would come to terms with the Tsar and Augustus, preferably through Dresden rather than France, if a general
    peace fails and Dresden yields on the royal title and a pension for Stanislas.

  Kirchmann answers that Augustus will never grant either. Görtz asks for an answer on these two points.
- **Mid-Jan 1717 (G4).** Manteuffel tells Kirchmann that Görtz's reasoning is right about Prussia but wrong otherwise.
  Augustus can still make a diversion. Görtz is wrong if he thinks the King of Sweden would be doing Saxony a favour. And
  Ilgen reports that Görtz is hiding at Amsterdam.
- **Pro memoria for Loss (G5).** Loss is to watch the Tsar so that he makes no separate peace without Saxony, and to
  find out on what terms the Tsar would make peace.

The papers in `letters/`:

- **8 Jan 1717, Manteuffel to Flemming (L8 and L67, one letter).** A friend had read a secret report of the Prussian
  envoy Löllhöffel of 26 December: the King of Poland promises the Confederates a Diet with the free veto, and Flemming
  is called the greatest scourge of the dissidents. Then Manteuffel's audience with Frederick William I on "the great
  affair". The King fears that a sovereign king of Poland, less a friend than the present one, would one day drive him or
  his successor out of Berlin. Manteuffel fears that Prussia, enlarged, would cut Poland off from the Baltic. "Often two
  neighbours get on together like thieves at a fair," he says, "and then the third is the dupe of it"; the King laughs.
- **5 Jan 1717, Manteuffel to Kirchmann, the rest (G2b and P41).** Sweden should declare to the Tsar that it wishes to be
  reconciled with Saxony too; Saxony hopes to be master of the negotiation at Brunswick if Görtz helps; the court of
  Cassel works to detach the allies one by one.
- **Mid-Jan 1717, Manteuffel to Kirchmann, the end (L68).** Sweden's affairs are not so good as it says; harmony among
  the allies could finish reducing its King. Ilgen came with the news that Görtz had left The Hague and was hiding at
  Amsterdam. Manteuffel does not believe it.
- **Two letters of an unnamed informant at Berlin (L110)**, sent on in copy by Manteuffel. The writer offers a secret
  correspondence and sets the terms: what is secret is to be copied in cipher in his presence and his draft given back.
- **Two covering letters to Flemming (C5)**, 5 and 8 January 1717: why Kirchmann was sent to Holland, Görtz's
  mistress from Paris, and a second correspondent, Whitworth, "very ill content with his court".
- **The end of the Pro memoria for Loss (G5b).** He is to put the Tsar on his honour: Saxony, his oldest ally, is the
  worst off of all.

## Who read these before

- The Saxon cabinet office deciphered G1 and G3 at the time (0048R-0049R), and wrote or kept the clear versions of G2
  with its continuation (0054R-0055R), of G4 with its continuation (0065R-0067R), and of the *Pro memoria* (the left
  columns of 0080R and 0081). Its decipherers are not named on these pages.
- **The cipher of the letter of 8 January 1717 (L8 and L67) was also deciphered at the time**, on 0099R, 0100L-R, 0101L,
  0102R and 0103L of the same volume. We found this on 21 December 2026, after our own decode; until then these pages said
  that no decipherment existed.
- Interlinear glosses of the time stand over some words of N1 (for example "les raisons", "le sort de", "lisière du",
  "en le détachant", "sur le premier venu"). They are a partial reading of the time; they were not used in the tests,
  and those checked agree with the decode.
- The key: DECODE record R5075 (images 29250-29254, 29258). `targets/flemming1716/NOTES.md` credits Anne-Simone Rous and
  George Lasry with transcribing the Flemming keys of Loc. 03233/02 in DECODE; the R5075 record page itself names no
  transcriber. The Hauptstaatsarchiv Dresden holds the key and the letters.
- In this repository, `targets/flemming1716` lists the "131" items of Loc. 00695/05 as an unread gap. Brice Dudout's
  pointer in issue #357 concerns another key, Loc. 00675/10 file 0080, which is used for the 1717-18 items of
  Loc. 00695/06. We found no edition or earlier modern reading of these letters.

## How it was done (order and checks)

1. **Key.** R5075 was identified from 131 and 126 on the pages. Its table was read twice, once by the lead agent and
   once by a helper who had not decoded anything; every letter value agrees. Its *Chiffres raiez* table was also read
   twice.
2. **Protocol** (`freeze/PROTOCOL.md` and addenda): hashed before each decoding step and stamped by an RFC 3161
   time-stamping authority, at 10:10:23, 10:17:11, 10:57:49, 11:33:04 and 11:38:14 GMT on 9 Dec 2026. The receipts are
   in `freeze/` (`TIMESTAMPS.txt` says which file each one covers). Four of them verify against the manifests here. The
   10:57:49 receipt covers an earlier version of `MANIFEST_addendum2.sha256` that was later overwritten, so it cannot be
   checked. The manifests list the key table by its relative path; since 11 Dec 2026 it is included at that path (`keys/R5075_key.tsv`, with the two readings).
   - That each test ran after its stamp rests on local file times only.
   - The pass marks of all seven tests were fixed in the protocol stamped at 10:10.
   - G1, G2 and 0059R: settled files stamped at 10:17:11, results written at 10:17:33 (local file time).
   - 0060L-0062R: the two readings were finished at 10:57 and the language test was run at 10:58 (local file times);
     the readings and settled files are covered only by the 11:33:04 stamp, after that test. The merge rule that makes
     the settled files is in `verify.py`, which rebuilds them from the two readings.
   - G3/G4 and G5: settled files stamped at 11:33:04 and 11:38:14, each just before its test (local file times).
3. **Transcription.** Each page was transcribed twice:
   - G1, G2 and 0059R: the lead agent, plus a blind helper who never saw the key.
   - 0060L-0062R, G3 and G4: two blind helpers.
   - G5: the lead agent, plus a blind helper.
   On 0046R-0059R disagreements were settled on enlarged crops. Elsewhere they were merged by a fixed rule (see
   `verify.py`) and the rest left as holes {a|b}. Agreement before merging was 2,004 of 2,144 groups (N1 continued),
   1,189 of 1,279 (G3/G4) and 146 of 162 (G5).
4. **Disclosed (seen before the tests).**
   - The first stretches of 0046R and 0052R were decoded by eye while identifying the key; they are excluded from the
     scores.
   - The lead agent read and transcribed the office decipherments and clears (0048R-0049R, 0054R, 0065R-0067R, the
     left column of 0080R) from the images, single reading, before decoding.
   - The transcribers saw the interlinear glosses on N1 (they are on the images).
5. **Limits.**
   - The scans are low resolution. Strikes are the weakest call: both readers missed some, which gives false names in
     the decode, such as [la Reine] for struck 200 a. The readings mark these.
   - Not settled on crops: 65 holes in N1 continued and 57 in G3-G5. Every hole is in `transcriptions/*_settled.tsv`
     as `{a|b}` (both readings), and appears as `?` in `decode/`.
   - The small unstruck numbers 1-9 beside names on the key's table repeat the struck numbers 1-9 of *Chiffres raiez*
     (beside "le Roy" of the Polish court stands 4, and struck 4 is "le Roy de Pologne"). On 0061L (p. 43v) the group
     after "poursuivit-il," is 4, written with a dash through it (struck 4 or a dash: a hole in the settled file); both
     give the King of Poland, and the sense needs him. On 0080R, however, the clear column has "le Roy d'Angl." where
     the cipher column has 4.

`python3 verify.py` rebuilds the merged transcriptions from the two readings. `python3 verify.py --key <table.tsv>
[--lexicon <words.json>]` rebuilds every decode, compares it with `decode/`, and reruns all the tests. It needs the
table as a local file. Run on 9 Dec 2026, every decode was identical and every figure above was reproduced.

## Not done

Brought up to date on 21 December 2026 (the list of 9 December is superseded):

- 0070R-0071R, 0073R and 0075R-0079L are in this key too (tested on 21 December 2026) and were deciphered by the office between the lines;
  we have not transcribed them. 0026R-0036L: cipher runs crossed out by long lines (0027R-0032R transcribed once, not decoded).
- 0040R-0042L (Nostitz to Manteuffel, 27 November 1716) and 0104R-0106L (Görtz) are in other ciphers.
- DECODE R5075 images 29253-29254 hold a second system of the same record. No page counted here uses it.

## Cold check (9 Dec 2026)

A second AI agent of ours (Claude Opus 5.5), which built none of this, with one blind helper (same model), reran every
script twice (identical output; every figure above reproduced; four receipts verify, the 10:57:49 one cannot be
checked) and read the key and a fixed sample of the pages from the images before opening these files:
- Key: every value of the letter table (including its struck column 200-225), struck 1-9 and 200-218 of *Chiffres
  raiez*, the note, and 30 name codes or blank numbers used in these letters agree with the table used here.
- Transcription sample (lines fixed in advance), cold checker / helper against the settled files. 0046R 162 groups:
  145 / 143 exact, 10 / 13 compatible. 0063R 190: 171 / 179 exact, 17 / 9 compatible. 0080R 161: 145 / 144 exact.
  0059R-0062R 397 / 408: 364 / 381 exact, 22 / 19 compatible. Every struck group of the settled files in the sample was
  also read as struck by both readers (28, 46, 29 and 94 strikes).
- Two settled values look wrong on the image; the scored files are not changed (they are frozen):
  - 0046R run 6: settled 61 (one reader); both cold readers read 67, which gives "je le vis hier" for "je le sis hier".
  - 0061L run 8: the hole {4|x11|x4} is 4 or struck 4 (above), so "⟨il⟩ est entré" in the reading is "[le Roy] est
    entré"; the reading is corrected.
- Not decidable on the image although settled as one value: 0046R run 11, first group (24, under the page's ruled
  line); 0061R run 4, 68 (both cold readers 66).
- The decode of the sampled lines of 0059R-0062R is continuous French of the period. Stettin and Stanislas are spelled
  in cipher; Scania is code 441, Görtz 252 and 339, the figures 100,000 and 50,000 are codes 437 438 and 432 438;
  the date "à la Haye le 3 Janvier" is in cipher (codes 393, 421, 407).
