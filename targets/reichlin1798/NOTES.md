# A Bavarian minute from St. Petersburg, 12 October 1798, on Hompesch and the Order of Malta (BayHStA, Gesandtschaft St. Petersburg 26): clear text there; key rebuilt and tested

Status: **already known in clear; nothing is deciphered here**. The sheet is the minute itself, in clear, with the cipher groups above the underlined words. What is new is the key, taken from image 123 and **tested on image 124: 63 of 65**.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images.

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft St. Petersburg 26**, "Politische Korrespondenz", 1797-1799: https://www.gda.bayern.de/mets/5ffc6bee-e789-4400-9e00-96a6cea90e28 . Images **123** (one page) and **124** (two pages), headed "ad Serenissimum", St. Petersburg, "d 12t oct. 798", subject "die Übergabe von Malta".

The writer is not named on the sheet. A letter of 13 June 1798 in the same volume (`targets/vieregg1798`) is addressed to Baron von Reichlin, so he is the likely writer; that is an inference, and the folder name rests on it.

Terms of use: the Bavarian State Archives put their digitised items under CC0 or the Public Domain Mark and ask for archive and shelfmark (https://www.gda.bayern.de/en/footer/nutzungsbedingungen/, read 23 Dec 2026). They say nothing about AI analysis or text mining. No image is copied here.

## What it says

See `reading/p123-124_en.md`. The reconciled text is in `reading/p123.md` and `reading/p124.md`. The first two blind copies of each image gave text and groups together, so a third agent copied the clear text alone, without the numbers and without seeing any other copy: `verification/copies/h1-clair-seul.txt`. It differs from the text first reconciled in **35 places** out of about 420 words, most of them abbreviations, spelling and the place of marginal additions. Another reader judged the seven that matter, without knowing whose variants they were (`verification/copies/troisieme-lecteur-reponses.txt`): *Roubeln*, *wollte*, *richtig* adopted; *wahren* or *wehren*, *Landesfürste*, *Aergerniß*, *einer* stay in doubt. The numbers are on the same image, so the separation is not complete. The scores above were declared before this check and are unchanged; nothing was measured again.

## The cipher

Numbers of one to three figures (7 to 943) for German words, syllables and letters, in no order that we can see. "ut s." or "ut supra" stands for a word already given. Several numbers can stand for one letter or syllable: *n* is 49 and 636, *t* 241 and 817, *i* 25, 30, 52 and 589, *s* 168 and 856. 200,000 is written *zwei mal hundert tausend* (727.767.419.252).

`key.tsv`: 98 values of grade A (alone on a whole word, or one value in at least two places, number seen by both copies) and 66 of grade B. 372 is *et* in *etwas* and *erschöpfet* but stands where *c* is expected in *Protecteur*; it is left in grade B. It is a different key from `vieregg1798` (French, same volume), `cetto1799` and `gravenreuth1804`: no shared value.

## Test

This was **the second attempt**. The first, the same day, used images 900 pixels wide: only 3 places could be measured where 25 were required, and it failed. The images were then taken at full size (2726 and 4551 pixels) and everything was copied again under a new protocol, hashed before the images were opened.

Key from image 123 only; image 124 copied by two agents who saw neither the key nor image 123; one measure, on places where both copies have the same number and a legible word.

| | In the word | Best permuted key (5 seeds of 1,000) | Required |
|---|---|---|---|
| grade A | **63 of 65 (0.969)** | 0.446 | 0.80, 25 places, 0.30 above the control |
| grade A, two letters or more (no criterion) | 35 of 37 | 0.378 | |
| grade A and B (no criterion) | 88 of 93 | 0.333 | |

The two misses: 369 *höfe* over *Hof* (the key now has *hof*), and 819 *ru* over *Rubeln*, where the word had been joined to "200/m". The measure asks whether the value is contained in the word, not whether it is at the right spot; the control answers for that.

Known to the agent who cut the words: the key of the first attempt and its cuts of image 123. Not seen before the freeze: any copy of image 124.

## Limits

- All copyists are Claude agents: two blind copies are not fully independent. No person has checked the copies against the images.
- Hashes are local only (`verification/GEL.txt`), with no outside time stamp.
- Protocol, measuring programs and copies are in French or carry French comments. The protocol covers three pieces tried together; each has its own folder.

## Prior art (23 Dec 2026)

No key and no edition of this minute found. Searched: this repository, its pull requests and issues; DECODE, public search: 0 records for "Reichlin" and "Hompesch", only Saxon ones for "Gesandtschaft". **Not done:** the lives of Hompesch, editions of the Bavarian correspondence, Cryptiana. Someone may have quoted the minute from its clear text.

## Remaining gaps

- 66 values of grade B - blocker: workable; one place each.
- About fourteen overwritten figures and a few groups not cut - blocker: workable; other minutes in the same volume may repeat them.

## Escalation

- [ ] siblings: other letters of the legation were not looked at for this key.
- [x] clear-pages: the sheet is the minute in clear.
- [x] known-keys: no shared value with `vieregg1798`, `cetto1799` or `gravenreuth1804`.
- [ ] print: see "Prior art"; editions not searched.
- [n/a] key-rebuild: the key comes from the clear text.
- [n/a] retry: the text is known.

## Files

`transcription/`, `reading/`, `key.tsv` (final key, no score of its own), `verification/` (protocol, hashes, both copies of each image, cut words, tested key `cle-A.tsv`, programs, result `MESURE-A.txt`).
