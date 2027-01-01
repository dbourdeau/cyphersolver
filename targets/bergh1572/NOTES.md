# bergh1572: Count Willem van den Bergh to William of Orange, 19 September 1572

Status: **read**
Key state: recovered
Method: key recovered from ciphertext-only.

Not in the catalogue. One page in cipher; date, signature and address are in clear. Record: [WVO 11106](https://resources.huygens.knaw.nl/wvo/app/brief?nr=11106); [scans](https://resources.huygens.knaw.nl/media/wvo/images/11000-11999/11106.pdf). The year is not on the letter; the text gives it.

- 19 September [1572], Koninklijk Huisarchief, The Hague, A 11/XIV A/10-12 (WVO 11106): 111 of 116 cipher words, read

111 of 116 cipher words (95.7%), 528 signs. One hole more would put the letter under 95%: if the second sign for *a* in *malade* (line 5) is a q, as both copies first had it, the count is 110 of 116 (94.8%).

## The key

`key.tsv`: two alphabets, used for alternate words. The signs without a value stand between the words. The writer sometimes starts a word in the wrong alphabet, strikes it out and writes it again; the struck signs are kept in `transcription.txt`.

## The five slips

| line | written | meant |
|---|---|---|
| 2 | iuon | qu'on |
| 4 | tietons | pietons |
| 4 | fawenborch | Lawenborch |
| 11 | accaire | affaire |
| 17 | sun | son |

*Amserdam* and *d'un bonne* are as written and count as read: nothing is supplied.

## People and events

By the contributor, from Gachard, Wagenaar and WVO 12155: Alba wrote on 15 September 1572 that Duke Erich of Brunswick would serve him; Lumey left Amsterdam on 23 August; Dathenus was in Holland in September. Not checked in the review.

## Checked in the review (31 December 2026)

All 528 signs were put through the two alphabets: the contributor's 116 words come out. Five have a wrong sign, so 111 of 116. A web search and Groen show no print of the letter. `python decode.py` applies `key.tsv` to `transcription.txt`; `docs/_replay.py` compares the result with the reading.

Not checked: the scan and the database record (the server could not be reached), Gachard and Wagenaar. Not checked in any item of this author: the time stamps and seals, the solver runs, and whether the second copies were blind. No person has checked the signs or the reading.

## Transcription doubts

- sign for a in *malade* (line 5) - read: 9; checked: image (contributor), decode; evidence: both copies had q; the stem was measured by the contributor and bulges like a 9
- first sign of *tietons* (line 4) - read: 4; checked: image (contributor), decode; evidence: t is possible, then the word is right

## Remaining gaps

- five words with a wrong sign - blocker: illegible; slips of the writer; nothing more can be got from this copy

## Escalation

- [x] siblings: no other letter in this cipher known
- [x] clear-pages: none
- [x] known-keys: not needed, the key is complete
- [x] print: none found
- [x] key-rebuild: done
- [x] retry: every sign was put through the key again in the review

## Credit

Jacob Houtrouw (writing as Jake Tschakka), with an AI agent: transcription, key, reading and translation. Issue [#5703](https://github.com/dbourdeau/cyphersolver/issues/5703), CC BY 4.0.
