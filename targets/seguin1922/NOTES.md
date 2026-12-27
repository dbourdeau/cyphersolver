# seguin1922: Seguín, New York, to General Calles, received 2 April 1922

Status: read. 29 of 31 cipher words come straight from the key; the other two have a slip of one letter each. The text has fewer than 40 cipher words, so the floor for short texts applies (two holes).

El Colegio de México, Archivo Plutarco Elías Calles, "Claves", MX CM_CFCE_0020_1067, PDF p. 12, leaf 163 ([record](https://repositorio.colmex.mx/concern/archival_documents/kw52jc82p)). Linked, not copied (CC BY-NC-ND 4.0). [Spanish](reading.md) · [English](translation.md)

## What it says
Félix Díaz is in New York, meeting enemies of the Mexican government and American oil men, to raise money for a movement against President Obregón. The sender is watching them, promises details and advises telling the President. The addressee, Calles, was Secretary of the Interior (Gobernación).

## Who read it before
Probably Calles's office, in 1922. Someone wrote the key word above the first nine groups and ticked almost every cipher letter in pencil. No decipherment was found in the file's 22 pages, and no printed text was found on 27 Dec 2026.

## Key
A Vigenère square on the alphabet `GONZALESBCDFHIJKMPQRTUVWXY` ("González", then the unused letters). All of it comes from Calles's own key files:

- **The square:** file 0020_1067, PDF p. 18, leaf 169.
- **A worked example:** p. 19, leaf 170. With DUBLO, *soledadgonzalez* becomes `pviffjlbeziyifa`. `decode.py --check` repeats it exactly.
- **The key word:** KIOSO is written on the telegram itself. It is no. 9 in the list of 15 words headed "Clave con el Consul General de Laredo, Texas" ([0020_1065](https://repositorio.colmex.mx/concern/archival_documents/8k71nn090), PDF p. 24, leaf 93). The telegram ends in clear with *nueve*, nine.

The key word starts again at every group. The last group has six letters; its sixth takes the first letter of the key word. The table is in [key.tsv](key.tsv).

## Sender
The form is signed only SEGUIN. He is probably Guillermo S. Seguín, whom Obregón addressed on 7 August 1921 as consul in Laredo, Texas: the key words are those of the Laredo consulate. Source for the post: C. A. Marcial Campos, *Líneas de acción política* (doctoral thesis, UABC, 2022), PDF p. 268, note 528, citing AHGE 6-14-155. The thesis also has a Guillermo S. Seguín at San Francisco (PDF pp. 163, 165). Nothing found places him in New York in April 1922, so the full name stays an inference.

## Context
The thesis (PDF pp. 42, 208) says that in 1921 and 1922 Félix Díaz and other exiles met United States officials and oil companies, seeking to remove the Sonoran government. The telegram is a report of such meetings from the other side. `felicista1922` holds three letters of Díaz's own network from February and March 1922.

## Transcription doubts
- Struck group (line 3, group 7) - read: left out; checked: image, second copy; X typed over each letter, and no pencil tick, unlike its neighbours. Under it RKJ can be seen, so it looks like a failed start of the next group, RKJDL.
- The company's word count agrees: 46 groups, three clear words and the signature make 50, and the form has "50/49".
- `O` (EESOS, BPOIZ, TJCOS) - read: O; checked: image, decode, second copy; first copied as Q.
- A pencilled note at the top, perhaps *isntycyhz*, is not part of the telegram. None of the 15 key words gives sense on it.

## Checks
- A second AI agent copied the telegram from a crop without the key word. All 231 letters agree ([copy](verification/blind-copy.txt)).
- `docs/_validate.py`: **pass**, 231 letters, each cipher letter taken with its place in the group. The reading scores -2.224, random keys average -6.304, and the best key fitted to shuffled text reaches -2.739 ([validation.tsv](validation.tsv)).
- No person has compared the copy with the image.

## Remaining gaps
- *pretendn* (*pretenden* or *pretende*) - blocker: slip in the original; the letters are clear on the form. The groups of five run on without a gap, so the letter was probably left out in enciphering. Only the sender's draft would settle it
- *obteter* (*obtener*) - blocker: slip in the original; the form has a clear U (CRUIT) where *obtener* needs Z

## Escalation
- [x] siblings - no other telegram in this square was found in the seven key files, 0020_1061 to 1067
- [x] clear-pages - no clear copy in the file
- [x] known-keys - the filed square and key word
- [x] print - no edition or decipherment found on 27 Dec 2026
- [x] key-rebuild - not needed; the key is complete
- [x] retry - every letter copied twice
