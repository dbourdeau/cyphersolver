# Pericard, Paris, 21 July 1593: a small intercepted note with figures and cover words (BnF fr. 3984 f. 152)

**State:** read in part. The key was recovered from the letter itself. All 104 letter signs have a value and the sentences hold together; four cover words for persons or places (Adveniat, Regnum, Tuum, Fiat) are not identified. The cipher is short: 108 signs, 26 words, of which 20 (77%) are counted as sure. That is just over the 75% for "read", but the letter is kept one state lower: 16 of the 27 letter signs occur only once or twice, the transcription is not blind, and four of the 26 words are names nobody has identified.

Where: BnF Français 3984 no. 73, f. 152r, [Gallica view 280](https://gallica.bnf.fr/ark:/12148/btv1b9060633d/f280.item). A narrow slip, 14 lines, mostly clear. The name Pericard comes from the BnF inventory ("Lettre, avec chiffre, du Sr P[ericard]"); the slip has only a mark.

## What was known before

- Satoshi Tomokiyo, Cryptiana, ["fr. 3974-3994"](http://cryptiana.web.fc2.com/code/league.htm), no. 73: "Portions in figure cipher. Undeciphered." (page as fetched on 1 January 2027).
- No decipherment on the slip. The leaves around it were seen only on views 278-282; a clear copy elsewhere in the volume is not excluded.
- Project: no target, issue or pull request found under Pericard, and no catalogue entry for no. 73.
- Two web searches, made after the reading was hashed, found no printed text. The *Mémoires de Nevers* (1665) were not paged through, so a print there is not excluded.

## System

One letter of the alphabet per sign, without word division. Letters are written with figures (1 to 20; 3, 4, 5, 6, 11 and 18 do not occur) or with cover words: planets (Juppiter s, Lune o, Mars r, Saturne t), money and metal (ducatz l, pistoletz m, billon f), and others (poudre e, ciel n, estoille p, vin a, cheval u, vecinos d). Mixed into clear lines, the cover words look like talk of planets and coins.

Four Latin words behave differently. *Adveniat*, *Regnum*, *Tuum* and *Fiat* come from the Lord's Prayer ("adveniat regnum tuum, fiat voluntas tua"), and each stands where the sentence needs a person or a power: "les minitres de ADVENIAT et REGNUM", "TUUM demeureroit mal avec ses ennemys et amys". Their meaning is open. No guess is entered in the key.

## Method and order of work

1. The slip was looked at, and the values were found by hand on a first, lower-resolution view. Runs such as 9 14 9 20 20 9 and 13 9 14 7 13 9 9 12 gave e, t, r, i, s ("retirees"); "se sont retirees", "Flandres" and "la treuue" gave the rest. Transcription and reading therefore grew together: **this is not a blind transcription.**
2. Then the lines were read again at higher zoom, and transcription, key and first reading were hashed before any key sheet was opened and before any search for a printed text. They are in `passes/`, unchanged; SHA-256:
   - `transcription.txt` `9a3bb14478b8d87cdfab17fc2da1df77e2791e35592815ba3deeb1e5a0d7aaa5`
   - `key.tsv` `e4cf59679cc9a8bbcb45d97a947a97d30bf41d054a5acaf4e404115333f27b41`
   - `reading_first.txt` `1b914afd47675445249f1b324bbb2fa18fe70e8a89557340f705560679f674f3`
3. Then the period sheet for "Mr Pericard avec Mr de St Laurin" was read (BnF fr. 3995 no. 50, f. 91v, view 178). It is another cipher, letters for letters, and has no figures from 7 to 20, so it cannot be this key. Tomokiyo's key for Pericard to Mercoeur of 11 July 1593 (fr. 3984 no. 69) does not fit either: he gives 12 n, 19 o, 21 vous, where this letter has 12 s, 19 n.

Tomokiyo's page, with the figure values he prints for no. 69, had been read while the letter was being chosen, before step 1. Those values were not used and do not agree with this key. The order rests on our own record.

## How much this proves

- Key replay (`python docs/_replay.py pericard1593`, adapter `replay.py`, written by the maintainers): of the 22 spelled words every one is what the key gives. The first `reading.md` had "trefve" where the signs give *treuue*; it now has "treuve". The four cover names have no value.
- The maintainers counted again from the files (108 signs, 27 letter signs) and ran 5,000 shuffled keys with their own code: 1.57 words on average, 9 at best, against 17.
- `docs/_validate.py` (104 letter signs, 27 types): reading -1.965 per letter; random keys -4.80 on average, best -3.38; keys fitted to shuffled text -2.58 on average, best -2.42. Verdict: pass. The same solver started from a random key on the real text reaches -1.945, slightly above the reading, so the letter model alone does not single out every value.
- `control.py`: 17 of the 22 spelled words are in the project's French word list; 20,000 shuffled keys give 1.55 on average and 8 at best. The word limits are those of the reading, which favours it. The five others are retirees, renouuer, minitres, emmenent, roiaute.
- Sixteen of the 27 letter signs occur only once or twice. They are fixed by the word they stand in, not by repetition.

## Content

Paris is in turmoil. The League's weak forces have withdrawn to Flanders; Belin has left to renew the truce with "Chombert" (taken here as Schomberg). In the secret council the ministers of two powers say they will leave and take someone with them, who is hidden under *Fiat*. The writer expects a "perilous leap" over the kingship.

## Transcription doubts

- 9? (l. 3, in 12 9? 12) - read: 9; checked: image, decode; faint and broken, the bowl is visible. "se" follows from it.
- 9? (l. 7, in 9 19 9? 19 14) - read: 9; checked: image, decode; the bowl is open and it could be a 7. "emmenent" is therefore probable.
- I (l. 5, 6, 9) - read: 1; checked: image, decode; a short stroke barred at both ends, three times, always a.
- Ciel (l. 3) - read: n; checked: image, decode; one occurrence. "en Flandres" and "de Flandres" both give sense; poudre = e, needed in "minitres de", decides for "en". Probable.
- minitres (l. 5-6) - read: 7 19 7, line end, Saturne; checked: image, decode; no sign for s is visible at the line end.
- tuum (l. 8) - read: tuum; checked: image, decode; written like the clear text, not marked as cipher.
- avec (l. 4, 7, 8) - read: an abbreviation that looks like "aut"; checked: image, decode; the same sign three times, "avec" fits each.
- beatiffié (l. 9, clear) - read: uncertain; checked: image, decode; the sense is unclear.
- two blotted words (l. 5, 6), struck out by the writer - read: not read; checked: image, decode; the sentence is complete without them

"Image" is the contributor's check; the maintainers applied the key again to every sign (`replay.py`) and did not open the scan.

## Remaining gaps

- The persons behind Adveniat, Regnum, Tuum and Fiat - blocker: no-key-material; one use each; other letters in this cipher would be needed, and none is known to us
- The addressee - blocker: no-key-material; not named on the slip
- "en" and "emmenent", probable - blocker: too-short; the sign Ciel occurs once, and one 9 is open and could be a 7

## Escalation

- [x] siblings: no. 69 of the same volume (Pericard to Mercoeur, 11 July 1593) has another key; the maintainers found no other letter in this key in the project
- [x] clear-pages: views 278-282 seen; no decipherment there
- [x] known-keys: the sheet for Pericard and St Laurin (fr. 3995 f. 91v) is another cipher; the keys of the other League letters of 1593 in the project are other ciphers
- [x] print: two web searches by the contributor and one by the maintainers found nothing; the *Mémoires de Nevers* and the *Mémoires de la Ligue* were not paged through
- [n/a] key-rebuild: every letter sign has a value; the four names cannot be found from one use each
- [x] retry: the lines were copied again at higher zoom by the contributor; the maintainers did not compare the copy with the scan

## Files

`transcription.txt`, `key.tsv`, `decode.py` (writes `decryption.txt` and `validation.tsv`; `--check` compares), `control.py`, `reading.md`, `translation.md`, `passes/`, and `replay.py` with `replay.tsv` and `replay.json` (maintainers).

## Credit

Listing as undeciphered: Satoshi Tomokiyo. Transcription, key, reading and translation: KubaFracek with Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz, 1 January 2027. No human palaeographer has checked it. Images: Gallica, BnF; none are stored here.
