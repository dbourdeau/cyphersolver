# bordeaux1837: a letter in French for the Queen Regent of Spain, Bordeaux, 24 September 1837

Status: **read in part** (145 of 207 cipher words, 70.0%, strict count)
Key state: recovered (four word signs open)

Not in the catalogue before issue #5251. Madrid, Archivo Histórico Nacional, DIVERSOS-TITULOS_FAMILIAS,3388,LEG.88,Exp.1, papers of Queen María Cristina, 106 images, [PARES 1352752](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/show/1352752). The letter is images 62 (front) and 63 (back). The date and "Monsieur" are in clear. Sender and recipient are not known; the address on the back has not been read.

Method: key recovered based on adjacent plaintext (the Toulouse letter in the same file has letters written above its cipher).

## The key

25 letters, no j. Four signs for each: 75-99, 101-125 and 551-575 in alphabetical order, and the alphabet moved five places (f = a, g = b ... e = z). A plain i is d; an underlined i is i, as the first line says. 116 is s, where the rule asks for q, in five of six places. Word signs: 13 la Reine Christine, 42 Naples, 214 la, 217 sa (all written above the Toulouse letter), 222 elle, P la, N l' (from the sentence). 1-4 are punctuation; 126, 127, 129 are taken as nulls. See key.tsv.

## Count

Of 207 cipher words 145 come whole from the key with no doubtful sign (70.0%). 18 more fit but hold a doubtful sign (with them 78.7%). 44 have a wrong or missing letter, are not read, are word signs without a value, or were left out by the writer (two). The contributor counts 96.6% of the words as read, or 91.8% without the doubtful ones; the house rule takes every supplied or changed letter as a hole. `python decode.py count` prints the count and writes words.tsv.

## Checked in the review (30 December 2026)

- The rule, in our own script, over all signs: the same output as the contributor's.
- The Toulouse letter (toulouse_glosses.txt): 146 of the 158 letters written above at the time are the letters of the rule. Nine of the others are plain i signs, which in that letter are really i.
- `docs/_replay.py`: reproduces, every difference marked.
- Not checked: the photographs; the contributor's test on the back (-2.540 against -3.925); his historical note on the Baron de Milanges. No person has checked the reading.

## Who and what

"Her Majesty's august brother" is the King of Naples, Ferdinand II: the Toulouse letter has "roi de Naples, frère bien aimé de Sa Majesté la Reyna Cristina". The uncle [28] is probably Don Carlos, brother of their mother (inferred by the contributor). He points to a Neapolitan memorandum published by J. R. Urquijo Goitia (*Spagna contemporanea* 3, 1993, pp. 152-154), by which the king sent the Baron de Milanges to Don Carlos in October 1836 and the offer reached María Cristina in August 1837. It does not mention this letter.

## Transcription doubts

- signs with ? in transcription.txt (about 40, most on image 63) - read: as copied; checked: image (contributor, twice), decode
- 63.8, sign 2 before i_ - read: 2; checked: image, decode; it is short and low like a z, and z would give *et qui*
- 62.17, 116 in *jonction* - read: 116; checked: image, decode; the word needs 114
- 63.19, last sign 100 - read: 100, a closing sign; checked: image (contributor), decode; by the rule it is z

## Remaining gaps

- 44 words with a wrong, missing or unread letter - blocker: illegible; ink shows through from the other side, and the writer made slips; the contributor looked at both pages twice
- 18 words that rest on a doubtful sign - blocker: illegible; the sign is not clear in the photograph
- word signs 18, 28, 53 and 183 - blocker: open-codes; each stands once in this letter

## Escalation

- [x] siblings: the Toulouse letter of 9 December 1837 in the same file gave the key. The contributor has seen only a few of the 106 images.
- [x] clear-pages: the letters above the Toulouse letter are used. Images 68-73, headed "Clave", seem to belong to another system, a grille (contributor).
- [x] known-keys: the keys of the Carlist letters of 1837 (alcudia1837, villafranca1837, azuares1837) are other systems.
- [x] print: a short search by the contributor; no edition found.
- [x] key-rebuild: the rule is complete.
- [x] retry: both pages were looked at again by the contributor.

## Credit

Carlos Ortega (coforfe), with Claude: find, copy, key, reading and translation (issue #5251, https://github.com/coforfe/carta-burdeos-1837, texts CC BY 4.0). Strict count and check of the key: the review (AI agent).
