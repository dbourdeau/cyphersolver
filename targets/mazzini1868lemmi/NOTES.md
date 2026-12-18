# Three Mazzini letters of 1868-1869 in one key, Manzoni's Adelchi chorus (not in the catalogue)

Letters: to Adriano Lemmi, [London], 19 August [1868] (VMMMDCCLXXVII); to Federico Campanella, 9 January 1869
(VMMMDCCCXXXVI); to the Committee of Messina, [Lugano], 4 December [1869] (VMMMMXL).

Status: read in part. 44 of 54 cipher words read with nothing supplied (81%): Lemmi 31/36, Campanella 4/7, Messina 9/11;
2 more read with one supplied letter (que[s]ta, avertir[e]); 8 not read. New cipher with its solution: none of the letters
is in the catalogue. The Lemmi and Campanella numbers are printed bare; the Messina letter is printed from Aurelio Saffi's
copy, which glosses most groups in brackets (a contemporary partial decipherment, credited; PRIOR_ART.md).

## What it is

A letter of Mazzini from London to the Livornese banker Adriano Lemmi in Florence, printed as unpublished ("Inedita") in
Scritti editi ed inediti, Edizione Nazionale vol. LXXXVII (Epistolario LIV), pp. 155-159, from the autograph in the
Museo del Risorgimento, Rome (fondo A. Lemmi). Dated in the edition's heading "[Londra], 19 agosto [1868]". Two passages are in cipher, 36 groups in all, printed as bare numbers.

In clear, Mazzini argues that Italy, "dead, inert, sceptical" after Aspromonte and Mentana, holds every cause of revolution
and needs "a strong initiative crowned with success". The cipher then says: "this initiative I hold in my fist in the
South", certainly [of a rising] immediate, in other important [places] elsewhere; "I lack one [..] thousand francs". He asks
Lemmi, if he can find "men of speculation", to put two proposals to them, both in cipher: either, the rising having
succeeded, to repay one hundred thousand francs; or to warn them three, four or five days before, so that they can
"speculate on funds that will naturally fall", that is, sell Italian government stock before the news. A clear
postscript adds that the two conditions could be combined for the lender's greater security.

Context: Lemmi was Mazzini's chief financial backer in the 1860s. In 1868-1870 Mazzini prepared risings in the South and
in Sicily, and the same key runs through two later letters:

- To Federico Campanella, 9 January 1869 (vol. LXXXVII pp. 248-250, from the autograph in the Istituto Mazziniano, Genoa;
  cipher on p. 250). Mazzini, ill, has "formal notice" that the **military element** in **Milan**, fearing ruin, plans a
  move within (probably) two days; he expects it to fail, but if it spreads, **riots** elsewhere would split the forces.
- To the Committee of Messina, [Lugano], 4 December [1869] (vol. LXXXVIII p. 254, printed from Aurelio Saffi's copy, which
  glosses the cipher; "L'inviato vi spiegherà la cifra"). Mazzini is certain the **Italian** [mainland] will **follow** if
  the **rising** is **general** in the **Island**, and asks whether the **Messinese** will follow; if so, push **minds**
  **elsewhere** too.

## The system and the key

Mazzini's verse book cipher (as in mazzini1870, mazzini1869clarina, mazzini1864brusco): a Roman numeral picks a line of a
poem, each Arabic number a letter of that line (letters only, accents dropped); the line holds until the next Roman
numeral. ", etc." after a group is Mazzini's own abbreviation mark.

Key: Alessandro Manzoni, Adelchi (1822), chorus of Act III ("Dagli atrii muscosi, dai Fori cadenti"), lines 1-12
(KEY_TEXTS.md). The line "atrii" (with two i) is fixed by four decoded words. It is the second Adelchi chorus Mazzini
used as a key: the Ermengarda chorus of Act IV is the key of mazzini1870giarrizzo.

Found by the Gemini agent (17 Dec 2026) by running the numbers against Italian verse after the known Mazzini keys
failed; checked by Claude on the page images and with its own decoder. control.py: 31 of 31 checkable words with the real
key (44 of 44 over the three letters); 2000 shuffles of the letters inside each key line give at most 2 (mean 0.07).

## Transcription doubts

Printed type: Lemmi, leaves n155 (p. 158) and n156 (p. 159) of scrittieditiedin87mazz; Campanella, leaf n247 (p. 250) of the
same scan; Messina, leaf n267 (p. 254) of scrittieditiedin88mazz. Campanella and Messina were transcribed by Claude alone
from the images (18 groups, clean type), and Messina's agree with Saffi's printed glosses at every word the key reads. Lemmi: The doubts are groups that do not give a
word; the print is clean at each. Independent transcription: the Gemini agent's, made before Claude's; the two agree at
all 36 groups.

