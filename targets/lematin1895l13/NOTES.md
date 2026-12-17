# Le Matin, Petite correspondance, the "L. 13" notices of 13 December 1895 and 13 January 1896 (catalogue 9659-9660)

Status: read (14 Dec 2026): 35 of 37 cipher words read from the key unchanged (0.946), 2 holes (one-letter slips of the print, marked); read under the short-text floor of the read bar (under 40 cipher words, at most 2 holes). Key recovered from ciphertext-only; key state: recovered (Atbash).

Two notices headed "L. 13." in the *Petite correspondance* column of *Le Matin* (Paris), page 4: 13 December 1895
(catalogue 9659) and 13 January 1896 (catalogue 9660, OCR label "Ll3"). Both are wholly in cipher after the label,
with the same key, so they are one target. The notices are addressed to a man (*mon aimé*, itself read after a
one-letter correction); nothing in the text shows the writer's sex (*soucieuse* agrees with *tendresse*).

## Sources

BnF Europeana OCR export (`.archive850/le_matin.zip`, `<year>/<date>/<date>.metadata.fulltext.json`,
`contentAsText[3]`) to find the notices; Gallica facsimiles, page 4 (`f4`), through `openapi.bnf.fr` IIIF for the
transcription: 13 Dec 1895 `bpt6k556518s` (column 2 of the left third, about 76% down), 13 Jan 1896 `bpt6k556560g`
(crop `pct:81,60,19,5`). Crops in `img/` (git-ignored).

## Text and reading

`transcription.txt`, `cipher_words.txt`, `texts/<date>.cipher.txt`, `decryption.txt`, `reading.md`, `translation.md`.

- 13 Dec 1895: *L. 13. Vous avez le meill. de mon coeur, mon aim[é] ; et toute ma joie est dans votre chère tendr.*
  ("You have the best of my heart, my beloved; and all my joy is in your dear tenderness.")
- 13 Jan 1896: *L. 13. Je ne sais si nos deux vies seront touj. sépar. ; [m]ais tu as ma plus intime et soucieuse
  tendr.* ("I do not know whether our two lives will always be kept apart; but you have my most intimate and anxious
  tenderness.")

Counts (measured): 37 cipher groups (18 + 19), 139 letters (67 + 72); 35 read from the key as printed, 2 after a
one-letter correction of the print. Key replay: reproduces, every difference marked; 137 of 139 letters are the
key's output. The column heading of 13 Jan 1896 gives the rate, 1 fr. 25.

## System and key

Atbash: each letter is replaced by its mirror in the alphabet (a z, b y, c x, ..., m n); the same table enciphers and
deciphers. Whole words, word division kept. Four words are cut short by the writer and read as
abbreviations: *nvroo* meill. (meilleur), *glfq* touj. (toujours, printed with its full stop), *hvkzi* sépar.
(séparées), *gvmwi* tendr. (tendresse, in both notices).

## How the key was found

Atbash was among the first systems tried on the OCR text of the 13 Dec notice (the groups looked like whole French
words under a simple substitution); *Elfh zeva ov* gave *Vous avez le* and the rest followed, two words after a one-letter correction. The second notice
(13 Jan 1896) was already catalogued as 9660; a sweep of all Petite correspondance sections of the BnF OCR text of
Le Matin, 1893-1897, with Atbash flagged it and found no other.

## Checks

- Key replay: reproduces, every difference marked (`replay.tsv`).
- `docs/_validate.py`: 139 letters, fr-modern, reading -2.184 per letter, random keys -7.019 (z 7.7); verdict pass.
- Independent check (issue 2430, 15 Dec 2026): minimumnz, with Gemini 4 Neon (Medium) as an AI tool, made a blind transcription of the printed notices from Gallica f4 and decoded it with `key.tsv`: 100% letter agreement; its counts (37 cipher groups (18 + 19), 139 letters (67 + 72)) match the repo. `python docs/_replay.py lematin1895l13` run here: 41 words, 39 exact (95.1%), 2 marked (the printing slips aim[e] and [m]ais), "reproduces". Both keys are trivial, so the value of the check is the transcription and the reading; the profile's `reading_review` is not changed (no grade was given). No person checked the scans; the facsimile was not opened here.

## Transcription doubts

- zrnw (13 Dec) - read: aim[é]; checked: image, decode; Atbash gives *aimd*; w (d) printed for v (e).
- mzrh (13 Jan) - read: [m]ais; checked: image, decode; Atbash gives *nais*; m (n) printed where n (m) belongs.

The OCR export reads *wv* as "\vv", *Elfh* as "El fh", and garbles the end of the 1896 notice
("vfihll'xryl'hv grrowi"); the facsimiles are clear.

## Prior art

Catalogue vetting (13 Dec 2026): no DECODE, Cryptiana, Lasry, HistoCrypt or Cryptologia match. Web searches (14 Dec
2026) for *hlfxrvfhv*, *glfgv nz qlrv* and for ciphered notices in Le Matin found nothing. No earlier reading known.

## Remaining gaps

Not cipher: the correspondents (L. 13) are not identified.

## Escalation

- [x] siblings: catalogue 9660 (13 Jan 1896) read with 9659; every Petite correspondance section of Le Matin 1893-1897 in the OCR export decoded with Atbash: no other notice
- [n/a] clear-pages: the notices have no clear text beyond the label
- [x] known-keys: Atbash
- [x] print: both notices checked against their facsimiles
- [n/a] key-rebuild: Atbash is complete
- [n/a] retry: no group is unread
