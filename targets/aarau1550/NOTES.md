# Words in shifted letters in a Muri recipe book, Aarau, MsMurQ 12

Status: read. 84 of 87 cipher words (96.6%).
Key state: recovered.

Not in the catalogue; sent as a new cipher with its solution by Jacob Houtrouw (issue #3653, 24 Dec 2026, 22:04 UTC).

Aarau, Aargauer Kantonsbibliothek, [MsMurQ 12, ff. 63v-68r](https://www.e-codices.unifr.ch/en/kba/MurQ0012/63v): 26 household recipes and party tricks, added in the 16th century to a 15th-century recipe book from Muri Abbey. The first are in German, the rest in Latin. Single words are in cipher.

## The key

The alphabet is shifted by one letter. Key 1 takes the letter before the one meant (a for b), key 2 the letter after (b for a). i and j are one letter, u and v too. From the second recipe of f. 64v on, key 1 alone is used. A few words mix the two (`words.tsv`).

## How it was read

On f. 63v the scribe wrote *böllen Safft* in clear above the cipher words *cfmmfo tbgv*. The contributor fixed the keys on ff. 63v-64v, time-stamped them and then opened ff. 65r-68r: 43 of the 46 longer words there come out letter for letter (as reported).

## Count and checks

- `python decode.py --check`: 87 words, 3 holes, 8 words with slips of the scribe. The issue counts two holes; we also count *de[c]ol[l]a*, where two letters are supplied.
- We compared ff. 65r and 66v with the images: the 12 cipher words agree.
- Outside support, as reported: Pliny, *Natural History* 30.145, has owl's eggs in wine for three days against drunkenness, as on f. 65r.
- Statistical test (`docs/_validate.py`, model la-letters): pass. The key scores -2.558 a letter; 200 random keys average -6.815, and the best key fitted to shuffled signs reaches -3.91.

## Who read it before

The Voynich Ninja forum has a [thread](https://www.voynich.ninja/thread-3035.html) of 5 January 2020 that asks for decryptions of this cipher. Its replies are for members only. Neither the contributor nor we have seen them, so we cannot say that this is the first reading.

## Transcription doubts

- c and r, about 11 letters - read: as in transcription.txt; checked: image (contributor), decode; the two look alike in this hand
- no. 37, noctuę - read: mnbstd,; checked: image, decode; smudged
- nos. 19, 23, 25 and 40 - read: as given; checked: image (contributor), decode; blotted or smudged

## Remaining gaps

- no. 13, f. 64r, a struck false start - blocker: too-short
- no. 41, f. 65v, de[c]ol[l]a - blocker: too-short; two letters not written
- no. 55, f. 66v, *mouenkrut* - blocker: too-short; the letters are clear, the plant is not identified

## Escalation

- [x] siblings: the rest of the volume was not searched (contributor)
- [x] clear-pages: the clear words on f. 63v
- [n/a] known-keys: the key is a plain shift
- [x] print: the library description of 2005 gives no reading; the forum thread is closed to us
- [x] key-rebuild: every letter has a value under both keys
- [x] retry: mouenkrut was tried against names of lovage without a result

## Provenance and licence

Jacob Houtrouw (writes as Jake Tschakka) with Claude Opus 5.6. The transcription, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3653. This does not cover the pictures (e-codices, CC0); none are in this folder. No person has compared the signs with the images.
