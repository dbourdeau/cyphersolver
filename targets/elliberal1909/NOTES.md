# elliberal1909: the notices of H. de A. in El Liberal, Madrid, September to December 1909

Status: **read in part** (149 of 184 cipher words, 81.0%, strict count; 13 notices, six of them read)
Key state: recovered

Not in the catalogue before issue #5438. Biblioteca Nacional de España, Hemeroteca Digital, *El Liberal* (Madrid), 14 September to 30 December 1909, p. 4 or 6; the links are in profile.json (CC BY 4.0). One notice, 15 December, is signed *H. de A.* That one person wrote all thirteen is inferred from the key and the newspaper. The page is docs/elliberal1908.html, with the notices of H. de S.

Method: key recovered from ciphertext-only (the vowels are those of the notices of H. de S.).

## The key

5 4 3 2 1 are a e i o u, as in the notices of H. de S. (targets/elliberal1908). 6 c, 7 r, 8 l, 9 m, (1) n and ñ, 1¦2 t. The last is the printer's fraction ½. All other letters stay as they are. The spaces inside the cipher fall anywhere: `s4p5757 1¦2 41 (1) 9294 (1) 1¦2 2` is *separarte un momento*. In the four notices of September and on 4 October many words run backwards, as with H. de S.: `272d5` is *adoro*. The sentences run forwards. The writer leaves out the silent h (elado, oi, ambriento, ombre).

## Count

| Notice | Cipher words | Holes | Sure | State |
|---|---|---|---|---|
| 14 September 1909 | 10 | 2 | 80.0% | read (short-text floor) |
| 19 September 1909 | 12 | 3 | 75.0% | read in part |
| 26 September 1909 | 15 | 4 | 73.3% | read in part |
| 30 September 1909 | 16 | 4 | 75.0% | read in part |
| 4 October 1909 | 23 | 2 | 91.3% | read (short-text floor) |
| 20 October 1909 | 3 | 1 | 66.7% | read (short-text floor) |
| 23 October 1909 | 12 | 4 | 66.7% | read in part |
| 26 November 1909 | 12 | 0 | 100.0% | read |
| 15 December 1909 | 13 | 2 | 84.6% | read (short-text floor) |
| 18 December 1909 | 20 | 5 | 75.0% | read in part |
| 19 December 1909 | 10 | 1 | 90.0% | read (short-text floor) |
| 24 December 1909 | 12 | 4 | 66.7% | read in part |
| 30 December 1909 | 26 | 3 | 88.5% | read in part |

`python decode.py count` prints the count and writes words.tsv.

## Checked in the review (30 December 2026)

- All thirteen clippings (the contributor's, from the BNE viewer) against the copy.
- Words that the contributor had left open or read another way:
  - 4 October, `272d?5`: oroda, *adoro* (the issue has "ormaa", from `27955`). The d has a broken stem.
  - 26 September, `s53b4?d`: saibed, *debías* (the issue has `s53b1d`, unread).
  - 30 September, `s4?(1)26?8?5b`: senoclab, *balcones* (the contributor had thought of it), and `2s?23b57`: osoibar, *rabioso*.
  - 19 September, `4s1¦25b5s?`: *estabas* (the issue has *estaba*).
  - 18 December, "verdad ó M": the ó is a clear letter with its accent, not a 6.
  - 24 December, the sign after "salí de" looks more like a clear S than a 3. S is a place in the notices of 23 October and of H. de S. Left open.
  - 30 December, `1 (1) 9294(1) 1¦2 58`: the last o of *momento* is missing in print; counted as a hole.
- `docs/_replay.py`: reproduces, every difference marked.
- Not checked: the contributor's tests with random keys. No person has checked the readings.

## Transcription doubts

- 09-14.6 fifth sign of the last group - read: 8; checked: image, decode; 6 is needed (caricias)
- 09-19.1 `5b5s?` - read: s; checked: image, decode; the last sign could be an e
- 09-19.2 `9?375s` - read: 9; checked: image, decode; it could be a 0
- 09-19.2-3 `5b5?(1)5?` - read: 5; checked: image, decode; the issue has 6
- 09-26.3 `s53b4?d` - read: 4; checked: image, decode; the issue has 1
- 09-30.1 `562h?6` - read: h; checked: image (contributor), decode; it could be a b
- 09-30.3 `s4?(1)26?8?5b` - read: 4, 6, 8; checked: image, decode; the type is broken, and the word helped to choose
- 09-30.3 `272d5?` - read: 5; checked: image, decode; the issue has 6
- 09-30.4 `2s?23b57` - read: s; checked: image, decode; a low sign, the issue has 8
- 10-04.5 `272d?5` - read: d; checked: image, decode; broken stem
- 10-20.2 `62(1)?` - read: (1); checked: image, decode; the sign in the brackets is broken
- 10-23.1 `s5?8?37` - read: 5, 8; checked: image, decode; the issue has 6; the third sign could be a 3
- 10-23.3 `475?d2` - read: 5; checked: image, decode; the issue has 6
- 10-23.3 `3735?5s` - read: 5; checked: image, decode; the issue has 6
- 10-23.4 `3?` - read: 3; checked: image (contributor), decode
- 12-15.4 `d4 6?` - read: 6; checked: image, decode; it could be a 5, which is needed
- 12-18.1 `58?` - read: 8; checked: image, decode; it could be a 5
- 12-18.4 `1¦2 6?` - read: 6; checked: image, decode; 5 is needed
- 12-24.2 `3?` - read: 3; checked: image, decode; perhaps a clear S
- 12-24.4 `5?` - read: 5; checked: image, decode; the issue has 6
- 12-30.9 `73tb375?` - read: 5; checked: image (contributor), decode

## Remaining gaps

- 15 words with a sign that cannot be told in the clipping, most often 5 against 6 - blocker: illegible; another copy of the newspaper is needed
- 14 misprints that were corrected, such as shnora for señora - blocker: illegible; the word is clear from the sentence, but the printed sign is another
- 6 groups that are not explained: abana, antonis, vusuclo, ritbira, tristín, and the sign after "salí de" - blocker: open-codes; each stands once

## Escalation

- [x] siblings: the notices of H. de S. gave the vowels; September to December 1909 was searched by the contributor. The BNE has no El Liberal for January to March 1910.
- [x] clear-pages: most notices are partly in clear.
- [x] known-keys: the keys of the other notices of the Madrid press are different.
- [x] print: two web searches by the contributor.
- [x] key-rebuild: all eleven signs have a value.
- [x] retry: every open word was looked at again in the clippings in the review.

## Credit

Carlos Ortega (coforfe), with Claude: find, copy, key, readings and translation (issue #5438, https://github.com/coforfe/anuncios-en-clave, texts CC BY 4.0). Five words, the comparison with the clippings and the strict count: the review (AI agent).
