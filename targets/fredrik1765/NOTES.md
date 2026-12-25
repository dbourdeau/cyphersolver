# Frederick II of Prussia to Queen Lovisa Ulrika, 1764-1765: his personal French nomenclator in K 259, and a misfiled letter on 00059R-00060R (Riksarkivet A0073297)

Status: in progress

Stockholm, Riksarkivet, Kungliga arkiv, Drottning Lovisa Ulrikas utgångna skrivelser, SE/RA/710003/02/008/b/K 259 (image
series A0073297, 223 images; manifest `https://lbiiif.riksarkivet.se/arkis!A0073297/manifest`), images 00051-00071. Same volume
as `duben1764` (C. W. von Düben's *Chiffre n° 1* and *n° 2*, images 107-124), but a different cipher: King Frederick II's
own hand ("Federic") to his sister the Queen of Sweden. Catalogue 450 lists the volume; `duben1764` NOTES (line 140) already
cite Frederick's letter of 3 March 1765 as printed in the Politische Correspondenz. No images are published here.

**Contributed by Viktor Kvant (GitHub Precatio, with AI agents), issue #1313, 5 Dec 2026**, with a Zenodo deposit
(10.5281/zenodo.24869535, CC BY 4.0): key tables, a four-reader corpus, a decode of the misfiled leaf, the locked plan and
figures. Files as downloaded on 5 Dec 2026 are in `contributor_kvant/` (his solver script was not run). He also reports an
independent reconstruction of Düben's two ciphers (Zenodo 10.5281/zenodo.24869522, not downloaded here; see Remaining gaps).

## The letters (his names)

| his name | images | what | in the volume |
|---|---|---|---|
| F1 | 00052R-00053L | Berlin 26 Jan 1765 | cipher, with its contemporary French clear text on 00051R-00052L |
| F2 | 00058R-00059L | Potsdam 3 March 1765 | the contemporary clear text only; its cipher is not at 00059R-00060R (see U1) |
| F3 | 00067R, 00068L, 00069R | Potsdam 25 Apr 1765 | cipher, with its contemporary clear text on 00066R, 00067L, 00070L |
| S1 | 00068R | Count von Solms's dispatch from St Petersburg, 16 Apr 1765 | misfiled inside F3, matches 00071R |
| **U1** | **00059R-00060R** | **Breslau 7 Sept 1764 (24 Dec 2026), a letter signed Federic, 754 numbers, pencilled "1765?" (read "1768?" in the issue; round 37)** | **no clear text anywhere in K 259** |

## The system (his table)

405 codes in the full table. 1-99 mostly nulls (40 of 54 codes below 100 empty; the second scribe of U1 uses 2.4% nulls, the
first 18-21%); 100-722 a French syllable and word nomenclator, alphabetical (93.35% of ordered pairs for frequency 3 or more),
with adjacent homophones for single letters (255/257 = e, 469/470/471 = n, 608/614 = s/se, 629/637 = t); about 2.65 letters a
code.

## Checked here (own code, `replay/replay_u1.py`, output `replay_u1.out`)

- The F3-only table on F1 (640 numbers, 66.7% with a value) against the clear text of the volume: character-sequence ratio
  **0.7145** (his figure 0.7202); the full table, in-sample: 0.8964. His held-out claim for F1 is reproduced to two decimals.
  His own null mean for this test is 0.151 (max 0.186).
- The full table on U1 (754 numbers, 73.2% with a value) reads French (`... je comprends ... les raisons que vous pouvez avoir
  de ne point marier votre fils ... votre plus grande ennemie ... je vous avoue que pour ce qui me regarde ... votre
  établissement ...`); against the clear text of the 3 March letter it gives **0.1728**, at the noise level: U1 is not the cipher
  of that letter, as he says.
- His reading of U1, filed as `avkodning_U1_00059R_60R.txt` with unread codes in brackets, is the full table's output; it is
  not cut into words and nothing is counted. His French and English renderings in the issue reduce to: Frederick understands
  why the Queen will not marry her son (Gustav) to a princess of a nation that is Sweden's greatest enemy; he did not find
  her own establishment as advantageous as he wished; he fears the same for his niece, 13 years old, whose guardian he is (the issue names
  Wilhelmina), and speaks of negotiations in Holland; and of a niece of Schwedt, beautiful and well brought up, and his sister Sophie. That sense is plausible from the stream; the names and the 13 years are in the issue's
  excerpts and in brackets in the stream, not counted here.
- His dating argument (Wilhelmina of Prussia, b. 7 Aug 1751, 13 in late 1764 to Aug 1765; Philippine of Brandenburg-Schwedt,
  b. 10 Oct 1745) is consistent with late 1764 or the first half of 1765 for U1. It argues against the pencilled 1768 as given in the issue; the pencil reads 1765? (round 37).
  Not tested by us against a printed edition.
- The misfiling of 00068R and the placement of U1 are claims about the leaves; the images were not opened here.

## Prior art

**Settled 24 Dec 2026: U1 was printed in 1869, see "U1 is in print" below.** What follows was written before. The volume gives contemporary clear texts for F1, F2 and F3, so those letters are read already; U1 and S1 have
none in the volume. Frederick's letters to Lovisa Ulrika are printed in the Politische Correspondenz Friedrichs des Grossen
(vols 24-25 for 1764-65): a late 1764 letter on Prince Gustav's marriage may be printed there from the Prussian draft. Not
searched here; until it is, U1 is "no decipherment in the volume", not "unpublished".

## Round 31 (9 Dec 2026): the key tables of K 259, and the Politische Correspondenz

- **The key tables bound in K 259 opened** (IIIF, 700 px for all, 2400 px for 00168, 00218, 00219, 00220). None is
  this cipher:
  - 00161 is the cover *Chiffre Chiffrant & Dechiffrant ... Numero 1*, pencilled as used in the correspondence of C. W.
    von Düben; 00162-00168 are a four-digit table (values to about 2,700; 00168 runs 2552 *Secours* to 2724 *tous*).
  - 00218: an alphabetical three-digit table from 751 (*a* 751, *ab* 752, *Allmagne* 761, *Ambassadeur* 763 ...;
    *Fersen*, *Sena: Düben* 951).
  - 00219: a three-digit table laid out by tens (*ab* 121, *ac* 131, *ad* 141 ...).
  - 00220: a table headed *La marque de ce Chiffre est ###* (*Votre Majesté* 111/112, *Sa Majesté* 113/114, *Le
    Comte Solms* 122, *berlin* 525, *Bestucheff* 526; *e* = 212, 311, 416, 514, 613; *Majesté* 251, *mei* 257).
  Frederick's table has *ab* 105, *e* 257/258, *la* 412-414, *le* 415/416: none of the four agrees (spot checks of
  these values). The 00220 table, with Solms and Bestuzhev, is a Russian-court cipher; whether it is one of Düben's
  (`duben1764`) was not checked here. So the volume holds no key for Frederick's cipher.
