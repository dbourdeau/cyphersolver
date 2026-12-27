# General Lorenzo García to Bernardo Reyes, Mier, 1891 and 1892

Status: read. Two telegrams with one key. 16 December 1891: 8 of 8 cipher words. 29 December 1892: 49 of 50 (98.0%); the one hole is a slip in *jefe*. Together 57 of 58 (98.3%).
Key state: the letter table is complete for these texts; of the code list fifteen words are known.

CEHM-Carso, Fondo DLI: DLI.15.2924.1 ([scan](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/15/2924/1/DLI.15.2924.1.0001.jpg)) and DLI.17.3348.1 (scans [1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/17/3348/1/DLI.17.3348.1.0001.jpg), [2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/17/3348/1/DLI.17.3348.1.0002.jpg)). Not in our catalogue before issue #3724.

1891: [transcription](t1_transcription.txt) · [key output](t1_decryption.txt) · [Spanish](t1_reading.md) · [English](t1_translation.md). 1892: [transcription](t2_transcription.txt) · [key output](t2_decryption.txt) · [Spanish](t2_reading.md) · [English](t2_translation.md). [Key](key.tsv) · [decode.py](decode.py)

## What they say

In 1891 García is ready to arrest three soldiers: Major Ramírez, Captain Cervantes and Sergeant Luna. In 1892 Manuel Guerra offers, through his brother Victorino, to raise twenty-five ranchers on the American side at a peso a day each. They are to pursue the bandits, and their chief will take García's orders. Guerra wants help with half of their monthly pay.

The pencil draft of an answer (DLI.17.3348.2, image 1) refuses: the Mexican Government cannot pay armed men on foreign soil. The writer suspects Guerra of being in league with the bandits, and the offer of being a trap. The draft has no date or signature. It was read once, by an AI agent.

## Key

- Letters: a table of three rows. Tens 3, 5, 7: h s d a l f g under units 3 to 9, with ll and j under 0 and 1. Tens 2, 6, 9: p u i y e q o r t under 0 1 2 3 5 6 7 8 9. Tens 1, 4, 8: m ch n c z v b under 1 2 3 5 6 8 9, with rr under 0.
- ll, j and rr are not in the other telegrams. They came from the sense of the 1892 telegram: *ellos* (twice), *jefe* (twice), *Guerra*. The clear text of that telegram has the same words.
- Numbers of three or four figures are words of a list; a form of *atar* in clear follows a verb and shows its tense (1580 *atará* is *recibirá*). 318 armar, 592 decir, 942 estar, 1226 justificar, 1358 montar, 2503 Territorio Americano, 2571 Camargo, 3041 General, 3557 usted. From the clear text of the 1892 telegram: 135 acabar, 393 ayudar, 1580 recibir, 2024 vencer, 2088 perseguir, 3000 bandido.

## Evidence

- The clear text of the 1892 telegram is in the same file ([DLI.17.3348.2, image 2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/17/3348/2/DLI.17.3348.2.0002.jpg)), found by Tarruck Wheeler on 26 December 2026. It has no heading, date or signature. It follows the telegram word for word, and the letter table was made without it: all 43 words read before agree with it. The review compared it with both pages of the telegram.
- García's telegram of 14 April 1892 ([DLI.16.3130.1](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/16/3130/1/DLI.16.3130.1.0001.jpg)) has its clear copy in the same file ([DLI.16.3130.2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/16/3130/2/DLI.16.3130.2.0001.jpg)). The review read both scans and applied the table: "... aladmor de laaduana de [2571] lo que siguenoimpida[3557] el pasopara el [2503] alosagent es ... con lafirmadel[3041]bernardoreyes[942]asuservicio", the words of the copy.
- Reyes's answer side: his note to García of 12 December 1892 ([DLI-1.10.6165](https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI-1/10/6165/DLI-1.10.6165.0001.jpg)), opened in the review, ends "Importa 1,313. 83. 21. es 29. 28. 97. 54. 3,085 es 56. 2,503." The table gives "Importa [1313] nuestros [3085]es a Territorio Americano".
- Copybook entries DLI-1.7.4258 and 4259 name the three soldiers of 1891 (contributor; not opened in the review).
- Contributor's test, not repeated: 199 letter groups shuffled 100,000 times and 100,000 random keys of the same build; none comes near the real text.
- All numbers of both telegrams were compared with the scans in the review: no difference.

## The six code words found last

Four of the five verbs fall into the alphabetical order of the verbs known before: acabar 135, armar 318, ayudar 393, decir 592, estar 942, justificar 1226, montar 1358, recibir 1580, vencer 2024. *Perseguir* 2088 stands outside that order. The review had proposed *acabar* for 135 (right) and *auxiliar* for 393 (it is *ayudar*).

## Second copy (issue #4064, 25 Dec 2026)

A second copy, made before this folder was opened, agrees in 50 of 51 numbers (1891) and 208 of 209 (1892). The two differences are slips of that copy, seen on enlargement. It also corrects a clear word at the end of the telegram of 1892: *Suplico*, not *Suplica*, so García asks for the decision himself. An AI agent of the maintainers looked at the scan (image 2) and also sees a final o.

Copy and check: Brice Dudout, with Claude agents. The April 1892 pair was not copied again. No person has compared the numbers with the scans.

## Transcription doubts

- the word after "y que" on page 2 of the telegram of 1892, in clear - read: *seran*; checked: image, decode; the clear text has *serán*.
- the word after a verb number (*ata*, *atará*, *ate*, *atan*) - read: a form of *atar*; checked: image, decode; the t is crossed in the first three, less clear in *atan*.
- 71-95-78-28 (*jefe*, second time, 1892) - read: 28; checked: image, decode; clear on the form, a slip for 25.

## Remaining gaps

- 71-95-78-28 in "jefe" - blocker: illegible; clear on the form, a slip (28 is r, 25 is e); the clear text has *jefe*

## Escalation

- [x] siblings: DLI.15.2924.1, DLI.16.3130.1 and DLI-1.10.6165 used
- [x] clear-pages: DLI.16.3130.2 and DLI.17.3348.2
- [x] known-keys: the key of Colonel Cerón ([ceron1891](../ceron1891/NOTES.md)) has another table and another list (his *usted* is 4059)
- [x] print: one web search on 25 December 2026, nothing on these telegrams
- [x] key-rebuild: the letter table
- [x] retry: the six code words filled from DLI.17.3348.2

## Provenance and licence

Tarruck Wheeler with Claude, issue #3724 (25 December 2026; the clear text of the 1892 telegram added on 26 December), CC BY 4.0. Comparison with the scans, the note of 12 December 1892, the two proposals and `decode.py`: the maintainers' AI agent. No person has checked the texts. The scans belong to CEHM-Carso and are linked, not copied.
