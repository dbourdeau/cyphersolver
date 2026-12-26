# Elector Max Emanuel to his envoy in Vienna, 12 February 1723, on Mirandola and Concordia (BayHStA, Gesandtschaft Wien 144): deciphered at the time; key rebuilt and tested

Status: **already known in clear; nothing is deciphered here**. The syllables stand above the numbers, in a hand of the time. What is new is the key, taken from six pages and **tested on the seventh: 103 of 114**. The page on this code is [moermann1726](https://cyphersolver.com/moermann1726.html).

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images.

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft Wien 144**: https://www.gda.bayern.de/mets/05bdcaf4-4c67-4169-9f56-f716bbc86203 . Images **101 right to 104 right**, seven pages, dated Munich, 12 February 1723. The envoy is addressed only as "Wohlgebohrner, Lieber getreuer" and we do not name him.

Terms of use: the Bavarian State Archives put their digitised items under CC0 or the Public Domain Mark and ask for archive and shelfmark (https://www.gda.bayern.de/en/footer/nutzungsbedingungen/, read 23 Dec 2026). They say nothing about AI analysis or text mining. No image is copied here.

## What it says

See `reading/p101-104_en.md`: Bavaria's expectancy to Mirandola and Concordia in the treaty being negotiated in Vienna. The joined text, `reading/p101-104.md`, was made once, by one agent.

## The cipher

A syllabary in **alphabetical order**. Two series of letters (10 *a*, 11 *b*, 12 *c*, 13 *d*, 15 *e*, 16 *f* ... and 50 *m*, 51 *n*, 60 *s*, 75 *t*, 82 *z*), syllables beginning with a consonant (106 *be*, 107 *bi*, 110 *bu* ... 232 *we*, 233 *wi*, 252 *zu*), syllables beginning with a vowel (260 *al* ... 338 *us*), then words (352 *auf* ... 625 *herzog*, 813 *modena*, 1011 *römreich*, 1162 *wer*). 670 is an abbreviation read *JKM*, Ihre Kaiserliche Majestät; the copies differ on it.

`key.tsv`: 112 values of grade A (same syllable in both copies in at least two places and two thirds of them), 44 of grade B and three of grade C, settled on the image after the test (670 *JKM*, 21 *k*, 153 *ke*). The program knew nothing of the alphabetical order, so the order is a check of its own; it also shows where the missing numbers should fall. No missing value is filled in here.

## Test

This was **the second attempt**. The first, the same day, used images 900 pixels wide and failed (12 of 28); its key is not published. The images were then taken at full size (4671 pixels) and everything was copied again under a new protocol, hashed before the images were opened. The page held out, 103 right, is the same as in the first attempt; the agent who made the key had not read any copy of it.

| | Equal to the syllable | Best permuted key (5 seeds of 1,000) | Required |
|---|---|---|---|
| grade A | **103 of 114 (0.904)** | 0.175 | 0.80, 60 places, 0.30 above the control |
| second copy alone (no criterion) | 117 of 118 | 0.136 | |

Seven of the eleven misses are one letter: the first copy took the long *f* for *st*. The image has *f* where we checked it (103 right, lines 7 and 11). Six numbers underlined with dashes on lines 12-13 have no syllable; with the key they give *er-t-ha-il-te-n*, a word that comes two lines later, so they look cancelled.

## Limits

- All copyists are Claude agents: two blind copies are not fully independent. No person has checked the copies against the images.
- Hashes are local only (`verification/GEL.txt`), with no outside time stamp.
- Protocol, measuring programs and copies are in French or carry French comments. The protocol covers three pieces tried together; each has its own folder.
- The copyists saw number and syllable on the same image; the second copyist of the six pages took the clear text from the glosses, so it is not a separate reading.

## Second copy of the clear text

One of the two copyists of the six pages had taken the clear text from the glosses, so a new agent copied the clear text alone (syllables and clear words, no numbers) on all seven pages, without seeing any other copy: `verification/copies/g1-clair-seul.txt`. It differs from the transcription in **56 places** out of about 1,190 units, marks of doubt and spelling included. The 19 questions on this sheet, together with those on the two pieces of 1798, went to a third reader, who was given the variants but not whose they were. For the three pieces: 38 answers, 12 sure, 25 probable, 1 undecided (`verification/copies/troisieme-lecteur-reponses.txt`). This changed the key (21 *k*, not *t*; 153 *ke*) and about twenty words of the joined text. **The separation is not complete**: the numbers are on the same image, and both the new copyist and the third reader say that some of them may have weighed on a few readings. The scores above were declared before this check and are unchanged; nothing was measured again.

`docs/_check_reading.py` rates this text **"marginal" (0.472: 25 of 53 sentences come out clean)**: the German of 1723 is abbreviated and tangled, the syllables are joined by us, and holes remain.

## Prior art (23 Dec 2026)

No key and no edition found. Searched: this repository, its pull requests and issues; catalogue row 582 (Bavarian envoy in Vienna, 1730-1735, Gesandtschaft Wien 201 and 215) has another, much larger code; DECODE, public search: one record for "Mirandola" (Madrid, 1517), only Saxon ones for "Gesandtschaft". **Not done:** editions and studies of the Bavarian-Austrian treaty talks of 1722-1723, Cryptiana.

## Remaining gaps

- 45 values of grade B and the gaps of the table - blocker: workable; other letters of 1721-1725 in the legation's files may use this key, not looked at.
- Six numbers without syllables, image 103 right, lines 12-13 - blocker: workable; underlined with dashes, perhaps cancelled.

## Escalation

- [x] siblings: fourteen more folders use this code, 1719 to 1726; see the page [moermann1726](https://cyphersolver.com/moermann1726.html).
- [x] clear-pages: the syllables stand above the numbers on the letter itself.
- [x] known-keys: catalogue row 582 (Bavarian envoy in Vienna, 1730-1735) has another, larger code.
- [x] print: 26 Dec 2026. DECODE public search, Cryptiana (German page, Habsburg page, code index) and the AI register of HCPortal: nothing on this letter or its code. Not seen: a study of the Bavarian-Austrian talks of 1722-1723.
- [n/a] key-rebuild: the key comes from the clear text.
- [n/a] retry: the text is known.

## Files

`transcription/p101-104.txt`, `reading/`, `key.tsv` (final key, no score of its own), `verification/` (protocol, hashes, all copies, tested key `cle-C.tsv`, programs, result `MESURE-C.txt`).
