# Jacob Jan Hamel Bruynincx (Vienna) to Cornelis Calkoen (Constantinople), letter no. 2, 15 January 1737: a homophonic number cipher (Nationaal Archief 1.02.20 inv. 33, scan 114; catalogue 7101)

Status: read (10 Dec 2026): 76 of 77 cipher words read (98.7%), one word lost whole in a hole of the paper; key recovered
based on adjacent plaintext (the pencil letters of a later reader on the page, and the letter's clear words), contributed by
David Oranchak (issue #1723).

The Hague, Nationaal Archief, 1.02.20 (Inventaris van het archief van de Legatie in Turkije, 1668-1810), inv. 33 ("Brieven
van J.J. Hamel Bruynincx, gezant te Wenen"), 160 scans, IIIF through `zvt.nationaalarchief.nl/api/eads/1.02.20/clevels/33`.
Letter no. 2 is scans 112-116: 112 right is headed "N.o 2. Vienne le 15. Janv.r 1737. Monsieur" with the receipt note
"Reçû le 8.e fevrier 1737 / Rep: le 24.e d.to N.o 5."; 113 and 115 are clear French; 114 holds the cipher (left page 23
lines, right page 11 lines, then clear French); 116 left closes the letter with the signature "J. J. Hamel Bruÿnincx" and a
postscript (116 right is letter no. 4 of 16 February 1737). Catalogue 7101 (vetted 8 Dec 2026, "unglossed cipher passages").
Images are not kept in the repository; the site crops come from the IIIF image of scan 114
(`service.archief.nl/iip/iipsrv?IIIF=34/fd/7c/b8/c7/d3/44/b7/b9/69/10/ad/45/2c/5e/94/7b027a88-533d-48ef-90cc-883c87a9e955.jp2`).

**Contributed by David Oranchak (GitHub doranchak), issue #1723, 10 Dec 2026**, with Claude Opus 5.5, and published the same
day as his own report, `https://doranchak.github.io/misc-crypto-mysteries/hamel-bruynincx-1737-cipher/`. His data files as
downloaded on 10 Dec 2026 are in `contributor_oranchak/` (transcription, key, line-by-line reading, plaintext, translation,
validation summary; SHA-256 in `SHA256SUMS`). His solver and scripts were not run here.

## What the contributor reports (his figures, not re-run)

- 34 cipher lines, 369 legible groups, 92 distinct numbers (1-186); uncertain groups, partly lost groups and holes marked.
- Key: 91 numbers for 24 letters (`contributor_oranchak/key.txt`); 186 unexplained; 136 read from context (damaged); 50 = p
  off the table pattern.
- Method, in his words on the report page: key from adjacent plaintext (the pencil working letters and the letter's own clear
  text), extended by a ciphertext-only solver (azsolve.c, a C port of AZdecrypt's core, Jarl Van Eycke's French 5-grams, clear
  words held fixed). A blind run with no key: the eight best restarts agree with the final key on 77-92% of tokens. Controls:
  four passages of Voltaire's *Candide* enciphered with the same table and solved blind, 93-99% of tokens right.
- Pencil letters: a later reader wrote letters over L16-L20 ("...e avant la campagne; l'on croi[t] icy, que la Russie"), 41 in
  all; 38 agree with the key, three on L16 do not (87 glossed o, 22 r, 26 t; the key has e, s, r).
- The issue form says the key was obtained "from the ciphertext alone"; his report's own method line says key from adjacent
  plaintext. The adjacent-plaintext category is used here.

## Checked here (10 Dec 2026)

- **Transcription against the full-resolution IIIF image (4920 x 3860).** The catalogue's opening groups
  `13.6.22.33.51.57.34.19` and `7.21.30.64.49.80.8.73.103.56.59.72` agree with his L01-L02. R01 reads `114.186.18.6.18.6`
  ("de [186] même"): the catalogue entry's `166.13` was a misreading. Line L07 reads `57. 1_ [hole] 67. 6. 103.`: the group
  he read `?7` has the tall-looped 6 of the hand (the same 67 as "mille" on L06) and the next is a small 6 (he read `8?`), so
  the word is "[h]o[m]mes" (o ? m e s), not "o..os". transcription.txt is his file with that one change.
- **Key replay** (`replay.py`, `python docs/_replay.py hamel1737`, output `replay.tsv`): all 369 groups with a key value give the
  reading; 76 words, 65 exact, 11 with marked letters, 0 unmarked; result "reproduces (every difference marked)". 370 legible
  groups with 186; 5 partly lost groups; 7 holes.
- **Table structure** (counted here from his key): numbers 1-27, 28-54, 82-108 and 109-135 are rows of 27 in which a column
  gives one letter: 61 of the 62 key numbers in those rows agree (50 = p, in column 23 with 23 = y, is the exception). Row
  55-81 is in another order, and 136-185 is too sparse to judge. This structure is independent of the language model.
- **Statistical test** (`mk_validation.py` -> `validation.tsv`, `python docs/_validate.py hamel1737`, model fr-1750-nospace):
  369 read tokens, 91 types; reading -2.434 per letter; random keys mean -6.472, best -5.368 (z 11.7); keys annealed onto
  shuffled ciphertext best -2.962 (z 20.6); annealer on the real text -2.869. Verdict: pass.
- **The pages around it.** Scans 112, 113, 115 and 116 are clear text: no other cipher in letter no. 2. Scan 113 ends "dans une
  conjoncture aussi" with the catchword "delicate", so "Delicate." at the top of scan 114 ends the sentence on the language
  Monsieur de Thalman is to hold at the Porte; it is not a heading (his report and the issue print it as one).
- **His plaintext against the cipher.** It adds "de" after the clear "en forme" (no group carries it; the line end is torn, so
  a clear "de" may be lost there), and silently corrects the clerk's aute, negotiaions and supecte. reading.txt marks all of
  these. "l'on croit icy que la Russie;" has no verb: the cipher ends with "Russie" on L20 and the clear "Et que" follows at
  once, with no gap on the page.
- **Pencil letters.** Over L16-L20 only; seen on the image (faint, small). Who wrote them and when is not known. They are the
  "lower-left pencil superscripts" that catalogue 7101 kept outside its scope; the new reading is the other cipher lines.
- **Names.** Carlson and Hepken are Edvard Carlson (Carleson) and Carl Fredrik von Höpken, Sweden's chargés d'affaires at the
  Porte, whose own dispatches of 1735-1741 are targets here (`hopken1735`, `hopken1739`, `hopken1740`).
- **Clear text** before and after the cipher (scans 113 and 114) transcribed here from the IIIF images for reading.txt.
- Prior art: as in the catalogue vetting of 8 Dec 2026 (DECODE, Tomokiyo, Lasry, the Dutch inventories, exact-date searches:
  no reading). Nothing was published before the contributor's report of 10 Dec 2026.

## Reading

`reading.txt` (running French with the clear text in ⟨⟩), `translation.txt` (English). 77 cipher words, 76 read, 1 hole:
**98.7%**. Eight words have letters supplied where the paper is lost ([t]rente, quar[an]te, p[ar], t[r]aitté, p[o]ur, c[o]mme,
puis[s]ance, and the m of [h]o[m]mes) and four have letters the encipherer left out ([h]ommes, aut[r]e, negotia[t]ions,
su[s]pecte); each is marked and replayed.

## Remaining gaps

- One word lost whole in the hole of L07-L08 (probably "le": "qu'il doit p[ar] [...] t[r]aitté") - blocker: illegible; the paper is lost there
- Group 186 (R01, between "de" and "même") - blocker: no-key-material; occurs once, the sentence reads without it, the rows 136-185 are too sparse to place it; a null or a slip

## Escalation

- [x] siblings: scans 112, 113, 115 and 116 of letter no. 2 opened: clear text. The other letters of inv. 33 (160 scans) were not swept for cipher in the same key; a follow-up, not a gap of this letter.
- [x] clear-pages: the pencil letters over L16-L20 are the only decipherment on the page; no clear copy found in inv. 33 around the letter.
- [x] known-keys: catalogue vetting (8 Dec 2026): the inv. 17 keys, the Haarsolte table (scan 102) and the Latin table (scan 39) do not fit.
- [x] print: catalogue vetting searches (editions, Dutch inventories, exact date, both correspondents): no reading.
- [n/a] key-rebuild: every group but 186 already has a value that reads; the key replays the whole passage.
- [x] retry: the uncertain groups re-read on the full-resolution image (L07 corrected to 67 6, the rest confirmed).

## Transcription doubts

- 6? (L02, last group, *possible*) - read: 6 = e; checked: image, decode; the group is at the torn edge, the word needs e
- 10? (L04, *la* of "à la Russie") - read: 10 = a; checked: image, decode; faint, looks like 11 (d) on the image, the sentence needs a
- 136? (L05, *les*) - read: 136 = s; checked: image, decode; damaged at the hole, read from context
- ?0 (L05, *[t]rente*) - read: partly lost, not used; checked: image, decode; t supplied
- 57 1_ # 67 6? 103 (L07, *[h]o[m]mes*) - read: o, lost, hole, m e s; checked: image, decode, transcription (his ?7 8?); 67 read as in L06, h not written
- 1_ (L07 end, L08, *p[ar]*, *t[r]aitté*) - read: partly lost, not used; checked: image, decode; letters supplied
- 15? (L09, *auxi*) - read: 15 = x; checked: image, decode; smudged
- 16? (L11 end, *c[o]mme*) - read: 16 = c; checked: image, decode; at the torn edge
- 7_ (L12 end, *puis[s]ance*) - read: partly lost, not used; checked: image, decode; s supplied
- 37? (R05, *guarde*) - read: 37 = a; checked: image, decode; second digit unclear (4 or 7), 34 would give i
- 33? (R05, *guarde*) - read: 33 = e; checked: image, decode; second digit unclear
- pencil 22 r?, 87 o, 26 t? (L16) - read: the key's s, e, r; checked: image, decode; the pencil letters disagree with the key and the sense ("se faire")

## Corrections to the catalogue and DECODE

- Catalogue 7101: the right-page anchor `...119.114.166.13.6.18.6` is `...119.114.186.18.6.18.6`.
- Not on DECODE (searched in the catalogue vetting): a new record can be proposed with the transcription and reading.

## Credits

David Oranchak (doranchak), with Claude Opus 5.5: transcription, key, solver runs and controls, reading and translation
(issue #1723). The project: catalogue 7101 (found and vetted in the Nationaal Archief sweep, 8 Dec 2026); the L07 correction,
the replay, the statistical test, the clear text and the reading in running text (10 Dec 2026).
