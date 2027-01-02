# Desmarets, Marly, 4 June 1710 (DECODE R10198)

Status: read with an existing decipherment (Tomokiyo's table); 97.0 % of the groups attested, 11 group types open

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Outcome: read from Tomokiyo's published reconstruction of the 1710 code (Cryptiana 11B), applied to the 471 groups
read as one continuous stream. The key is Tomokiyo's, built from this very letter with Alexandre Pillon's alignment;
it was not broken here. Credit for the pointer goes to the author of issue #28 (yuanyi-350, 9 Oct 2026).

## Correction to the first attempt (21 Sept 2026)

The first version of this note said the French between the figure lines was not the decipherment and that no key
existed. Both were wrong. I had aligned each French line to the figure line under it, and the four models
(`em.py`, `em2.py`, `em3.py`, `emw.py`) could not converge, because the French and the figures are not in step:
the secretary deciphered on a separate sheet and wrote the clean text on the original, so the text drifts against the
numbers, and the last 22 figure lines carry the decipherment of the whole tail with no French at all. Tomokiyo says
so on Cryptiana (11B) and notes that the letter was printed in *L'Intermédiaire des curieux* 50 (1904). The fix is to
concatenate all 471 groups and apply a variable-length table (letters with homophones, syllables, a few short words).

## The document

DECODE R10198 "Desmaretz_1", contributed by Alexander Pillon. Nicolas Desmarets, Controller General of Finances,
Marly, 4 June 1710, to an unnamed "Monsieur". Three pages (590 px images, not public domain). 34 pairs of French line
over figure line, then 22 figure lines alone, then the clear closing formula and signature.
`transcription.txt`: 471 groups, 183 distinct since the five corrections of 2 Jan 2027 (182 from 11 Dec 2026), range 1–568.

## The reading

`tomokiyo_decode.py` holds the table as transcribed from Tomokiyo's image and decodes the transcription as one stream.
`reading.txt` is the stream with words divided by hand. 457 of 471 groups (97.0 %) are in the table and the whole
letter reads as sense, glossed lines and tail alike: the tail runs from "pouvoir qu'on vous envoie est assez estendu"
to "si l'on estoit demeure fermes dans les premieres resolutions". The sense is the one already read in the
interlinear French: the King wants peace, a safe peace, but means to protect "l'honneur du gouvernement"; further
demands must not reach "demembrements entiers"; the powers sent are wide enough; explanations and conferences are
needed, but this is "un relachement qui peut produire la paix".

Limits: Tomokiyo derived his table from this letter, so the check is against the sheet's own decipherment and
not independent of it. A few table cells are queried in his own table (e.g. 463 "temps?", 25 "S?"), and the table
shows some glosses as hand variants.

## The 1904 print (issue #1840, 11 Dec 2026)

GitHub user mikaelhammarlind-spec collated the transcription with the print in *L'Intermédiaire des
chercheurs et curieux* 50 (1904), col. 835-836: 55 rows, 471 groups, as here. Two of his corrections change this
transcription and are adopted: P1.R14 g1 189 -> 489 (*et* in the table; the gloss has "necessaire et inevitable"),
which fills one open group (he notes that the manuscript image leans towards 1 there, so the print, the table and
the gloss decide it), and P2.R11 g2 1 -> 4 (*e*; 1 = *on* gave "eclaircis-s-on-ments"). His P3.R03 g7 (347)
and P3.R10 g6 (4) were already so here; his "250 (not 230)" named no position; it is group 174, settled from the
scans (issue #6028, below). The print was not seen in this review; the two changes are confirmed by the table and the
gloss. His row-by-row alignment and co-occurrence tests find no alignment between the French and the figure lines,
which agrees with the out-of-step writing described above. He suggests DECODE R8753/R8754 (anonymous French letter of
10 Feb 1710, Blencowe) as a possible sibling; not checked.

## Further reading (issue #2684, 18 Dec 2026)

mikaelhammarlind-spec recounted the 471-group stream and compared it with Tomokiyo's table. Checked here on
`transcription.txt`, `tomokiyo_decode.py` and the reading files:

- **559 annotated once too often (adopted).** 559 occurs twice in the stream (groups 113 and 379, counting from 1). The
  reading also marked it in "Le pouvoir qu'on vous [559] envoie", where the stream has 209 505 116 128 35 with no 559.
  The mark is removed from `reading.txt` and `texts/R10198_reading.md`. The open-group count (14 tokens) was already
  right. Words of `texts/R10198_reading.md` read as sense (v2_score, explicit holes): 0.945 before, 0.949 after, still
  under 95%.
- **559 as a null (recorded as a hypothesis).** The same phrase "qu'on vous envoie" is 209 385 559 116 128 35 in the
  tail and 209 505 116 128 35 earlier: the same words with and without 559. With "premiers" already complete before
  23 559 (pos. 111-112, after 250 = *ers*), 559 behaves like a null. His wider null class (23, 65, 147, 229) is untested:
  65 and 147 depend on the reading of 343 in "renvoyer vostre courier".
- **94, 539, 565** were already marked clear from the context here; they stay outside the table count.
- **189 = et** was already settled: 189 was a misread of 489 (*et*), corrected from the 1904 print (issue #1840).
- **Two table codes are not in this letter.** The table as transcribed in `tomokiyo_decode.py` has 173 codes; 171 occur
  in the stream, and 25 (S?) and 495 (N) never do. The stream had 182 types then. Superseded on 2 Jan 2027: 495 occurs once (group 126), only 25 is absent, 183 types (below).
  Either Tomokiyo had a second source, or these are readings of groups transcribed otherwise here (25 for the open 23,
  for example); not checked on the image.
- **123** stands in "a[plan]ir" and "Le p[?]n"; Tomokiyo's cell is P, as used in both places.

## Five groups corrected from better scans (issue #6028, 2 Jan 2027)

Alexandre Pillon, who bought the letter, sent mikaelhammarlind scans of the three pages at about twice the DECODE
resolution, with his own transcription. Hammarlind collated them with the stream and reported seven corrections on 20 December
2026, in a comment on issue #2684 after it was closed. Two (groups 124 and 273) were already in from the 1904 print. The
other five were overlooked and are now in. The scans were not seen in this review; each change was checked against
Tomokiyo's table and the clear French:

| group | place | was | now | effect |
|---|---|---|---|---|
| 126 | P1.R14 g3 | 493 *sa* | 495 *n* | i-n-evitable |
| 132 | P1.R14 g9 | 301 *z* | 304 *e* | d-e semaines |
| 174 | P1.R19 g4 | 230 *cu* | 250 *ers* | cour-ri-ers |
| 268 | P2.R10 g6 | 221 *de* | 224 *la* | ec-la-ircissement |
| 396 | P3.R4 g9 | 219 *veu* | 249 *con* | con-clura |

- Table count unchanged: 457 of 471 groups (97.0%), the same 11 open types. Distinct types 182 -> 183. Of the table's 173 codes 172 now
  occur; only 25 (S?) does not.
- Words of `texts/R10198_reading.md` (v2_score, explicit holes): 0.949 -> 0.952, because *conclura* no longer needs a supplied *con*.
- Group 112 is 23 on the scans too, by his report. Pillon's own transcription and, by his report, the 1904 print have 25 there.
- His "189 = et" is withdrawn: 189 does not occur in the letter.

## Transcription doubts
- groups 126, 132, 174, 268, 396 - read: 495, 304, 250, 224, 249; checked: image, decode; the image is Pillon's scans, compared by mikaelhammarlind (issue #6028) and not seen in this review; each value gives the expected French
- group 174 (P1.R19 g4, 250 *ers*) - read: *courriers* by the table; the clear French above has *courier* and the next sentence has *il*, so the reading keeps *courier*; checked: decode
- P1.R14 g1 (page 1, figure line 14, first group) - read: 489 (et); checked: image (590 px: leans towards 1, i.e. 189), decode (489 = et fits the gloss "necessaire et inevitable"; 189 is not in the table), transcription (1904 print, collated by mikaelhammarlind-spec, issue #1840: 489)
- P2.R11 g2 (page 2, figure line 11, second group) - read: 4 (e); checked: image (read 1 on 21 Sept 2026), decode (4 = e gives "eclaircissements", 1 = on does not), transcription (1904 print, issue #1840: 4)
- other digits on the 590 px images (538 or 558; 115) - read: as transcribed; checked: image, decode; better images needed

## Remaining gaps
- groups 23, 65, 94, 133, 147, 179, 229, 534, 539, 559, 565 (14 tokens) - blocker: no-key-material; not in Tomokiyo's table. 94 = ce (three places), 539 = l'esper and 565 = oit are clear from the context. 179+534 (differer), 133 (aplanir), 65 and 147 (renvoyer vostre courier) and 229 are plausible only; 559 occurs twice and is probably a null: "qu'on vous envoie" is 209 385 559 116 128 35 in the tail and 209 505 116 128 35 earlier (issue #2684). Tomokiyo's code 25 (S?) never occurs in this letter. (189 was a misread of 489, corrected from the 1904 print, issue #1840.)

## Escalation
- [x] siblings: no sibling record on DECODE; the Cryptiana note is the only parallel source
- [x] clear-pages: the interlinear French and the out-of-sync clear text on the sheet are the decipherment, as Tomokiyo says
- [x] known-keys: Tomokiyo's 1710 table applied
- [x] print: L'Intermédiaire des chercheurs et curieux 50 (1904) col. 835-836 collated by mikaelhammarlind-spec (issue #1840): 471 groups, two corrections adopted; not seen here; Boislisle III not searched
- [x] key-rebuild: the missing types (11 since 11 Dec 2026) filled from the French glosses where the context fixes them
- [n/a] retry: no further groups can be fixed without a better image or another copy

## Files
`transcription.txt`, `tomokiyo_decode.py`, `reading.txt`, the superseded alignment scripts (`em*.py`, `offset_test.py`),
`profile.json`.
