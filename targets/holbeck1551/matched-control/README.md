# Holbeck matched control

Source: Elizabeth to the Lord Protector, 21 February, probably 1549, Lansdowne MS 1236, fol. 33, printed in Henry Ellis, *Original Letters Illustrative of English History*, vol. II (1824), pp. 155–158. [Public-domain letter in the Ellis edition](https://luminarium.org/renlit/elizsomerset2.htm).

The control takes the first 270 words of the letter body, from “My Lorde havinge” through the second “for I knowe”, for exactly 1,081 letters. It lowercases the text, drops punctuation, and retains the printed spelling and word boundaries. The key is the frozen Holbeck key, including all its candidate sets. For enciphering this sample, the symbols for a through y in order are:

```text
letters  a b c d e f g h i j k l m n o p q r s t u v w x y
symbols  4 b s D e j 9 h 2 2 r Q w p o y q z D t v v 8 x 2
```

The ambiguous sets remain in the scoring key, and the same 200 permutations (seeds 0–199) are used. Run from `frozen/cle/` with web2 at `/usr/share/dict/words`:

```sh
python3 mesure.py key-FROZEN.json ../../matched-control/ciphertext.txt
```

[FreeBSD web2](https://github.com/freebsd/freebsd-src/blob/main/share/dict/web2), SHA-256 `92165d95d72a67377e80052b1b9c3d63a4ac402ccd71690c89d949e809738238`. The run also reproduced the original page-3 score of 0.6836 and best shuffled key of 0.5014. The enciphered control scores 0.8631, with a best shuffled score of 0.4107, meeting both thresholds. Its spelling and length are matched, while the writer and subject differ. It has exact boundaries and no image-transcription errors. The comparison tests whether the measure can pass this sort of period text under the candidate sets. The original page-3 verdict stays failed and the key remains provisional.
