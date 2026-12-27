# Armfelt to Gustav III, cipher letters of 1791 (Uppsala UB, Alvin F 508)

Status: read in part (46 of 85 cipher words, 54.1%, rest on values attested outside this letter; 26 Dec 2026). With the 38 words
whose values are known from this letter only, 84 of 85 words give sense. The cipher runs of the mixed letter of 29 July 1791
(view 834 right page and view 835) were first decoded in part by Brice Dudout in a single pre-registered measurement on
30 Nov 2026 (83 words: 34 sure, 38 probable, 11 unresolved; 41.0% sure, 86.7% by sense). On 25 Dec 2026 Viktor Kvant extended the
key to 228 values (`key_v2.tsv`, PR #3967) from more glosses of Uppsala UB `F 493` no. 106 (views 427-429) and Gustav III's
cipher letter from Aachen of 7 July 1791 (Kansallisarkisto, Helsinki), and corrected two places of the transcription. On
26 Dec 2026 Nithin Nagarajan found a second glossed letter in the code, 21 June 1791 (PR #4185, `nagarajan/`), which supports
some of those values. 214 of 215 code groups have a value; code `392` is open.

The fully enciphered letter of the same day (views 836-840) is in another system, is not read, and was split off on 1 Dec 2026
to its own folder, `targets/armfelt1791b/` (one key, one entry). A Swedish translation of this letter was printed in 1852
(Schinkel and Bergman, *Minnen* II, Bilagor no. 26, pp. 328-329); it was found at the write-up on 1 Dec 2026, after the
frozen v1 measurement, and is preserved in `print/schinkel1852_bil26_ocr.txt`.

Originally contributed by Brice Dudout (Europe chiffrée, https://bdudout.github.io/europe-chiffree/), with Claude Opus 5.5
agents; key extended and corrected, running reading and translation (v2) by Viktor Kvant (with AI-assisted sessions);
second glossed letter, second copies in Helsinki and a held-out test by Nithin Nagarajan (with ChatGPT and Claude Opus 5.6).

## Source and images
Uppsala universitetsbibliotek, Gustavianska samlingen, **F 508** (letters of Gustaf Mauritz Armfelt to Gustav III),
Alvin record `alvin-record:581329`: https://www.alvin-portal.org/alvin/view.jsf?pid=alvin-record:581329 .
Views used: 823 (letter of 19 July 1791 by the copy in Helsinki, earlier given as June; contemporary decipherment on its p. 3), 834 (letter of 29 July 1791, left
page in Swedish, right page in French with cipher runs), 835 (continuation), 836-840 (fully enciphered letter, copyist's
hand). Additional sibling key sources:
- Uppsala UB, **F 493** no. 106 (`alvin-record:568979`, views 427-429): Cazal to Gustav III, Breslau, 18 Aug 1790, with
  contemporary interlinear glosses.
- Kansallisarkisto (National Archives of Finland, Helsinki), Armfelt collection: Gustav III to Armfelt, Aachen
  (*Aix-la-Chapelle*), 7 July 1791 (*N:o 151*), autograph (`1430033622`, pp. 367-368) and fair copy (`1430320576`, pp. 288-289,
  with a note stating Armfelt no longer had the key).

**No image or derivative is included in this repository**; the images were used for study only. Cite them as
"Uppsala UB, Alvin F 508, view n" (and "Uppsala UB, Alvin F 493, view n" / "Kansallisarkisto, Armfelt collection").

## The system: the Gustavian code of 1790
The cipher runs of views 823 and 834-835 are in the same code as Uppsala UB, Alvin F 493 no. 106 (Cazal, Breslau,
18 Aug 1790, with contemporary interlinear glosses) and Gustav III's Aachen letter of 7 July 1791: groups of three figures,
and four figures for groups starting with 9 (the run is cut by that rule, `dudout/frozen/tools/segment.py` and
`verify_replay.py`).
- 482-523: single letters in alphabetical order (`a` ... `y`, with homophones such as `483/488 = d`, `505/506 = n`, `512/513 = r`);
- 530-889: syllables in alphabetical order (`an`, `as`, `at`, `au`, `ba`, `bo`, `bu`, `ble`, `bli`, `ca`, `ce`, `ci`, `co`,
  `che`, `chi`, ..., `ve`, `vi`, `voi`, then endings `ant`, `co`, `eux`, `ment`, `nce`, `oit`);
- 9xxx: words in alphabetical order (`9004 tion`, `9013 affaires` ... `9027 bien` ... `9358 Votre Majesté`);
- 1xx-4xx: proper names, places, offices, numbers, months, and common words (`105 Angleterre`, `111 Baltique`, `138 France`,
  `196 Russie`, `227 Bischoffswerder` ... `252 Lucchesini`, `300 chef`, `320 flotte`, `322 force`, `382 ministère`,
  `385 Monsieur`, `407 = 15`, `425 = 50`, `431 = 000`, `460 mai` ... `465 octobre`, `467 décembre`, `469 mois`).

Brice Dudout's frozen partial key `dudout/frozen/gel/KEY-v1.tsv` (161 values, untouched) was built only on the v1 training
material: (T1) view 823 p. 2 against its contemporary decipherment on p. 3, and (T2) part of the glosses of F 493 no. 106.
View 823 is an **existing** contemporary decipherment; it served as training and is not a new reading.

## Outcome method
Key recovered based on adjacent plaintext (decision by Daniel Bourdeau, 1 Dec 2026): the partial key was rebuilt from
view 823 p. 3, the contemporary decipherment of another letter in the same volume F 508, and the glosses of F 493 no. 106,
then extended by the alphabetical order of the series and additional sibling evidence (`key_v2.tsv`, 228 values). It was not
a key already identified for this letter, so "read with known key" does not fit.

## Pre-registered v1 measurement (30 Nov 2026, preserved untouched)
Files in `dudout/` (see `dudout/README.md`). The prereg, protocol, key, training text, held-out ciphertext, scripts and
two blind transcription passes were frozen in `dudout/frozen/MANIFEST_v1.sha256` (sha256 `049fa937df11c709...e8f242cb4`,
2026-11-30T08:15:55Z), posted to the freeze registry, issue #1023:
https://github.com/dbourdeau/cyphersolver/issues/1023#issuecomment-7272703580 .
Held-out portion: the 49 cipher runs of view 834 right page and view 835 (215 groups), never used for `KEY-v1.tsv`.
Rule (Daniel Bourdeau's): at least 95% of the words read as sense on at least 300 characters of new text; probable and
restored words counted apart and justified.

Result (`dudout/measure/FICHE-v1.md`, `LECTURE-v1.txt`, raw decode `mesure-decode-v1.txt`):

| | words | share |
|---|---|---|
| sure (all groups in the frozen key, sense complete) | 34 | 41.0% |
| probable (value outside the key from the alphabetical order of the series, or a variant chosen by sense) | 38 | 45.8% |
| restored (by context alone) | 0 | 0% |
| unresolved | 11 | 13.3% |
| **read by sense (sure + probable)** | **72 / 83** | **86.7%** |

Portion: 49 runs, 215 groups (143 in `KEY-v1.tsv`), 83 words, 533 characters of clear. Below 95% at v1. That held-out portion
was spent on 30 Nov 2026 and compared against the 1852 printed Swedish translation on 1 Dec 2026. All files under
`dudout/frozen/` remain strictly unmodified.

Declared v1 deviation: the v1 decode was run once just after the manifest was sent and before its posting on #1023 was
confirmed (comment at 08:16:40Z).

## Key v2: extension, corrections and running reading (Viktor Kvant, 2026-12-25)
`key_v2.tsv` expands `KEY-v1.tsv` from 161 to **228 code values** and `transcription_v834-835_adjudicated.txt` fixes two
manuscript-level transcription issues. Because the v834-835 portion was already opened and compared with the 1852 printed
translation on 1 Dec 2026, v2 is explicitly documented as a **post-measurement key expansion and reading**, not a blind
holdout test.

### 1. Explicit corrections to `dudout/frozen/gel/KEY-v1.tsv`
Five entries in `KEY-v1.tsv` were corrected or refined from direct image inspection of `F 493` no. 106 (views 427-429),
Gustav III's Aachen letter of 7 July 1791, and `F 508` views 834-835:
- `371`: `ent` -> `Comte` (`F 493` no. 106 p. 1, view 427 line 7: `pour le 371 244`, glossed `Cte Hertzberg`).
- `486`: `pe|c` -> `c` (`F 493` no. 106 p. 2, view 428 bottom line: `564 512 565 505 785 486 821 706`, glossed
  `circonspection` = `ci-r-co-n-spe-c-ti-on`; confirmed by `v835.02` `fa-c-tion` and `v835.11` `c-ou-ra-ge`).
- `494`: `gi` -> `g` (`T1` `482 494 675` = `a-g-ir`; confirmed by Aachen 7 July 1791 `512 490 494 490 884` = `r-e-g-e-nce`).
- `497`: `j` -> `i|j` (standard 18th-century merged `i/j` slot between `494 g` and `499 k`: `T1` `jouer`, `v835.01`
  `dé-trui-i-ra`, `v835.05-06` `as-su-je-tt-i`).
- `707`: `o` -> `op` (`F 493` no. 106 p. 3, view 429 line 1: `750 523 707 720 750 rois`, glossed `s'y opposeroient`).

### 2. Newly harvested contemporary glosses from Uppsala UB `F 493` no. 106 (views 427-429)
- View 427 (p. 1): `111 = Baltique` (`les affaires dans la Baltique`), `371 = Comte` (`Cte Hertzberg`), `425 = 50` and
  `431 = 000` (`j'ai 50,000 hommes`).
- View 428 (p. 2): `286 = bloquée` (`Riga bloquée`), `407 = 15` (`15 jours d'avance`), `889 = oit` (`auroit`),
  `9093 = effectivement` (alongside `effet` in T1), `9139 = guerre` (`faire la guerre`), `9312 = victoire`
  (`la derniere victoire`); also confirms `785 = spe` (`circonspection`).
- View 429 (p. 3): `252 = Lucchesini` (`Marquis Lucchesini`), `382 = ministère` (`le ministère`), `614 = et`
  (`s'y opposeroient & il paroit`; also used for `è`/`é` in `diète`, `états`), `740 = qui` (`quitter`),
  `9272 = rupture` (`une rupture`).

### 3. Independent sibling confirmation from Gustav III's Aachen letter (7 July 1791)
Gustav III's autograph letter to Armfelt from Aachen, 7 July 1791 (*N:o 151*, Kansallisarkisto `1430033622` pp. 367-368,
fair copy `1430320576` pp. 288-289) uses the exact same 1790-1791 code (with slash separators between groups in the
autograph) and independently confirms `138 = France` (`la régence de 138 pourra rassembler`), `407 = 15` (`dans 407 jours`),
`494 = g` (`512 490 494 490 884` = `régence`), `513 = r` (`9191 513 507 501 490` = `mon rôle`), `734 = pré` and `753 = su`
(`300 753 734 9182` = `chef suprême`), while adding `300 = chef`, `460 = mai` (matching the sequential month table
`465 octobre`, `467 décembre`, `469 mois`), `586 = da` and `704 = ol` (`587 514 514 704 586 514` = `des soldats`),
`884 = nce`, `9052 = choisi`, `9182 = même|me`, `9191 = mon`, `9234 = plein`, `9247 = pouvoir`, and `9299 = traité|traiter`.

### 4. The 11 v1 unresolved words (and the omitted `[615 522]`) on `v834R-v835`
Every formerly unresolved run except `392` now has a value for each group (`verify_replay.py` -> `decryption_v834-835_v2.txt`,
214 of 215 groups). **39 of the 228 values have only this letter as their source** (`v834-835` in `key_v2.tsv`): they were set by
their place in the alphabet and by the Swedish translation of 1852, so words that need them are probable, not sure:
- `v834R.10` `620 569 873 632 516 514 499 523` = `fa-cti-eux Fri-t-s-k-y` -> **factieux ; Fritsky** (Claes De Frietzcky;
  `499 = k` between `497 i/j` and `501 l`; `569 = chi/cti` also in `chicané`; `632 = fri` between `623 fo` and `636 ge`).
  Matches Schinkel's `"af partimännen. Frietsky"`. **Doubtful:** the place of 569 (between 568 che and 578 clu) gives `chi` or `ch`,
  as in `chicané`, not `cti`; `faction` is written 620 486 9004. By the values alone the word is `fâ-ch(i)-eux`, *les fâcheux*. Only
  the Swedish translation speaks for *factieux*. Both readings stay open. Both contributors looked at 569 on the image (26 December 2026): the
  digits are clear and no word stands over them.
- `v834R.11` `482 9319` = `a vu` (`9319 = vu` after `9315 vos`; Schinkel `"har sett"`).
- `v834R.19` `542 744 677 9304` = `au-ra-it une` (`677 = it` directly after `675 ir`, `676 is`; the same code `677`
  simultaneously resolves `dro-it-s` on `v835.13`, proving both words together).
- `v834R.21-22` `711 845 512 516 9172 523` + `615 522` = `ou-ve-r-t les y-eu-x` (`615 = eu` after `614 et`; `522 = x` before
  `523 y`). The formerly uncounted run `[615 522]` is simply the continuation of `yeux` across the line break.
- `v834R.22` `587 828 676 865` = `dé-trui-s-ant` (`228` in `CT-test.txt` was a 2/8 confusion/slip for `828 = trui`, already
  attested in `T1` `détruire` and `v835.01` `détruira`).
- `v835.09` `138` = `France` (independently attested in Gustav III's Aachen letter of 7 July 1791 and Schinkel `"Frankrikes"`).
- `v835.09-10` `501 435 518` + `693 706 9024 9171 196` = `l'u-ni-on avec la Russie`. Direct inspection of the high-resolution
  Alvin image of view 835 line 10 shows the initial digit `6` clearly written on the paper beneath the descender of `f` in
  `faut` on line 9 (pass B read it as a stray `0` and dropped it, shifting segmentation out of phase into
  `9370 690 249 171 196`). Restoring that single `6` decodes all five groups using codes already in the key!
- `v835.12` `de 322 ou 587 651 435` = `de force ou de gré` (`322 = force` alphabetically between `320 flotte` and
  `330 généraux`; `651 = gr` between `636 ge` and `659 hé`; idiomatic French matching Schinkel's `"med godo eller ondo"`).
- `v835.13` `597 677 514` = `dro-it-s` (`597 = dro` after `590 du`; `677 = it` shared with `aurait`; Schinkel `"rättigheter"`).
- `v834R.04` `392` (`Le Successeur de [392] sent la force du raisonnement de V. M.`): remains open (`blocker: open-codes`).
  In Schinkel Bil. no. 26 (p. 328), this phrase is rendered `"Håkanson känner styrkan af E. M:ts räsonnemang"`, indicating
  that Armfelt referred to Anders af Håkansson by a sobriquet ("the successor of [392]", e.g. his predecessor in finance
  administration, Erik Ruuth, or a title in the `370-399` block), which the 1852 translator replaced directly with Håkansson's
  name.

## The reading
Share of the 85 cipher words by the source of their values (`count_words.py`, `words_v2.tsv`; added at the merge, 26 Dec 2026):

| | words | share |
|---|---|---|
| sure (every value attested outside this letter) | 46 | 54.1% |
| probable (a value known from this letter only; `[?word]` in the reading) | 38 | 44.7% |
| open (392) | 1 | 1.2% |

Without the support of the letter of 21 June and the second copy of 19 July (562, 739, 746, 9004, 488) 42 words would be sure
(49.4%). These figures are not a measurement on unseen text; the only ones are the v1 test above and the failed test below.

Full running French reading in `reading_v834-835_v2.md`, English translation in `translation_v834-835_en.md`, and deterministic
mechanical replay in `decryption_v834-835_v2.txt` (verified by `verify_replay.py`). Brice Dudout's original v1 partial reading
is preserved in `dudout/reading_29jul1791.md`.

Armfelt writes to Gustav III about the plan to summon a Diet to address the state debts and their enormous interest (sparked
by Claes De Frietzcky among the opposition factionists), the Bank proposal, the growing rumour in Stockholm, the police warning,
and his conversation with Anders af Håkansson; on v835 he urges that "this last blow" destroy the "infernal faction" for ever,
give the finances a true form and the king's power the certainty of never being limited, quibbled with, or subjected to the
whims of the Estates, and that the restoration of France and the union with Russia come before everything — after which he will
brave everything to uphold the king's rights and authority by force or by consent. This is the immediate prelude to the Diet
that met at Gävle in January 1792.

## A second glossed letter, 21 June 1791 (Nithin Nagarajan with Claude Opus 5.6, 26 Dec 2026)
Files and details: `nagarajan/README.md`. Tools: ChatGPT, GPT-6.2 Sol (survey of sources), Claude Opus 5.6 (the rest).
- Witness: Finnish National Archives, Astia 1430327911, 19th-century copies from the Uppsala originals. Image 162 holds a letter of
  21 June 1791 in this code with glosses by unknown writers. Images 173-174 date the training letter (view 823) to 19 July 1791.
- Held-out test of Nagarajan's own key v2 (not `key_v2.tsv`) on the letter of 21 June: **failed**, 32 of 48 glossed groups, 66.7%,
  line 80% (#1023, comments 8087929642 and 8088043004). `key_v2.tsv` was not tested. The passage is now spent.
- The glosses give six values that `key_v2.tsv` does not have: 531 ai, 566 cu, 581 cra, 807 sto, 9125 fut, 9289 subside. They support
  four values known before from the letter of 29 July only: 562 ca, 739 que, 746 ri, 9004 tion. The second copy of the letter of 19 July
  supports a fifth, 488 d. For 435 é the gloss "arangé" is possible support, not shown (a-ra-n-ge-é; the scorer counts a miss).
- Readings of the copy that differ from the training text: 371 > 871 and 483 > 488 (commandent), 482 > 488 (d'octobre),
  345 > 845 (traverse), 432 > 482 (va), 9242 > 9248 (pour). So 371 = Comte (`key_v2.tsv`) and 871 = ent can both hold. The scan of
  view 823 was not seen again for these.
- The copy of the letter of 29 July (image 177) has 828 at v834R.22 and the 6 before 937069 at v835.10, as `key_v2.tsv` and Viktor
  Kvant's transcription have them.
- A pencil note at "successeur du 392" says "Ruuth"; the print of 1852 has "Håkanson" for the whole phrase. This agrees with the
  guess that 392 stands for Eric Ruuth; it is a note of unknown hand, not a value.

## The fully enciphered letter of 29 July 1791 (views 836-840): split off
Another system (four-figure blocks in a fixed phase, a personal key), not broken. Since 1 Dec 2026 it has its own
folder, `targets/armfelt1791b/` (one key, one entry; the contributor's transcription passes stay in
`dudout/frozen/transcription/` here because they are covered by the freeze manifest). Statistics and status are there.

## Prior work checked (30 Nov 2026; print searched 1 Dec 2026)
This repository: `catalogue.json`, the lead files under `research/`, pull requests and issues searched for "Armfelt",
"581329" and "F 508": nothing before Brice Dudout's 30 Nov 2026 submission.

Print (1 Dec 2026, at the write-up, after the v1 measurement): E. Tegnér, *Gustaf Mauritz Armfelt* I (Stockholm, 1883),
p. 425 note *, cites "hans bref till konungen d. 29 Juli 1791 (i chiffer bland Armfelts bref i Gust. MSS, löst och i
öfversättning tryckt i Schinkels Minnen, II: 328)": the letter in cipher among Armfelt's letters in the Gustavian
manuscripts, deciphered and printed in translation in Schinkel's *Minnen* II p. 328. That is B. von Schinkel, *Minnen ur
Sveriges nyare historia*, written and edited by C. W. Bergman, Andra delen (Stockholm, 1852), Bilagor no. 26, pp.
328-329, "Bref från baron G. A. Armfelt till Gustaf III", undated, in Swedish; the volume's text cites it at p. 483
note 4 with Håkansson's letter of 2 July 1791 on calling the Estates. The text of no. 26 is copied in
`print/schinkel1852_bil26_ocr.txt`. Its content matches views 834R-835 run for run, so this is a prior solution in print
(`first_break: false`).

## Transcription doubts
All transcription passes (Dudout's blind passes A and B, and the 25 Dec 2026 v2 re-checks of the Alvin high-resolution scans
of F 508 views 834-835 and F 493 views 427-429) were performed by AI sessions without an independent human eye-check of every
individual digit.
- 488/482 (v834R.18, first group) - read: 488 (`d`); checked: image, decode, transcription (passes A and B + v2 scan check);
  manuscript clearly shows `488`, fitting the alphabetical letter slot between `486 c` and `490 e` (`d'une diète`).
- 528/588 (v834R.21, second group) - read: 588 (`di`); checked: image, decode, transcription (passes A and B); `588` is in the
  key and gives `diabolique`.
- 9172/9178 (v834R.21) - read: 9172 (`les`); checked: image, decode, transcription (passes A and B); `ouvert les yeux`.
- 228/828 (v834R.22, second group) - read: 828 (`trui`); checked: image, decode, transcription; the ink on view 834R shows an
  open-top `8` resembling `2` (or a scribal slip for `8`), while `828 = trui` is attested in `T1` (`détruire`) and `v835.01`
  (`détruira`), giving `détruisant`.
  A second copy of the letter (Astia 1430327911, image 177) has 828 (Nithin Nagarajan, 26 Dec 2026).
- 9352/9358 (v835.01) - read: 9358 (`Votre Majesté`); checked: image, decode, transcription (passes A and B); `9358` is in the key.
- 277/877 (v835.07, first group) - read: 277 (`arme`); checked: image, decode, transcription (passes A and B); `277` is glossed in T1.
- 881/281 (v835.09) - read: 881 (`ment`); checked: image, decode, transcription (passes A and B); `rétablissement`, matching the
  alphabetical ending series (`865 ant`, `873 eux`, `881 ment`, `884 nce`, `889 oit`).
- 693/93 (v835.10, line start) - read: 693 (`ni`); checked: image, decode, transcription; the Alvin high-resolution scan of
  view 835 line 10 shows the leading `6` written on the page beneath the descender of `f` in `faut` on line 9 (previously
  discarded in pass B as a stray `0`, which shifted `693 706 9024 9171 196` into `9370 690 249 171 196`).
  The second copy (image 177) also has the 6 (Nithin Nagarajan, 26 Dec 2026).
- 435/438 (v835.09, second group) - read: 435; checked: image, decode, transcription (passes A and B); `l'union` needs the apostrophe, which is 438
  elsewhere (v834R.18, v834R.22), and 435 is `é`. Two contributors looked at the image on 26 December 2026 (Nithin Nagarajan, #4185, and Precatio, #3967):
  the 5 is clear on the original and on the Helsinki copy. So it is probably a slip of the writer for 438, and not a misread figure; that is an inference.
- 485/435 (v835.13, last group, overwritten figure) - read: 435 (`é`); checked: image, decode, transcription (pass A read `5`,
  pass B `8/3`); matches `435 = é` in `tranquillité`, `limité`, `chicané`, `gré`, giving `autorité`.
- v835.01 and v835.02 extra 7 in pass A - read: pass B (no extra 7); checked: image, decode, transcription (B checked three times).
- 486 (21 June 1791, after "1789") - read: 486; checked: image (Claude, Nithin Nagarajan), decode; gives no sense there, still open.
- 482/484 (21 June 1791, first group after "nous porter", overwritten) - read: 482?; checked: image, decode, transcription; on the image
  Nithin Nagarajan is unsure (perhaps changed to 484), Claude sees a 2; the margin gloss has "à aider"; still open.

## Remaining gaps
- v834R.04 code `392` ("Le Successeur de [392]") - blocker: open-codes; 1 of 215 code groups (0.5%) and 1 of 85 cipher words (1.2%) has no value
  in the recovered key; Schinkel (1852) translates the phrase directly as "Håkanson",
  indicating a sobriquet for Anders af Håkansson's predecessor or office, but no independent glossed occurrence of `392` has
  yet been located in F 508, F 493, or Kansallisarkisto.

- 38 words of the letter of 29 July need one of 34 values known from this letter only - blocker: open-codes; a further glossed
  letter in the code would settle them. Parts of four volumes of the Armfelt archive in Helsinki were searched without another one
  (ranges in `nagarajan/README.md`); 1430045966 images 210-721 were only sampled.
- 486 and 392 in the letter of 21 June 1791 - blocker: open-codes; the original at Uppsala was not seen.

## Escalation
- [x] siblings: views 823 and 834-840 of F 508, views 427-429 of F 493 no. 106 (Cazal 1790), and Gustav III's Aachen letter of
  7 July 1791 in Kansallisarkisto (`1430033622` pp. 367-368 / `1430320576` pp. 288-289) examined; all share the same
  1790-1791 code. 26 Dec 2026: copies in Astia 1430327911 (21 June, 19 July and 29 July 1791); glosses of 21 June used.
- [x] clear-pages: view 823 p. 3 identified as the contemporary decipherment of p. 2; view 834 left page (Swedish, clear)
  announces the personal cipher (`armfelt1791b`); no contemporary decipherment found with views 834-840.
- [x] known-keys: the Gustavian code of 1790 (`F 493` no. 106) fits views 823 and 834-835 (and Aachen 7 July 1791), not views
  836-840 (now `armfelt1791b`).
- [x] print: Tegnér, *Gustaf Mauritz Armfelt* I (1883) p. 425 note, points to a Swedish translation of this letter in Schinkel
  and Bergman, *Minnen* II (1852), Bilagor no. 26, pp. 328-329 (`print/schinkel1852_bil26_ocr.txt`); it matches the v2 reading
  run for run. No French decipherment found in print.
- [x] key-rebuild: alphabetical bracketing of `482-523` letters, `530-889` syllables/endings, `9xxx` words, and `1xx-4xx`
  blocks combined with contemporary glosses from `F 493` views 427-429 and Gustav III's Aachen 7 July 1791 letter (`key_v2.tsv`,
  228 values).
- [x] retry: v2 deterministic replay (`verify_replay.py`) gives a value to 214 of 215 code groups; 46 of 85 words (54.1%) rest on values attested outside
  this letter; Dudout's frozen v1 files and figures are preserved untouched.
