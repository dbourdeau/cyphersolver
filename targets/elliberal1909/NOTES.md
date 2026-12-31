# elliberal1909: the notices of H. de A. in El Liberal, Madrid, September 1909 to September 1910

Status: **read in part** (365 of 433 cipher words, 84.3%, strict count, in 32 notices, 19 of them read; four more notices are decoded, not read; all 36 notices: 387 of 479, 80.8%)
Key state: recovered

Not in the catalogue before issue #5438. Thirteen notices came in on 30 December 2026, 23 more on 31 December (22 of issue #5438, one of issue #5661). The library has no issues of January to March 1910 online (contributor). Biblioteca Nacional de España, Hemeroteca Digital, *El Liberal* (Madrid), 14 September 1909 to 16 September 1910, p. 4, 5 or 6; the links are in profile.json (CC BY 4.0). One notice, 15 December, is signed *H. de A.* That one person wrote all thirty-six is inferred from the key and the newspaper. The page is docs/elliberal1908.html, with the notices of H. de S.

Method: key recovered from ciphertext-only (the vowels are those of the notices of H. de S.).

## The key

5 4 3 2 1 are a e i o u, as in the notices of H. de S. (targets/elliberal1908). 6 c, 7 r, 8 l, 9 m, (1) n and ñ, 1¦2 t. The last is the printer's fraction ½. All other letters stay as they are. The spaces inside the cipher fall anywhere: `s4p5757 1¦2 41 (1) 9294 (1) 1¦2 2` is *separarte un momento*. In the four notices of September and on 4 October many words run backwards, as with H. de S.: `272d5` is *adoro*. The sentences run forwards. The writer leaves out the silent h (elado, oi, ambriento, ombre).

From April 1910 the consonants changed: (9) n, (7) s, (2) d, (6) c, and the bare 6 is b, also for v (`635` in *tranbia*, `563471¦22(7)` *abiertos*). 5 4 3 2 1, 7 8 9 and 1¦2 stay. key.tsv has a column for each year. The contributor saw this in the notices of May and noted that two 6s of April, which he had taken as misprints, are b or v too (*sabes* on 24 April, *va a* on 30 April). All words of 1910 run forwards.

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
| 10 November 1909 | 14 | 4 | 71.4% | read in part |
| 22 November 1909 | 2 | 1 | 50.0% | read (short-text floor) |
| 26 November 1909 | 12 | 0 | 100.0% | read |
| 5 December 1909 | 8 | 1 | 87.5% | read (short-text floor) |
| 14 December 1909 | 11 | 3 | 72.7% | read in part |
| 15 December 1909 | 13 | 2 | 84.6% | read (short-text floor) |
| 18 December 1909 | 20 | 5 | 75.0% | read in part |
| 19 December 1909 | 10 | 1 | 90.0% | read (short-text floor) |
| 24 December 1909 | 12 | 4 | 66.7% | read in part |
| 28 December 1909 | 12 | 5 | 58.3% | decoded, not read |
| 30 December 1909 | 26 | 3 | 88.5% | read in part |
| 31 December 1909 | 21 | 2 | 90.5% | read (short-text floor) |
| 3 April 1910 | 9 | 1 | 88.9% | read (short-text floor) |
| 17 April 1910 | 6 | 1 | 83.3% | read (short-text floor) |
| 22 April 1910 | 7 | 0 | 100.0% | read |
| 24 April 1910 | 6 | 3 | 50.0% | decoded, not read |
| 25 April 1910 | 16 | 11 | 31.2% | decoded, not read |
| 30 April 1910 | 7 | 2 | 71.4% | read (short-text floor) |
| 2 May 1910 | 12 | 5 | 58.3% | decoded, not read |
| 7 May 1910 | 16 | 2 | 87.5% | read (short-text floor) |
| 8 May 1910 | 13 | 3 | 76.9% | read in part |
| 12 May 1910 | 29 | 4 | 86.2% | read in part |
| 24 May 1910 | 15 | 0 | 100.0% | read |
| 2 June 1910 | 19 | 1 | 94.7% | read (short-text floor) |
| 3 June 1910 | 3 | 1 | 66.7% | read (short-text floor) |
| 22 June 1910 | 12 | 0 | 100.0% | read |
| 27 June 1910 | 28 | 4 | 85.7% | read in part |
| 28 June 1910 | 12 | 0 | 100.0% | read |
| 16 September 1910 | 17 | 3 | 82.3% | read in part |

`python decode.py count` prints the count and writes words.tsv. A notice under 60% with more than two holes is "decoded, not read" and stays out of the total (4 notices, 22 of 46 words). In the reading, `[la*] [piel*] [un*]` of 10 November fit the key, but their sense is not clear, so they are holes.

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

## Checked in the review (31 December 2026)

