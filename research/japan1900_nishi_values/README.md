# Japanese legation, Peking 1900: ten more values for George Lasry's code

Two enciphered telegrams from Nishi, Japanese minister in Peking, to Aoki, foreign minister in Tokyo, sent on **4 and 8 June 1900**. George Lasry has read parts of both. This folder adds ten values. **Neither telegram is read in full.**

## Credit and sources

- **George Lasry**, The WWI Cipher Repository: transcriptions, the reconstruction of the code and 362 values. His pages: [4 June, image 597](https://www.ww1ciphers.com/message/paaa-rz201-18497-img597), [8 June, image 611](https://www.ww1ciphers.com/message/paaa-rz201-18497-img611), [the code](https://www.ww1ciphers.com/code/japanese-legation-1900). Originals: Politisches Archiv des Auswärtigen Amts, RZ 201/18497. We worked from his transcriptions and have not seen the originals. **His pages are linked, not copied.**
- **Diplomatic Archives of the Ministry of Foreign Affairs of Japan**, online at JACAR (Japan Center for Asian Historical Records), B02031941800, reel A-0824: English texts of other telegrams about the same events.

## Method

The code has one part, in reversed order: code words rise from A to Z while the English words fall from Z to A. Numbers and some places stand in sections of their own. Two known neighbours therefore set an alphabetical gap for each unknown word. The choice inside the gap comes from the sentence and from a text on the same event.

## What is added

**4 June 1900.** George Lasry has *persons missed 3* and *and*. The new values complete the passage:

> **Seven** persons missed, 3 **French**, **1 Italian**, **rest Belgians** and **Swiss**

Aoki's telegram No. 38 to Komura, St Petersburg, 8 June 1900 (frame 0359), on the railway engineers attacked on their way to Tientsin: "the whereabouts of the remaining seven, consisting of 3 French, 1 Italian and certain Swiss and Belgians are still unknown".

**8 June 1900.** George Lasry has *the situation* and *and*:

> the situation **Tientsin getting critical** and ...

The consul in Tientsin to Aoki, 8 June 1900, 8.45 p.m. (frame 0364): "The situation of Tientsin getting serious and critical every day".

The ten values, with the gap and the grade of each, are in `key_values.tsv`.

## Measure

- **Nationalities.** Of the 43,680 ordered sets of four taken from a list of 16 nationalities, 2 fit the four gaps: French, Italian, Belgians, Swiss, and the same with Swedish for the last. Among the 17,495 ordered sets of four unknown units that have a gap in the two telegrams, only this one admits the four nationalities. `check_order.py` reruns the first count.
- **Getting, critical.** Both values, with *Tientsin*, were written down and hashed before the consul's telegram was found. *Critical* was then marked probable and *getting* doubtful. In 2,000 shuffles of the 1,393 words of clear text we had, no sequence of the same pattern (*situation*, *Tientsin*, then a word from each gap) appeared.

The hashes were kept locally, not published.

## Reservations

- The match with the nationalities was seen before the count was set up. The count says how rare it is; it is not a blind test.
- The two JACAR texts are accounts of the same events by other writers, not the clear texts of these telegrams.
- **None of the ten values has been tested on a third telegram.** The two telegrams share almost no code words, so neither can check the other.
- The JACAR texts were transcribed once, by eye, by an AI agent.
- *Belgians* could also be *Belgium*: George Lasry already has another code word for *Belgian*, just after this one.

## What failed

- **Nishi's No. 45** (8 June 1900, 9.45 p.m., 144 words; frames 0361 and 0360) is not the telegram of image 611, which has 37 words. Aligned with it in order, it scores below the best shuffled control.
- Two other clear texts, No. 46 against image 611 and a copy numbered 39 of 1 June against image 597, failed the same test.
- George Lasry gives the number of image 611 as 44 or 45. With 45 excluded, **44** remains. This is a deduction: we did not find a copy of No. 44.

**Next:** a clear text of No. 44 (8 June, 37 words), No. 42 (5 June) or the telegram of 4 June (44 words) would test these values directly.
