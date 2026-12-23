# aguilar1864: Ignacio Aguilar y Marocho to José Manuel Hidalgo, Paris, after 18 August 1864 (syllable code)

Status: decoded, not read. 3 of 6 cipher words (50%); the other three are codes for names or titles without a value, blocked from outside. **Roberto Narváez printed a reading of this note in 2019;** we correct one word of it. See "Who read it before".
Key state: a syllable code, key rebuilt from the values written over another letter in the same code, as Narváez had done; 12 of the note's 15 groups have a value.

The note asks Hidalgo to tell someone that a printed booklet has an innocent purpose, and that he is not to be alarmed. Who, and what the booklet is, stands in the three open codes.

A longer letter to Aguilar from a third envoy, Francisco de Paula de Arrangoiz, of 26 July 1864 and from the same papers, is in another key, a book cipher: see [arrangoiz1864](../arrangoiz1864/NOTES.md).

## How the code works
Hidalgo sent Aguilar this code with his letter of 18 August 1864. Over the numbers in that letter someone has written their values (`key_source_1864-08-18.txt`). They show a plain order:

| numbers | values |
|---|---|
| from 34 | single letters: 34 a ... 42 i ... 47 n, 48 o ... 51 r, 52 s |
| from 92, ten for each consonant | before a, e, i, o, u, then after them: 102 ca, 103 ce, 104 ci ... 107 ac |
| above 211 | whole names and titles: 367 is the nuncio, Meglia |

So 42 165 103 47 203 is i-no-ce-n-te, *inocente*. Of the 12 groups with a value, 4 have it written over them in Hidalgo's letter and 8 follow from the order.

The order is tight. The glosses leave four blocks open for the consonants from f to m. Of the 35 ways to fill them, 4 give words for both *ob.eto* and *a.ar.e*, and all four give *obgeto* or *objeto*, and *alarme* (`controls/note_order.py`, `controls/results.txt`). Whether 133 is *ge* or *je* is not settled.

Narváez built a table from the same glosses before us and read *inocente* and *alarme* with it. He differs on the first word: he takes 100 as *bo* and thinks 133 may be a slip for 103, *ce*, and so prints *boceto*, "sketch". In the order above, 92 to 96 are *ba* to *bu* and 97 to 101 are *ab* to *ub*, so 100 is *ob*. 133 stands clearly on the page, and his table has no value for 132 to 141. The word is then *obgeto*, "purpose", with nothing altered.

## What was happening
On 10 April 1864 the Archduke Maximilian accepted the crown of Mexico [1]. Aguilar was named his envoy to the Holy See the same day [2]. Hidalgo had been kept in Paris as Maximilian's channel to the French court [3]; he was later listed as minister there [4].

[1] F. de P. de Arrangoiz, *Méjico desde 1808 hasta 1867*, vol. III (Madrid 1871-72), p. 199. [2] CEHM-Carso, IX-1.1-8.39.1, by the archive's summary (record 21362); not read by us. [3] Arrangoiz, *Apuntes para la historia del segundo imperio mejicano* (Madrid 1869), p. 175. [4] *Méjico*, vol. IV, p. 21, list of legations, autumn 1865.

## Documents
Centro de Estudios de Historia de México (CEHM-Carso, Fundación Carlos Slim), Mexico City, Fondo IX-1, papers of Ignacio Aguilar y Marocho.

| document | shelfmark | record |
|---|---|---|
| Aguilar to Hidalgo, undated | IX-1.1-8.26.1-2, 3 images | https://www.cehm.org.mx/Buscador/FichaBasica/21348?Tipo=A |
| Hidalgo to Aguilar, 18 August 1864 (source of the key) | IX-1.2-8.164.1, 4 images | https://www.cehm.org.mx/Buscador/FichaBasica/21486?Tipo=A |

No image is included. We have not established the archive's terms for its images, so the pages are linked.

The note is a few lines, probably for the telegraph.

