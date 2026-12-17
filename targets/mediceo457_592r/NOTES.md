# Informazione of 30 January 1556 (1557), ASF Mediceo del Principato 457, c. 592r (catalogue 2331)

Status: in progress (read in part, 15 Dec 2026; held back from write-up until the doubtful signs can be checked on the folio). A working key of 139 types, found by shimakaze-maker (issue #2171, with Antigravity/Gemini, OpenAI Codex and ChatGPT) from the text of the two blocks; NOT an external key match. 155 of 171 words read as sense (90.6%, counted here), 114 of them on grade A signs only. Not on the site yet: write-up owed.

## The document

Archivio di Stato di Firenze, Mediceo del Principato 457, c. 592r: a clear heading (30 January, Florentine style, so 1557), then two blocks of figures with superscript marks, eight lines each, 399 groups as transcribed. The inventory (vol. VIII p. 305) says the cipher is the one used officially by Bongianni Gianfigliazzi and Giordano Orsini and cites ASF Cifrari II serie, Chiavi delle cifre del Carteggio di Cosimo I, F. III; that key sheet is not online. Images: ASF PAD (public); not opened here, not copied.

## The reading

An informant's note to Cosimo I (writer unnamed): a Sunday visit to Cardinal Carpi, Salvestro Aldobrandini likely to fall into disgrace, Benevento his enemy; then the Portuguese ambassador reading a letter from Venice, Cardinal Carafa asking the Venetians for forty galleys and offering Cervia, Ravenna and Ancona as security, Colonel Lorenzo da Gentiglone's coming and his return to Ancona on the 25th. Files: `reading_it.md`, `translation_en.md`, `decryption.txt`, `ciphertext.txt`, `key.tsv`.

## What was checked here (15 Dec 2026, integration agent for the maintainers)

- `replay.py`: every one of the 399 groups has a value in the 139-entry key; the grades come to A 329, B 52, C 12, open 6, with 40 proposed nulls, exactly as the issue says. The letters of the contributor's Italian line up with the key's output sign by sign (795 letters, no break), so the key does give the printed Italian; the six open groups are left open.
- Word count over the reading (cipher words only; the three open `11^.` positions, proposed nulls, are not words): 171 words, 16 holes: a word on a C-grade or open sign (visitai, messer, sua, suo, quello, debbe, conoscuto, Portogallo, in, presente, Cervia, venticinque), the three words whose open group the reading leaves bracketed (s[39^2]ne, [27^m] = the connector before "cosi meritano", ha[72^2]va) and the 2.6 word the key gives as "pracheca" (35^m = che; the contributor proposes pratica with 35^2, a change of reading not accepted here). Read share 155/171 = 0.906; on grade A signs only 114/171 = 0.667.
- Not checked: the transcription against the scan (the ASF server timed out for the reviewer on 13 Dec; nobody has read 592r a second time), the superscript measurements of the follow-up, the slide, the Navagero dispatch.

## Provenance of the key (not an external match)

The contributor first labelled this "external key matched" from Simonetta's Medici Archive Project lecture, slide 15 (about 39:00). He has withdrawn that. The 139 entries are a working map made with both blocks in view; the old A grade does not say which cell comes from the slide. From the saved slide screenshot he keeps three cells only (35^2 = ti, 75^2 = ve, 89^2 = vi), read from the handwriting; applied alone to block 2 they assign 6 of 201 groups and 0 of 90 word units. The counts 51/90 (95 block-1 entries frozen, block 2 replayed without contextual fills) and 42/90 (only the 72 A entries of block 1) are retrospective: the map and the word division were informed by both blocks, so they are not a held-out test. The inventory's summary of the letter was known to the solver (a crib). Recorded method: key recovered from the ciphertext, with the inventory as clue.

## Historical context (context, not key evidence)

Bernardo Navagero, dispatch no. 207, Rome, 9 January 1557, ed. Daniele Santarelli, pp. 345-346: Cardinal d'Armagnac says that Carafa offered Ravenna and Cervia to Venice. This agrees with that part of the report; it does not confirm the forty galleys or Ancona, and it does not supply a value for any sign. Not opened here (academia.edu).

## Transcription doubts

- 2.6 group 5, `35^m`. read: che (so the word is pracheca). checked: nothing; the contributor's follow-up measures the superscript at 11 px against single-hump comparators of 10-13 px and double-hump 16-19 px on the 2000 x 2829 recto, and proposes 35^2 = ti (pratica). Left open: a reading change waits for a second reader.
- 2.2 group 18, `72^2` (haveva), possibly a slip or a misread 75^2 (ve); 1.3 group 13, `39^2` (stiene, proposed tie); 1.4 group 10, `27^m` (perche): conjectures of the supplement, not in the counts.
- 2.7 `88..` = cin is tentative; the split in 2.7 and the restored digit in 1.5 are the contributor's editorial choices (397 groups in the first transcription).
- The name read Lorenzo da Gentiglone needs a second reader.

## Remaining gaps

- a second reader of the 592r signs on the ASF scan, and the 12 grade-C and 6 open types - blocker: workable; open PAD images (id 625000, ua 1016) and check each against the transcription
- the three words with an open group (stiene, perche, haveva) and the 2.6 word (pracheca / pratica) - blocker: workable; depends on the second reading of the superscripts
- the key sheet itself (ASF Cifrari II serie, Chiavi delle cifre, F. III) - blocker: needs-physical-access; not online, would settle the whole key
- the name Lorenzo da Gentiglone - blocker: workable; needs the images

## Escalation

- [x] siblings: c. 591v and 593r checked by the contributor in the ASF viewer (faint show-through on 591v, an unrelated text on 593r); the neighbouring letters were not opened here
- [x] clear-pages: no decipherment on 591v or 593r per the contributor; a loose slip elsewhere in the volume is not excluded
- [x] known-keys: the inventory names the Gianfigliazzi/Orsini cipher; its key is in ASF (F. III), not online, so no external key is held
- [x] print: Navagero (Santarelli ed.) for context; no printed reading of this letter found by the contributor or the review
- [x] key-rebuild: the key was built from the text (this is the key)
- [ ] retry: not done; waits on the second reading of the superscripts

## Write-up session checks (15 Dec 2026)

- ASF images not reachable: the PAD page for c. 592r (id 625000, ua 1016) timed out by curl and showed an error page in Chrome; no Wayback copy. No sign was compared with the scan, so the image check that the "Transcription doubts" rule asks for is still owed.
- `python docs/_validate.py mediceo457_592r --write` (model it-cinquecento, pairs from `mk_validation.py`): pass. Reading -2.066 per letter; shuffled-text refits at best -2.198 (z 9.5, n = 6); random keys at best -2.721. The key was fitted to this text, so this speaks to chance and overfitting by the annealer, not to independent evidence for the key.
- `replay.py` now also serves docs/_replay.py: 176 of 177 words exact, the one difference marked ([27^m]).
- No write-up yet: with workable gaps a partial reading needs the open-avenues tier, which asks for evidence for the key from outside the text it reads. What is held (three cells read from a slide screenshot, which give no word on their own; the inventory summary, used as a crib; Navagero for context) was judged too thin. A second reading of the scan, a held-out text in the same cipher or the F. III key sheet would change that.

## Credit

shimakaze-maker (issue #2171, 13-15 Dec 2026): transcription of both blocks, the working key and the reading, with Google Antigravity (Gemini 4), OpenAI Codex (GPT-6.3) and ChatGPT as disclosed in the issue; the follow-ups withdrew the external-key label. Replay and recount by the integration agent for the maintainers (an AI agent; no person has checked a sign against the scan).
