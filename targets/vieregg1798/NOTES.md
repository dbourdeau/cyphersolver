# Munich to Baron von Reichlin in St. Petersburg, 13 June 1798 (BayHStA, Gesandtschaft St. Petersburg 26): clear extract there; partial key proposed, test failed

Status: **already known in clear; nothing is deciphered here**. A clear extract of the time follows the letter in the volume. What is new is a partial key. **Its test failed for want of places: the key is proposed, not validated.**

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images.

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft St. Petersburg 26**, 1797-1799: https://www.gda.bayern.de/mets/5ffc6bee-e789-4400-9e00-96a6cea90e28 . Letter on images **59-60**, extract in clear on images **61-62**. The signature is read "Vieregg" with doubt, by both copies; the folder name rests on it.

Terms of use: the Bavarian State Archives put their digitised items under CC0 or the Public Domain Mark and ask for archive and shelfmark (https://www.gda.bayern.de/en/footer/nutzungsbedingungen/, read 23 Dec 2026). They say nothing about AI analysis or text mining. No image is copied here.

## What it says

See `reading/p059-062_en.md`: the etiquette Reichlin's wife must observe at the Russian court. The clear extract was copied by two agents who saw neither each other's copy nor the cipher; its sheets carry no numbers (some show through, faint and reversed, on a blank page). They differ in **2 places** (the ends of *nouvel(le)* and *Com(te)*, at the edge of the sheet), which a third reader could not settle for certain. The passages in clear on the letter itself were copied with the groups. The scores above were declared before this check and are unchanged; nothing was measured again.

## The cipher

Numbers of one to four figures (3 to 1677) for French words, syllables and letters, in no order that we can see, mixed with plain words and plain endings (*Majesté* + *s*, *plusieurs année* + *s*). `key.tsv`: 40 values of grade A (alone between two clear passages, as many groups as words, or one value in at least two places) and 46 of grade B.

Internal check, not a test: 1165 *se* and 994 *jour* give *séjourné* and *séjour*; 1015.560.898.669.702.27 gives *Pe-te-r-s-b-ou(rg)* and 702.27.898 returns in *Wickenb-ou-r(g)*; 71.173 gives *i-que* in *étiquette* twice. 550 is *te* in one place and *g* in another, and 71 is written 75 in one *étiquette*. The cipher has "Madame son épouse" where the extract has "son épouse". The German key of the same volume (`targets/reichlin1798`) is another one.

## Test

A first look the same day, on images 900 pixels wide, had left this letter aside. On full-size images both copies agree on all 160 groups. Key from image 59 and the left half of image 60; right half of image 60 held out (split fixed by an amendment before any copy was opened, knowing only the counts of groups). The groups held out are laid in order along the clear extract by a program.

| | In place | Best permuted key (5 seeds of 200) | Required |
|---|---|---|---|
| grade A, two letters or more | 9 of 9 | 0.889 | 25 places, 0.80, 0.30 above the control |

**Failed.** The held-out half is too short, and nine values are easily laid along a text of 1,160 letters. The result says little for or against the key. The measure was made once and will not be repeated.

## Limits

- All copyists are Claude agents: two blind copies are not fully independent. No person has checked the copies against the images.
- Hashes are local only (`verification/GEL.txt`), with no outside time stamp.
- Protocol, measuring programs and copies are in French or carry French comments. The protocol covers three pieces tried together; each has its own folder.

## Prior art (23 Dec 2026)

No key and no edition found. Searched: this repository, its pull requests and issues; DECODE, public search: 0 records for "Vieregg" and "Reichlin". **Not done:** editions of the Bavarian correspondence, Cryptiana.

## Remaining gaps

- 46 values of grade B and about ten groups without a value - blocker: workable; other letters from Munich in the same volume may use this key, not looked at. They could also give the test the places it lacked.

## Escalation

- [ ] siblings: other letters of the legation were not looked at for this key.
- [x] clear-pages: clear extract of the time on images 61-62.
- [x] known-keys: the German key of the same volume (`reichlin1798`) is another one.
- [ ] print: see "Prior art"; editions not searched.
- [n/a] key-rebuild: the key comes from the clear text.
- [n/a] retry: the text is known.

## Files

`transcription/`, `reading/`, `key.tsv` (final key from the whole letter, no score of its own), `verification/` (protocol, amendment, hashes, copies, cut words, tested key `cle-B.tsv`, programs, result `MESURE-B.txt`).
