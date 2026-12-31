# aragon1675swap: five leaves in a cipher of exchanged consonants in the Aragón papers (BNE Mss/2043, ff. 33r, 37r-38v, 40r, 41r)

Status: already solved, read in part (189 of 197 cipher words with the clear text of the time beside; ff. 37v-38r and 40r read, ff. 33r and 41r in part). One key for all five leaves. Taken from f. 33r alone, it was tried unchanged on ff. 40r and 41r and holds. **The text of f. 40r stands in clear on f. 39r, and ff. 33r and
37v-38r have glosses of the time**, so most of the content was known in clear; new here are the transcription, the key, and the end of f. 41r, for which we saw no clear text.

**How the leaves were found.** Carlos Ortega (coforfe, issue #5195) stated that the volume has six pieces in other ciphers, without giving folios. Our own search of the volume found these
leaves. Carlos Ortega confirmed on 30 December 2026 (comment on #5359) that the six are ff. 34r, 37r-38v, 40r, 41r, 250r and 558r-v; f. 33r was not among them. `profile.json` names Carlos Ortega for "new cipher". Transcription, key and tests by AI agents (Claude Opus 5.6, with Claude Sonnet copyists) for Brice Dudout. No person has checked them.

## The leaves

Madrid, Biblioteca Nacional de España, Mss/2043 (olim G. 85; BDH bdh0000042925).

| leaf | what it is | clear text of the time |
|---|---|---|
| f. 33r | note of nine lines, nearly all in cipher | margin, left edge lost in the fold |
| ff. 37r-38v | letter in clear, with one passage of nine lines in cipher (f. 37v line 6 to f. 38r line 2) | margin beside the cipher; names over the figures |
| f. 40r | note of five lines, written sideways, all in cipher | f. 39r, the whole text |
| f. 41r | note of nine lines; lines 1-6 in clear, 7-9 in cipher | last line, in another hand, for the first of the three |

- **To whom.** The foot of f. 38v has *s.or don Pedro Antonio de Aragon*. The other leaves have no address. Ff. 33r, 37r and 41r begin *primo amigo y s.or mio*. The writer is not named.
- **When.** F. 38v: *la posada 3 de nobiembre* (the month is not clear) *de 16[..]*, the year lost in the fold. The letter says "I am going, as it is the first Sunday of the month, to the
  Caballero de Gracia". Between 1670 and 1679 a 3 November is a Sunday only in **1675**. If the visit is on the day of the letter, that is its date; the neighbouring papers fit. Inferred. The other leaves have no date.
- **F. 39r is the clear copy of f. 40r**, not a note about it. We saw this after the test below was finished.
- **Persons as figures**, glossed in the time: 121 señor Don Juan, 218 the King's teacher, 34 *Castell R.* (Castel Rodrigo, our expansion), 33 Aia, 90 Oropesa, 74 (or 84) Valenzuela.
  The Queen's figure (28?) is written over.
- The count on f. 33r is not established: the margin has *conde de [..]lara*, the note `s9`.

Images: BNE Digital viewer (https://bnedigital.bne.es/bd/es/viewer?id=c2534ea7-8a02-47d4-bfb1-7e12fcc71fae&page=35), images 35, 39-41, 42, 43, CC BY 4.0, "Biblioteca Nacional de España".
We worked from screenshots at 100 to 150 percent, not from the full-size file. No image is in this folder.

## The cipher (`rule.py`, `key.tsv`)

**Six pairs of consonants change places, both ways: t-l, r-f, m-b, d-p, c-n, s-g.** Vowels, *q* and *y* stay.

- The exchange is made on a consonant **that a vowel follows**. At the end of a syllable the letter stays: *dor* por, *eslar* estar, *non* con, *en* en, *ennontfafebos* encontraremos.
- Before *f* (= r), *d* and *p* change, *t* and *f* stay: *dopf2po* podrido, *adfele* aprete; *quatfo* quatro, *fastfo* rastro, *n2ffa* cifra. *ch* stays (*echo*, *pesdacho*). *tt* = ll.
- `2` = i or y (v in *a2er*), `3` = os, `23i` or `231` = vos. `s` = g is seen only for the sound of j (*p2so* dijo).
- `bo` is the Cardinal: *el Cardenal mi señor* or *su Eminencia* in the clear texts at all five places.
- The writer often leaves clear words as they are and runs words together.

It is not S1 of `targets/aragon1676`, which writes syllables, and not the key of f. 558 (pull request #5356).

## Tests (`test/`)

**1. F. 33r, consistency only.** The pairs were known before (the coordinator of the work had seen them, and the margin). Score: Spanish letter trigrams from `lang/lexicons/es.json.gz`,
without the margin. Among all 10,395 ways to pair the twelve consonants ours is rank 4 (criterion: 103). With every consonant exchanged, not only those before a vowel, it is rank 5,959: the
syllable rule is needed, and we had formulated it on this same leaf.

**2. Ff. 40r and 41r, held out.** `key_f33.tsv`, the scoring script and `PREREG2.md` were hashed before the images were opened. Known before: that more leaves exist in the same system, with the
usual opening, partly in clear, and the figures 231 and 218. The reader of copy A knew the key and could not help seeing words while copying; copy B is by a reader who had neither key nor
explanation. We were told that the leaves had no clear text; ff. 37-39 were opened after the scores were written down. One run.

| copy | leaves | S1 trigrams, rank among 10,395 pairings | S2 letters in dictionary words, rank among 2,000 |
|---|---|---|---|
| A | **40r + 41r (the criterion: 103 and 20)** | **3** | **1** (0.310; mean 0.180) |
| A | 40r | 1 | 1 (0.463; mean 0.186) |
| A | 41r | 335 | 897 |
| B | **40r + 41r (the criterion: 520)** | **2,388** | 162 |
| B | 40r | 1,260 | 387 |
| B | 41r | 5,132 | 201 |

**Copy A passes, copy B misses its criterion.** Copy B is rough (on f. 33r such a copy gave rank 458). F. 41r alone does not pass: six of its nine lines are in clear and were scored as cipher, as fixed beforehand.
The better evidence is f. 39r, seen afterwards: 51 of the 66 cipher words of f. 40r had come out as in that clear copy (one of them, *alla*, as *atla*: `tt` = ll was added to the rule afterwards).

The hashes were made on our machine; no notice was posted. `test/hash_log.txt` has them in order. In the two scripts the path of the word list was changed for this folder, so their hashes differ from the log.

## Counts (`decode.py --count`; cipher words only)

| text | key alone | with the clear text of the time at the same place (#4889, #4993) |
|---|---|---|
| f. 33r | 42 of 48 (87.5 %) | 44 of 48 (91.7 %) |
| ff. 37v-38r | 54 of 58 (93.1 %) | 58 of 58 (100 %) |
| f. 40r | 51 of 66 (77.3 %) | 65 of 66 (98.5 %) |
| f. 41r | 21 of 25 (84.0 %) | 22 of 25 (88.0 %) |
| all | 168 of 197 (85.3 %) | 189 of 197 (95.9 %) |

A word of f. 40r whose signs we corrected after seeing the clear text is not counted for the key. The passage of ff. 37v-38r was copied once, with the glosses in view, so its first count is the
least independent. `bo` and 218 count, as their value is glossed at another place.

**What the key adds where the margin is lost.** F. 33r: *re-, por, que, y, tratar, con*. F. 38r: *que, no, ni*.

**Letter and clear text differ.** F. 33r: *seis y media*, margin *tres [y] media*. F. 38r: *ni yo se lo movi*, margin *yo me mobi*. *Vos* in the cipher is twice *V.E.* in clear.
F. 40r has a struck *q* before *quiera*. F. 33r has *podrido* where one expects *podido*; the margin has it too.

**Slips of the writer.** *tanlo* for *lanlo* (tanto), *t2np2a* (linda) with one i too many, perhaps *n2fa* for *n2ffa* (cifra).

## Transcription doubts

- `dupore` (f. 33r, line 3) - read: open; checked: image, decode; evidence: the margin has *pudre*, which would be `dupfe`
- `2nr2lo` (f. 33r, line 4) - read: open; checked: image, decode; evidence: it gives *infito*, the margin has *cierto*
- `ler do cad` (f. 33r, lines 7-8) - read: open; checked: image, decode; evidence: the margin has *el car.l*
- `74` (f. 37v, line 7) - read: 74 or 84; checked: image; evidence: the margin has Valenzuela
- `28` (f. 37v, line 13) - read: open; checked: image; evidence: written over; the margin has *la Reina*
- `lopas ofas cedbe` (f. 40r, lines 2-3) - read: todas oras, haced me; checked: image, decode; evidence: settled only with f. 39r
- `ruerna` (f. 41r, line 8) - read: fuerça; checked: image, decode; evidence: the strokes of `ue` can be counted in another way
- `p2refenles` (f. 41r, line 8) - read: diferentes; checked: image, decode; evidence: the strokes of `en` are not clear

## Remaining gaps

- the count's name and two words on f. 33r, lines 2-4 - blocker: too-short
- one word overwritten on f. 41r, line 8, and the last two words - blocker: illegible
- the figure for the Queen on f. 37v - blocker: illegible
- the left edge of the margin on ff. 33r and 38r - blocker: needs-physical-access
- the clear lines 1-6 of f. 41r and a few clear words of ff. 37r-38v - blocker: workable

## More leaves in the same cipher (not worked here)

Carlos Ortega (coforfe, comment on #5359, 30 December 2026) reports that ff. 34r and 250r are in the same cipher, each with its text in clear at the foot. On f. 34r figures
also stand for letters: 3 a, 5 e, 6 o, 7 s, 8 f, 9 y, 11 l, 13 n, 14 p, 15 q, 16 r, 18 u, and 74 is the Count of Medellín, so the doubtful figure of f. 37v is perhaps 84. F. 35r names
a "conde de Talara", which fits the [..]lara of f. 33r. Not checked by us.

## Prior art

Searched on 30 December 2026: this repository, its open and closed pull requests and its issues; nothing on these leaves. **DECODE and printed editions were not searched.**

## Files

`transcription.txt`, `clear_passages.txt`, `rule.py`, `key.tsv`, `decode.py`, `decryption.txt` (output of the rule, not edited), `words.tsv`, `count.txt`, `reading.md`, `translation.md`, `test/`.
