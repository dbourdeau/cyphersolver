# Averardo Serristori to Cosimo I, Barcelona, 23 March 1538 (2335)

Status: read in part

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Serristori, Cosimo I's envoy at the court of Charles V, reports in cipher that he told Granvelle that Cosimo had heard, through a man of the papal nuncio and from elsewhere, that the Emperor had resolved to spare the life of a person written as the barred group 49. Granvelle flew into a rage and began to say that the nuncio's man and the others were lying (*mentiuano*) that [64] had taken any decision. The last cipher passage, on the verso, says Serristori will not fail to remind the Emperor, in the city's name, of "the matters of the wife and of the fortresses" and of the matter of Fatio. The barred 49 is probably Filippo Strozzi, the exiles' leader captured at Montemurlo in August 1537, but this is not proven.

The figure key comes from outside the letter. Francesco Caglioti (2012, note 165) prints seven figure strings with their Italian from Serristori's dispatch of 16 October 1537 and its copy. Six of them fit one table and only one: the figures 0, 1 and 2 stand alone and every other leading figure takes a second figure, giving 16 letters. That table alone turns long runs of both pages into Italian, for example *s'era resoluta di saluare la uita a* [49]. Seven more values were added from repeated contexts on the recto, and three single-context values are marked as tentative.

## The document

- Archivio di Stato di Firenze (ASF), *Mediceo del Principato* 335, c. 132r–v (the dispatch, with figure passages on both pages) and c. 139 (its clear postscript). Dated "Da Barzalona il dì xxiij di marzo 1538". The court was at Barcelona from January to March 1538 and at Toledo in March 1539, so the date is modern style.
- 13 cipher-bearing lines on the recto and 5 on the verso, set inside clear Italian. A vertical tear and water stain cross both pages. The transcription has 799 legible figures, 6 struck figures (the three barred 49s), 14 unread single figures and 10 losses of unknown extent.
- Images: the archive's public viewer (links below). No reproduction was ordered.

## System

A figure cipher without word division. 0, 1 and 2 are single figures (o, l, r); every other figure starts a two-figure group. Homophones occur for a (79, 94) and e (54, 95). 37 (*et*) and 38 (*che*) stand for whole words. The group 49 is written with a stroke through it at all three of its places, which marks it as a codeword. Five other unbarred complete groups have no value (35, 45, 47, 64, 87); five additional barred nomenclator pairs (~14~, ~17~, ~28~, ~29~, ~3?~) are marked on r03, r05 and r09.

## Key

key.tsv gives every value with its grade, its occurrences and its evidence.

- **Grade A, 16 values (outside the letter).** Across all 1,024 possible sets of single figures, the six compatible printed samples admit exactly one set, {0, 1, 2}, and one table. The fourth sample (*et la statua*) begins with 37 and does not align at its end; with it included no set works. october1537_samples.tsv holds the strings. They were copied from the article and have not been re-checked against the printed page; that six independent strings agree under one table is evidence against copying errors.
- **Grade B, 7 values (from the recto only).** 75 = c and 95 = e (per le cose, la riconpensa, alcuna); a recto-only refit reproduces them in 34 to 40 of 40 seeds. 56 = f (fato, facese, fara). **37 = et, 38 = che, 58 = h and 97 = o are editorial**: they come from repeated recto phrases (*homo del nuntio* twice, *hauese* twice, *che hauese*, *et aprouera*), and the refit never chose h or et, chose che in 13 of 40 seeds in one mode only, and divided between o and a for 97.
- **Grade C, 3 values (one context each).** 36 = z (*forteze*), 73 = q (*quiete*), 96 = i (*lei*). Words that need them are not counted.

The parse of the figure stream after a tear or an unread figure can start at two places. decryption.tsv shows the division ranked best by an Italian letter model with the grade A table, before any recto value was added.

## Held-out test and counts

