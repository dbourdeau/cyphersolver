# Michał Kazimierz Radziwiłł to Beck, Branicki's secretary, 1758: two letters in the cipher of branicki1757

Status: read in part (read with a known key). Text B is at 454 of 477 cipher words (0.952), or 453 (0.9497) if the odd *dépineuses* is taken out ("The bar" below), so it stands right at the bar of 95%. **Who came first:**
- The key is Prabal Gupta's. His target `branicki1757` (AGAD fonds 338) found it from letter 446. It is used here unchanged, with one value added.
- Text A has a period decipherment (the "Traduction du Chiffre" on leaf 16), made in the office of the man it was sent to.
- Text B has no decipherment beside it. Nothing here is a solution from the ciphertext alone.

| text | leaf | count | image only |
|---|---|---|---|
| **B** | 17-19 | **454 of 477 (0.952)** | 408 of 477 (0.855) |
| A | 14 | 60 of 66 (0.909) | 60 of 66 |

Text A is counted apart, because its plaintext survives in the Traduction.

**How B is counted (Andrew's rule of 26 Dec 2026).** A doubtful sign counts as read when three things hold:
- a reader who had not seen the decode limited it to a few shapes, written down before decoding;
- the key is independent of the passage (it is Gupta's, from other letters);
- only one of those shapes gives a word that fits the sentence.

A second reader re-read, blind, every group of B that the first reader was unsure of, and froze its shapes before decoding (hashed). An agent that had built none of the reading then checked each candidate group against those frozen shapes (45 of the 46 below; *très* came later, from the new look):
- **46 groups meet all three conditions** and count (`shortlist` in `B_words.tsv`, listed in `B_two_way.tsv`).
- **Two words were taken out of the count in the review of PR #4146** (it was 455): item 88 (*aux*), because the blind reader called the place unreadable, and *les* before *expressément* (p3.05 `eld`), because it is no French in its sentence; the sense wants *très* (`fcld`).
- **Both places were looked at again on 26 Dec 2026**, on the full-size scan (2705 x 3635 pixels) at nine times enlargement. A new reader, given only the crops and no key, language or expected word, wrote down the shapes first (`verification/LOOK_p3.05.md`):
  - `eld` is **`fcld`, *très***. The first copy had missed the f: it has its hook, crossbar and long tail, and the tail of an f in the line above runs through it. The second sign is c (e, less likely, gives `feld`, no word). Counted, so 454.
  - Item 88 is h, then b or o, then k or h, with nothing below the line. *Aux* needs p, which has a long tail in every example compared. No shape allowed gives a word, so it stays a hole; `B_transcription.txt` now has `hbk`.
- **The bar.** Brice Dudout asked in the same review whether p1.05 `slumolpdld`, "des affaires *dépineuses*", should count. Every sign is clear and the key gives those letters; the writer seems to have put *d'épineuses* or a wrong *d* before *épineuses*. By the rule used here for other slips (*d[e] penser*) a wrong *d* would make it a hole. It is counted because the key gives the whole word from clear signs, and the 453 of the review included it. Without it B is 453 (0.9497), under the bar. The state is therefore left at "read in part".
- **Items 2 and 48 fail and are holes.** For item 2 the frozen shape `ramfttcl` gives *chitffre*. For item 48 no n is visible after the R (*cmpagnies*).

The **image-only figure, 408**, counts only groups whose every sign is clear on the image. The context test below (471) is a separate figure; its words count only where they meet the same three conditions.

**How the figures got here.**
- When the reading was written out as French, three groups that an earlier count had taken as read turned out not to give French in their sentence (*tres*, *leassomption*, *defendfnt*). They are counted as not read.
- A count check by a third agent joined one run-on group, item 84, into the word *suivrois*, and four words split at line ends.
- The earlier figures were 462 and 416 of 482, then 455 and 409 of 477.

AGAD Warsaw, Archiwum Roskie (fonds 1/336/0), unit 1/336/0/1/1.18, "Do Becka, sekret. Branickiego J.K.", 1756-1758, 25 scans: [szukajwarchiwach unit 17841546](https://www.szukajwarchiwach.gov.pl/jednostka/-/jednostka/17841546). The scans are open in a browser; no image is included here. Each scan shown on the unit page has a full-size version: the thumbnail address with `_max` in place of `_mid` (2452 x 3622 pixels).

## The letters
Both letters are from "Duc de Radziwiłł Pal. de Vil. grand gén. de Lit.": Prince Michał Kazimierz Radziwiłł ("Rybeńko", 1702-1762), palatine of Vilnius and grand hetman of Lithuania. Both are addressed "M. Beck Secrétaire de S.E. Mgr le Palatin de Cracovie Grand Général de la Couronne", the secretary of Jan Klemens Branicki, grand hetman of the Crown. They are in French, numbered in pencil on the leaves. The unit is dated 1756-1758. Leaf 13, in the same hand as A, is dated Nieśwież, 24 February 1758. The date line of B was not read; it speaks of the coming reopening (réassomption) of the Lithuanian Tribunal at Vilnius, so it is 1758 or close to it.

- **Text A (leaf 14, scan 17).**
  - It opens in clear: Bohusz has brought Branicki's letter.
  - In cipher: Major-General Mokronowski acted prudently in declining the commission. Nobody who comes to change Radziwiłł's mind will succeed, because giving way would harm "the authority of our offices", that is, of the two hetmans.
  - Leaf 15 holds the clear close. Leaf 16 is the period decipherment (`A_traduction.txt`). It agrees with the decryption word for word, except that it shortens "général major" and "de ne s'être pas voulu charger", and adds "certainement".
- **Text B (leaves 17-19, scans 20-22).**
  - It opens in clear, then runs almost three pages in cipher, then ends in clear on leaves 19-20.
  - Radziwiłł thanks Branicki for remarks sent in cipher. He promises firmness in keeping the laws and the authority of his office, and expects no help from his absent brother, the Prince (Hieronim Florian Radziwiłł).
  - For the reopening of the Tribunal at Vilnius he has assembled dragoons, infantry companies and light cavalry, but not Polish companies. He means to found the Tribunal on his authority as palatine of Vilna rather than on fear of arms, and not to be the aggressor.
  - He doubts that "Monsieur le [390] de Lithuanie" would dare challenge him to a duel. If he did, Radziwiłł would follow Branicki's advice and prosecute him before the Grand General's courts rather than go out.
  - He encloses an extract of four constitutions that forbid ministers to compete for the Tribunal's marshalcy or deputy seats. He also encloses a copy of a letter from Protasowicz, agent of the chancellery of the Lithuanian army, to be shown to Branicki, kept "sub rosa" and burnt after reading.
  - The clear end asks for poppy-red plush and thanks Beck for news of France's answer to the Dutch proposals.

## The key
- Letters: the reciprocal alphabet of `branicki1757` (pairs a-h b-q c-r d-s e-l f-t g-z i-m k-x n-o p-u w-y; j is read as i).
- Numbers: three-digit code numbers. Those met here, with values in `branicki1757/key_with_numbers.tsv`: 330, 333 Excellence; 365 général; 380, 381 Grand Général; 490, 491, 493 Lithuanie; 575 Palatin; 620 Prince; 740 Tribunal. 830-850 are punctuation and 851 and up are nulls.
- **New value: 540 = Mokronowski.** It comes from the period decipherment of A ("M. le Général Mokronowski"). It stands between Lithuanie and Palatin in the alphabetical order of the table. It is counted as not read in A, because its value comes from A's own Traduction.
- Not values (counted as not read):
  - 382 and 384, guessed as Grand Général from their block;
  - 334, guessed as Excellence from its block;
  - 390, 393 and 208, which are open.
- `key.tsv` lists every sign and number used, with its source.

## How the texts were read
- **Text A.** One reader, Claude Opus 5.5, read it on the full-size scan in a browser on 26 Dec 2026, settling doubtful signs at 2.5 times enlargement before decoding. The period decipherment then served as an independent check of the reading: every cipher group corresponds to it.
- **Text B, first reading.** The same reader transcribed it. B is in a second, smaller hand. The reader marked 99 groups in which a sign could not be settled at that resolution.
- **Text B, blind second reading.** A second Claude Opus 5.5 agent, which had not seen the first reader's choices, got the text with those 99 groups masked. It transcribed each sign by sign on the full-size scans, enlarging up to 7 times, before decoding, and listed every alternative the image allows. It also re-read six unmasked lines as a control; all six agree sign for sign.
  - It corrected three places that the first reader had not marked: "défendent", "brûler" and "intenter".
  - Its signs are the ones in `B_transcription.txt`, except p3.05 `fcld` and `hbk`, which come from the new look.
  - Of the 99 groups: 44 settled with every sign clear, 52 settled with an alternative the image allows, and 3 unreadable.
- **Count.** `count.py` checks `A_words.tsv` and `B_words.tsv` against the transcriptions and key and prints both figures. `replay.py` is the adapter for `docs/_replay.py`; the result is "reproduces (every difference marked)".

## Transcription doubts
- Text A, places `dlfc·l`, `sih`, `cldpefl cnmlof`, `loclmhmeem`, `kmbel` (leaf 14) - read: as in `A_words.tsv`; checked: image, decode, transcription; settled on the full-size scan at 2.5 times before decoding; the period decipherment confirms every word.
- 99 groups of text B that the first reader could not settle (leaves 17-19) - read: as in `B_words.tsv`; checked: image, decode, transcription; transcribed again, blind, by the second reader from the enlarged scans (no overlay), every shape the image allows written down before decoding (frozen and hashed: `verification/CHECK.tsv`). 44 settled with every sign clear.
- 45 of those groups and p3.05 `fcld` (text B) - read: marked `shortlist` in `B_words.tsv`, listed in `B_two_way.tsv`; checked: image, decode, transcription; exactly one frozen shape gives a fitting word under the independent key. The kinds of doubt: c/e, h/k, d/s/o, q/g/z, the capitals I/J/P/T/F, and minim counts (ii/u, ni/m).
- 7 two-way groups that fail the rule (text B, items 2, 48, 16, 21, 32, 38, 44) - read: open, not counted; checked: image, decode, transcription; for the last five no frozen shape gives a fitting word.
- 2 unreadable groups (text B, items 24 and 89) - read: open, not counted; checked: image, decode, transcription; blotted.
- hbk or hok (text B, item 88, p3.05) - read: open (*aux* by the sense only); checked: image, decode, transcription; looked at twice, both times blind; three tails from the line above cross it.

The blind reader's sheet, its list of shapes for all 99 groups and the rule check are in `verification/`; the result is in `B_words.tsv` and `B_two_way.tsv`.

## Context test (separate from the count)
After the counts were fixed, every doubtful place in B was tried with each reading the image allows, in the sentence, and against the same words in A and in the published branicki1757 letters. Two of the gaps match spellings used there: letter 1399 spells *fermeté* `tlcilfl` and *assembler* `hddliqelc`.
- Ten of the 13 groups unsettled on the image and the slip in *atti[r]er* are settled by context: ma reconnoissance, réciprocité, fermeté, aide, toute, assembler, Monsieur, écartade, aux, and *suivrois*. *Suivrois* is now read by the key itself, once the run-on group is joined.
- So are codes 382 and 384 (Grand Général) and 334 (Excellence).
- With context (now also *ferés*, *réassomption* and *défendent*), B gives 471 of 477; the six open places are unchanged. This figure is not the count. Of the context words, only *ma reconnoissance* (item 12) meets the three conditions and is counted; *suivrois* (item 84) counts as one of the 46. The reading shows these words in [ ] and the translation in ( ).

## Writer's slips
- Text A: "a [t] agi"; "cha[r]ger"; "d[e] ma"; "inflexi[b]le" (b written for q, a swap inside one pair of the key); "d[e] penser".
- Text B: "atti[r]er"; "assem[b]ler" (the same b for q); "récipr[o]cité" (o for n, another pair); "t[ou]te" (a letter written twice); "[fe]rés", "[r]éassomption", "défend[e]nt".
- All are counted as not read.

## Remaining gaps
- Codes 390 and 393, probably one title - blocker: open-codes; "Monsieur le [390] de Lithuanie", a minister who might challenge Radziwiłł to a duel and who is barred by the constitutions from seeking the Tribunal's marshalcy; in the order of the table after Grand Maréchal (385-386). What would settle it: a letter in this code with the title in clear; the 1758 Tribunal quarrel in Konopczyński (1909) or Matuszewicz's memoirs; T. Szwaciński on Chreptowicz's candidacy for the Lithuanian Tribunal's marshalcy in 1758 (Kwartalnik Historyczny 118, 2011), not seen.
- Code 208, a place where Protasowicz is Radziwiłł's agent - blocker: open-codes; between Br- (195) and Castellan (215) in the order. What would settle it: as above.
- Item 36, "et que ___ des avis" (`dhm`; the sense wants j'ai, `mhm`) - blocker: illegible; a stroke from the line above crosses the first sign; a look at the original at AGAD.
- Item 74, "ne m'y ___ contre mon gré" (`eofchmcl`; neither entraîne nor contraigne fits) - blocker: illegible; as written; a second text in this hand.
- Item 89, "et d'___ à la fonction de maréchal" (signs 4-6 blotted) - blocker: illegible; a look at the original at AGAD.
- 14 holes settled by context only (items 2, 16, 21, 24, 32, 38, 42, 44, 48, 75, 81 and 88, *défendent*, *attirer*) - blocker: illegible; as written, or the writer's own slips; a person reading the original.
- Codes 382, 384 and 334, read from their block only - blocker: open-codes; the codes found in clear elsewhere.

## Escalation
- [x] siblings: the other units of letters to Beck (1.15-1.17, 1.19), units to Father Betański (1.24-1.30) and Radziwiłł's own letters to Branicki (18.16, 200 of 216 scans) paged for more in this cipher; none found (clear letters). The four branicki1757 letters and agad131 used for spellings and code values.
- [x] clear-pages: the clear passages of A and B read; the period decipherment of A (leaf 16) used as a check, not for B.
- [x] known-keys: branicki1757 (Prabal Gupta), applied unchanged; 540 added from A's Traduction.
- [x] print: web search for an edition or earlier reading of these letters (26 Dec 2026), DB repo targets, issues and pull requests, Gupta's repository, Zenodo: none found. Konopczyński (1909) and Matuszewicz's memoirs not opened.
- [x] key-rebuild: not needed for the letters; the open codes are blocked (see Remaining gaps).
- [x] retry: the 99 doubtful groups of B re-read blind by a second agent; every doubtful place tried in context (above).

## Who did what
- Found by Andrew Beling with AI agents, 25-26 Dec 2026, in a page-by-page browse of Archiwum Roskie.
- Readings and counts: AI agents (Claude Opus 5.5); the blind second reading by a separate agent.
- Key: Prabal Gupta (targets/branicki1757, repository prabal-rje/branicki-1757, CC BY 4.0).
- The decipherment of text A in 1758 was made in Beck's office.
- No person has checked the signs.