- **Print.** Vol. 24 of the *Politische Correspondenz* (1765) is on the Internet Archive (`politischecorres24fred`,
  Google scans `politischecorre10herrgoog`); its text file could not be downloaded from this session (the archive's
  download host is not reachable here). Not searched.

## Round 37 (10 Dec 2026): U1 cut into words and counted, S1 replayed, the leaves seen, Düben's keys compared

Maintainer session, from the issue #1313 close-out list (items N26-N29).

- **S1 replayed (N27).** `replay/replay_u1.py` part (3), output `replay/replay_u1.out`: the F3-only table on S1 (00068R, 542
  numbers, coverage 0.655) gives a character-sequence ratio of **0.7239** against the clear extract on 00071R, his held-out
  figure to four decimals; the full table (built with S1 in it) gives 0.875. The held-out decode with unread codes in
  brackets is filed as `replay/replay_s1_decode.txt`. S1 is read through its clear (00071R); the decode is not counted
  word by word.
- **U1 cut into words and counted (N26).** `reading_u1/marked_U1.txt` (marked reading, one line per cipher line),
  `reading_u1/context_values_U1.tsv` (the values used beyond his table, each with the places that carry it) and
  `reading_u1/count_U1.py`. Count: **188 sure, 145 probable, 9 unread of 342 words**. By the read bar the probable words
  are holes: **188 read of 342 words (55.0%)**; with the probable words 333 of 342 (97.4%). Sure = every code of the word valued in his table and spelling it; probable = a word that
  needs one of about 50 context values (most are the alphabetical neighbours of a valued code: 582 r, 608 s, 255 e, 469 n,
  637 t, 409 l, 356 i/j, 711 x, 718 y ...) or an override of his value (725 z, not l; 306, 461, 518, 681, 691); 13 codes
  below 100 read as nulls. The unread words: the woman of the enemy nation (59R06, code 224), 59R19 (231), 531 twice
  (60L06, 60R01: "quant à" or "pour" fits both; in S1 the same code stands in "S. M. la Reine"), the number of years
  (60R04, 731) and the close (60R08-09, 609, 170, 735; counted as four words, an estimate).
  The letter in short: Frederick answers the Queen's frank letter; he understands her reasons not to marry her son to a
  princess of the nation that is Sweden's greatest enemy; her own establishment did not answer what he had hoped; he fears
  the same for the niece whose guardian he is; negotiations are under way in Holland and, though her future husband is only
  Stadholder, she will not meet the bitterness the Queen met in Sweden; nothing is settled yet. His niece of Schwedt is a
  true beauty, well brought up, a little shy, and his sister Sophie would not refuse her; parents must choose; he saw her
  for a fortnight. "Ma petite Wilhelmine" is only thirteen, so the marriage could not be consummated for some years.
  This agrees with Viktor Kvant's summary in the issue. The names (Wilhelmine, Schwedt, Sophie, Stadthouder, Hollande) are
  probable words here, each resting on one or more context values.
