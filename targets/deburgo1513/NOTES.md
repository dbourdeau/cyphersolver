# Andrea de Burgo's cipher of 1513-1515: a key from the clear copy of January 1515 (HHStA, RK Maximiliana)

Status: decoded, not read. No write-up.
Key state: partial. 105 rows in `key.tsv`, 97 of them from the clear text of the time that lies beside the cipher in 33-2-29.

Readers who take part in the blind run on 32-1-4 (registry issue #1811) should not open this folder first: it holds values for the same cipher.

## Documents

| Item | AIS ID | What it is | Use here |
|---|---|---|---|
| 33-2-29, Brussels, January 1515 | 4628612 | cipher on views 2-12 and 23, clear copy of the time on views 13-21 | source of the key, and test 1 |
| 32-2-6, Milan, 2 August 1514 | 4622394 | cipher; a clear extract of the time (views 6-10) stops before the end | view 15 for test 2; the end of the cipher (view 16, 15 lines) has no clear text that we have seen |
| 29-3-19, Milan, 14 July 1513 | 4602080 | long cipher passages, no clear copy; faint notes between some lines on views 9, 10, 11 and 12 | the letter we wanted to read |
| 32-2-20, 1514 | 4622408 | cipher with its clear text on the neighbouring views | not worked on |

The archive description names the addressee of 29-3-19 as [Matthäus Lang], not the emperor.

## The cipher

One sign for a letter, many signs for each letter, vowels often left out, and a few signs for syllables and words. It is the system of `../maximiliana1510/key_deburgo.md` (1510-1512), and most values are the same. *alpha*, in plain letters, means the Swiss (32-2-6, view 15, three times against the clear text).

## Tests

Each criterion was written and hashed before its measure, on a local machine and without an outside timestamp. Pass meant a score of at least 0.85 and at least 0.30 above the best of 200 shuffled keys. The score is the share of decoded letters that match the clear text in one alignment.

| Test | Page | Result | Best shuffled key | Verdict |
|---|---|---|---|---|
| 1 | 33-2-29 view 5, 14 lines, same letter as the key | 0.912 (387 letters) | 0.540 | **pass** |
| 2 | 32-2-6 view 15, 20 lines, another letter, August 1514 | 0.834 (511 letters) | 0.546 | **fail**, just under both limits |
| A | 29-3-19 view 4, 10 lines, letter pairs only, no clear text | -2.875 per letter, z 3.2 | -2.949 | **fail**: above all 200 shuffled keys, but z 5 was required |

- In all three the signs were copied by an agent that had neither the key nor the clear text.
- With the second copy of the clear text, test 1 gives 0.920. This run was made later and is not the registered result.
- `key.tsv` changes one value and adds seven after the tests. On the page of test 2 it gives 0.835 (not a test: that page taught us the seven). So the limit there is probably the copy of the signs, not the values. We did not run a further test.
- Departure from our protocol: it said that the 1513 letter would be read only if test A passed. We looked at it all the same, because the notes of the time agree with the key in many places. For this reason `draft_words.md` is a list of proposals, not a reading.

## The clear text was copied twice

Two agents copied 33-2-29 views 14-16 separately. They differ on 58 of about 1,200 words (4.8%), with u and v counted as the same letter; most are endings, short words and abbreviations. View 13, from which the key was built, was read by the key builder and then copied by an agent without the key. All the words used as evidence are on that copy, apart from spelling (*dirrigent*, *accipient*).

## Files

- `key.tsv`: the key, with the source of each value. `tests/key_v1.tsv` and `tests/key_v2.tsv`: the frozen keys of the tests.
- `transcription/`: signs copied by shape (`tests/LEGEND2.md` names the shapes). `clear/`: the copies of the clear text.
- `decryption.txt`: unedited output of `key.tsv`; `decryption_frozen_key.txt`: the same with the key of test 2. Both by `decode.py`.
- `draft_words.md`: word proposals. `tests/`: protocols, scripts, results. `MANIFEST.sha256`: hashes of the files.

## Who read it before

Searched on 27 December 2026: this repository and its open pull requests, Cryptiana's page of unsolved ciphers (nearly all of it), and the web. We found no reading or edition of 29-3-19 or of the end of 32-2-6. DECODE was not consulted; leads 889 and 890 record that a local list of DECODE had no entry. Not checked: the volumes of the *Lettres du roy Louis XII*, Le Glay, and the Innsbruck theses. On view 2 of 32-2-6 and of 29-3-19, small later letters stand above the first cipher words: someone began to decipher them. We do not know who.

## Transcription doubts

- 31 unclear signs in 32-2-6 view 15 and 20 in view 16 - read: `?`; checked: image once; the paper is stained at the fold.
- tall stem with a small bowl (32-2-6) - read: `hm` (m); checked: decode; in several places the clear text wants r (*coegerunt*, *cetera*), so `hm` and `dl` are mixed.
- `Dfl` (32-2-6) - read: c; checked: decode; twice the clear text wants t (*terras*): perhaps two signs.
- `ob` (32-2-6, 29-3-19) - read: p; checked: decode; in several places it is i, the sign `do`.

## Remaining gaps

- 29-3-19, all cipher passages - blocker: illegible in part (stains, ink from the other side); the signs need two blind copies from better images.
- 32-2-6 view 16 - blocker: not-attempted: a second blind copy with the four doubts above settled, and a new test on view 14 against views 8-9.
- 33-2-29, 32-2-6 and 32-2-20: roughly 20 further cipher pages with clear text were not used for the key - blocker: not-attempted.

## Provenance

Images: Österreichisches Staatsarchiv, Haus-, Hof- und Staatsarchiv, Vienna, public viewer, viewed 27 December 2026; not included here. Copies, key and tests: Claude agents, for Brice Dudout. No person has checked them.
