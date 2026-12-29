# latin6943: BnF Latin 6943, f. 107v, a date in a next-letter alphabet, 30 August 1326

Status: finished (read; already solved in print, found after the reading; write-up `docs/latin6943.html`)

Paris, BnF, Latin 6943 (Gallica `btv1b10029524w`, colour): medical texts under the name of Mesue and the supplement of Petrus de Apono (BnF notice, https://archivesetmanuscrits.bnf.fr/ark:/12148/cc66104q, which says only 14th century).
On f. 107v (view 218), after a chapter on cautery and the line "Qui scripsit scribat semper cum domino vivat", stand two notes in clear and one in cipher.
Found on 28 Dec 2026 in the machine-read text of the CoMMA database (`research/comma_pilot_2026-12-28/`): a program that tries every shift of the alphabet ranked it first.

## Result

    . fu ipd gxku ef boop dxssfouf nkmm|fyknp        et hoc fuit de anno currente mill|eximo
    usfdfoufyknp xkhftknp tftp                       trecenteximo vigesimo seso
    ekf tbcbuk qfsxmuknp nfotkt bxhxtuk .            die sabati perultimo mensis augusti

"And this was in the current year 1326, on Saturday, the last day but one of the month of August." 87 letters, 15 words, all read (`cipher.txt`, `decrypt.txt`, `reading.txt`, `translation.txt`).

**The rule.** Every letter is written as the next letter of the 23-letter Latin alphabet (a b c d e f g h i k l m n o p q r s t u x y z): b = a, k = i, x = u, y = x. No exception and no abbreviation.
It is a known medieval cipher: Bischoff 1954, no. 13. The word `tftp`, gives *seso*: the scribe left out the letter u for the t of *sesto* (sexto).
The spellings milleximo, trecenteximo, seso and sabati are the writer's own; the clear note spells differently.

**The clear notes** (`clear_colophon.txt`). "In the name of our lord Jesus Christ, in the year from his birth one thousand three hundred and twenty-six, on Saturday, the last day but one of August. This book is master Amizinus Çucha's, surgeon,
of Bellano, and will be his ..." (the end is not settled); then "I, master Petrus Çucha of Bellano, wrote it". Names as we read them: *Amizini Çuche*, *Petru(s) Çucha*. Bellano is a town on Lake Como.
The word *petrus* is larger and in a different ink, perhaps added or rewritten. The two notes stand at the top of the second column; the text ends at the foot of the first. Below the cipher follow a blessing and a prayer in smaller writing.
The coded note repeats the date of the clear one: same year, weekday, day and month. 30 August 1326 was a Saturday (Julian calendar, computed in `decode.py`).

## Earlier knowledge

- **The solution is in print.** Bénédictins du Bouveret, *Colophons de manuscrits occidentaux* V (1979), under Petrus Çucha de Bellano, prints the coded lines and after them "(= et hoc fuit de anno curente milleximo trecenteximo ...". Seen 29 Dec 2026 only as
  extracts from the full-text search of archive.org (`colophonsdemanus0005sain`), by searching for the coded words themselves; pointed out by a second Claude session checking the sweep's finds.
- P. Arnauldet, "Inventaire de la librairie du château de Blois", *Le Bibliographe moderne* 12 (1908), no. 845 (archive.org `BibliographeModerneVol12`, full text read), prints the clear notes and "ces trois lignes écrites en cryptographie", with small errors and no solution. He cites the page as f. 108v.
- Both were found **after** the reading here, which used neither.
- The BnF notice does not mention the colophon or the cipher. Its cards name *Colophons de manuscrits occidentaux* V (1979), nos. 15461 and 16024, É. Pellegrin, *La bibliothèque des Visconti et des Sforza* (1955), A. 452, p. 173, and
  its *Supplément*, p. 64, and a work by F. Avril. Pellegrin and Avril were not opened.
- Web searches on the names, the date and the shelfmark found no mention of the cipher. DECODE itself was not searched.

## How it was read

The next-letter shift, one of the systems tried on every line of the database, gave Latin. The first transcription, corrected from machine-read text, had three words wrong (gfdk, nkmmftknp, usfdfouftknp); the lines were then read
again letter by letter on native-size crops. The clear date above confirms the reading but was not needed for the key.

**Second transcription** (`blind_transcription.txt`): a separate AI agent saw only enlarged strips and reported shapes. It agrees except where shapes are hard to tell apart in this hand, most of which it marked itself
(c, t and e; u and n; the h of xkhftknp; the d of dxssfouf). It is of the same model family.

## Transcription doubts

- tftp (line 2) - read: tftp, seso; checked: image, decode, transcription; cramped at the line end; no letter u between f and t, though *sesto* needs one.
- tbcbuk (line 3) - read: one c; checked: image, decode, transcription; a double c (sabbati) cannot be excluded.
- dxssfouf (line 1) - read: d; checked: image, decode, transcription; the first stroke of the d is flat; *currente*.
- gxku (line 1) - read: gxku; checked: image, decode, transcription; *fuit*; the machine text had feci, which the letters do not allow.
- fyknp, usfdfoufyknp (line 2) - read: y; checked: image, decode, transcription; y = x, so the writer spells -eximo.

## Remaining gaps

- none

## Escalation

- [x] siblings: the machine text of the whole volume searched with the same key: no other coded line.
- [x] clear-pages: the clear date stands above on the same page.
- [x] known-keys: Bischoff no. 13 fits unchanged.
- [x] print: BnF notice and web searched; full-text search of archive.org for the coded words: solved in Colophons V, printed unsolved by Arnauldet 1908.
- [n/a] key-rebuild: every letter has a value.
- [x] retry: all lines read again on native-size crops.
