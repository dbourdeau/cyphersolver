# Frederick V of the Palatinate to Johann Joachim von Rusdorf, The Hague, 18/28 October 1630 (Heidelberg, Urk. Lehmann 593)

Status: read. Seven cipher words: five from the key, two (*van der*) from the name.
Key state: partial. 20 letter numbers and the code 1274 are attested in other letters; 4931 and 4879 are conjectures.

Catalogue 858. Heidelberg University Library, Urk. Lehmann 593 ([scan](https://doi.org/10.11588/diglit.9570)). A French letter in clear with three short runs of cipher, one of them on the verso.

[Signs](transcription.txt) · [key](key.tsv) · [glossed words in Munich](witnesses_bsb.tsv) · [script](decode.py) · [key output](decryption.txt) · [reading](reading.md) · [English](translation.md)

## What the letter says

Frederick V, in exile at The Hague, has received letters from the Capuchin *Alexander d'Ales* by the hands of one *Veecken*. He asks Rusdorf to thank the friar for his offers to speak to the Emperor, but refuses to have his children brought up in another religion. He also thanks *d'Alez* for a small portrait.

## Key

- Letters: a 4 x 6 table (A G N T, B H O U, C I P W, D K Q X, E L R Y, F M S Z) numbered three times, 22-47, 48-71 and 72-95, with 30 and 39 as nulls; 96-100 are extra vowels; 1-21 and 101-115 are nulls.
- Four-figure numbers are words: 1274 *Capucin*.
- The order of the letters is the same as in George Lasry's key for [rusdorff1625](../rusdorff1625/NOTES.md); the numbers are different. [rusdorf1635](../rusdorf1635/NOTES.md) has another key.

## How it was found

Vincent Johansson, with Google Gemini, took the key from letters of 1627-1630 to and from Ludwig Camerarius in Munich (BSB Clm 10375 and Clm 10373), where the deciphered words are written above the numbers. The 25 glossed words listed (183 numbers) all agree with the table. The catalogue had only the recto; the third run is on the verso.

## What was checked

- The review ran the script and repeated the 25 words.
- On the scan of Clm 10375, image 522, the review saw *Henricus*, *Ecken*[berg] and 1274 *Capucinus* over the numbers given. The other glosses were not looked at.
- Our own transcription of the recto (2 November 2026) has the same numbers in the first two runs. The verso and the clear text were not compared with the scan.

No person has checked the numbers or the reading.

## Transcription doubts

- 4931 4879 - read: *van der*, a conjecture; checked: image, decode (by the contributor), transcription (ours of 2 Nov 2026 agrees). Johann van der Veecken was the agent of the Elector of Cologne at The Hague, by the contributor's account. No gloss gives either code.
- recto, last null before 1274 - read: 13, could be 23; checked: image, decode (by the contributor). As 23 it would be a *g* with no sense.

## Prior work

The library describes the letter from its clear text. No decipherment found in this repository or by the contributor (Cuhn 1789, Loen 1725 and Krüner 1876 named). Other editions of Rusdorf's papers were not checked by the review.

## Remaining gaps

- 4931 and 4879 - blocker: no-key-material

## Escalation

- [x] siblings: Clm 10375 and Clm 10373 use the same key; two more places with 4931 and 4879 have no gloss
- [x] clear-pages: the letter is mostly in clear
- [x] known-keys: rusdorff1625 and rusdorf1635 differ
- [x] print: three editions named by the contributor
- [x] key-rebuild: table complete for the letters
- [x] retry: 13 or 23 looked at again by the contributor

## Provenance and licence

Transcription, key and reading: Vincent Johansson (OrjanLax345) with Google Gemini, issue #3944, MIT ([LICENSE](LICENSE)). English translation by the review. Scans: Heidelberg and Munich, public domain, not included.
