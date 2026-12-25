# William of Orange to Count John of Nassau, Malines, 21 September 1572 (Groen van Prinsterer, Archives I/3, letter CCCLXXXV)

Status: no write-up. **Already deciphered in print in 1836** (C. M. van der Kemp, *Algemeene Konst- en Letterbode*
1836, vol. I, no. 20, 29 April 1836, pp. 311-313: the same key, and the whole letter deciphered). The key was
recovered again here on 24 Dec 2026 from letter 387 before that article was seen; nothing is added to his reading.
Outcome method: read from existing decipherment (the rule of `targets/perwich1670`, memory note of 24 Sept 2026: a
target broken by others first, with nothing added here, gets no page).

## The letter

- William of Orange to his brother Count John (Johann) of Nassau, Malines (Mechelen), 21 September 1572: the St
  Bartholomew massacre, the failure of his second campaign and the relief of Mons, where Louis of Nassau was besieged
  by Alba. Printed by G. Groen van Prinsterer, *Archives ou correspondance inédite de la maison d'Orange-Nassau*, 1st
  series, vol. III (Leiden, Luchtmans, 1836; title page of the archive.org copy), letter CCCLXXXV, pp. 501-510, with the cipher passages printed as runs of numbers
  (about 1,120 numbers on pp. 503-510, a count from the hunt lane, not measured here: no number transcription is in
  this folder). Groen's note on p. 503 (seen on the page image, archive.org `archivesoucorr03groe`, leaf n612): a
  careful comparison with deciphered pieces gave no result; the numbers being "infiniment plus nombreux que les
  lettres", he thought the sense very hard, if not impossible, to recover.
- Groen prints letter CCCLXXXVII (Orange to John, Geel, 24 September 1572, pp. 511-514) in cipher and in clear: the
  crib.
- The original is in the Orange-Nassau archives Groen used; the shelfmark is not given on the pages seen and was not
  looked up (WVO, the Huygens edition of Orange's correspondence, was unreachable from this session: see below).

## The cipher

Numbers that are multiples of 3 are letters, 3 x the place in the 24-letter alphabet (a 3, b 6, c 9 ... i/j 27, k 30,
... u/v 60, w 63, x 66, y 69, z 72); every other number is a null. Single clear letters printed among the numbers are
plaintext. `key_print4.md` (copied from the hunt lane) has the table and the controls. Van der Kemp prints the same
table, with w = 63, and says that where the key fails a few times the fault is the writer's, the editor's or the
printer's.

Spot check here (24 Dec 2026), Groen III p. 503, page image n612: the first run "24. 31. 48. 60. 15. 33. 34. 9. 42. 60.
45. 25. d. e. 35. 36. 3. 54. s. 61. 60. 15. 13." gives h q u e l c o u p d e m a s s u e, "quel coup de massue" with
a stray leading h (van der Kemp makes the same remark on this 24); the next two runs give "mon unique espoir" and "du
costé de la France", as in both readings.

## Who read it before

- **C. M. van der Kemp, "Het Cijferschrift van Prins Willem I van Oranje", *Algemeene Konst- en Letterbode voor het
  jaar 1836*, vol. I, no. 20 (Friday 29 April 1836), pp. 311-313**, in the section "Letter- en geschiedkundige
  bijzonderheden". Seen 24 Dec 2026 on archive.org `bub_gb_Jzs3AAAAMAAJ` (Google scan, University of Michigan copy),
  OCR text and page images n319-n322 (pp. 310-313). He takes up Groen's note, says he found the key soon by comparing
  letter 387's cipher with its clear text, prints the table (3, 6, 9 ... 72), explains that all other numbers are
  nulls, reads the first run as "quel coup de massue", and prints the deciphered passages of letter 385 in sequence,
  ending "Ziedaar den ganschen brief ontcijferd" (there is the whole letter deciphered). He adds that the key fits
  letter 387 as well. Signed C. M. van der Kemp.
- His text resolves the three words the hunt reading left open: "de Sarbruc ilz scendissent Lesin" (our 'arbrucilz'),
  "Bruxelles ou Anvers" (our 'sou'), "m'en servir" (our 'penservir'). Read from the OCR and the image of p. 313; not
  compared run by run with Groen's numbers.
- **L. J. Nepveu tot Ameyde, "Cijferschrift in de Archives de la Maison d'Orange-Nassau", *Algemeene Konst- en
  Letterbode* 1842, vol. I, pp. 18-22**: listed in the WVO literature list (web-search result for
  resources.huygens.knaw.nl/wvo/app/literatuurlijst). Not seen: archive.org's Letterbode run has no 1842 volume
  (search of 24 Dec 2026: 1788 series dates, 1804-1839 and 1845 volumes found). The web-search excerpt that the hunt
  lane saw (WVO edition file NAC/05199_ed.pdf, a letter to the editors of the Letterbode naming letters CCCLXXXV and
  CCCLXXXVII, pp. 503 and 513, with decoded text) is probably this article or a reply to it; that PDF did not load
  (resources.huygens.knaw.nl timed out twice on 24 Dec 2026, no Wayback copy).
- Searched with no further hit: catalogue.json, research/leads.json, the DECODE record list of 30 Oct 2026
  (`research/catalogue_harvest/decode/list.json`, 10,106 records: four Orange-Nassau records, all 1795-1799, none for
  this letter), one web search for Cryptiana / Tomokiyo (nothing on this letter).
- Not checked: Groen's later volumes and *Supplément* (1847) for a note citing van der Kemp, Gachard's *Correspondance
  de Guillaume le Taciturne*, Japikse, Cryptiana's site itself, Delpher. With a printed decipherment of 1836 in hand
  these do not change the outcome.

## How the key was found here

Hunt lane print4 (24 Dec 2026, archive.org only; `C:/Users/dbour/cypher-hunt500b/research/hunt_2026-12-24/print4/`,
not in this repository): the lane flagged letter 385 as an unread printed cipher and built a 20-number partial key from
letter 387; a second reader (an AI agent) completed the rule (multiples of 3 = letters, others nulls) from 387 alone and
read 385 with it, which was not used to build it. The page images n612-n619 and n623 of Groen III were used where the
OCR confuses 3/5 and 13/15. The lane's reading (`reading_print4.txt`) reads all but three words. The excerpt pointing to
a printed decipherment was noted in the same pass; it carried no key and was not opened, so the reading did not use it.
Van der Kemp's article was found in this session, after the reading.

## Files

- `key_print4.md`: the key and the controls, copied unchanged from the hunt lane.
- `reading_print4.txt`: the lane's reading of the cipher runs of letter 385, unchanged (three words marked unread; van
  der Kemp's readings of them are above).

## DECODE

No DECODE record for this letter; queued as a skip with the facts a new record would need.
