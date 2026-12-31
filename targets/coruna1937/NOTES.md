# A police telegram about a silver smuggler, Valladolid to La Coruña, 1937 (Arquivo do Reino de Galicia, Goberno Civil da Coruña, 32551-116)

Status: read in part by the strict count, complete in sense (states left to the maintainers). The key alone gives 16 of 21 cipher words (76.2%) and 121 of 126 numbers (96.0%) exactly as received. The civil governor's office worked out the telegram in 1937, and its clear copy (32551-117) is the next item in the file; under the PR #4889 clear-copy rule it supplies all five transmission-slip words, giving **21 of 21 cipher words (100.0%)** (20 of 21, 95.2%, if *sesenta* vs. the office copy's *setenta* in passport 168/178 is set aside; see "Recount of 30 December 2026").
Key state: complete for this telegram. Rebuilt from another telegram of the same file; no key sheet was seen.

Catalogue entry 11832.

## How the cipher works
A moving strip, *cinta móvil*. Under an alphabet of 29 places (a b c ch d e ... n ñ o p q r rr s ... z) run the numbers 10 to 96, three times 29, so each letter has three numbers. The key word tells how far to move the strip: for its first letter not at all, for the second one place, for the third two, and so on; after the last letter it starts again.

**Only the length of the key word counts.** In the two telegrams we have, the letters of the word do not matter. MARCO, named in the clear in the Ferrol telegram, gives shifts 0 to 4. Here the word has seven letters and is not named; the shifts are 0 to 6. A clerk wrote the running numbers 1 to 7 under the cipher.

One line, *Saintcoair*:

| number | 94 | 16 | 55 | 83 | 34 | 44 | 88 | 15 | 54 | 94 |
|---|---|---|---|---|---|---|---|---|---|---|
| place in the key word | 5 | 6 | 7 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| number less the shift | 90 | 11 | 49 | 83 | 33 | 42 | 85 | 11 | 49 | 88 |
| letter | s | a | i | n | t | c | o | a | i | r |

## How it was solved
1. **The key** comes from 32551-210 alone, a telegram from Ferrol of September 1937 on which the clerk wrote the letters: 125 of its 128 numbers fit the table (`make_key.py`). The hash (SHA-256) was taken on 22 December 2026, after a first trial on this telegram had already read, not before. The table takes nothing from this telegram, and its numbers have not changed since.
2. **This telegram.** Seven comes from the clerk's running numbers. All 7 starts and 29 positions of the strip were tried; one gives Spanish, and its start is the clerk's own.
3. **Test on numbers not used.** 32551-209, the second sheet of the Ferrol telegram, was opened afterwards: 38 of 38 numbers give *conducía*, *zona roja*, *material sanitario*.
4. **The office's copy** (32551-117) was opened after that. It confirms the text.

The table fixes the places *ch*, *rr* and *w* by the order of the alphabet only; they do not occur in 32551-210. *rr* is confirmed here by *territorio*.

## What was happening
In 1937 La Coruña and Valladolid were both in the zone held by Franco's side. The police chief at Valladolid wired five provinces in the north-west to watch, search and check one traveller, Antonio Saintcoair Casanova, who held a Portuguese passport and went by car. He was "pointed out as a silver smuggler" and should have crossed the frontier at Badajoz on the 17th.

The export of silver coin had been banned by a decree-law of 9 November 1936. [1] The telegram does not name the decree, and it says silver, not coin.

Only the sensitive words are in cipher: the name, the passport number, the charge, the day and the place. The rest of the message is clear.

**What was done.** Under the typed copy someone wrote "22-9-37" or "22-7-37" and "orders to the Guardia Civil and the Vigilancia"; the governor's order to them, quoting the text, is on the second sheet. [2] What became of the man we do not know. One web search on the cipher and two on the silver trade found nothing on him.

**Date.** The heading has day 19 and hour 23. The catalogue dates the order 27 September 1937. The note reads 22, not 27, and its month can be 7 or 9. The postmark on the telegram ends its month in a single upright stroke. That is not the P of SEP (the Ferrol telegram has "14 SEP"); it could be the L of JUL or the end of a Roman numeral. So 19 July or 19 September 1937 is open.

[1] *Boletín Oficial del Estado*, no. 28, 12 November 1936, https://boe.es/gazeta/dias/1936/11/12/pdfs/BOE-1936-28.pdf. [2] Arquivo do Reino de Galicia, 32551-117, https://arquivo.galiciana.gal. Both read 22 December 2026.

## What did not add up (read first)
- **The passport number.** The cipher has 65, *s*: *sesenta*, so 168. The office's copy says 178, which needs 66, *t*: *setenta*. One of them is a slip and we cannot say which.
- **Five numbers are wrong as received:** 32 for 39 (*territorio*), 11 for 19 (*de*), 70 for 69 (*Casanova*), 11 for 18 (*ocho*), 93 for 92 (*frontera*). The office's copy has the right words.
- **The name may be Saintclair (our inference, not a reading).** The key gives *Saintcoair* for the numbers as received, and the office's first sheet has the same; its second sheet has *Sanintcoair*. The first *o* is 88. One digit less, 84, would give *l*: *Saintclair*. The image has 88, so the reading stays. Anyone looking for the man should try both.
- **The office wrote "de plata"**; the cipher has only *plata*.

