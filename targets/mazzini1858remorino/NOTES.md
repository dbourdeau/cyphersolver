# Giuseppe Mazzini to Girolamo Remorino, Genoa, [London], 20 July [1858] (letter VLXXIV; not in the catalogue)

Status: read (short-text floor, README Conventions: under 40 cipher words, at most 2 holes; here 1 hole in 11). 10 of
11 cipher words read with nothing supplied (91%); 1 more read with one supplied letter (r[e]co), a scattered hole. New cipher with its solution: the letter is not in the catalogue, and the edition prints the numbers without a
decipherment (PRIOR_ART.md).

## What it is

A letter of Mazzini from London to Girolamo Remorino, one of his Genoese organisers, printed as unpublished ("Inedita")
in Scritti editi ed inediti, Edizione Nazionale vol. LXI (Epistolario XXXVI), pp. 84-86, from the autograph in the Museo
del Risorgimento, Rome. Dated in the edition's heading "[Londra], 20 luglio [1858]". Eleven cipher groups, all on p. 85,
printed as bare numbers.

In clear, Mazzini refuses a government proposal (the amnesty for political prisoners) and hears of "Muratist intrigues in
Genoa": a plan to put Lucien Murat, Napoleon III's cousin, on the throne of Naples. "Murat, that is the Empire, helped in
Italy by Italian hands, is a real crime." The cipher gives his answer: if that movement breaks out, raise the flag of
National Unity elsewhere at once, at Gen[oa]; where that is impossible, in Lomb[ardy]; and since that needs money they do
not have, limit it to the Duc[hies] and Tusc[any]: direct the work at Lun[igiana], Liv[orno] and Par[ma]. Check whether at
R[e]cco and other points of the Riv[iera] there are fuc[ili] (rifles), where and how many. The only safe way to write was
by the vap[ori] (steamers). The plot came to nothing; a year later the 1859 war changed the map of the Duchies.

## The system and the key

Mazzini's verse book cipher (as in mazzini1859_lugano, mazzini1864brusco, mazzini1870): a Roman numeral picks a line of a
poem, each Arabic number a letter of that line (letters only, accents dropped); the line holds until the next Roman
numeral. ", etc." after a group is Mazzini's own abbreviation mark; most words here are short place names.

Key: Dante, Purgatorio XXIV 145-147, three lines ("E quale annunziatrice degli albori / L'aura di Maggio movesi, e olezza
/ Tutta impregnata dall'erba e dai fiori"), copied from Mazzini's own edition of Dante (Foscolo's Commedia, vol. 3,
Londra: Rolandi, 1843, p. 189; KEY_TEXTS.md). Two readings are fixed by decoded words: line I "degli" (LOMB, TOSC) and
line III "dai fiori" (FUC). The groups use only the numerals I, II and III. A month later (VCIV, 21 August 1858, vol. LXI
p. 142) Mazzini tells the same Genoa group that "three lines alone are few" and sends them again a small dictionary instead,
and that they must find "someone on the English steamers", which is the vap. of this letter.

Found by the Gemini agent (17 Dec 2026) by testing short verse passages against the groups; checked by Claude on the page
image of p. 85, with the key lines read on the page image of the 1843 edition, and decoded with its own decoder.
control.py: 10 of 10 checkable words with the real key; 2000 shuffles of the letters inside each key line give at most 1
(mean 0.00).

## Transcription doubts

Printed type, leaf n100 (p. 85) of the Internet Archive copy. One transcription by Claude from the image; the Gemini
agent's earlier transcription agrees at all 11 groups.

- g01 `II. 16. 2. III, 8., etc.` - read: vap.; checked: image, decode, transcription; a comma is printed after III where a full stop is usual; read as the line numeral III.
- g09 `I. 16. I. 18, 28.` - read: r[e]co; checked: image, decode, transcription; key gives rco. The second "I." is set like the Roman numerals on the page, but under line I it gives no letter; as a digit 1 it would give I.1 = e and the word Recco (the town on the Riviera east of Genoa). Not changed: the e is supplied and marked.
- p. 85 lines 26-29 - read: the passage "18. 28. e altri punti II. 4. 7. 16. si trovino, III. 28. 2. I." printed twice in a row; checked: image, decode, transcription; decoded once it gives riv. and fuc. as in the rest of the letter, decoded twice it adds the same words again; a printer's repeat (the second copy has commas where the first has full stops). Transcribed once, so g09-g11 are I. 16. I. 18, 28. / II. 4. 7. 16. / III. 28. 2. I. 18.

## Remaining gaps

- g09 (rco, read r[e]co with one supplied letter; a scattered hole, within the short-text floor) - blocker: needs-physical-access (the autograph in the Museo del Risorgimento, Rome, would show whether Mazzini wrote 1 or I, and the repeat on p. 85 against the manuscript).

## Escalation

- [x] siblings: VCIV (21 Aug 1858, same Genoa group) has no verse groups, only a dictionary; the 1858 volume LXI has no other letter in this key (Gemini sweep of vols. LVIII-LXIV; checked against the OCR).
- [x] clear-pages: the clear text (Muratist intrigues in Genoa, the flag of National Unity "in another point", funds lacking, "circumstances will guide us") fits the decoded place names.
- [x] print: the edition (vol. LXI) is the only printing; its note says "Inedita" and gives no decipherment (PRIOR_ART.md).
- [x] known-keys: Dante Inferno I (1859) and XX, Petrarca, Byron, Foscolo, Manzoni, Berchet do not read this letter.
- [x] key-rebuild: not needed; the key is a complete printed text, so every (line, position) value is known.
- [x] retry: g09 retried under all three lines; only I.1 for the second "I." gives a word.
- [ ] physical: the autograph (Museo del Risorgimento, Rome) not seen.

## Checks

- `python3 replay.py --write`; `python3 docs/_replay.py mazzini1858remorino --check`.
- `python3 control.py`: 10/10 checkable words; 2000 line-wise shuffles max 1.
- `docs/_check_profile.py`, `docs/_check_terms.py`, `docs/_check_reading.py`: results in the PR.

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) found the key and made the first
transcription. Anthropic Claude Opus 5.5 (lead) checked every group on the page image, found the key lines in Mazzini's
own 1843 edition of Dante, and wrote this folder.
