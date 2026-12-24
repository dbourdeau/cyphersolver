# Raphael Egli's closing remark, partly in cipher, Kassel, 1605-1621 (4° Ms. chem. 58, f. 33v)

Status: read. 3 of 3 cipher words.
Key state: recovered (a rule, no table).

Catalogue 11864. Solved by Jacob Houtrouw with Claude Opus 5.6 (issue #3424, 23 Dec 2026).

Universitätsbibliothek Kassel, 4° Ms. chem. 58, f. 33v, the last two lines ([ORKA image 70](https://orka.bibliothek.uni-kassel.de/viewer/image/1535097025823/70/)). The library catalogue (Broszinski 2011) gives the remark to Egli: "Schlußbemerkung des Egli, z. T. in Geheimschrift".

## What it says

> Ignis ist oleum SULPHURIS per se. Azoth ist MARTIS VITRIOLUM. Et: solve, coagula.

Fire is oil of sulphur by itself. Azoth is the vitriol of iron. And: dissolve, coagulate.

The sentence before it stands in clear: "△ & Azoth tibi sufficiunt", fire and azoth are enough for you. The remark says what the two are, and hides only the names of the substances.

## The cipher

Ordinary letters, with a padding letter before every real one. Strike the first of each pair and keep the second.

| Cipher word | Kept | Struck |
|---|---|---|
| psauqlmpiheuzraixs | sulphuris | paqmiezax |
| amxapr / ptaixs | martis | axppax |
| avxiptoraiqomlgunm | vitriolum | axpoaqmgn |

The rule has nothing to tune. It was seen on the first word and then read the other two.

## Count

`python decode.py --check`: 48 letters, 3 words, all read. Too short for `docs/_validate.py`. The contributor shuffled the letters of each word 300,000 times and found no Latin word of nine letters in the even places (as reported).

The maintainers' AI agent compared the two lines with the scan on 23 Dec 2026: all 24 letters that count agree.

## Support from Egli's own notes (issue #3550, 24 Dec 2026)

Tarruck Wheeler, with Claude Opus 5.6, read the three words separately on 23 December with the same result, and found the sense in clear in the same volume. As reported; the maintainers have not opened these pages:

- f. 134v, note at the foot, given to Egli's hand by the library: oil of sulphur made under the bell gives, with twice as much spring water, vitriol of iron ("generat Vitriolum ♂"). Those are the three hidden words.
- f. 117v, a motto in large letters: "IGNIS ET AZOTH TIBI sufficiunt. SOLVE ET COAGULA."
- Reading every second letter is a method printed in Trithemius' *Steganographia* (Frankfurt 1606).

This supports the meaning, not the rule: no second text written this way was found. Both readings were made with a Claude model.

## Transcription doubts

- A tall flourish stands before p at the head of the last line - read: a sign that the word goes on; checked: image, decode. If it is a letter, it is more padding.
- Some padding letters are doubtful: letter 5 of the first word (q or g), letter 17 of the first and letter 11 of *martis* (x or p), letter 17 of the third (n or u) - read: q, x, x, n; checked: image, decode. The reading does not depend on them.

## Who read it before

Not in Broszinski's catalogue (Manuscripta chemica in quarto, 2011) beyond the word Geheimschrift, the AI Decipherment Register (HCPortal copy of 23 Dec 2026), the HistoCrypt survey of alchemical ciphers (Lang, Zotov, Piorko 2024), or a web search. Kennedy's preprint (Zenodo, 26 Nov 2026) covers other Kassel volumes. The live DECODE list has two records that name Kassel, neither this manuscript (Tarruck Wheeler, 23 Dec 2026). Not seen: Schmitz and Winkelmann, Pharmazeutische Zeitung 106 (1961), which prints Kassel cipher alphabets A to H.

## Remaining gaps

None.

## Escalation

- [x] siblings: Tarruck Wheeler looked through ff. 1r-11v and 71v-138v at small size and found no second text of this kind (issue #3550); ff. 12r-71r were not searched, except f. 33v

## Provenance and licence

Jacob Houtrouw (writes as Jake Tschakka) with Claude Opus 5.6, issue #3424. Licence: Jacob Houtrouw's transcription, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3424. This does not cover the library's images; none are in this folder. No person has compared the letters with the image.