- The clippings of the 23 new notices (contributor's, from the BNE viewer) against the copy, enlarged three to eight times. The BNE pages were not opened.
- The contributor looked at six doubtful places of 1909 on the page images (issue #5438, 31 December): *adoro* (4 October), *debías*, *balcones*, *rabioso*, *estabas* and "verdad ó M" agree with the copy here; "salí de S" he calls probable. The type is broken there, so the count of the first thirteen notices was left as it was.
- Words that the contributor had left open or read another way:
  - 8 May, `94?62358(6)59p2`: *me voy al campo* (the issue has `9162358 (6) 69 p2`, "muboial [...]"). The second sign is a broken 4 or 1.
  - 7 May, `92?(2)2(7)`: *modos*, "de buenos modos" (the issue has `93 (2) 2 (7)`, "midos").
  - 2 May, `672?(9)(6)5`: *bronca*, a row (the issue has `673 (9) (6) 5`, "brinca").
  - 12 May, `4(7)4(7)565(2)2`: *ese sábado*, with no misprint (the issue has *este sábado* with a missing sign); `(6)13(2)?5(2)2`: *cuidado*.
  - 25 April: *adoro, rica* and, after "En el campo", *y solo*. The rest of the notice stays open.
  - 28 December, `6375 935`: *cara mía* needs one wrong sign, *rica mía* (the issue) two. Counted as a hole.
  - 22 November, `5?657`: the first sign can be a 5, so *una carta* needs no correction; counted as a doubtful sign.
  - 27 June, `376? {S} p27 586 6?(9)39?4(7)`: *ir a S por albañiles* (unread in the issue). *ir* and *por* are sure, *a* and *albañiles* are holes.
  - 16 September, line 1: *Roca sigue visitando* (unread in the issue); `(6)292` and `(6)2(9)`: *como*, *con* with no misprint (the issue reads (8) for (6)). Only the clipping was seen; the last sign of line 1 is cut at its edge.
- 14 December 1909 has the number of an identity card in clear. It is not copied here.
- `docs/_replay.py`: reproduces, every difference marked.
- Not checked: the contributor's tests with random keys (April, May, June, September 1910).
- Four more notices of October 1910 (nos. 95-98 in the contributor's repository) were not in the issues and are not in this folder.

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
- 11-10.3 `481(1)` - read: 8; checked: image, decode; the contributor thinks of 4S1
- 11-22.4 `5?657` - read: 5; checked: image, decode; the issue has 6
- 12-28.2 `48?b3?g21¦2` - read: 8, 3; checked: image, decode; broken type
- 12-28.4 `5?f431¦257 9?482` - read: 5, 9; checked: image, decode; the issue has 6 and no reading of the 9
- 12-28.6 `82?6175` - read: 2; checked: image, decode; broken type
- 12-31.5 `37593s5?` - read: 5; checked: image, decode; the issue has 6
- 12-31.7 `2d5?` - read: 5; checked: image, decode; the issue has 6
- 04-03.3 `743(9)5?` - read: 5; checked: image, decode; the issue has 6
- 04-17.3 `32?` - read: 2; checked: image, decode; blotted
- 04-24.2 `3?5(7)56?4(7)` - read: 3, 6; checked: image, decode; the first sign could be an 8
- 04-25.2 to 04-25.6 - many blotted signs, marked in transcription.txt - read: as given there, each with ?; checked: image, decode
- 04-30.1 `816?` - read: 6; checked: image, decode; it could be a 9 or a 0
- 04-30.3 `6?` - read: 6; checked: image, decode; 5 is needed
- 05-02.1 `g3?` - read: 3; checked: image, decode; it could be a 2
- 05-02.2 `56?5(2)2` - read: 6; checked: image, decode; badly printed
- 05-02.4 `672?` - read: 2; checked: image, decode; the issue has 3
- 05-02.5 `3?` - read: 3; checked: image, decode; it looks like an 8
- 05-07.8 `92?` - read: 2; checked: image, decode; the issue has 3
- 05-08.1 `4?` - read: 4; checked: image, decode; the issue has j
- 05-08.2 `94?` - read: 4; checked: image, decode; the issue has 1
- 05-08.4 `f348?` - read: 8; checked: image, decode; the issue has 3
- 05-12.9 `6347(9)?` - read: (9); checked: image, decode; it could be (3)
- 05-12.12 `(2)?` - read: (2); checked: image, decode; the issue has (7)
- 06-03.2 `386?2` - read: 6; checked: image, decode; a broken 8 is needed
- 06-27.2 `376?`, `6?`, `39?4` - read: 6, 6, 9; checked: image, decode; 5, 5 and 8 are needed
- 09-16.5 `82?(6)175` - read: 82; checked: image, decode; a stray sign stands before it; the issue has 183

## Remaining gaps

- 41 words with a sign that cannot be told in the clipping, most often 5 against 6 or 3 against 8 - blocker: illegible; another copy of the newspaper is needed
- 36 misprints that were corrected, such as shnora for señora - blocker: illegible; the word is clear from the sentence, but the printed sign is another
- 15 words that are not explained or whose sense is not clear: abana, antonis, vusuclo, ritbira, tristín, the sign after "salí de"; la piel un (10 November), three groups of 25 April, asp (12 May), the 2 after "ohi" (2 June), Ob1 2. (16 September) - blocker: open-codes; each stands once

## Escalation

- [x] siblings: the notices of H. de S. gave the vowels; the contributor searched September to December 1909 and April to July and September 1910. The BNE has no El Liberal for January to March 1910.
- [x] clear-pages: most notices are partly in clear.
- [x] known-keys: the keys of the other notices of the Madrid press are different.
- [x] print: two web searches by the contributor.
- [x] key-rebuild: every sign has a value.
- [x] retry: every open word was looked at again in the clippings in the two reviews.

## Credit

Carlos Ortega (coforfe), with Claude: find, copy, key, readings and translation (issue #5438, https://github.com/coforfe/anuncios-en-clave, texts CC BY 4.0). Some words (listed above), the comparison with the clippings and the strict count: the review (AI agent).