The verso was kept out of the key extension. The transcription of both pages was fixed (SHA-256 6db688cb…e725, the hash of transcription.txt) at 14:16:48 UTC on 11 December 2026, before the October table was derived (14:17–14:19 UTC). The extended key was hashed at 14:28:54 UTC, before the reading (14:29) and the count (14:31). These times are local file records with no outside timestamp. The hash shows only that the key did not change after it was sealed. It cannot show that no verso decode was looked at before; that matters only for the verso words that need recto values.

**Strict count: 76 words** (strict_words.tsv): 51 on the recto, 1 across the page turn (*deliberatione*) and 24 on the verso. A strict word uses only grade A and B values, contains no emendation, damaged group or clear letter, and belongs to a connected Italian phrase. The grade A table alone spells 46 of them (32 on the recto, 14 on the verso).

Cautious verso counts:

| Verso count | Words |
|---|---:|
| Strict | 24 |
| Without the four words on hard-to-read figures (*cita*, *di* and *lei* in v05:10–18, the final *di*) | 20 |
| Also without the editorial *et* | 19 |
| Grade A values only, on secure figures | 11 |

**Whole text.** reading_it.md has 128 cipher words, of which 97 read as sense and 31 are holes (0.758), measured with the repository's rule (research/reading_audit/v10_relabel.py, cipher words in bold). Each tear counts as one hole whatever its width, so 31 is a floor for the holes.

## Controls

- Fixed key, letter order: the verso decode was compared with 999 surrogates that shuffle the valued groups within each line (unread places fixed), scored by an Italian character model of order five. None of the 999 reaches the manuscript with the grade A table (−2.061 against a best shuffle of −3.165) or with the recto values added (−2.097 against −3.487).
- Refits: automatic fits of the remaining groups on the recto, with the grade A values locked, scored on the verso, beat all 19 refits to shuffled recto signs in three model variants (control_results.json). The planted test (a passage encrypted with the same grammar) used clean synthetic figures and adds little.
- Repository validation (docs/_validate.py, it-cinquecento, the whole text with grades A and B): −1.930 per letter; random keys −4.203 (z 7.1); best key annealed onto shuffled ciphertext −2.936 (rerun 24 Dec 2026); verdict pass. This test covers the recto from which the B values were taken, so it is not a held-out test.
- Other tables, no fit: the table of Serristori's glossed 1552 insert, Cosimo's earlier key for Agnolo Niccolini (DECODE R4033) and his later key, and the Nucci, Farnese, Griffoli, Babbi, Baldovino del Monte, Pagni 444 and Mediceo 407 tables give no sustained Italian on the recto.

## The barred 49

The recto reads *S. M.tà s'era resoluta di saluare la uita a* [49], then *mala uolontà che hauese uerso* [49]. In January to March 1538 Cobos and Granvelle "vorrebbero salvare la vita a Filippo" (Canestrini 1853), and the clear text of this letter's verso reports that Ruberto Strozzi and Cecchone de' Pazzi had left for Lyon to raise money "per il riscatto di Filippo Strozzi". Filippo Strozzi is therefore the likely referent. In R4033, Cosimo's key for Niccolini, barred 55 is Filippo Strozzi and barred 49 the Viceroy of Naples; that key's alphabet differs from Serristori's and the reading "spare the life of the Viceroy" makes no sense, so it does not settle the question. Only Serristori's key sheet or a deciphered copy can.

## Reading notes

reading_it.md prints consonantal u as v and expands the clear abbreviations (S. May.tà, V. Ex.tia, Mons.r, cō, nō); decryption.tsv and strict_words.tsv keep the cipher's spelling.

