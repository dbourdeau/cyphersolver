# Catalogue 2333: Giovanni Lanfredini, Lyon, 30 July and 4 August 1537 (ASF, Mediceo del Principato 333, c. 225)

Status: read (59 of 62 cipher words, 95.2%; key recovered from the ciphertext alone, then two signs corrected from the archive's key table). Work of Yassin En Naimi, issue #2812, with Gemini, Claude and Codex. Transcription compared with the scan here at every position, 22 Dec 2026. Written up 22 Dec 2026: https://cyphersolver.com/lanfredini1537.html.

## The document

- Archivio di Stato di Firenze, Mediceo del Principato (MdP) 333, c. 225r-v. Inventory vol. I p. 58: Giovanni Lanfredini, Lyon, 4 August 1537, "Parzialmente in cifra". Signed "Gio. Lan.".
- Addressed to "Ill.mo et R.mo S.or mio", not named.
- The cipher is in the lower third of the recto: ten manuscript lines hold cipher, in passages A (3 lines), B (split by the clear word "certamente") and C.
- The verso says "Fino qui è scritto sotto 30 di luglio et hoggi siamo alli 4 d'Agosto" (contributor's reading; "30 di luglio" and "4 d'agosto" are legible on the scan). So the cipher page is of 30 July and the letter was closed on 4 August.
- Images: https://archiviodistatofirenze.cultura.gov.it/iipsrv/iipsrv.fcgi?IIIF=/data/iip-data/asfi/mdp_carteggio_universale/333/0464_C_225_R.ptif/full/2000,/0/default.jpg (recto), .../333/0465_C_225_V.ptif/full/2000,/0/default.jpg (verso). 2000 x 2829 px is the full size on the server.
- Licence: transcription, key and reading CC BY 4.0 (contributor, 20 Dec 2026). The archive's images are not covered: no crop is published here, the page links the viewer.

## The system and the key

Homophonic substitution, single letters, no word division, no code words. Two-figure numbers and drawn signs; `key.tsv` has every value. 21 31 41 51 61 71 81 91 = a b d e g h l m; 92 83 74 65 56 = a e i o u. Nulls: a plain ring and a dotted i (7 places). A dot over c or D changes nothing. A bar over two b makes one sign, o.

303 cipher signs, 38 shape labels; with bb counted as two places and four marks of notation this is the contributor's 310 positions (`python decrypt.py --count`).

## How the key was found, and the table in the archive

1. The contributor filed issue #2812 on 19 December 2026 with a key described as recovered from the ciphertext alone: 28 values found blind, 83 = e and 56 = u by grammar. The barred 8 was read i and the plain b was taken for a null. Count then: 57 of 62.
2. The round-18 review (20 Dec 2026) rebuilt the decoder from that key and transcription: same output, letter for letter.
3. On 22 December the contributor reported DECODE R6000 (ASFi_SIVol3_5): "Cifra Lanfredini Giovanni", 1537, "Carteggio Universale Mediceo Filza N. 333". It gives 83 = e, 56 = u, the barred 8 = e and the plain b = t. The contributor corrected the last two in the key. Count: 59 of 62.
4. The contributor states that before filing only the record page and its 200 x 266 pixel preview had been seen, and that the values cannot be read there. In the comment of 22 December the contributor adds that they had measured where the ink falls in its columns, "which showed room for our homophones but no values". The issue as first filed did not mention the record. This is the contributor's statement; the key as reviewed on 20 December had the two errors that the table corrects.

Hence `outcome.method`: key recovered from ciphertext-only, with the later correction from the table stated.

**R6000 opened here (22 Dec 2026, DECODE login; image not reproduced).** Its values agree with `key.tsv`, after the correction of the barred 8 and the plain b. Under E it has one more entry, a barred double sign, which is not in `key.tsv` and was not matched in the letter; it may be a copy of C.126 (read "et"). If C.126 were a cipher e, the count would be 60 of 63 (95.2%), the same class. It also has shapes that look like single accidents of this letter: a ring joined to a small ring under C (compare B-I.11), a d with a box-shaped foot under I (compare B-II.10), p with a bar above under Q (compare A.17), dotted c and dotted D beside the plain ones, and 71 written twice under H. So the table was probably drawn up from this very letter by an earlier reader (our inference from the shapes). Consequences:

- it is good evidence that another reader reached the same values, but not an independent original key;
- somebody had very probably deciphered the letter before, so no first-reading claim is made. No text of an earlier decipherment was found.

The contributor dates the volume to 1865 and names Pietro Domenico Gabbrielli as its maker, from its title page (DECODE R5996; not opened here). In this repository Gabbrielli's table no. 120 is already known as a reconstruction (`targets/acciaiuoli1513`).

## Scan check, 22 December 2026

The archive's server had timed out from here on 19-21 December. On 22 December an AI agent (Claude Opus 5.6) read all ten cipher lines from the 2000-pixel scan, in strips enlarged 3.5 times, and wrote the reading down before opening the submitted transcription. The captions of the contributor's plates, which name some signs (among them the slips and C.79-C.89), had been seen before. `scan_check.tsv` has all 310 positions.

- 304 positions agree at the first reading, in the coarser labels used for it (all boxes one label, all tailed rings one label).
- B-II.26, C.60, C.72: the submitted label is a, the scan reading s. Both are rings with a tail, both are c. No letter changes.
- C.84: a blot, not readable as a sign.
- C.126: first taken for the barred 8; enlarged it has no cross-bar. It is the contributor's "et". (As the barred 8 it would be e, "and", the same sense.)
- C.127: read as the clear abbreviation p[er], as the contributor has it.

No difference changes a word of the reading. The box shapes (one cell, two cells, long strokes) were compared afterwards, with the labels known; the two z boxes, A.29 and B-I.24, have two cells.

Second copy of passage A (issue #4209, 26 December 2026): Andrew Sabo, with Claude, copied its three lines (115 signs, bb counted once)
from the archive's image before opening the transcription; the key, the list of sign names and the first two or three signs of each line
had been seen. 113 of 115 labels agree and all 115 letters. The two others: A.20, tailed ring a for our s (both c), and line A/3 sign 5,
closed box Q for our wide box T1 (both o). No label is changed. Passages B-I, B-II and C, with the three slips and the blot, were not
copied. No person has looked at the image.

Points looked at specially:

- **B-II.23** is a clear B (r), first sign of its line, followed by another B. The slip is the writer's: alrro for altro.
- **C.25** is a closed ring with no tail, like the null at A.14. The c signs have a tail. The slip is the writer's: he for che.
- **C.57** is the looped g (p) as at A.100, without the flourish of the n sign at A.28. The slip is the writer's: alegapdo for alegando.
- **C.84** is a wide patch of ink with a thin stroke rising to the right, wider than the c signs around it. It could be a filled c sign or a cancelled one. The scan does not settle it.
- **Barred 8** (A.6, B-I.19): an 8 with a long cross-bar at both places. **Plain b** (A.10, A.52): a single b with no bar at both places.
- **6m** (C.95): a 6 with a small letter above it that looks like m or n, then a filled triangle. "Sei mila scudi" in cipher in passage B supports 6,000 scudi.

## Count and class

`python decrypt.py --count`: A 21, B 15, C 26 = 62 cipher words; 3 with a corrected letter (al[t]ro, [c]he, alega[n]do); 59 read = 95.16%. The bar is 95%, so the class is read, by a narrow margin.

- C.84 stands before "costoro", whose seven letters are all spelled by clear signs (C.85-C.91). Nothing is supplied, so the word counts as read. The blot gets no letter here ("a costoro"); the contributor reads a doubled c ("a ccostoro"). If the word were held open the count would be 58 of 62, 93.5%, and the class read in part.
- 6m, the scudi sign, et and p[er] are notation or clear abbreviations and are not counted. If all four were counted as read words it would be 63 of 66, 95.5%; with 6m open, 62 of 66, 93.9%.
- One-digit rule for slips: not used (these are signs, and no original key is known).

Replay (`python docs/_replay.py lanfredini1537`): 59 of 62 words exact, 3 marked, none unmarked; 300 of 302 units exact. Statistical test (`docs/_validate.py`, model it-cinquecento): -2.247 per letter against -3.561 for the best of 200 random keys and -2.652 for the best key fitted to shuffled text. Verdict: pass.

## Reading

`reading.md`, `translation.md`. Lanfredini has learned from "some Frenchman" that "voi altri, protecttori della nostra libertà" are busy winning it back by stratagems. He writes of a "gheribizo" to make "costoro" come out with other than six thousand scudi, and that it would have been better to act alone than to ask them for so small a sum; if it succeeds they will think that with 6,000 scudi they gave "us" back our liberty, and if it fails the loss is ours.

The contributor connects this with the Florentine exiles, beaten at Montemurlo on 1 August 1537 (Segni, Nerli and Lapini, cited in the issue; not checked here). Who "costoro" are is not known.

## Transcription doubts

- C.84 (before costoro) - read: blot, no value; checked: image, decode; wide patch of ink with a thin stroke; every reading held possible leaves the word costoro
- C.25 (he ricercarli) - read: plain ring, null; checked: image, decode; no tail; slip for a c sign
- B-II.23 (alrro) - read: B; checked: image, decode; clear; slip for D
- C.57 (alegapdo) - read: g; checked: image, decode; clear; slip for G
- B-I.7 (felice) - read: s, c; checked: image, decode; the tail is short but visible
- A.24 (between qualche and franzese) - read: plain ring, null; checked: image, decode; touches the + after it
- 6m (C.95) - read: 6 with a small m above; checked: image, decode; notation, not counted; "sei mila scudi" stands in cipher in passage B
- C.126 - read: et; checked: image, decode; no cross-bar, so not the barred 8

## Siblings (survey by the contributor, 20 December 2026)

Made from the "in cifra" notes of the Carteggio universale inventory; not a page-by-page search. None uses this table.

- MdP 330 cc. 2-4 and 22-29 (January 1537): other systems, no value carries over.
- MdP 331 cc. 70r-71v (Giovanni Noceto, Bagnone, May 1537; `targets/noceto1537`): shares 71 and 91, neither agrees.
- MdP 332 cc. 121r, 147r, 170r, 173r, 178r (Vitelli and his agents, March-May 1538): a letter cipher and number codes for names.
- MdP 333 c. 163r (avviso from Paris, 29 July 1537, deciphered between the lines): 21 = n, 51 = mi there.
- MdP 335 cc. 132r-v and 139 (Averardo Serristori, 23 March 1538; `targets/serristori1538`): 74 = i agrees, 56 and 83 do not. MdP 335 c. 135, from Lyon, is all in clear.
- MdP 334: not looked at.

Next places to look, all needing a visit to Florence (Carte Strozziane, from the inventories, as listed by the contributor): CS V 1207 ins. 1 (letters and papers of the Strozzi, "precedono diversi cifrari"); CS III 135 no. 34 cc. 322-324 (two cipher tables) and pp. 13-18 (Lanfredini to Roberto Strozzi, 1544); CS III 95 cc. 31, 199, 204v (copies of Lanfredini's letters to Filippo Strozzi, 1536-37); CS V 1207 ins. 3, V 1208 ins. 4, V 1209 ins. 9 (letters to Filippo); CS I 100 cc. 29-30, 32, 35 (Filippo Strozzi to Lanfredini, July 1537); CS III 97 cc. 1v-2v, 28r-v, 34v-35v (1542-43). That a letter is listed does not show that it uses this table.

## Prior art

- DECODE: R6000 is the key table (above). No record of the letter was found (catalogue vetting, 6 Nov 2026).
- Tomokiyo: unsolved.htm, italian.htm and crypto.htm have no Lanfredini (22 Dec 2026). Lasry's list GL.htm: nothing (21 Dec 2026). HCPortal AI register, local copy: no Lanfredini (22 Dec 2026).
- Web searches for the letter and its phrases (22 Dec 2026): only issue #2812.
- Edition: none found (catalogue vetting; Desjardins vol. III has no Lanfredini letter).

## Remaining gaps

- C.84, the blot before costoro - blocker: illegible; the 2000-pixel scan is the largest online
- the original key sheet, or a second letter in this cipher - blocker: needs-physical-access; not found online, Carte Strozziane items above

## Escalation

- [x] siblings: contributor's survey of MdP 330-333 and 335; MdP 334 not looked at
- [x] clear-pages: verso and neighbouring leaves are clear letters (catalogue vetting, 6 Nov 2026)
- [x] known-keys: DECODE R6000 found and compared
- [x] print: no edition or decipherment found
- [n/a] key-rebuild: every sign except the blot has a value
- [x] retry: reading replayed on the compared transcription, 22 Dec 2026

## Files

`transcription.txt`, `key.tsv`, `decrypt.py`, `decryption.txt` (key output, unedited), `reading.md`, `translation.md`, `scan_check.tsv`, `replay.py`, `mk_validation.py`, `validation.tsv`.
