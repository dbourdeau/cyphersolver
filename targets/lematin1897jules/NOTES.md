# Le Matin, Petite correspondance, the "JULES" notices of 21 and 23 May 1897 (catalogue 9661-9662)

Status: read (14 Dec 2026): 17 of 17 cipher words read from the key unchanged (1.0), no holes. Key recovered from ciphertext-only; key state: recovered (Caesar shift of one).

Two notices headed "JULES." in the *Petite correspondance* column of *Le Matin* (Paris), page 4: 21 May 1897
(catalogue 9661, OCR label "T TJLES") and 23 May 1897 (catalogue 9662). Both mix clear French with single words in
cipher, the same key in both, so they are one target. The cipher words address a woman (*ma grande aimée*, *ma
chérie*). Whether JULES is the writer, the addressee or a code name is not shown by the text.

## Sources

BnF Europeana OCR export (`.archive850/le_matin.zip`, `1897/<date>/<date>.metadata.fulltext.json`,
`contentAsText[3]`, at the offsets the catalogue gives) to find the notices; Gallica facsimiles, page 4 (`f4`),
through `openapi.bnf.fr` IIIF for the transcription: 21 May `bpt6k5570564` (crop `pct:19.5,94.6,17,3.2`),
23 May `bpt6k557058w` (crop `pct:2,91.4,17,2.6`). The OCR export reads the displaced initials of 21 May as the label
"T TJLES" and the group *bjnff* as "ijnff", and misreads *efnbjo* (21 May), *ejnbodif* and *ubjnfs* (23 May); every
group was transcribed again from the facsimiles, which are clear.

## Text and reading

`transcription.txt`, `cipher_words.txt`, `texts/<date>.cipher.txt`, `decryption.txt`, `reading.md`, `translation.md`.

- 21 May 1897 (a Friday): *JULES. — Reçu télégrammes, merci ma grande aimée. Je ferai mon possible pour demain, mais
  redoute fort empêchement. Dans tous les cas, [s]erai libre samedi, dimanche et lundi.* ("Telegrams received, thank
  you, my great beloved. I will do my best for tomorrow, but greatly fear a hindrance. In any case, [I] shall be free
  Saturday, Sunday and Monday.")
- 23 May 1897 (a Sunday): *JULES. Ma chérie bien entendu pour demain dimanche deux et demie et dîner. Lundi dîner et
  toujours t'aimer.* ("My darling, agreed of course for tomorrow, Sunday, half past two, and dinner. Monday dinner,
  and always to love you.")

The issue of 23 May is a Sunday, so *demain dimanche* was written the day before the issue date.

Counts (measured): 17 cipher groups (8 + 9), 94 letters (43 + 51), all read from the key unchanged; 28 clear words.
Key replay: reproduces, 94 of 94 letters the key's output, no difference.

## System and key

Caesar shift of one: each plain letter is written as the next letter of the alphabet (a b, b c, ... z a). Only
single words are enciphered, inside clear sentences: the endearments, the days and times, *libre*, *dîner*, *toujours
t'aimer*. Accents and the apostrophe are dropped (*difsjf* cherie, *ejofs* diner, *ubjnfs* taimer), word division
kept.

## How the key was found

From the catalogue's OCR landmarks: *hsboef* and *tbnfej* step back one letter to *grande* and *samedi*; the shift
then reads every group of both notices.

## Checks

- Key replay: reproduces, no difference (`replay.tsv`).
- `docs/_validate.py`: 94 letters, fr-modern, reading -2.213 per letter, random keys -6.551 (z 5.7); verdict pass.
- Independent check (issue 2430, 15 Dec 2026): minimumnz, with Gemini 4 Neon (Medium) as an AI tool, made a blind transcription of the printed notices from Gallica f4 and decoded it with `key.tsv`: 100% letter agreement; its counts (17 cipher words (8 + 9), 94 letters (43 + 51)) match the repo. `python docs/_replay.py lematin1897jules` run here: 45 words, 45 exact (100%), none marked, "reproduces". Both keys are trivial, so the value of the check is the transcription and the reading; the profile's `reading_review` is not changed (no grade was given). No person checked the scans; the facsimile was not opened here.

## Transcription doubts

- erai (21 May) - read: [s]erai; checked: image, decode; a clear word, so the decode does not bear on it: the first letter of line 4 is lost from the print (the first letters of lines 1-3 stand in the margin a line low, J, b, r, and were put back).

## Prior art

Catalogue vetting (13 Dec 2026): no DECODE, Cryptiana, Lasry, HistoCrypt or Cryptologia match. A web search (14 Dec
2026) for *hsboef*, *difsjf* and *upvkpvst* with Le Matin 1897 found nothing. No earlier reading known.

## Remaining gaps

Not cipher: the correspondents (JULES) are not identified.

## Escalation

- [x] siblings: every Petite correspondance section of Le Matin 1884-1942 in the OCR export decoded with all 25 Caesar shifts (14 Dec 2026): the shift of one flags these two notices and no other; the only other shift with real hits is 15, the B. B. notices of 1895 (lematin1895auffay)
- [n/a] clear-pages: the clear words are printed with the cipher and are read
- [x] known-keys: Caesar shift of one
- [x] print: both notices checked against their facsimiles
- [n/a] key-rebuild: the shift is complete
- [n/a] retry: no group is unread