- **The leaves (N29)**, IIIF at 1,100 px and full-size crops: U1 is written on separate smaller leaves (00059R, 00060L,
  00060R) laid into the volume over Queen Lovisa Ulrika's draft reply "Au Roi de Prusse, le 18me d'avril 1765", which
  answers "votre lettre du 3me mars"; the 3 March clear copy (00058R-00059L) is on another small leaf laid over the same
  draft. So U1 sits with the 3 March letter because of where it was laid in, not because it is that letter's cipher. U1 ends
  with the signature *Federic* (00060R). The pencilled date at the head of 00059R reads **"1765?"** at full size (the last
  digit has the flat top stroke of a 5), not "1768?" as given in the issue. 00068R (S1) is the right-hand page of the sheet
  whose left page 00068L carries F3's cipher; it lies over the Queen's draft reply of 23 May 1765 (pencil "1765, 23 maj"):
  "votre lettre du 25 d'avril et l'extrait de celle du Cte de Solms m'ont été fidèlement rendus". S1 is therefore the
  Solms extract sent with F3 on 25 April, in its place, not misfiled; its clear is on 00071R ("Arrivé le 17 de mai").
- **Transcription.** 59R10 g6, read 360 (*jai*) in his transcription D, is under an ink blot that covers its first digit;
  660 (*tro*) gives *trouvé*. Not changed in his files; the marked reading uses 660.
- **Düben's two ciphers (N28).** His 5 Dec keys (Zenodo 10.5281/zenodo.24869522, files in
  `../duben1764/kvant_90R-93L/zenodo_24869522/`, the rest of the deposit fetched and checked against its SHA256SUMS on 10 Dec,
  not kept) compared value by value with Brice Dudout's keys: see `duben1764` NOTES, round 37.

## U1 is in print: Breslau, 7 September 1764 (24 Dec 2026)

Contributed by Brice Dudout with Claude agents. Files in `print_fersen/`. **U1 was deciphered at the time and printed in 1869: it is
an existing decipherment, not a new reading.**

- **Where.** R. M. Klinckowström (ed.), *Riksrådet och fältmarskalken m.m. grefve Fredrik Axel von Fersens historiska skrifter*, vol. III
  (Stockholm 1869), Bilaga XXIII, pp. 350-351, "Dechiffreradt bref ... dateradt Breslau den 7 September (1766)" (Internet Archive
  `riksrdetochfltm02fersgoog`; text in `print_fersen_XXIII.txt`). The editor worked from the original letter and its deciphered
  contents among the Queen's papers; the year 1766 is in the Queen's hand, he says.
- **How it was found.** The letter itself is not in the *Politische Correspondenz* vols 23, 24 and 25 (six-word runs of the reading
  searched in the OCR of the three volumes: 3, 1 and 0 set phrases, against 236 in Fersen III). Vol. 24 p. 15 n. 3, on the Swedish request for the King's niece, points to it: "Fersen, Historiska
  skrifter, Bd. 3, S. 350", wrongly printed under 1766 and belonging to 1764, with a copy in the Geheimes Staatsarchiv, Berlin.
- **Date.** 7 September 1764. The cipher itself ends "Breslau ce 7 de Septembre" (60R09), read until now as an unread close. The year is
  that of the editors of the *Politische Correspondenz*; it agrees with "treize ans" (Wilhelmine, born 7 Aug 1751, was 13 on a
  7 September only in 1764) and with the King's letter to the Queen dated Breslau, 8 September 1764 (vol. 23, no. 15234). The
  contributor's "late 1764" was right; 1765? (pencil) and 1766 (print) are not.
