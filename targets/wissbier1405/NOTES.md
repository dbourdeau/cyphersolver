# Wissbier's line of strokes and circles, Augsburg UB, Cod. III.1.4° 1, f. 1*r

Status: explained, not a cipher (22 Dec 2026)

**Result.** The line catalogued as "1 Zeile in Geheimschrift (Striche und Kreise)" is a solution of the Josephus
problem: fifteen Christians and fifteen others stand in a ring, every tenth man is thrown overboard, and the row shows
who must stand where so that only the others go. Strokes are the fifteen who survive, circles the fifteen who go.

## The manuscript

- Augsburg, Universitätsbibliothek, Cod. III.1.4° 1, a paper miscellany copied mainly by Johannes Wissbier of Gmünd,
  student at Ulm, 1400-1405, with additions to about 1414; later at St Mang, Füssen.
- Catalogue: Karin Schneider, *Deutsche mittelalterliche Handschriften der Universitätsbibliothek Augsburg* (1988),
  pp. 240-248. (The task that sent us here called it Hilg's catalogue; that is wrong for this shelfmark.) The wording
  "1 Zeile in Geheimschrift (Striche und Kreise)" was read through the PAL/Jordanus record, ms 1041.
- Scan: urn:nbn:de:bvb:384-uba006048-1, digital.bib-bvb.de, pid 19073483; f. 1*r is pid 19074004 (frame 0029), found
  through handschriftencensus.de/11252. Images are not kept in the repository apart from the crop on the page.

## The line

`II O III OOOOO II OO IIII O I OOO I OO II O` : 30 signs, 15 strokes, 15 circles (`transcription.txt`, frozen before
the test). A blind second reader gave the same 30 signs (`second_reader.md`).

## Tests (`josephus_check.py`, output in `josephus_check.out.txt`)

1. Counting off every tenth man in a ring of 30 until 15 are gone gives the row exactly. Steps 2 to 100 were tried
   as written, with the signs exchanged and backwards: only step 10, as written, fits.
2. Control: the 99 steps read three ways give 296 different rows out of 155,117,520 possible, so a random row has about one
   chance in 524,000 of fitting any of them. In one run of 200,000 random rows none did; another seed may give one.
3. The run lengths 2 1 3 5 2 2 4 1 1 3 1 2 2 1 are the vowels (a=1, e=2, i=3, o=4, u=5) of the known Latin memory verse
   "Rex paphi cum gente bona dat signa serena" (wording as in MathWorld, "Josephus Problem", after Ball and Coxeter).
   MathWorld's list of safe places for every tenth man is the list of strokes here.

The verse itself is **not** on this page. It is a check from outside the manuscript.

## Prior art

- No earlier identification of this line was found: web, DECODE (local dumps only, which are partial), Tomokiyo's
  Cryptiana index and Lasry's GL.htm (both fetched 22 Dec 2026), and the KdiH entry 11.4.2, which does not mention it.
- **Not seen:** Netzer 1981 (unpublished Innsbruck thesis, which transcribes ff. 1*r-26v) and Burmeister 1983. Either
  may already say what the line is, so no priority is claimed.
- The puzzle is well known in medieval manuscripts; this is one more copy, not a new problem.

## Transcription doubts

- The word after the row: read here as "Criste(n)" with a stroke over it, and by the second reader as roughly "Eriſtē".
  Then one separate stroke. If the first reading is right, this is a legend ("Christians: I"), which would fit the
  strokes being the survivors. The identification does not depend on it.
- Nothing doubtful in the 30 signs.
- The line is not dated or signed, and its hand was not compared with Wissbier's.

## Remaining gaps

- [ ] the word after the row, one word | illegible | two readings from the scan disagree on its letters
- [ ] Netzer 1981 and Burmeister 1983 | needs-physical-access | unpublished thesis and a print not online

## Escalation

- [x] siblings: no second line of this kind is noted in the catalogue description of the volume.
- [x] clear-pages: the puzzle's verse is not on the page.
- [x] known-keys: not applicable, the row is a diagram.
- [x] print: MathWorld after Ball and Coxeter; Schneider 1988 through Jordanus; KdiH 11.4.2.
- [x] key-rebuild: not applicable.
- [x] retry: second blind reading of the signs.

DECODE: no record found in the local dumps, and a puzzle row is not a cipher record, so nothing is queued.
