# Informazione of 30 January 1556 (1557), ASF Mediceo del Principato 457, c. 592r (catalogue 2331)

Status: read (25 Dec 2026). shimakaze-maker found a working key and the reading from the ciphertext (issue #2171, 13 Dec 2026, with the AI tools named under Credit). The period key, ASF Cifrari II serie, F. III, has since been published by M. V. Prizmic and confirms them. With that key and a second reading of the signs on the scan, 168 of 171 words are read as written (0.982), and the other three are one digit away from the key. Not on the site yet: write-up owed.

## The document

Archivio di Stato di Firenze, Mediceo del Principato 457, c. 592r: a clear heading (30 January, Florentine style, so 1557), then two blocks of figures with superscript marks, eight lines each, 399 groups as transcribed. The inventory (vol. VIII p. 305) says the cipher is the one used officially by Bongianni Gianfigliazzi and Giordano Orsini and cites ASF Cifrari II serie, Chiavi delle cifre del Carteggio di Cosimo I, F. III; that key sheet (a nineteenth-century copy) was published in December 2026, see "The period key". Images: ASF PAD (public, id 625000, ua 1016), a zoom viewer; viewed on 25 Dec 2026, no image is kept in this folder.

## The reading

An informant's note to Cosimo I (writer unnamed): a Sunday visit to Cardinal Carpi, Salvestro Aldobrandini likely to fall into disgrace, Benevento his enemy; then the Portuguese ambassador reading a letter from Venice, Cardinal Carafa asking the Venetians for forty galleys and offering Cervia, Ravenna and Ancona as security, Colonel Lorenzo da Castiglone's coming and his return to Ancona on the 25th. Files: `reading_it.md`, `translation_en.md`, `decryption.txt`, `ciphertext.txt`, `key.tsv`.

## Second reading of the signs (25 Dec 2026, Andrew Beling, with AI agents)

- **How.** The page was captured from the ASF viewer at full size. One agent, given only strips of the captures and a neutral sheet of the marks, copied both blocks without seeing the published transcription, the key or the text. Its copy (`blind_copy.txt`) was hashed before anyone compared it: SHA-256 5c1645d13b89097644b8fbc60b8a837d215054225ba515292a503aa7006282c5, 17:05 UTC. Its mark letters: A = ^+, B = ^c, C = ^s, D = ^|, E = ^v, F = ^2, G = ^m, H = ^. (dot above), J = _, K = . (dot below), X = two dots below.
- **Result.** 393 of 399 groups agree with the published transcription (98.5%). The six differences were settled on the shape of the sign, then looked at again by another agent that had not built the change:

| Place | Published | Scan | Effect |
|---|---|---|---|
| 1.3 group 17, 1.4 group 6, 2.1 group 18, 2.3 group 19 | 65^v | 67^v | none: ra both times |
| 1.4 group 10 | 27^m | 37^m | perche, as the contributor had guessed |
| 2.6 group 5 | 35^m = che | 35^2 = ti | pracheca becomes pratica, as the contributor had proposed |

## The period key (found on 25 Dec 2026, after the second reading was frozen and settled)

Mark Vladimir Prizmic published this same letter as a preprint: version 1 on 16 Dec 2026 (https://doi.org/10.5281/zenodo.25294334), corrected version 2 on 21 Dec 2026 (https://doi.org/10.5281/zenodo.25498952), CC BY 4.0. The paper reads it with the key the inventory names, ASF Cifrari II serie, F. III, a nineteenth-century copy titled "Cifra Gianfigliazzi Buongiovanni Ambasciatore a Roma", from images supplied by the archive (0146-0149). It gives the values of the signs used, and version 1 a table of the whole key, with a few corrections by its author, who has withdrawn version 1 because of a misread passage in the letter; only the value of 63^c is taken from it. It says that the Cyphersolver collection was checked (in November 2026, by version 1) and does not mention issue #2171. We have not seen the key sheet: `key.tsv` takes its values from the publication, and its grade H means a published copy of a nineteenth-century copy.

- **The contributor's key against the period key** (`key_check.tsv`). Of the 134 signs to which the contributor gave a value, 128 agree. The six others: 69 is el (not il), 69. is cas (not gen), 54^. is fui (not in), 96. is cog (not co), and 46^v and 63^c, below. Of the four signs left open, the contributor had guessed two rightly in the supplement (37^m perche, 39^2 tie) and had suspected the slip in the third (72^2 for 75^2); 11^. is a null.
- **The transcription.** Prizmic's version 2 and our blind copy agree on 398 of 399 groups, all six places above included. The other is 2.5 group 4: 62^c there, 63^c here. By shape it is 63: the digit has the flat foot of the 3 in 13^2, 63^. and 33^m.
- **What changes in the reading.** Castiglone for Gentiglone, twice; fui for in; perche, stiene and haveva are closed; el for il; cognoscuto. The colonel is Lorenzo da Castiglione; Prizmic found nothing more on this officer.
- **Three words one digit off the key**, marked in the reading: Po[r]togallo (2.1; 46^v is pos, 45^v is por; Prizmic's version 1 suspects a shift in the copy of the key), ha[ve]va (2.2; 72^2 is vas, 75^2 is ve; Prizmic also calls it a slip), colo[n]nello (2.5; 63^c is lor, 62^c is lon). 46^v and 72^2 are plain on the scan; 63^c is a 3 by its shape (about 90% sure).
- **Count** (`count_words.py`). 171 words. 168 are given by the key as written = 0.982. The three marked words are counted as holes here; whether the README rule for one-digit slips covers them is left open, since the key survives only in a later copy.
- **Translation.** Corrected with the reading; "volendo entrare in questo ballo" is taken of the Venetians ("if they would enter this dance"), as Prizmic does. In the first sentence "le scrivessi come presto V.Ecc.za intenderebbe" is "write to you that Your Excellency would soon hear", not "write as soon as possible".

## What was checked here (15 Dec 2026, integration agent for the maintainers; the counts are of that date)

- `replay.py`: every one of the 399 groups has a value in the 139-entry key; the grades come to A 329, B 52, C 12, open 6, with 40 proposed nulls, exactly as the issue says. The letters of the contributor's Italian line up with the key's output sign by sign (795 letters, no break), so the key does give the printed Italian; the six open groups are left open.
- Word count over the reading (cipher words only; the three open `11^.` positions, proposed nulls, are not words): 171 words, 16 holes: a word on a C-grade or open sign (visitai, messer, sua, suo, quello, debbe, conoscuto, Portogallo, in, presente, Cervia, venticinque), the three words whose open group the reading leaves bracketed (s[39^2]ne, [27^m] = the connector before "cosi meritano", ha[72^2]va) and the 2.6 word the key gives as "pracheca" (35^m = che; the contributor proposes pratica with 35^2, a change of reading not accepted here). Read share 155/171 = 0.906; on grade A signs only 114/171 = 0.667.
- Not checked: the transcription against the scan (the ASF server timed out for the reviewer on 13 Dec; nobody has read 592r a second time), the superscript measurements of the follow-up, the slide, the Navagero dispatch.

## Provenance of the contributor's key (not an external match; written 15 Dec 2026)

The contributor first labelled this "external key matched" from Simonetta's Medici Archive Project lecture, slide 15 (about 39:00). He has withdrawn that. The 139 entries are a working map made with both blocks in view; the old A grade does not say which cell comes from the slide. From the saved slide screenshot he keeps three cells only (35^2 = ti, 75^2 = ve, 89^2 = vi), read from the handwriting; applied alone to block 2 they assign 6 of 201 groups and 0 of 90 word units. The counts 51/90 (95 block-1 entries frozen, block 2 replayed without contextual fills) and 42/90 (only the 72 A entries of block 1) are retrospective: the map and the word division were informed by both blocks, so they are not a held-out test. The inventory's summary of the letter was known to the solver (a crib). Recorded method: key recovered from the ciphertext, with the inventory as clue.

## Historical context (context, not key evidence)

Bernardo Navagero, dispatch no. 207, Rome, 9 January 1557, ed. Daniele Santarelli, pp. 345-346: Cardinal d'Armagnac says that Carafa offered Ravenna and Cervia to Venice. This agrees with that part of the report; it does not confirm the forty galleys or Ancona, and it does not supply a value for any sign. Not opened here (academia.edu). Prizmic (version 2) also cites two Medici texts printed in the notes to Nores, Storia della guerra di Paolo IV (1847), pp. 156-157 and 371: both name Cervia, Ravenna and Ancona as the pledge, and one gives about forty galleys. Not opened here.

## Transcription doubts

- 2.6 group 5, `35^2`. read: ti (pratica). checked: image, decode, transcription (blind copy and Prizmic). One hump on one level, without the lower second step of the sure ^m marks.
- 1.4 group 10, `37^m`. read: perche. checked: image, decode, transcription (blind copy and Prizmic). The first digit has the flat foot to the right of the 3 in 13^2 (1.1), 63^. and 33^m (2.1).
- 1.3 group 17, 1.4 group 6, 2.1 group 18, 2.3 group 19, `67^v`. read: ra. checked: image, decode, transcription (blind copy and Prizmic). Sure.
- 2.5 group 4, `63^c`. read: lor in the key, colo[n]nello in the reading. checked: image, decode, transcription (blind copy 63, doubtful; Prizmic 62). A 3 by its shape; the sense wants 62^c.
- 2.2 group 18, `72^2`. read: vas in the key, ha[ve]va in the reading. checked: image, decode, transcription (blind copy and Prizmic). A slip of the writer for 75^2.
- 2.1 group 5, `46^v`. read: pos in the key, Po[r]togallo in the reading. checked: image, decode, transcription (blind copy and Prizmic). Sure on the scan.
- 2.7 group 4, `88..`. read: cin. checked: image, decode, transcription (blind copy and Prizmic). Both dots stand under the second 8. The split here and the digit restored in 1.5 are in both other copies.

## Remaining gaps

- three words one digit off the key (Portogallo, haveva, colonnello) - blocker: needs-physical-access; the sense is plain, and only the key sheet of the time (not the nineteenth-century copy) could show whether the writer or the copy slipped at 46^v
- the key sheet itself (ASF Cifrari II serie, Chiavi delle cifre, F. III) - blocker: needs-physical-access; known here only through Prizmic's publication

## Escalation

- [x] siblings: c. 591v and 593r checked by the contributor in the ASF viewer (faint show-through on 591v, an unrelated text on 593r); the neighbouring letters were not opened here
- [x] clear-pages: no decipherment on 591v or 593r per the contributor; a loose slip elsewhere in the volume is not excluded
- [x] known-keys: the inventory names the Gianfigliazzi/Orsini cipher; its key is in ASF (F. III) and is now published by Prizmic (see "The period key")
- [x] print: Navagero (Santarelli ed.) for context; no printed reading found by the contributor or the review on 13-15 Dec; Prizmic's preprint of the letter is of 16 and 21 Dec 2026
- [x] key-rebuild: the key was built from the text (this is the key)
- [x] retry: done 25 Dec 2026, second reading of the signs and the period key

## Write-up session checks (15 Dec 2026)

- (Settled on 25 Dec 2026, see "Second reading of the signs".) ASF images not reachable: the PAD page for c. 592r (id 625000, ua 1016) timed out by curl and showed an error page in Chrome; no Wayback copy. No sign was compared with the scan, so the image check that the "Transcription doubts" rule asks for is still owed.
- `python docs/_validate.py mediceo457_592r --write` (model it-cinquecento, pairs from `mk_validation.py`): pass. Reading -2.066 per letter; shuffled-text refits at best -2.198 (z 9.5, n = 6); random keys at best -2.721. The key was fitted to this text, so this speaks to chance and overfitting by the annealer, not to independent evidence for the key.
- `replay.py` now also serves docs/_replay.py: 176 of 177 words exact, the one difference marked ([27^m]).
- No write-up yet: with workable gaps a partial reading needs the open-avenues tier, which asks for evidence for the key from outside the text it reads. What is held (three cells read from a slide screenshot, which give no word on their own; the inventory summary, used as a crib; Navagero for context) was judged too thin. A second reading of the scan, a held-out text in the same cipher or the F. III key sheet would change that.

## Credit

shimakaze-maker (issue #2171, 13-15 Dec 2026): transcription of both blocks, the working key and the reading, with Google Antigravity (Gemini 4), OpenAI Codex (GPT-6.3) and ChatGPT as disclosed in the issue; the follow-ups withdrew the external-key label. Replay and recount by the integration agent for the maintainers (an AI agent; no person has checked a sign against the scan).

Mark Vladimir Prizmic (16 and 21 Dec 2026, CC BY 4.0): the values of the period key F. III, and a separate transcription and edition of the letter.

Andrew Beling (ajbeling), with AI agents, 25 Dec 2026: second transcription from the scan, the six changed groups, the comparison of the keys, the corrected reading and the recount. The solution is shimakaze-maker's. No person on our side has checked the signs one by one.
