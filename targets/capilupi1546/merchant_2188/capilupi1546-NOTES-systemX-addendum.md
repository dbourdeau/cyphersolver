## 10 Dec 2026: system X (03r, 09r), keyless attack against controls: negative

Worked by Jason Alan Merchant (Houston, TX) with AI agents: Claude Opus 5.5 (Anthropic) ran the searches and controls; Gemini (Google) supplied scan readings of the pale interlinear glosses and three digit fixes, marked (G). Input: the arbitrated `dudout/transcription_03r.txt` and `transcription_09r.txt`.

**Result: no decryption.** No layout tested turns system X into Italian, and none fits the glosses.

- **Controls first.** On synthetic text of the same length, a 1-2 digit system-Y-type cipher is recovered at 95% or more. A full 2-digit homophonic cipher is not (about random) without glosses. A correct layout scores about -10.0 to -10.5 per letter on Italian 4-grams with a frequency penalty; a wrong one about -11.6.
- **Prefix/suffix layouts.** 698 layouts of 1-2 digit codes: 468 keeping `9=`, `3~` and `7~` as symbols (1,375 tokens) and 230 dropping them as nulls (1,263 tokens). Best scores -11.65 and -11.71, at the wrong-layout level, with a gap of 0.04-0.13 between 1st and 3rd (0.7-1.4 on solvable controls). Shuffled X: -12.26 to -12.35.
- **Glosses (G).** 27 glosses read from the image. 0 of 698 layouts fit them; each has at least 4 conflicts (8 = i and l, 9 = n, c and u, 7 = a and o, 5 = m and h). Glosses on adjacent digits (5^m 7^a, 8^i 0^s 9^u) also rule out a strict 2-digit grid. The glosses have had one reader only.
- **Irregular pair table** (any set of 2-digit codes, longest match first, as in system Y). On its own control (830 letters, system Y shape) it recovered only 8-23%, so it was not run on X.
- **Modena sibling (G).** Catalogue 2188 (Camillo Capilupi, cc. 44-47) was checked as a possible source of more system X text. It is system Y (see `../capilupi2188/`), so no further X text is known online in the Estense.

**What could open it:** more text in system X or a key, e.g. in the Archivio Gonzaga, Mantua; or a second reader for the glosses, which would allow a hand reconstruction (glosses suggest 91 = n, 95 = c, 87 = l, 06 = r, 70 = a, 8 = i), guided and therefore not an independent test.

Scripts and outputs: available on request (not committed here).
