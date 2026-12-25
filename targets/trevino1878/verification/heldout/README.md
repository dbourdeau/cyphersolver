# Held-out test, 23 December 2026

The folder keeps the working files as they were hashed (French names and protocols). Local times are in each `HEURE.txt`. The freeze was
not posted on #1023, so the order rests on our own files.

| Step | Files | What |
|---|---|---|
| 1 | `gel1/`, `GEL-1.sha256` | Key 1 (table of `trevino1878` plus values from the clear/cipher pairs f. 1-2, 14-15, 19-20, 21-22 of file 9922) and protocol, before the test telegrams were opened |
| 2 | `gel2/`, `GEL-2.sha256` | Cipher of f. 29 and f. 34, transcribed and hashed before the clear texts f. 28 and f. 33 were opened |
| 3 | `mesure/MESURE-1.txt` | Result for Treviño |
| 4 | `cible1/`, `GEL-3.sha256` | Transcription of 9922 f. 16, hashed before decoding |
| 5 | `gel4/`, `GEL-4.sha256` | Key 2 (key 1 plus the pair f. 2-3 of file 9919: 20 f, 23 j, 28 ll, 32 q) and protocol 2 |
| 6 | `gel5/`, `GEL-5.sha256` | Cipher of 9919 f. 13, hashed before the clear f. 12 was opened |
| 7 | `mesure/MESURE-2.txt` | Result for Naranjo |
| 8 | `cible2/`, `GEL-6.sha256` | Transcriptions of 9919 f. 4 and f. 18-19 |

**Measure.** Longest common subsequence between the decode and the period clear text, over the longer of the two. Controls: 200 keys with the
same values shuffled, seed 1878. **Bar, fixed before:** at least 0.85, and at least 0.25 above the best control.

| Held-out text | Numbers | Without a value | Score | Best control | Mean control |
|---|---|---|---|---|---|
| Treviño, 9922 f. 29 and 34, key 1 | 747 | 9 | **0.910** | 0.360 | 0.323 |
| f. 29 alone | 406 | 4 | 0.942 | 0.366 | 0.321 |
| f. 34 alone | 341 | 5 | 0.857 | 0.359 | 0.313 |
| Naranjo, 9919 f. 13, key 2 | 237 | 2 | **0.937** | 0.353 | 0.293 |
| the same, key 1 | 237 | 7 | 0.921 | 0.350 | 0.301 |

Both pass. Not part of the protocol: the table first published in this folder, alone, gives 0.842 on the 747 numbers (best control 0.379), with
71 numbers it does not know. In the training pairs (1,222 letters) no value contradicts it. Values 25, 35 and 73 do not occur in the pairs.

**Descriptive only**, share of letters in dictionary words on the three added telegrams, against 200 shuffled keys: 9922-16 0.943 (0.645),
9919-04 0.956 (0.720), 9919-18 0.907 (0.638). The word list, `lexicon_es_v1.txt`, is named in one manifest but is not copied here:
`shasum -c` reports it as missing. It is the file of that name in `targets/diezgutierrez1878/`.

**Second copy of the period clear texts.** After the measurement another Claude agent transcribed the eight clear texts used here (9919 f. 1 and 12; 9922 f. 1, 14, 19, 21, 28 and 33) in full from the images,
without the first copy or the cipher (`second_copy/`, in French headers). On the 432 cipher words the two copies
differ twice: *creses* (9922 f. 1, first copy *creces*) and *hallan* (9919 f. 12, first copy *hayan*). The image gives the second copy right both
times. One more word, *urañado* or similar (9922 f. 19), is a hole in the second copy. The check also showed that one pair was wrongly aligned (9919 f. 2: `18 12`
is the *de* of *de Lampasos*, not *se*). With all this corrected no value of the key changes. Treviño stays at 0.910; Naranjo goes from 0.937 to 0.933
(best control 0.357) with key 2, and from 0.921 to 0.916 with key 1. The hashed files were left as they were; the corrected ones are in `second_copy/`.

**Limits.** The clear texts are the Ministry's working copies and sometimes
differ from the cipher in wording, which lowers the score.

Run: `python3 outils/measure_pair.py gel1/key_frozen.tsv mesure/both_cipher.txt mesure/both_clair.txt 200 1878`.
