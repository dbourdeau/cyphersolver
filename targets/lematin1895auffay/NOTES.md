# Le Matin, Petite correspondance, "B. B." notice, 19 August 1895 (catalogue 9658)

Status: read (13 Dec 2026). Key recovered from ciphertext-only; key state: recovered (Caesar shift 15).

The second notice of the *Petite correspondance* column, *Le Matin* (Paris), Monday 19 August 1895, p. 4, last column
(Gallica [bpt6k556371k](https://gallica.bnf.fr/ark:/12148/bpt6k556371k), view f4; crop `img/snip_x2.png`, taken from
the BnF IIIF image at openapi.bnf.fr). Catalogue 9658 came from the BnF Europeana OCR export (`le_matin.zip`,
`1895/18950819/18950819.metadata.fulltext.json`, contentAsText[3]), which labels it "88."; the facsimile prints a
drop-cap **B. B.**, the heading of a run of lovers' notices in the column from February to August 1895. The
"ADMISSION remise à lundi. Lettre." line above it is a separate notice and is not counted.

## Text and reading

As printed (`transcription.txt`): *B. B. Tâchez epgixg bientôt. Serons à Pjuupn yjhfjpj 26. Irai D. voir P. R. yt ipxbt.*

Reading (`reading.md`, `translation.md`): *B. B. Tâchez **partir** bientôt. Serons à **Auffay jusqu'au** 26. Irai D.
voir P. R. **Je t'aime**.* "Try to leave soon. [We] will be at Auffay until the 26th. [I] shall go to D. to see P. R.
I love you." Auffay is a small town in the Seine-Inférieure on the Rouen-Dieppe line. Five cipher words (26 letters),
all read with no letter changed: 5 of 5 words, 1.00.

## System and key

Each cipher word is a single French word with every letter moved 15 places on (plain a = cipher p; decipher by moving
15 back). Apostrophes are left out (*jusquau*, *taime*); word division and capitals are kept (Pjuupn for Auffay).
`key.tsv` is the key table (cipher letter, plain letter); `decrypt.py` applies it and writes `decryption.txt` and `validation.tsv`; `replay.py` is the key replay adapter (`python docs/_replay.py lematin1895auffay`: 26 of 26 letters are the key's output).

## How the key was found

1. The B. B. notices of 1 Feb to 19 Aug 1895 in the same OCR export form one correspondence, with recurring groups.
2. The 11 June notice ends *Tout à vous idjydjgh*: the pattern (letters 2 = 5 and 3 = 6, eight letters) fits *toujours*.
3. The closing *yt ipxbt*, which ends eight notices from 1 Feb to 19 Aug (OCR variants i't ipxbt 1 Feb, Yt ipxîit 24 Feb, Yt ipxht 13 Apr, ytipxbt 1 Jun), then fits *je t'aime* with the same letters. *idjydjgh* also occurs on 3 June (*Kdjh edjg idjydjgh* = *vous pour toujours*).
4. The ten letter pairs from those two cribs are all at distance 15: a Caesar shift, so the key is complete.
5. The shift applied to this notice reads it whole. The OCR's *yjhijpj* gives *justuau*; the facsimile prints *yjhfjpj*,
   *jusqu'au*.

No plaintext and no existing key was used. The cribs are pattern words in the ciphertext (Lasry's ciphertext-only
category).

## Checks

- Facsimile against OCR (13 Dec 2026): heading B. B. (OCR "88."), *yjhfjpj* (OCR *yjhijpj*); *epgixg*, *Pjuupn*, *yt
  ipxbt* as in the OCR.
- Siblings: the same shift on 26 groups of the series (the two cribs among them) gives French that mostly fits its
  clear context (*écrivez, consigne, partez, sentiment, samedi, minuit, permission, pardon, fou, fâché*), some with
  single-letter OCR slips (*tadme*, *aorle*, *pardop*, *dimancfe*); a few (*embrattwter*, *voparent*, *fai*) are not
  clean. Several sibling notices are separate catalogue entries among 9648-9657 (which also hold other writers'
  notices, e.g. T. F. 19); others (1 Feb, 16 Mar, 23 May, 1 Jun) have none. This folder reads only 9658.
- Statistical validation: 26 letters is below what `docs/_validate.py` can test (see `profile.json`); the key rests on
  the constant shift and the sibling texts.

## Transcription doubts

- yjhfjpj (line 2, third cipher word) - read: f in fourth place; checked: image, decode, transcription; the BnF OCR has i, the facsimile shows f with its crossbar, and f gives jusqu'au where i gives justuau.
- B. B. (heading) - read: B. B.; checked: image, decode, transcription; clear text, not cipher, so the decode passes it through unchanged; the OCR's "88." is the drop-cap B and a B with full stops, as in the other B. B. notices.

## Prior art

The catalogue vetting (13 Dec 2026) found nothing in DECODE, Cryptiana, Lasry's keys, HistoCrypt or Cryptologia. Web
searches here for *Pjuupn*, *epgixg*, *ipxbt* and for the column with *je t'aime* found no reading. Not checked: the
Petite Correspondance database built for *Le Figaro* (a different newspaper) and printed studies of French personal
columns. `prior_solution` is "unknown".

## Remaining gaps

None in the cipher. The clear initials D. and P. R. and the correspondents B. B. are not identified (not cipher).

## Escalation

- [x] siblings: the B. B. series shares the key; several notices are catalogue entries among 9648-9657, not read here
- [x] clear-pages: the notice's clear words supplied the context
- [n/a] known-keys: none needed
- [x] print: facsimile checked against the OCR
- [n/a] key-rebuild: the key is a single shift and complete
- [n/a] retry: nothing unread