- g01 `VIII.1.2.16.28.18.` - read: que[s]ta; checked: image, decode, transcription; key gives queta, no number for the s is printed (VIII.17 or 21 would give it). Supplied, marked.
- g11 `11.15.7.22.` - read: hole; checked: image, decode, transcription; after III.1.3 ("di") line III gives atcv. Under line I the same numbers give moto ("di moto immediato"), so Mazzini seems to have left out an "I." marker; every line tried (only line I gives a word). Not counted as read.
- g15 `XI.19.20.21.9.` - read: hole; checked: image, decode, transcription; key gives sprd; the group names line XI; no line gives a word that fits.
- g20 `16.29.` - read: hole; checked: image, decode, transcription; key gives sn under line I (se under line II), probably an abbreviated number of thousands; not read.
- g32 `III.2.22.20.21.15.3.28.` - read: avertir[e]; checked: image, decode, transcription; the final e is not printed. Supplied, marked.
- campanella g04 `III.12.3.21,` - read: hole; checked: image, decode, transcription; key gives gir ("si propone gir, tra .."); no line gives a word.
- campanella g05 `I.1.12.27.III.12.3.21.13.9.` - read: hole; checked: image, decode, transcription; key gives dudgirni; "due giorni" would need I.28 for I.27 and an o not given (two changes), so not counted.
- campanella g06 `II.6.20.7.5.13.2.21.` - read: hole; checked: image, decode, transcription; key gives sccolai ("bisogna ..."); every line tried, none gives a word.
- messina g06 `IV.10.17.5.1.13.29. etc.,` - read: hole; checked: image, decode, transcription; key gives selura; Saffi glosses the pair g06-g07 "(seguiranno Messinesi)"; IV.6 for IV.5 would give segura; not changed.
- messina g09 `V.11.29.5., etc.` - read: hole; checked: image, decode, transcription; key gives etn; Saffi's gloss "(del moto Palermitano?)" carries his own question mark.

## Remaining gaps

- lemmi g11 (atcv / moto), g15 (sprd), g20 (sn) - blocker: needs-physical-access (the autograph in the Museo del Risorgimento, Rome, would show whether the numbers are misprinted or Mazzini's slips).
- campanella g04 (gir), g05 (dudgirni), g06 (sccolai) - blocker: needs-physical-access (the autograph in the Istituto Mazziniano, Genoa).
- messina g06 (selura), g09 (etn) - blocker: needs-physical-access (the edition prints Saffi's copy; the original letter is not known to survive).

## Escalation

- [x] siblings: the letters to Campanella (VMMMDCCCXXXVI, 9 Jan 1869) and to the Messina committee (VMMMMXL, 4 Dec 1869) decode with the same key and are included here (one key, one entry); the Gemini sweep of vols. LXXIV-LXXXVIII found no other letter in it.
- [x] clear-pages: the clear text around the cipher (Italy ripe for revolution, "uomini di speculazione", "due proposte") fits the decoded words.
- [x] print: Lemmi is "Inedita" in vol. LXXXVII with no decipherment; Campanella was first printed by Mazzatinti (Rivista d'Italia, June 1905), as bare numbers in the edition; Messina is printed from Saffi's glossed copy (PRIOR_ART.md).
- [x] known-keys: Dante (Inferno XX), Petrarca, Byron, Foscolo, Manzoni (Ermengarda), Berchet do not read this letter.
- [x] key-rebuild: not needed; the key is a complete printed text, so every (line, position) value is known.
- [x] retry: every hole retried under all twelve lines of the key; only lemmi g11 gives a word (moto, line I).
- [ ] physical: the autographs (Museo del Risorgimento, Rome, fondo A. Lemmi; Istituto Mazziniano, Genoa) and Saffi's copy not seen.

## Checks

- `python3 replay.py --write`; `python3 docs/_replay.py mazzini1868lemmi --check`.
- `python3 control.py`: 44/44 checkable words (Lemmi 31, Campanella 4, Messina 9); 2000 line-wise shuffles max 2.
- `docs/_check_profile.py`, `docs/_check_terms.py`, `docs/_check_reading.py`: results in the PR.

## Who

William L. L. Williams V (williamsv) directed the work. The Gemini agent (Google) found the key and made the first
transcription. Anthropic Claude Opus 5.5 (lead) checked every group on the page images, added the Campanella and Messina letters and
wrote this folder. Aurelio Saffi's contemporary copy glosses the Messina cipher (credited as prior solution).