- **The reading of 10 Dec against the print** (`compare_print.py`; that reading was made without the print, so this is a clean test):
  136 of its 145 probable words and 179 of its 188 sure words are the same word at the same place. Eleven runs of four or more sure words stand in the print, none in the two other letters used as controls (threshold fixed beforehand: five).
- **What changes** (`reading_U1.txt`, `values_U1.tsv`): Danoise (224), pour (531, twice), trois ans (731), Guilelmine (321), qu'elle puisse
  (the contributor's own 416 *le* was right), parens (609 = s, no word missing), Breslau (170 = bre), 7 (735); "Schwedt et durant" loses
  its "et" (278 is the end of *Schwet*). 731 = 3 has a witness outside U1: "en 742 731" in F3 is "en -33" in its clear copy.
- **Where the cipher and the print differ, the cipher is followed**: "jusqu'à ce moment-ci" stands earlier; "qu'en seriez contentes" (print:
  "qu'elle en seroit très contente"); "à pères et à mères" (print: "aux parents"); "désapprouveres"; "d'aussi proches"; "ce 7 de
  Septembre" (print: "le 7 de Sept."). The print is an edited text.
- **Count** (`align_U1.py`, rule fixed before the run, `aligned_U1.tsv`): **325 read of 341 words (95.3%)**, 16 holes. A word is read when it stands
  in the print at its place, or all its codes are in the contributor's table, and its codes spell it within a third of its
  letters. 328 words are spelled by their codes; with the values shuffled among the codes (200 times) at most 19. The spelling test
  is in-sample: the supplement values were fitted on U1. Several holes are not in doubt as words (que, dont, laquelle, mères): the
  codes spell them short, a cancelled code (686, 59R02) is counted against them, or a line break is misplaced in the reading.
- One word is not in the codes: "pour" before "l'établir" (59R19, code 231).
- **Also printed there**: Bilaga XIV (p. 330) is the letter of 3 March 1765 (F2), undated. Bilagor IV-XIII (pp. 319-329) are ten more
  deciphered letters of the King to the Queen, Oct 1760 to May 1762; whether their ciphers survive, and in which system, was not looked at.

## Remaining gaps

- *Closed 24 Dec 2026:* U1 is printed (Fersen III, pp. 350-351); 325 of 341 words read, 16 holes.
- 531: "pour" twice in U1 but "Reine" three times in S1. Perhaps 591 in S1 (the slot between 590 *raison* and 593 *ren*); to be seen on the
  images - blocker: workable
- 231 (59R19), where the print has "pour" - blocker: open-codes
- F1, F2 and F3 are read through their clear copies; no word count of their ciphers - blocker: workable
- *Closed 10 Dec 2026:* S1 replayed (held-out 0.7239, his figure) and its decode filed; S1 is read through its clear on 00071R.
- *Closed 10 Dec 2026:* Düben's two ciphers: his keys compared value by value with Dudout's (`duben1764` NOTES, round 37).
- *Closed 10 Dec 2026:* placement of 00059R-00060R and 00068R seen on the images (round 37); 00068R is in its place.

## Escalation

- [x] siblings: `duben1764`, same volume, different cipher family; no key shared.
- [x] clear pages: the volume's clear copies of F1, F2 and F3 are the plaintext of the table; replayed on F1.
- [x] known keys: the key tables bound in K 259 (images 00161-00168, 00218-00220) opened in round 31: Düben's four-digit Chiffre n° 1, two other three-digit tables and a table naming Solms; none is Frederick's cipher.
- [x] print: Politische Correspondenz vols 23-25 searched (24 Dec 2026): U1 is not in them, but vol. 24 p. 15 n. 3 points to Fersen, *Historiska skrifter* III, pp. 350-351, where it is printed.
- [x] retry: S1 replayed and its decode filed; U1 cut into words and counted (10 Dec 2026, round 37).

## Transcription doubts

- 59R10 g6: 360 in transcription D, first digit under an ink blot; 660 by sense (round 37).
- 59R01 g4-g5 (506, 588): "Ma chère soeur" by the formula; 588 = ro is sure elsewhere, so the codes do not spell *soeur* as read.
- 59R02 g9 (686): underlined on the image (a cancel mark?); read as no word.

## Credits

Viktor Kvant (Precatio), with AI agents: transcription of nine images, the 405-code table, the held-out tests, the decode of
U1 and the finding that 00059R-00060R is not the 3 March letter.

Brice Dudout, with Claude agents (24 Dec 2026): the printed text of U1, its date, the comparison and the values in `print_fersen/`. The contemporary clear copies in the volume are the plaintext
the table is built on.
