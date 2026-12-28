# Paris, BnF Copte 70, f. 334v: two lines of cipher at the end of a Holy Week book, 1319

Status: read (27 Dec 2026). Two lines, 52 signs, ten words, in Bohairic Coptic; the usual cipher of the Coptic scribes. No earlier decipherment found. É. Amélineau noted in 1890 that some of the letters seemed secret and others undecipherable.

Bibliothèque nationale de France, Département des Manuscrits, Copte 70: Holy Week lectionary, Bohairic and Arabic, 335 leaves; once in the libraries of the chancellor Séguier and of Coislin, bishop of Metz, then Saint-Germain-des-Prés no. 51.
Scan: <https://gallica.bnf.fr/ark:/12148/btv1b100872043>, view 343 (black and white, from microfilm). Left page = f. 334v (the right page is numbered 335). BnF notice: <https://archivesetmanuscrits.bnf.fr/ark:/12148/cc108597r>.

## Text

    cipher l. 1: ⲉⲑⲃⲉ ⲫϯ ⲁⲣⲓⲡⲁⲙⲉⲩⲓ ⲁⲛⲟⲕ ⲡⲓⲣⲉϥⲉⲣ-
    cipher l. 2: -ⲛⲟⲃⲓ ⲣⲁⲫⲁⲏⲗ · ⲫϯ ⲉϥⲉϯ ϣⲉⲃⲓⲱ ⲛⲱⲧⲉⲛ
    clear l. 3:  [abbreviations: "year of the Martyrs"] ⲁ̅ⲗ̅ⲋ̅ ϧⲉⲛ ⲭⲟⲓⲁⲕ [two signs]

"For God's sake, remember me, the sinner Raphael. May God give you a reward." Then in clear: "(year of the Martyrs) 1036, in Choiak ...".
Choiak 1036 of the Martyrs is late November to late December 1319. The two signs after "Choiak" are probably the day and were not read.

The note does not say that Raphael wrote the book. "The sinner" with a name, a request to be remembered and a date are what scribes put at the end of a book, so he is probably the scribe. No other source for him was found. Another Raphael wrote the note of 1262 in Hamburg (`pischoihorol15`), 57 years earlier.

## The cipher

The nine units, tens and hundreds, each row reversed (`key.tsv`; `decode.py` applies it to `signs.txt` and checks that the key is the known table with nothing added). ⲫ, ϣ and ϯ stay as they are. Two kinds of disguise make it look like an unknown script:

- ⲉ is three level strokes three times and a tall ⲉ with a long middle bar six times; ⲛ is three upright strokes once and two strokes on a base three times.
- Many letters are bent out of shape: ⲑ, ⲕ, ⲗ, ⲝ, ⲡ, ⲃ, and the ⲫ inside the name.

The same key stands written out in another Paris book, Copte 77, f. 207r (view 210), after a word list: ⲁⲑ ⲃⲏ ⲅⲍ ⲇⲋ, ⲓϥ ⲕⲡ ⲗⲟ ⲙⲝ, ⲣ + a sign like ⲯ, ⲥⲱ ⲧⲯ ⲩⲭ.

## Checks

- The key was known before the text and fits without a change.
- Repeated signs of a clear shape keep one value: tall ⲉ (6 times), ϥ (5), Z-shaped sign for ⲣ (4), ⲗ and ⲏ (2 each in the same shape), ⲓ (2), ⲕ (2).
- Nine of the 52 signs are not settled by shape alone (below); the second reader also doubted signs 8 and 14 of line 1 (ⲣ, ⲩ). The other 43 give ⲉⲑⲃⲉ ⲫϯ, ⲡⲓⲣⲉϥⲉⲣⲛⲟⲃⲓ, ⲉϥⲉϯ and ϣⲉⲃⲓⲱ without help.
- **Blind second reading** (27 Dec 2026): a separate model session had only the crops and the table. It counted the same 52 signs and got the same text. It read the last word as ⲛⲱⲧⲉⲛ, where the first reading had ⲛⲉⲙⲉⲛ. The reading was changed: the crossed sign (24) has a foot that ϯ lacks, and ϯ ϣⲉⲃⲓⲱ takes ⲛ- of the person who gets the reward. Sign 23 is weaker: it does not look like the ⲥ of ϣⲉⲃⲓⲱ and comes close to the tall ⲉ, though no stroke above the bar shows.
- **Claims review** (27 Dec 2026, a third model session, with the images and catalogues): text and counts confirmed; it had the last two signs added to the doubtful ones.
- The date in clear agrees with Amélineau and Delaporte.
- Too short for the statistical test (52 signs; no Bohairic letter model in `lang/`).