- Extent unknown: every `[…]` inside a cipher passage stands on a tear or lost stretch whose width the image does not show (r01, r02, r03, r05, r07, r08, r11, r13 to v01, v02). Each counts as one unread word, so 31 holes is a floor.
- *gion[…l…] […]ente* (r02): the visible l stands between a smudged group and the tear. *[?ruq]* (r05): after the tear, r, the unvalued 82, u, q (tentative) and an unread figure.
- *[?forteze]* (r01, v04): *forte-e* with 36 = z, a single-context value. *[?lei]* and *[?quiete]* (r08) rest on 96 = i and 73 = q, also single-context values.
- *mala volonta* (r07): *mala uolonta* (`59 = n` confirmed at `r07:29` beneath the descending loop from the line above, giving *mala volontà*, "ill will"). *mala* stands next to a tear, so its division is less certain than the rest.
- *[?deliberatione]* (r09): *deli[7]* and *[4?]atione* on either side of the tear; the same word is read in full at r13 to v01.
- *aprova* (r10): the second figure of the last group is 4 (settled on the scan, 24 Dec 2026), so 94 = a (*aprova*, "approves"), not 97 = o (*aprovò*, "approved").
- *mentivano* (r13): the second figure of the first group is 3 (settled on the scan, 24 Dec 2026), so it is 43 = m (*mentivano*, "were lying"). *[?havese]* (r13): *h[7]*, tear, *uese*; the same word is read in full at r07.
- *[?destramente]* (v03): *de[35]tramente*; 35 has no value, and *destramente*, "deftly", would make it a second s.
- *co[…] […] come* (v02): the figure at `v02:33` reads `7` (`75 0 43 95` = *come*, eliminating the single unvalued `50`, matching the second verso transcription); the damaged words before *come* stay unread.
- *Fatio* (v05): identified on 24 Dec 2026 as *Cap.no Fatio* of the Livorno fortress, named three times in the deciphered dispatch of 28 March 1538 (ASF MdP 1a, c. 248r); it counts as read.
- *per parte di lei* (v05): *lei* may be Cosimo addressed in the third person ("on Your Excellency's behalf") or a woman named earlier.
- The clear passage on c. 132v ("Farò intendere … non mancherò di") was read from the archive image for context; the tear removes letters in *Rub[erto Stro]zzi* and *pr[ovedere]*, supplied in brackets. The clear words framing the other passages are those of transcription.txt.

## Transcription doubts

- 4 + unread figure after the tear (r01:17–18) - read: 4 ?; checked: image, decode, transcription; the second figure is lost at the tear and stays unread.
- 8? and 1 4 before the tear (r02:8–11) - read: 8? 1 4; checked: image, decode, transcription; a smudged figure precedes the visible 1; the second transcription had ? for the 1.
- 2 or 3 before 7 (r03:18) - read: ?; checked: image, decode, transcription; the fork of the overwritten figure does not separate 2 and 3.
- 0 or 8 (r05:34) - read: ?; checked: image, decode, transcription; under a dark smear.
- 4 or 7 before the barred 49 (r06:49) - read: 4; checked: image, decode, transcription; 94 = a gives *la uita a*.
- 3 or 9 before the tear (r07:13) - read: ?; checked: image, decode, transcription; damaged and overwritten. (At r07:29, `5` is confirmed on the native ASF image, giving `59 = n`, *uolonta*.)
- mark at the right lip of the tear (r08:24) - read: ?; checked: image, decode; no secure value or width.
- 4 or 5 (r09:6) and 3 or 2 after the tear (r09:28) - read: ?; checked: image, decode, transcription; damaged or overwritten.
- 4 or 7 (r10:34) - read: 4; checked: image, decode, transcription; settled on the scan on 24 Dec 2026, 94 = a gives *aprova*.
- 1 ? 7 (r11:19–21) - read: 1 ?7; checked: image, decode, transcription; across the tear and a dark stain.
- 3 or 5 (r13:4) - read: 3; checked: image, decode, transcription; settled on the scan on 24 Dec 2026, 43 = m gives *mentivano*.
- 5 with an upper trace (v02:18) - read: 5; checked: image, decode, transcription; the trace may be the following figure.
- 3 or 8 (v02:23) - read: ?; checked: image, decode, transcription; the independent transcription reads 3; no counted word depends on it.
- 2 or 7 after the tear (v02:33) - read: 7; checked: image, decode, transcription; confirmed on the native ASF image (straight diagonal `7` over faint recto bleed-through), giving `75 0 43 95` (*come*), matching the second verso transcription.
- 5 or 1 at the right margin (v03:54) - read: 5; checked: image, decode, transcription; accepted by the independent transcriber on a second look; *cita* depends on it and is left out of the cautious count.
- 7 or 2 (v05:12) - read: 7; checked: image, decode, transcription; the bar that suggests 2 probably belongs to the following 4; *di* and *lei* depend on it and are left out of the cautious count.
- blotted 5 or 8 (v05:29) - read: 5; checked: image, decode, transcription; *di* depends on it and is left out of the cautious count.
- the three barred 49s (r01:39, r06:50, r08:9) - read: 49 with a stroke; checked: image, decode; the stroke is the same at all three places and is read as a codeword mark, not a cancellation.

