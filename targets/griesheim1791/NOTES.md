# Van Reede (Berlin) to Von Griesheim (Warsaw), 1791-1794: number groups for show, the message in secret ink

Status: in progress. Not a cipher, as far as can be shown: the numbers are most probably filler, and the message is plain French in secret ink. No page yet.

## The documents

Nationaal Archief, The Hague, 2.01.08 (Ministerie van Buitenlandse Zaken 1796-1810), inv. 395. Eight letters of Arend
Willem van Reede, Dutch envoy in Berlin, to C.F.L. von Griesheim, Dutch chargé d'affaires in Warsaw, from 20 August
1791 to 21 June 1794, in French. Griesheim's name is not on every letter; the rest of the volume holds his own drafts
and answers. The letter of spring 1794 has no date; April or May is inferred from its contents.

| Letter | Numbers, scan | Groups | Secret-ink text, scan | What it says |
|---|---|---:|---|---|
| 1. 20 Aug 1791 | 0278-0279 | 24 | 0279 | how to hand the King of Poland his secret letter and warm it over coals |
| 2. 27 Nov 1791 | 0264 | 64 | 0265 | pass on a letter written in lemon to the Prussian envoy Goltz; watch "the Marquis" |
| 3. 3 Dec 1791 | 0262 | 97 | 0263 | help the Duchess of Courland with a marriage plan with Orange, as a private person only |
| 4. 31 Dec 1791 | 0249 | 68 | 0250-0251 | lemon writing on two pages; messages for the Duchess |
| 5. 8 May 1792 | 0216 | 47 | 0217 | the marriage should wait until the princess is 15; do not alarm Russia |
| 6. spring 1794 | 0092 | 51 | 0092 | stay neutral in the Polish rising, stay close to the King |
| 7. 7 June 1794 | 0077 | 41 | 0078 | sound out Marshal Potocki; the rising cannot resist Russia and Prussia together |
| 8. 21 June 1794 | 0073 | 39 | 0074 | stop carrying Polish government letters in the Dutch packet |

`letters.md` is the contributor's text, unchanged but for two lines of scan 0251 right (below): all numbers, the French line by line with doubtful places marked,
and English translations. `numbers_1.txt` to `numbers_8.txt` have the 431 numbers alone.

## Why the numbers are taken as filler

1. Letter 1 speaks of a sealed letter for the King in "encre simpathique": "les Chiffres ne sont que pour la forme".
   That is said of the King's letter, which is not in the volume.
2. Letter 4 tells Griesheim to copy what he will find "dans la feuille avec le Chifre". The inside of that sheet has
   plain French in secret ink.
3. The same embassy did this again: on 1 July 1800 Bourdeaux wrote that the inner pages were in lemon juice and that
   the numbers "zyn van géen waarde" (`bourdeaux1799`, letter 0224R).
4. In letters 1 and 2, 14 of 24 and 29 of 64 numbers end in 0; in the others 2 to 11.
5. Review: the French code that Van Reede used from 1782 (DECODE R1024; `vanreede1787`, `vanreede1792`) gives no
   sentence in any of the eight letters.
6. Contributor: five real letters in the Dutch code of the time share many groups with each other, and the five letters here
   that are mainly numbers (3, 4, 5, 7 and 8) share far fewer. Review: together their ten pairs share 20 groups where 12.9 are
   expected by chance. Most of the excess is one pair, letters 3 and 4: 10 against 3.9, in about 4 of 1,000 random
   runs. The contributor repeated the test (29 December 2026): 10 shared numbers, 4.2 on average with each number moved
   at random by up to 60, 10 or more in about 0.4% of 4,000 runs; one of the ten pairs shares more than chance, far less
   than letters in the real code do. A writer who invents numbers may repeat favourites, so this does not show a code, but
   the overlap is not nil.

Not proved: a real code changed for every letter would also share few groups. For letters 2 to 8 "filler" is an
inference.

## Checked in the review (26 December 2026, AI reviewer)

- 431 numbers counted again. Scan 0264 right: all 64 numbers agree. Some groups in its last two lines have bars or
  strokes above or below them (for example 167, 190, 450, 7006, 2360, 2400) that are not in the transcription. Van
  Reede's real code uses such marks, so here they would be part of the show, or a point against filler.
- Hidden text on scans 0265 right, 0279 right, 0078 left and 0251 right: agrees.
- Two gaps on scan 0251 right can be filled (the contributor agrees, 29 December 2026; now in `letters.md`). Line 1 begins "verrés que je me borne à faire sousentendre"; line 9 reads
  "pour déjouer les differentes vues de ceux qui voudroient par des".
- Not checked: the other scans, and De Leeuw's thesis on Dutch cryptology.

## Marks on the numbers (contributor, issue #4108, 29 December 2026; not checked in the review beyond scan 0264)

The contributor looked at all nine number pages again. Marks stand only in two letters, both with the numbers in Van
Reede's own hand:

- letter 2, 27 November 1791, scan 0264 right, last two rows: 167 (strokes below), 190 (two bars over the 0), 450 (a
  small hook above), 7006 (a bar and a caret above, a stroke below), 2370 (a stroke through the end), 15 (a bar above),
  11 (bars above and below), 01 (a stroke below), 2360 (bars above and below the 0), the second 2400 (bars above).
- letter 6, 1794, scan 0092 left, last two rows: 231 and 1112 in the second row (bars above and below), more in the
  third row, which ends with a double bar; on scan 0092 right a crossed sign after 777.

None on the five number pages in the clerk's hand (scans 0262, 0249, 0216, 0077, 0073), nor in Van Reede's short lines
of 20 August 1791 (0278 right, 0279 left), apart from ruled lines under the date and the first row. The marks fit the
reading as filler (he may have copied the look of his real code), but do not show it by themselves.

## Transcription doubts

- 167, 190, 450, 7006, 2370, 15, 11, 01, 2360, 2400 (letter 2, scan 0264 right) and 231, 1112 and the third row (letter 6, scan 0092 left) - read: as given, with bars, strokes or hooks (listed above); checked: image, transcription (marks not in the number files); what the marks mean is open.

## Remaining gaps

- Uncertain and unread places in the French text, marked in `letters.md` - blocker: workable, on the scans.
- What the bars and strokes on the numbers of letters 2 and 6 mean - blocker: no-key-material; no key of these numbers is known, and they may be part of the show.

## Credit

minimumnz, with Claude (issue #4108, 26 December 2026, CC BY 4.0): find, transcription, translation and explanation. No
person has checked it. The images belong to the archive and are not in this folder.
