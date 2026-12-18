# Giuseppe Mazzini to Adriano Lemmi, [London, August 1868] (letter VMMMDCCLXXVII; not in the catalogue)

Status: read in part. 31 of 36 cipher words read with nothing supplied (86%); 2 more read with one supplied letter
(que[s]ta, avertir[e]); 3 not read. New cipher with its solution: the letter is not in the catalogue, and the edition
prints the numbers without a decipherment (PRIOR_ART.md).

## What it is

A letter of Mazzini from London to the Livornese banker Adriano Lemmi in Florence, printed as unpublished ("Inedita") in
Scritti editi ed inediti, Edizione Nazionale vol. LXXXVII (Epistolario LIV), pp. 155-159, from the autograph in the
Museo del Risorgimento, Rome (fondo A. Lemmi). Undated; the edition places it in August 1868, between letters of 1 and
24 August. Two passages are in cipher, 36 groups in all, printed as bare numbers.

In clear, Mazzini argues that Italy, "dead, inert, sceptical" after Aspromonte and Mentana, holds every cause of revolution
and needs "a strong initiative crowned with success". The cipher then says: "this initiative I hold in my fist in the
South", certainly [of a rising] immediate, in other important [places] elsewhere; "I lack one [..] thousand francs". He asks
Lemmi, if he can find "men of speculation", to put two proposals to them, both in cipher: either, the rising having
succeeded, to repay one hundred thousand francs; or to warn them three, four or five days before, so that they can
"speculate on funds that will naturally fall", that is, sell Italian government stock before the news. A clear
postscript adds that the two conditions could be combined for the lender's greater security.

Context: Lemmi was Mazzini's chief financial backer in the 1860s. In 1868-1870 Mazzini prepared risings in the South and
in Sicily (the Messina committee letter VMMMMXL of 4 Dec 1869 is in the same key; not part of this submission).

## The system and the key

Mazzini's verse book cipher (as in mazzini1870, mazzini1869clarina, mazzini1864brusco): a Roman numeral picks a line of a
poem, each Arabic number a letter of that line (letters only, accents dropped); the line holds until the next Roman
numeral. ", etc." after a group is Mazzini's own abbreviation mark.

Key: Alessandro Manzoni, Adelchi (1822), chorus of Act III ("Dagli atrii muscosi, dai Fori cadenti"), lines 1-12
(KEY_TEXTS.md). The line "atrii" (with two i) is fixed by four decoded words. It is the second Adelchi chorus Mazzini
used as a key: the Ermengarda chorus of Act IV is the key of mazzini1870giarrizzo.

Found by the Gemini agent (17 Dec 2026) by running the numbers against Italian verse after the known Mazzini keys
failed; checked by Claude on the page images and with its own decoder. control.py: 31 of 31 checkable words with the real
key; 2000 shuffles of the letters inside each key line give at most 2 (mean 0.07).

## Transcription doubts

Printed type, leaves n155 (p. 158) and n156 (p. 159) of the Internet Archive copy. The doubts are groups that do not give a
word; the print is clean at each. Independent transcription: the Gemini agent's, made before Claude's; the two agree at
all 36 groups.

- g01 `VIII.1.2.16.28.18.` - read: que[s]ta; checked: image, decode, transcription; key gives queta, no number for the s is printed (VIII.17 or 21 would give it). Supplied, marked.
- g11 `11.15.7.22.` - read: hole; checked: image, decode, transcription; after III.1.3 ("di") line III gives atcv. Under line I the same numbers give moto ("di moto immediato"), so Mazzini seems to have left out an "I." marker; every line tried (only line I gives a word). Not counted as read.
- g15 `XI.19.20.21.9.` - read: hole; checked: image, decode, transcription; key gives sprd; the group names line XI; no line gives a word that fits.
- g20 `16.29.` - read: hole; checked: image, decode, transcription; key gives sn under line I (se under line II), probably an abbreviated number of thousands; not read.
- g32 `III.2.22.20.21.15.3.28.` - read: avertir[e]; checked: image, decode, transcription; the final e is not printed. Supplied, marked.

## Remaining gaps

- g11 (atcv / moto), g15 (sprd), g20 (sn) - blocker: needs-physical-access (the autograph in the Museo del Risorgimento, Rome, would show whether the numbers are misprinted or Mazzini's slips).

## Escalation

- [x] siblings: the letter to the Messina committee (VMMMMXL, 4 Dec 1869, vol. LXXXVIII p. 254) decodes with the same key; the Gemini sweep of vols. LXXIV-LXXXVIII found no other letter in it.
- [x] clear-pages: the clear text around the cipher (Italy ripe for revolution, "uomini di speculazione", "due proposte") fits the decoded words.
- [x] print: the edition (vol. LXXXVII) is the only printing; its note says "Inedita" and gives no decipherment; no other printing found (PRIOR_ART.md).
- [x] known-keys: Dante (Inferno XX), Petrarca, Byron, Foscolo, Manzoni (Ermengarda), Berchet do not read this letter.
- [x] key-rebuild: not needed; the key is a complete printed text, so every (line, position) value is known.
- [x] retry: g01, g11, g15 and g20 retried under all twelve lines of the key; only g11 gives a word (moto, line I).
- [ ] physical: the autograph (Museo del Risorgimento, Rome, fondo A. Lemmi) not seen; it would settle g11, g15, g20.

## Checks

- `python3 replay.py --write`; `python3 docs/_replay.py mazzini1868lemmi --check`.
- `python3 control.py`: 31/31 checkable words; 2000 line-wise shuffles max 2.
- `docs/_check_profile.py`, `docs/_check_terms.py`, `docs/_check_reading.py`: results in the PR.

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) found the key and made the first
transcription. Anthropic Claude Opus 5.5 (lead) checked every group on the page images and wrote this folder.
