# Elector Max Emanuel to his envoy in Vienna, 12 February 1723, on Mirandola and Concordia (BayHStA, Gesandtschaft Wien 144): deciphered at the time; key rebuilt and tested

Status: **already known in clear; nothing is deciphered here**. The syllables stand above the numbers, in a hand of the time. What is new is the key, taken from six pages and **tested on the seventh: 103 of 114**.

Contributed by Brice Dudout, with Claude agents. No person has checked the copies against the images.

## Document

Bayerisches Hauptstaatsarchiv (BayHStA), München, **Gesandtschaft Wien 144**: https://www.gda.bayern.de/mets/05bdcaf4-4c67-4169-9f56-f716bbc86203 . Images **101 right to 104 right**, seven pages, dated Munich, 12 February 1723. The envoy is addressed only as "Wohlgebohrner, Lieber getreuer" and we do not name him.

Terms of use: the Bavarian State Archives put their digitised items under CC0 or the Public Domain Mark and ask for archive and shelfmark (https://www.gda.bayern.de/en/footer/nutzungsbedingungen/, read 23 Dec 2026). They say nothing about AI analysis or text mining. No image is copied here.

## What it says

See `reading/p101-104_en.md`: Bavaria's expectancy to Mirandola and Concordia in the treaty being negotiated in Vienna. The joined text, `reading/p101-104.md`, was made once, by one agent, from two copies.

## The cipher

A syllabary in **alphabetical order**. Two series of letters (10 *a*, 11 *b*, 12 *c*, 13 *d*, 15 *e*, 16 *f* ... and 50 *m*, 51 *n*, 60 *s*, 75 *t*, 82 *z*), syllables beginning with a consonant (106 *be*, 107 *bi*, 110 *bu* ... 232 *we*, 233 *wi*, 252 *zu*), syllables beginning with a vowel (260 *al* ... 338 *us*), then words (352 *auf* ... 625 *herzog*, 813 *modena*, 1011 *römreich*, 1162 *wer*). 670 is an abbreviation read *JKM*, Ihre Kaiserliche Majestät; the copies differ on it and it was settled on the image after the test (grade C).

`key.tsv`: 112 values of grade A (same syllable in both copies in at least two places and two thirds of them), 45 of grade B. The program knew nothing of the alphabetical order, so the order is a check of its own; it also shows where the missing numbers should fall. No missing value is filled in here.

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

## Prior art (23 Dec 2026)

No key and no edition found. Searched: this repository, its pull requests and issues; catalogue row 582 (Bavarian envoy in Vienna, 1730-1735, Gesandtschaft Wien 201 and 215) has another, much larger code; DECODE, public search: one record for "Mirandola" (Madrid, 1517), only Saxon ones for "Gesandtschaft". **Not done:** editions and studies of the Bavarian-Austrian treaty talks of 1722-1723, Cryptiana.

## Files

`transcription/p101-104.txt`, `reading/`, `key.tsv` (final key, no score of its own), `verification/` (protocol, hashes, all copies, tested key `cle-C.tsv`, programs, result `MESURE-C.txt`).
