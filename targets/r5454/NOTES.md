# An ambassador of Portugal and "Mons. Argentum": a report from France, no date (ASMi, cart. 1597 no. 154; DECODE R5454)

Status: read in part (1 Jan 2027). 105 of 145 cipher words (72.4%) in 1 letter are exactly what the key gives; 528 cipher signs. Key state: recovered in part: some rare signs have no value, and two signs have two.

Contributed by Mikael Hammarlind: [issue #5873](https://github.com/dbourdeau/cyphersolver/issues/5873); packet on Zenodo, record 25852706.

## The letter

Archivio di Stato di Milano, Carteggio Visconteo-Sforzesco, cart. 1597 no. 154, pencil 149; [DECODE R5454](https://de-crypt.org/decrypt-web/RecordsView/5454) (images with a login). Twelve lines of cipher without heading, date or name.

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| ASMi, cart. 1597 no. 154 (`r5454`) | no date; most likely the 1470s or the 1490s | 145 | 105 | 40 | read in part | B |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

One to five signs for each letter. The names of the signs describe the shape. There are signs for double *l*, for *non*, *che*, *de* and *um*. Two signs have two values: T is *n* or *t*, and a is *e* or *a*. Where the second value is used the transcription says so: `T:t`, `a:a`.

## The count

The contributor's packet gives 109 of 145 words as the key has them. Four of them do not stand against the image: *bona*, *uedere*, *duca*, *anda*. That leaves 105 of 145. (His correction file says 107.) Ten of the 105 rest on a sign that is used once: *la, intende, heia, fra, dalphim, mons, argentum, prima, franc, soi*. Some strings are all letters and give no sense, such as "po ancai ma le pur asai heia" and "uadi".

## Who and when

Nothing of this stands in the letter. The contributor suggests that "Mons. Argentum" is Philippe de Commynes, lord of Argenton, and that the letter is from the 1470s or the 1490s. King Afonso V of Portugal was in France in 1476-77, but nothing shows that he is meant. Not checked.

## Transcription doubts

- portogalo in L04 - read: the sign c where the word needs t; checked: image (contributor), decode, transcription; kept as a hole.
- RX in L04, SQ in L04 and t6 in L09 - read: as in the transcription; checked: image (contributor), decode, transcription; the shape does not decide.
- 6 9 d8 a PI 8' in L07 (entendere) - read: as in the transcription; checked: image (contributor), decode; the sign d8 occurs once and has no value.

## Verification

- The hashes of the contributor's packet agree, and his replay script gives his figures.
- Not checked: the image, the solver runs, the persons and the date.
- `python decode.py --check`: 105 of 145 words, no unmarked difference. `docs/_replay.py r5454 --check` reproduces.

## Remaining gaps

- 13 words that are not read - blocker: no-key-material; signs too rare to value from this letter, or strings that give no word; no key sheet is known
- 27 words with a letter that the signs do not give - blocker: illegible; slips of the writer, or signs that look alike; the image check could not settle them

## Escalation

- [x] siblings: no other letter in this key is known; it is not the key of `r5438` or `r5419`.
- [x] clear-pages: the leaf has no clear text.
- [x] known-keys: the contributor knows of no key sheet that fits.
- [x] print: no earlier reading found in this repository.
- [x] key-rebuild: the signs that occur more than twice have values; the rest cannot be valued from this letter.
- [x] retry: the words that do not come out were looked at again after the image check (contributor).