## Who read it before
The governor's office in 1937. Its copy is described in the archive's catalogue under 32551-117, but the catalogue does not connect it with this telegram, whose own title says only "cipher telegram". We found no publication of the telegram or of this table (web searches, 22 December 2026). Strip ciphers of the same family are described for Málaga (*Clave PILAR*) in a book of the University of Málaga press and an article in *Cryptologia* (2019); we saw only the book's sample pages, https://www.umaeditorial.uma.es/media/umaeditorial/files/sample-2656.pdf.

## Transcription doubts
Two AI readers, the second blind (no key, no knowledge of the content). They agree on 125 of 126 numbers. A third agent, new to the work, later made its own copy (126 of 126 as settled), derived the table for itself and confirmed the count.
- `5494` - read: 94; checked: image, decoded text, transcription; glare on a crease. The first reader wrote 84 and noted 94 as possible; the blind reader chose 94 for the gap low on the left, as in this machine's other 9s. Settled on that.
- `1132`, first digit - read: 1; checked: image, decoded text, transcription; gone over by hand in ink, 7 possible. Neither 11 nor 71 gives *ch*.
- `1132`, last digit - read: 2; checked: image, decoded text, transcription; the foot is missing. It gives the *o* of *ocho*.
- `8815`, first digit - read: 8; checked: image, decoded text, transcription; glare.
- `19 23` in the heading - read: 19, 23; checked: image, decoded text, transcription; the blind reader had a view with the tops cut off and wrote 25; the full view is clear.
- the dark mark before `9217` - read: not read; checked: image, decoded text, transcription; not a number: the text runs on without it, and the running numbers pass over it.

## Recount of 30 December 2026

Under Daniel Bourdeau's decision in PR #4889, a cipher word spoilt by a single-number slip counts as read when a contemporary clear copy of the same message supplies it. The civil governor's office clear copy of this exact telegram (`Arquivo do Reino de Galicia, Goberno Civil da Coruña, 32551-117`, p. 1, the next item in the file) was re-checked directly on the saved scan (`117_p1a.jpg`, `117_p1b.png`) and supplies all five words listed in `clear_words_2026-12-30.tsv`:

| Measure | Cipher words read | Holes | Share |
|---|---:|---:|---:|
| Key alone (`decrypt.py --check`, unchanged) | 16 of 21 | 5 | 0.762 |
| With 1937 office clear copy 32551-117 (`recount.py --check`) | **21 of 21** | **0** | **1.000** |
| Setting aside *sesenta* (key) vs. *setenta* (office copy "178") | 20 of 21 | 1 | 0.952 |

In passport number `ciento sesenta y o[ch]o`, the office copy reads `178`, confirming the units digit `8` (*ocho*, where the received telegram has `11` for `18`) while differing in the tens digit (`7` = *setenta* vs. exact key `65` = *sesenta*). Both counts (with and without *sesenta*) are reported beside the strict key-alone count. `decrypt.py --check` and `docs/_replay.py --check` are unchanged; `state`, `outcome.class`, and `reading_review` are left untouched for the maintainers. No person has checked this recount against the scan.

## Remaining gaps
- *territorio*, *de*, *Casanova*, *ocho*, *frontera*: one wrong number each. The words are certain from the office's copy. Blocker: needs-physical-access. The outgoing copy at Valladolid (telegram 884) or the copies sent to Lugo, Oviedo, Pontevedra and Orense would show whether the slip was made on sending.
- *sesenta* (key) or *setenta* (office's copy): passport 168 or 178. Blocker: needs-physical-access. The same papers would show it.
- The seven-letter key word. Blocker: no-key-material. Any seven-letter word gives the same text, so the telegram cannot show it.

## Escalation
- [x] siblings: 32551-210 and -209 (key and test). Others with letters written in are listed in the catalogue entry (32551-229, key word Asturias; 32893-64, -96) and were not needed.
- [x] clear-pages: the back of the telegram has only the address; the clear copy is 32551-117.
- [x] known-keys: this table is not among the repository's targets.
- [x] print: web searches on 22 December 2026, none found.
- [x] key-rebuild: complete.
- [x] replay: `replay.tsv` does not list *fronte[r]a*, because one of the two r's of *rr* matches; it is a hole in our count.
- [x] retry: the five wrong numbers looked at again on the image; they stand as typed.

## Tools and models
AI agents under Andrew Beling's direction (Claude Opus 5.6) transcribed, rebuilt the key, read, counted and wrote. No person has checked the image, the reading or the translation.

## Provenance and licence
Images: Arquivo do Reino de Galicia, on Galiciana, Arquivo Dixital de Galicia, https://arquivo.galiciana.gal/arpadweb/es/catalogo_imagenes/grupo.do?path=316321. Terms not established: the site's rights page for these images (https://arquivo.galiciana.gal/arpadweb/es/author-rights/for-media-group.do?path=316321) shows only a link named "Creative Commons"; which licence it means is not on the page we saved. No image is included here. Transcription, key, reading, translation and notes: Andrew Beling (ajbeling), with AI agents.