**Corrections to the catalogues.** The archive's gives the note's place as Paris. "Hidalgo Paris 7 Rue Panthievre" is the address; the note was written elsewhere, probably in Rome. It is later than 18 August 1864, when Hidalgo announced this code and added that he would not trust it to the post. It may be a good deal later: by the letters of 27 August and September that Narváez cites (p. 168), the key was still being promised and had not arrived. Entry 11453 of this repository's catalogue already has Rome; to it can be added the date (after 18 August 1864), the source of the key and the printed reading of 2019. Its remark that the repeated numbers "do not settle a word" no longer holds.

## Who read it before
- **Roberto Narváez, 2019.** Roberto R. Narváez, *Criptografía diplomática, política y militar en México (1813-1926)* (Mexico City: SRE, 2019), pp. 158-163, prints Hidalgo's letter with its values, the note with a picture (fig. 3), and a table of letters and syllables rebuilt from them. He reads *boceto inocente* and *alarme* and leaves 360, 355 and 289 open. Our key was made from the same values without his book, which we compared afterwards. It agrees with him on two of the three words and corrects the first (see above).
- **Hidalgo**, no doubt, in 1864. No decipherment stands on the note; the archive catalogues it only as "nota en clave".
- **The values over Hidalgo's letter** of 18 August are of the time. That letter is used here as a source and not counted.
- **In this repository:** the note is catalogue entry 11453, taken from lead 1456, which was closed for Hidalgo's letter. No other target covers it.

## Checks
1. The 15 groups of the note and the 14 of Hidalgo's letter were read twice, by two AI readers, with no difference.
2. The order of the key was tested on its own (`controls/note_order.py`, above).
3. `replay.py` checks transcription, table, key and reading against each other and recounts; `docs/_replay.py` finds no unmarked difference.
4. Fifteen groups, each standing once, are too few for the statistical test.

No person has checked the images, the text or the translation.

## What to know before relying on it
- ***Inocente*** follows *obgeto* with no space or stop; the division is ours.
- ***Le*** in "de que le hablo" may be the person to be told, as translated, or Hidalgo.
- **The rubbed-out word.** Before 34 142 51 153 a word in clear was written and rubbed out. What is left, a low round letter and then a tall loop, would suit *al...*, so perhaps *alarme* was begun in clear and then put in code. One reader saw this; it is not evidence we rely on.

## Transcription doubts
- none: two AI readers agree on every group, and no figure is in doubt.

## Remaining gaps
- 360, 355 and 289 (three words) - blocker: no-key-material; each stands once and no gloss is known. Narváez left them open too. The key sheet that Hidalgo made in August 1864 would settle them. It is not among the records we swept, and no other letter in this code was found there.

## Escalation
- [x] siblings: every letter of Arrangoiz, Hidalgo and Facio in the catalogue records we swept (21323-22018) was looked through on its images, in reduced size, and every page with cipher enlarged. Only Hidalgo's letter of 18 August 1864 is in this code.
- [x] siblings, other copies: none found; the note is a draft.
- [x] clear-pages: the note and Hidalgo's letter were read whole.
- [x] known-keys: the archive's jargon key DCXIX.1.67 is another system, and so is the book cipher of [arrangoiz1864](../arrangoiz1864/NOTES.md).
- [x] print: Narváez 2019, chapter IV, read for these papers. Three theses of the National University of Mexico, at least two of them on Aguilar (nos. 0643237, 0677228, 0681218), which may quote these papers, were not seen: the university's server did not answer on 21 December 2026.
- [x] key-rebuild: from the glosses and their order.
- [x] retry: the groups looked at again on the enlarged image.

## Credit
- The papers: Centro de Estudios de Historia de México (CEHM-Carso), Fundación Carlos Slim.
- Roberto Narváez (2019): first reading of the note and first table of its code.
- The values written over Hidalgo's letter of 18 August 1864 are the source of the key.
- Andrew Beling (ajbeling), with AI agents: the corrected first word, with two values of the key; transcription, translation, checks.

Tools: Claude Opus 5.6 (transcription, solution, translation), with another agent of the same model for the second reading of the groups.