The independent transcription of the verso (second_verso.txt) was made blind and agrees with transcription.txt sign for sign on v01, v03, v04 and v05 (170 figures); its differences on v02 are listed above.

## Remaining gaps

- Barred 49 (r01, r06, r08) - blocker: needs-physical-access; a codeword; Serristori's key, ASF Cifrari, series II, vol. III, no. 455r (issued 23 July 1537), and the copies of the mission's letters in Mediceo del Principato 4296 are held only at the archive.
- Unbarred groups 45 and 64 (twice each) and 35, 47, 87 (once each), and the barred pairs ~14~, ~17~, ~28~, ~29~, ~3?~ - blocker: needs-physical-access; one or two occurrences are too few to fix a value from the letter; the key sheet would.
- Tentative values 36 = z, 73 = q, 96 = i - blocker: needs-physical-access; one context each; the words that need them stay unread until the key sheet confirms them.
- Ten tears and losses of unknown extent (r01–v02) - blocker: illegible; the paper is lost and the archive's 2000 px image is the best available.
- Damaged, overwritten and smeared figures (the doubts above) - blocker: illegible; checked at full size by two transcribers; an inspection of the original might settle some.
- *per parte di lei* (v05): whether *lei* is Cosimo or a woman named earlier - blocker: no-key-material; the words are read, and the clear text that follows does not explain them. *Fatio*, open here before, was identified on 24 Dec 2026.

## Escalation

- [x] siblings - cc. 131 and 133, the neighbouring leaves, are unrelated clear letters; c. 139 is this dispatch's clear postscript. The catalogue, built from the ASF inventory's "parzialmente in cifra" notes for filze 330–460, lists no other partly ciphered Serristori dispatch of 1537–38. The October 1537 dispatch behind Caglioti's samples was not located on the archive's viewer.
- [x] clear-pages - the postscript on c. 139r (dated "a lì xx[v?]": the Marquis of Aguilar, Altopascio, the silver fleet at Seville) is clear, is not a decipherment, and does not mention 49. No gloss is written on c. 132.
- [x] known-keys - the October 1537 table is the base of the key; the table of Serristori's 1552 insert, R4033 and eight other Florentine tables of the period were tried and give no Italian; the key sheet 455r is not online.
- [x] print - Canestrini, *Legazioni di Averardo Serristori* (1853): the Barcelona dispatches end at 2 March 1538, and no decoded phrase occurs; Niccolini, *Filippo Strozzi* (1847) and Desjardins and Canestrini, *Négociations* III (1865): no Serristori dispatch of March 1538; Caglioti (2012) prints only the October 1537 samples; Google Books phrase searches; Tomokiyo and Lasry's GL.htm (catalogue vetting, 6 Nov 2026); Zenodo, DataCite and GitHub; Bertomeu Masià, *Estudios Románicos* 34 (2025) pp. 27-45, read on 11 Dec 2026: it reconstructs four imperial ciphers used around Florence in 1537-1538 (Juan de Luna, Cobos, AGS Estado leg. 1439). Serristori appears once, in the opening paragraph (p. 29), as one of the Medici envoys (citing Pingaro 2016, p. 17) who argued for Filippo Strozzi's death; the article has no reading of this dispatch and no word on his key (text searched again on 11 Dec 2026 during the write-up). No earlier reading was found.
- [x] key-rebuild - the recto values were extended from repeated contexts and tested with recto-only refits over 40 seeds in two modes, and with refits that allow nulls and abbreviations.
- [x] retry - the verso was transcribed again blind and compared; every unread group was retried with the extended key; the v02 alternative is recorded and not counted.