## Transcription doubts

- l. 1, sign 7 (ⲑ = ⲁ) - read: from the word; checked: image, decode, independent transcription; rubbed out, only specks are left
- l. 1, signs 11 and 12 (ⲑ, ⲝ = ⲁ, ⲙ) - read: from the word ⲁⲣⲓⲡⲁⲙⲉⲩⲓ; checked: image, decode, independent transcription; a small crossed sign and a slanting loop, both disguised
- l. 1, sign 16 (ⲑ = ⲁ) - read: from the word ⲁⲛⲟⲕ; checked: image, decode, independent transcription
- l. 1, sign 19 (ⲡ = ⲕ) - read: from the word ⲁⲛⲟⲕ; checked: image, decode, independent transcription; may be a ⲡ in the form ϖ
- l. 2, sign 7 (ⲫ) - read: from the name; checked: image, decode, independent transcription; not the form of the two clear ⲫ
- l. 2, sign 9 (ⲃ = ⲏ) - read: from the name; checked: image, decode, independent transcription; close to the ⲏ of l. 2, sign 3, but with a rounder arch

- l. 2, signs 23 and 24 (ⲥ, ⲯ = ⲱ, ⲧ) - read: from the word ⲛⲱⲧⲉⲛ and the grammar; checked: image, decode, independent transcription; first taken as ⲉ and ⲙ (ⲛⲉⲙⲉⲛ, "with us")

The name rests on ⲣⲁ.ⲁ.ⲗ by shape; only Raphael fits.

## Remaining gaps

- none in the cipher. In the clear line, the two signs after "Choiak" (probably the day) were not read.

## Escalation

- [x] siblings: the last leaves of the book looked at; no other cipher
- [x] clear-pages: f. 335v has a prayer and an Arabic request in other hands, no plain copy
- [x] known-keys: the usual cipher
- [x] print: see prior art
- [n/a] key-rebuild: the table is the known one
- [x] retry: last word read again after the second reading

## Prior art

- É. Amélineau, handwritten catalogue of the BnF's Coptic manuscripts (1890), [f. 53r, Gallica view 115](https://gallica.bnf.fr/ark:/12148/btv1b53138759x/f115.image): the book ends at f. 334 "par des lettres qui me semblent secrètes et d'autres indéchiffrables"; he copies ≡ⲁⲏ≡ ⲫϯ "etc." and gives no reading. He read the date, 1036 of the Martyrs.
- J.-B. Chabot, *Revue des bibliothèques* 16 (1906), p. 360, no. 70: "A. D. 1390", nothing on the lines. Amélineau's own figure looks like 1390 or 1330, so Chabot probably copied it; this is a guess.
- L. Delaporte, *Revue de l'Orient chrétien* 15 (1910), p. 150-151, no. 46: date from the final note, 1319; nothing on the cipher.
- O. H. E. Burmester, *Le lectionnaire de la semaine sainte*, Patrologia Orientalis 24 (1933), foreword: his manuscript P1, the second oldest dated copy; no word like *cryptogram* in the OCR of volumes 24 and 25.
- BnF notice: "Textes en copte".
- A. Delattre, *Acta Orientalia Belgica* 36 (2023), pp. 185-204: not listed (he does not claim to be complete), nor in the numbers of Wisse 1979 and van Lantschoot that he cites. Wisse and Doresse themselves were not seen.
- Web search for the shelfmark with *cryptogram*, *Raphael*, *1319*: nothing.

The reading was made before Amélineau's note was found.
