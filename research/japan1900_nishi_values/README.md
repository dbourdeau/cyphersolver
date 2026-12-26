# Japanese legation, Peking 1900: telegram No. 44 matched with its clear copy, and 29 more values for George Lasry's code

Two enciphered telegrams from Nishi, Japanese minister in Peking, to Aoki, foreign minister in Tokyo. George Lasry has read parts of both.

- **8 June 1900** (image 611): this is **No. 44**. Its English clear copy is in the Japanese diplomatic archives. All 34 code words now have a meaning, 22 of them new.
- **4 June 1900** (image 597): seven new values, in one passage. The rest is not read, and no clear copy was found.

The clear copy of No. 44 already existed, so this is not a first reading of its text.

## Credit and sources

- **George Lasry**, The WWI Cipher Repository: transcriptions, the reconstruction of the code and 362 values. His pages: [4 June, image 597](https://www.ww1ciphers.com/message/paaa-rz201-18497-img597), [8 June, image 611](https://www.ww1ciphers.com/message/paaa-rz201-18497-img611), [the code](https://www.ww1ciphers.com/code/japanese-legation-1900). Originals: Politisches Archiv des Auswärtigen Amts, RZ 201/18497. We worked from his transcriptions and have not seen the originals. **His pages are linked, not copied.**
- **Diplomatic Archives of the Ministry of Foreign Affairs of Japan**, online at JACAR (Japan Center for Asian Historical Records): No. 44 in B02031926400, reel A-0817, frame 0095; the supporting telegrams in B02031941800, reel A-0824.

## Method

The code has one part, in reversed order: code words rise from A to Z while the English words fall from Z to A. Numbers and some places stand in sections of their own. Two known neighbours therefore set an alphabetical gap for each unknown word.

## No. 44, 8 June 1900

Sent 8.35 p.m., received 9 June 1.20 p.m., arrival No. 576, 37 words, like the enciphered form:

> 44. [Consul in Tientsin] reports that the situation at Tientsin is getting critical and suggests to call more ships. In view of uncertain state and growing anxiety here, I support the view and ask for more cruisers capable of landing 300 men in case of necessity. Nissi

The consul's title is in Japanese characters in the copy. The other 32 code words follow the text one by one, without a gap or a leftover.

### Blind test

Eleven values had been proposed from the gaps and the sentence alone. They were hashed, with their places, the criteria and the controls, before the copy was opened. *Tientsin*, *getting* and *critical* were also in the first commit of this folder.

| | Result | Best of 200 controls |
|---|---|---|
| Predicted words found, exact, in the right part of the text | **11 of 11** | 4 (random words from the same gaps); 6 (shuffled text) |
| Alignment score of the copy with the enciphered telegram | **207.4** | 99.2 (same words shuffled); 60.4 (random words) |

The eleven: *reports, Tientsin, getting, critical, suggests, more, ships, uncertain, growing, here, men*. For two of them a second choice had been allowed beforehand (*unexpected*, *great*); the copy has the first choice each time.

The other values of No. 44 were taken from the copy afterwards.

## 4 June 1900

George Lasry has *persons missed 3* and *and*. The new values complete the passage:

> **Seven** persons missed, 3 **French**, **1 Italian**, **rest Belgians** and **Swiss**

Aoki's telegram No. 38 to Komura, St Petersburg, 8 June 1900 (frame 0359), on the railway engineers attacked on their way to Tientsin: "the whereabouts of the remaining seven, consisting of 3 French, 1 Italian and certain Swiss and Belgians are still unknown".

Of the 43,680 ordered sets of four taken from a list of 16 nationalities, 2 fit the four gaps: French, Italian, Belgians, Swiss, and the same with Swedish for the last. `check_order.py` reruns this count.

## Reservations

- **The seven values of 4 June are not confirmed by No. 44**: the two telegrams share almost no code words. The match with the nationalities was also seen before the count was set up, so the count says how rare it is; it is not a blind test.
- **`ditative`, *support*, is out of order.** The code puts it between *state* and *station*. A spelling such as `dilative` would fall in the right place, between *suggests* and *suspended*. The original form should be checked; we have not seen it.
- `alicientes` is 300 in the copy, yet stands before the code words for 1 and 3. The order of the number section is not understood, so the 1 of 4 June rests on the sense.
- *Belgians* could also be *Belgium*: George Lasry already has another code word for *Belgian*, just after this one.
- Small words (*that, at, is, of*) are often not coded. Where the copy has more words than code words, the split is ours.
- The JACAR texts were transcribed once, by eye, by an AI agent. The hashes were kept locally, not published.

## What failed before

Nishi's No. 45 (8 June, 9.45 p.m., 144 words) and No. 46 were tried against image 611, and a copy numbered 39 of 1 June against image 597. None passed the same alignment test.

## Files

- `key_values.tsv`: the 29 values, with gap, grade and support.
- `check_order.py`: checks each value against its gap and reruns the count of nationalities.

**Next:** a clear copy of the telegram of 4 June (44 words) or of No. 42 (5 June) would test the remaining values.
