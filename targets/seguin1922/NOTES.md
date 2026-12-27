# seguin1922: Seguín, New York, to General Calles, received 2 April 1922

Status: read. 29 of 31 cipher words come straight from the key; the other two have a slip of one letter each. The text has fewer than 40 cipher words, so the floor for short texts applies (two holes).

El Colegio de México, Archivo Plutarco Elías Calles, "Claves", MX CM_CFCE_0020_1067, PDF p. 12, leaf 163 ([record](https://repositorio.colmex.mx/concern/archival_documents/kw52jc82p)). Linked, not copied (CC BY-NC-ND 4.0). [Spanish](reading.md) · [English](translation.md)

## What it says
Félix Díaz is in New York, meeting Mexican enemies (of the government) and American oil men, to raise money for a movement against General Obregón, the President. The sender is watching them, promises details and advises telling the President. The telegram is addressed to Calles as Secretary of the Interior (Gobernación).

## Who read it before
Probably Calles's office, in 1922. Someone wrote the key word in pencil above the nine groups of the first line and underlined every cipher letter from the 25th on. No decipherment was found in the file's 22 pages, and no printed text was found on 27 Dec 2026.

## Key
A Vigenère square on the alphabet `GONZALESBCDFHIJKMPQRTUVWXY`: *Gonzales*, then the unused letters. All of it comes from Calles's own key files:

- **The square:** file 0020_1067, PDF p. 18, leaf 169. Its U's are typed wrongly in the lower rows and corrected in pencil.
- **A worked example:** p. 19, leaf 170. With DUBLO, *soledadgonzalez* becomes `pviffjlbeziyifa`; `decode.py --check` repeats it. The square may be named after this Soledad González, who is addressed as private secretary on PDF pp. 8 and 10. KIOSO is pencilled on the same sheet.
- **The key word:** KIOSO is written on the telegram itself. It is no. 9, with a pencil tick, in the list of 15 words headed "[Cl]ave con el Consul General de Laredo, Texas" ([0020_1065](https://repositorio.colmex.mx/concern/archival_documents/8k71nn090), PDF p. 24, leaf 93). DUBLO is no. 4. The telegram ends in clear with *nueve*, nine.

The key word covers each group of five. The last group has six letters, and the sixth takes K again. The table is in [key.tsv](key.tsv).

## Sender
The form is signed only SEGUIN. He is Guillermo S. Seguín, consul general of Mexico in New York. The evidence is in Calles's own file, MX CM_CFCE_0020_6554 ([record](https://hdl.handle.net/20.500.11986/COLMEX/10048716)), by PDF page:

- **17 February 1922 (p. 8):** a letter to Calles on the paper of the consulate general at 7 Dey Street, New York, stamped "Gmo. S. Seguin, Consul General de Mexico".
- **27 February 1922 (p. 11):** Calles's answer, addressed to "Señor Guillermo S. Seguín, Cónsul General de México, New York". The telegram came five weeks later.
- **28 September 1921 (pp. 6-7):** Seguín writes from New York about their ciphers. The Foreign Ministry had given Calles "la clave 'fabuliveros'" for writing to that office; Seguín asks whether he did not bring a copy of the one left with "Chole", which is "especial y desconocida", while the earlier one is less safe. Chole is the short form of Soledad. The key he left with her may be the *Gonzales* square, whose worked example enciphers *soledadgonzalez*; this is an inference.

**Open:** why the key words are those of the list for the consul general at Laredo. Obregón wrote to Guillermo Seguín as "cónsul en Laredo, Texas" on 7 August 1921 (C. A. Marcial Campos, *Líneas de acción política*, doctoral thesis, UABC, 2022, PDF p. 268, note 528, citing AHGE 6-14-155), so he may have brought the list with him. Its last word is SEGUI, which looks like his name cut to five letters.

## Context
The same thesis says that in 1921 and 1922 Félix Díaz and other exiles were in contact with United States officials and oil companies, hoping to remove the Sonoran government (PDF p. 42; also p. 208, which has Díaz based in New Orleans). The telegram is a government agent's view of that movement. `felicista1922` holds three letters of Díaz's supporters inside Mexico from February and March 1922.

## Transcription doubts
- Struck group (line 3, group 7) - read: left out; checked: image, decode, second copy; X typed over each letter, and no underlining, unlike the groups around it. R can be seen under it, and perhaps K, J and D, so it looks like a failed start of the next group, RKJDL.
- `O` (EESOS, BPOIZ, TJCOS) - read: O; checked: image, decode, second copy; first copied as Q.

The form's word count "50/49" fits: 46 groups, three clear words and the signature make 50. The 49 is not explained. A pencilled note at the top, perhaps *isntycyhz*, is not part of the telegram, and none of the 15 key words gives sense on it.

## Reading doubts
- The key gives *pretendn* and *obteter*. *Pretende* would also be possible for the first.
- *Ésta* is "this city", New York. *Nueve* is the number of the key word. Accents, capitals and punctuation in the reading are editorial.
- *con notados enemigos* could also be *connotados enemigos*, well-known enemies. The sense hardly changes; the count would be 30 words with two holes.

## Checks
- A second AI agent copied the telegram from a crop without the key word. All 231 letters agree ([copy](verification/blind-copy.txt)).
- `docs/_validate.py`: **pass**, 231 letters, each cipher letter taken with its place in the group. The reading scores -2.224, random keys average -6.304, and the best key fitted to shuffled text reaches -2.739 ([validation.tsv](validation.tsv)).
- A third AI agent, which built none of this, compared every letter with the image and deciphered the text with its own table: no difference.
- `docs/_check_reading.py` rates the reading *marginal* (0.5). Its word list lacks ordinary words of 1922 such as *conferencias*, *mexicanos*, *petroleros* and *informar*, and it counts the two marked words as holes.
- No person has compared the copy with the image.

## The seven key files
All under the archive's subject "Cifras y claves", MX CM_CFCE_0020_1061 to 1067. Saved on 27 Dec 2026 by an AI agent browsing slowly in Andrew Beling's own browser, with his permission, because the site bars automated tools. Looked through in small views; only the pages used here were read closely.

| File | Pages | What is in it |
|---|---|---|
| 1061 | 5 | Abelardo L. Rodríguez: square on the plain alphabet with ñ, words *Mesa* and *Mena* |
| 1062 | 8 | General Antonio A. Guerrero, Chihuahua: one letter for one letter; list of cover names for people, places and firms |
| 1063 | 3 | Genaro Estrada, ambassador in Spain, 6 February 1932: one letter for one letter |
| 1064 | 71 | Key book of the private secretary: 26 number tables for immigration and consular offices, in two copies; three cipher wheels printed by the government press (PDF pp. 67-69); two squares with ñ |
| 1065 | 36 | Syllable code to 405; square on *Fermín* with 20 words; governors' four-number settings; the Laredo words; letter keys for de la Huerta, Rosas, Tamez (used in `tamez1920`) and others |
| 1066 | 46 | Four-number settings for about 60 generals; War Ministry instructions, April 1922 |
| 1067 | 22 | Cipher instructions, February 1922; number table *Bravos*, 1921; settings for Campeche and General Lugo; a telegram in the key *Ciclo*; this telegram, its square and worksheet |

A four-number setting gives the numbers of one letter on the four number rings of such a wheel, the kind of table in `carranza1915`.

**Tried on two open telegrams, without a reading:** catalogue 11471 (Enríquez, 20 February 1924) and 11473 (Vázquez, 28 October 1924). The letter keys and key words of the seven files give no Spanish, and neither does the key of `galvan1923`. *Fabuliveros*, from Seguín's letter, was also tried on both, as an alphabet and as a key word: no reading. A solver that broke 6 of 8 planted messages of the same length found nothing. They are too short, and the handwriting of 11471 is too doubtful, to say more. None of the filed letter keys is the key of `pardio1924`, `hegewisch1924`, `manjarrez1924`, `gonzalez1924` or `delahuerta1924no477`.

## Remaining gaps
- *pretendn* (*pretenden* or *pretende*) - blocker: needs-physical-access; a slip in the original: the letters are clear on the form. The groups of five run on without a gap, so the letter was probably left out in enciphering. Only the sender's draft would settle it
- *obteter* (*obtener*) - blocker: needs-physical-access; a slip in the original: the form has a clear U (CRUIT) where *obtener* needs Z

## Escalation
- [x] siblings - no other telegram in this square was found in the seven key files, 0020_1061 to 1067, or in Seguín's own file, 0020_6554 (17 pages, no cipher)
- [x] clear-pages - no clear copy in the file
- [x] known-keys - the filed square and key word
- [x] print - no edition or decipherment found on 27 Dec 2026
- [x] key-rebuild - not needed; the key is complete
- [x] retry - every letter copied twice