## Not done

- The clear Italian of the dispatch is transcribed only where it frames a cipher passage, with one clear passage on c. 132v added to the reading for context.
- Serristori's key sheet (455r; a second reference, series I, vol. III, no. 14) and MdP 4296 were not examined. A deciphered copy of this dispatch in MdP 4296 would not be a modern publication, but it would precede this reading.

## Sources

- ASF, *Mediceo del Principato* 335: [c. 132r](https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=475079&ua=377) · [c. 132v](https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=475080&ua=377) · [c. 139r](https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=475093&ua=377)
- Francesco Caglioti, "Il 'San Giovannino' mediceo di Michelangelo, da Firenze a Úbeda", *Prospettiva* 145 (January 2012), pp. 2–81, notes 159 and 165. [Academia.edu](https://www.academia.edu/21882371/_Il_San_Giovannino_mediceo_di_Michelangelo_da_Firenze_a_%C3%9Abeda_in_Prospettiva_145_gennaio_2012_pp_2_81)
- Giuseppe Canestrini (ed.), *Legazioni di Averardo Serristori, ambasciatore di Cosimo I a Carlo Quinto e in corte di Roma (1537–1568)*, Florence 1853. [archive.org](https://archive.org/details/bub_gb_eAY_I94htiwC)

## Files

transcription.txt (the cipher lines with the clear words around them in braces), decryption.tsv (the unedited output of key.tsv), key.tsv, reading_it.md, translation_en.md, strict_words.tsv, second_verso.txt, october1537_samples.tsv, control_results.json, validation.tsv, replay.py with its output (replay.tsv, replay.json; `python docs/_replay.py serristori1538`: every difference between the key output and the reading is marked), and verify.py, which checks the October table, the decryption, the counts and the controls (`python targets/serristori1538/verify.py`).

## Scan re-inspection and review updates (24 Dec 2026)

- Re-inspection of the ASF scans confirmed `5` at `r07:29` (`59 = n`, resolving *volonta*, Grade A+B recto) and `7` at `v02:33` (`75 0 43 95`, resolving *come*, Grade A+B verso, eliminating unvalued `50`).
- Barred nomenclator pairs previously read as plain digits are marked on `r03:18` (`~17~`), `r05:27–34` (`~28~ ~29~ 37 ~3?~`, recovering Grade B `37` = *et* between barred pairs and eliminating unvalued `82`), and `r09:1–6` (`53 74 ~14~`, recovering Grade A `53 74` = *di* before `~14~`). On `r11:16–21`, `[?b…l…]` is divided into two physical fragments `[?b…] [?l…]` (both remain holes), and the clear-text name on `132v` is corrected from *Carbone* to *Cecchone de' Pazzi*.
- Further scan checks on ASF MdP 335 c. 132r–v confirm `4` at `r10:34` (`94 = a`, Grade A *aprova*, contrasting with the adjacent open `7`s in `37 79`) and `3` at `r13:4` (`43 = m`, Grade A *mentivano*), and separate intact Grade A `63 54 2` (*per*) before the damaged spans at `r07:3–7` (`per [?alcuna]`) and `r08:15–19` (`per [?servititio]`). The parallel deciphered dispatch of 28 March 1538 in ASF MdP 1a c. 248r (*Decifrato*) three times names *Cap.no Fatio* of the Livorno fortress, including the exact phrase *la cosa del Cap.no Fatio*, identifying Grade A+B `56 79 83 74 0` (*Fatio*) at `v05:33–41`. Codeword `~49~` (whose exact key wording, *Filippo* vs *Filippo Strozzi*, cannot be fixed without key sheet 455r), unvalued `45` and `64`, single-word `36` (*forteze*) and single-occurrence `35` remain open.
- Updated counts via `verify.py`: **76 strict words** (51 recto, 1 across, 24 verso; 46 Grade A outside) and **97 of 128** bold cipher words in `reading_it.md` (75.8%, 31 holes via `v10_relabel.py`).
