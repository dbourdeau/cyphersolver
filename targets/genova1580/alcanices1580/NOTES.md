# alcanices1580: the Marquis of Alcañices, Rome, to Philip II, 3 October 1580

> Moved on 31 December 2026 from `targets/alcanices1580` into `targets/genova1580/alcanices1580` (one key, one entry: the key rebuilt here is Cp.30). The entry in force, with its profile and page, is [`targets/genova1580`](../NOTES.md). The profile of this folder as it stood is kept as `profile_before_merge.json`.

Status: already solved. The decipherment of the time lies beside the letter; new here are the key and the system.
Found by Carlos Ortega (coforfe), with Claude (issue #4779, 28 December 2026), CC BY 4.0. Method: key recovered based on adjacent plaintext.
Catalogue: none.

[Signs](transcription.txt) · [key](key.tsv) · [script](decode.py) · [key output](decryption.txt) · [decipherment of the time](period_text.txt) · [Spanish](reading.md) · [English](translation.md)

## The letter

Madrid, Biblioteca Nacional de España, MSS/18181 (letters of several people to Philip II, 1579-1583), ff. 36-39. Signed by Álvaro de Borja, Marquis of Alcañices. The date is Rome, 3 October 1580, in the letter itself (a single figure 3 with a long top stroke) and in the endorsement, which adds: received at Badajoz on 6 November. The contributor looked at the date again on 29 December 2026; the review did not see the scan.

| leaf | what | image |
|---|---|---|
| f. 36r | clear text only | [40, right](https://bnedigital.bne.es/bd/es/viewer?id=832ffed6-ebf2-4973-a27b-f1d34f5f0153&page=40) |
| f. 36v | 25 lines of cipher | [41, left](https://bnedigital.bne.es/bd/es/viewer?id=832ffed6-ebf2-4973-a27b-f1d34f5f0153&page=41) |
| f. 38r | 22 lines of cipher, closed with a mark | [42, right](https://bnedigital.bne.es/bd/es/viewer?id=832ffed6-ebf2-4973-a27b-f1d34f5f0153&page=42) |
| ff. 37r-37v | a loose sheet with the decipherment of the time of both blocks, closed with the same mark | 41, right, and 42, left |
| f. 38v | clear text, date and signature | [43, left](https://bnedigital.bne.es/bd/es/viewer?id=832ffed6-ebf2-4973-a27b-f1d34f5f0153&page=43) |

The clear parts of the letter were not transcribed in full. By the contributor’s report (issue #4779, 29 December 2026), f. 36r thanks the king for his letter of 30 August with the news of the victory of Lisbon and ends "...como cosa hecha de su mano,". The cipher begins at the top of f. 36v, so *Acerca ... del sentimiento* is the first thing in cipher. After it f. 38v goes on in clear: "y a darle la obediencia y cuenta del estado de los negocios que estavan a su cargo...". The figures seen at the top of f. 36r and under the date on f. 38v are ink from the other side of the leaf, not more cipher; so are the marks between the lines on images 41 to 43.

## What it says

The feeling about the treatment of the legate, and the jurisdictions. A proposal of the Dean of Calahorra, about which Alcañices wrote to the Viceroy of Naples; he does not want to ask through the Cardinal of Como, because the Pope might deny it. Giacomo Boncompagni told the Pope that it was a good time to persuade Philip II to an expedition to England and to offer him the subsidy. The Pope answered that Philip, now King of Portugal, would not need so much help.

## The key

A group is a syllable of up to three parts:

- the number is the first consonant: 6 d, 7 c, 8 b, 15 l, 16 m, 17 n, 20 p, 21 qu, 22 r, 23 s, 24 t, 25 v, 29 z, 33 fr, 34 gr, 35 pr or pl, 36 tr;
- the mark after it is the vowel: cross a, dot e, loop i, tail o;
- the mark above is the last consonant: angle n, v r, bar s, slanted stroke l.

Numbers alone are vowels (3 and 4 e, 9 and 10 a, 18 o, 28 i). Whole words have a raised cross or letters: 62\* *resolución*, 72\* *Portugal*, 76\* *satisfación*, 137\* *virrey*, 89 *cardenal*, *bana* *Ingalaterra*. Example: 36+ 24+ 16b 4^ 24e = *tra ta mi en to*.

`key.tsv` has 175 different groups; 19 of them (35 of 705 in the text) have no value. Each word sign stands once or twice, so its value rests on the clear text at one place. The key of Zúñiga's letter of 1573 ([zuniga1573](../../zuniga1573/NOTES.md)) is built in a similar way but is another key; the contributor's key of another letter from Rome of 1573 (issue #4171) does not read this one either.

## Tests

Made by the contributor, with the predictions saved first; not made again in the review:

- The key from three of the four paragraphs gives 0.595 of the letters of the fourth; with the parts of the key shuffled, 0.165 (99th percentile). Threshold 0.562.
- The key of 1573, unchanged: 0.074; shuffled tables 0.085.

`python decode.py --check` (review): the full key gives 298 of the 408 words of the decipherment exactly (73.0%) and 1,367 of 1,560 letters (87.6%). This is not a test, because the key was made from this text. Most of the other words are words with a sign of their own (*Vuestra Magestad, Su Santidad, agora, aunque*), or have one letter or syllable different.

## What was checked

- The review built the key table again from the contributor's edition and ran it over the transcription; it gives the text above.
- **Not compared with the scan**: the library's viewer did not open for a script. One reader (a model) made both transcriptions; the signs were copied before the decipherment was read.
- No person has checked the signs, the text or the translation.

## Prior work

No earlier edition found by the contributor. Not searched in the review: the literature on the "enterprise of England" and on Alcañices's mission, DECODE.

## Transcription doubts

- 28 groups with a question mark in `transcription.txt`, among them 141 (*ju*), 167 (*mu*) and 231 (*su*) - read: as given; checked: image, decode (by the contributor)
- decipherment: four words not legible, *illmo* and *afirma* doubtful - read: as given; checked: image (by the contributor)

## Remaining gaps

- 19 groups without a value - blocker: no-key-material (most stand once, where the old text has nothing that fits)
- six words of the decipherment - blocker: illegible (ink from the other side)

## Escalation

- [x] siblings: no other letter in this key is known; the other letters of the volume were not looked at one by one
- [x] clear-pages: the decipherment of the time on ff. 37r-37v
- [x] known-keys: the contributor's key of 1573 does not fit
- [x] print: none found by the contributor
- [x] key-rebuild: from the two blocks and their clear text
- [x] retry: not needed; the text is known
