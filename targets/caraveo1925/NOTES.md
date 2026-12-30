# caraveo1925: Marcelo Caraveo, Durango, to President Calles, 27 January 1925, no. 19, "Clave Primera"

FAPECFT, UNM fapecft item 6726, [PDF pp. 10-11](https://econtent.unm.edu/digital/api/collection/fapecft/id/6726/download#page=10). The scan is linked, not copied.

**Already known in clear.** The typed decipherment is in the same file, on [p. 12](https://econtent.unm.edu/digital/api/collection/fapecft/id/6726/download#page=12) ("Recibido en CLAVE"), and Calles passed the text on to Governor Nájera the next day ([p. 14](https://econtent.unm.edu/digital/api/collection/fapecft/id/6726/download#page=14)). What this folder adds is the key and the cipher.

**Key: the key word PALA**, pencilled above the groups on the received form, used with a rule already published. [Spanish](reading.md) · [English](translation.md) · [Transcription](transcription.txt) · [Output](decryption.txt) · [Decipherment of the time](contemporary.txt) · [Key](key.tsv)

| Cipher words read | All words | Without the name *Galindo* (twice) |
|---|---|---|
| As the key gives them | 12 of 16 | 11 of 14 |
| With one-digit slips corrected | 14 of 16 | 13 of 14 |
| With the decipherment of the time beside it | 16 of 16 | 14 of 14 |

Until 30 December 2026 the state in `profile.json` was the middle row, read in part by the key (87.5%).

30 December 2026: state set to **read** by the rule of issue #4889 (words given by a clear copy of the same message count). 16 of 16, the last row. The class stays already solved.

## Key
Spanish alphabet of 27 letters (Ñ after N), A = 1. Letter = (rank of key letter + 1) - group, mod 27. The key starts again at P with each run of figures. PALA gives the offsets 18, 2, 13, 2.

The rule is the one Daniel Bourdeau (with Codex) published on 8 December 2026 for the key words ANGE and LINA in [research/sweep_2026-12-08_clave_enrique_replay](../../research/sweep_2026-12-08_clave_enrique_replay/README.md). Nothing was fitted here. The name of the arrangement comes from the file: "Clave Primera" on the form, and on p. 13 the office note "Mensaje cifrado en la Clave Primera del Gral Caraveo con ésta Presidencia". We found no earlier mention of PALA.

## The six figures that do not fit
All 130 groups were copied twice with no difference. Six give a wrong letter:

| Run | Typed | Key gives | Wanted | Word |
|---|---|---|---|---|
| 2 | 00 | B | 10 = R | clericales |
| 5 | 10 | R | 01 = A | Galindo |
| 5 | 08 | T | 20 = I | Galindo |
| 7 | 25 | D | 24 = E | religiosos |
| 11 | 17 | A | 15 = C | conferencias |
| 11 | 08 | J | 13 = E | conferencias |

P. 13, a typed sheet dated 28 January with Calles's message to the governor, repeats the digit runs, and shows the same figures at these six places (checked by eye, one reader). It is a copy, not a second transmission. Run 2 ends in a Y (*clericales y*) that the decipherment of the time leaves out.

## Test
See [verification/README.md](verification/README.md). PALA against 200 random four-letter keys on the whole text: score -8.10, best random -13.36. Against the typed decipherment: 0.954 of letters, best random 0.519.

## Count with the clear copy of the same message (30 December 2026)
Rule applied: Daniel Bourdeau's answer in pull request #4889. A word that a clear text of the time gives counts as read when it is written over the cipher or stands in a clear copy of the same message.

P. 12 is a clear copy of this message, not a parallel one. It has the same number (19), place, date, sender and addressee, the same service line (*226.69-61*, *18 h*, *19.10*), and the same words around the thirteen runs of figures. P. 14 is another telegram that quotes it; it is not used for the count.

| Count | Words | Share |
|---|---|---|
| Strict: the key gives every letter | 12 of 16 | 0.750 |
| One wrong letter corrected from the sense (the share in `profile.json` until 30 December 2026) | 14 of 16 | 0.875 |
| With the clear copy of the same message | 16 of 16 | 1.000 |

- The copy gives the two holes, *Galindo* (second time) and *conferencias*, word for word at their places, and also *clericales* and *religiosos*.
- It leaves out the *y* after *clericales*. That word is counted from the key alone.
- The bar of 95% is met only with the clear copy. On 16 words the margin is less than one word: one word lost gives 15 of 16, 0.9375.
- The README counts a corrected letter as a hole. On that wording the count without the copy is 12 of 16, not 14.
- The maintainers then set the state to read and the share to 1.0.

Blind reading of pp. 10-12 (30 December 2026): two new model readers, criterion hashed before the cuts, one pass each, 69 crops of single words, number runs and whole typed lines. Both series are valid (witnesses 11 of 11 and 11 of 11 in series 1; 202 of 209 words within one letter in series 2). *Galindo* (second), *conferencias*, *clericales* and *religiosos* are read letter for letter on the sheet; at their places on both pieces the framing words are read and the number of number groups equals the number of letters (7, 12, 11, 10). The seven number runs tested are read as transcribed; one group was read 99|09 on one line, 09 on the other. So the four words are confirmed as being in the copy at those places, which supports 16 of 16 with the copy. It does not show that the key alone gives them: the strict count stays 12 of 16. Two model readers, no person; the second loaded its 36 crops at once.

Word by word: [verification/words_2026-12-30.tsv](verification/words_2026-12-30.tsv). The counting rule was hashed before the count, but its writer had already seen the three figures above in this file, so this is a recount and not a blind test. One AI reader compared pp. 10-12 on the scan; no person has checked it.

## Transcription doubts
None between the two copies. Pen and pencil strokes cross several figures on p. 11; both copies read them alike.

## Limits
- No person has checked the copies or the reading.
- Who pencilled PALA, and when, is not known.
- Galindo is not identified.
- Other messages in this key were not searched for.

## Escalation
- [x] siblings - none seen in item 6726 pp. 10-18 (pp. 15-16 are lettered cables of another system, with their decipherment written between the lines)
- [x] clear-pages - pp. 12 and 14
- [x] known-keys - the published rule, with the key word on the form
- [x] print - web searches, nothing found
- [n/a] key-rebuild - the key word is on the form
- [x] retry - second blind copy of cipher and of the typed decipherment, no difference in wording

## Prior work
On 24 December 2026 no earlier work on this message or on the key word PALA was found in this repository (main, open pull requests, issues), in DECODE's public record search (Caraveo, FAPECFT: no records), or in web searches. The catalogue note of the UNM item mentions the message's content. COLMEX's repository lists a record on the same subject that we did not open. Cryptiana and printed editions were not searched page by page. No claim of priority. Our pull request #3535 (gaxiola1925) reads another message in the same UNM file.

Source file: UNM 6726 PDF, 18 pages, SHA-256 `79c342c4cab939081bb6d33a2dca8e0c329c2e1f58ec6006c5664728865992d6`, taken on 24 December 2026 from the library's download link by a declared script (`private-research-fetch/1.0`). Its robots.txt, read the same day, allows this path and names no AI agent; no separate terms page was read. Page images in the PDF are 1275 px wide (150 ppi); a larger size was not sought. The record gives CC BY-NC-ND 4.0.
