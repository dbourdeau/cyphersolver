# Where and when to pick the herb Lunaria, in a number cipher, Kassel, 1583 (4° Ms. chem. 84, ff. 34v and 35v)

Status: read. 31 of 31 cipher words.
Key state: recovered. Each letter is its place in the alphabet.

New find, not in the catalogue. Found and solved by Jacob Houtrouw with Claude Opus 5.5 and 5.6 (issue #3428, 23 Dec 2026).

Universitätsbibliothek Kassel, 4° Ms. chem. 84, ff. [34v](https://orka.bibliothek.uni-kassel.de/viewer/image/1551335837145/74/) and [35v](https://orka.bibliothek.uni-kassel.de/viewer/image/1551335837145/76/). The library dates the volume to 1583 and places it at Eisenach (Broszinski 2011, pp. 396-397: "Text z.T. in Zahlengeheimschrift", no reading). The piece itself has no name and no date. A coloured woodcut of the plant is pasted on f. 35r. The text goes on in clear to f. 36v.

## What it says

The herb grows in high mountains, on rocks, by springs and waterfalls. Its leaves come and go with the moon. Look for it when the moon waxes, wait for the full moon, and pick it at sunrise. The clear text then tells how to turn lead into gold with its powder. Only the places and the times are in numbers.

## The cipher

a = 1 to z = 23 in the Latin alphabet of 23 letters: i and j share 9, and u, v and w share 20. The writer puts a dot on each side of a number and marks no words. A few numbers are written without a dot between them (*45*, *25*, *511*, *758.519*).

## How it was read

From the cipher alone: with each letter at its place in the alphabet the first numbers of f. 34v give *wecset in*. The rest followed without a change.

The contributor also gave a solver the 134 numbers of f. 35v under random names: 123 had the letter of the alphabet rule, and that key gave 18 of 19 numbers on f. 34v (as reported).

## Count

`python decode.py --check`: 155 numbers, 31 words, all read (f. 34v: 4 words; f. 35v: 27). *Zu gehet* and *zugehet* count as one word each time. The word division is ours.

Statistical test (`docs/_validate.py`, model de-1500s): pass. The key scores -2.338 a letter; 200 random keys average -6.192, and the best key fitted to shuffled signs reaches -3.341.

The maintainers' AI agent read both pages on the scan on 23 Dec 2026. The numbers agree. In the clear text it reads *volgett* (follows) where the issue has *vergeht*, so the sentence is "it grows and follows the moon as it waxes". It also has *im*(?) for the issue's *gar*(?), and small differences of spelling or doubt marks in *gerichts*, *himelfarbe*, *abgehett*, *wechset*, *hochsten* and *werte*(?).

## Transcription doubts

- F. 35v, line 2, *dauf* - read: 20; checked: image, decode; the tail of a p from the line above runs into the 0, which looks like a 6. *Dauf* is short for *da auf*.
- F. 35v, line 3, last number - read: 2; checked: image, decode; written above a blot.
- F. 34v, *wecset* and f. 35v, *aufghet* - read: as written; checked: image, decode; one letter is missing in each (*wechset*, *aufgehet*).

## Who read it before

Not in Broszinski's catalogue (Manuscripta chemica in quarto, 2011) beyond the word Geheimschrift, the AI Decipherment Register (HCPortal copy of 23 Dec 2026), the HistoCrypt survey of alchemical ciphers (Lang, Zotov, Piorko 2024), or a web search. Kennedy's preprint (Zenodo, 26 Nov 2026) covers other Kassel volumes. The live DECODE list has two records that name Kassel, neither this manuscript (Tarruck Wheeler, 23 Dec 2026). Not seen: Schmitz and Winkelmann, Pharmazeutische Zeitung 106 (1961), which prints Kassel cipher alphabets A to H.

## Remaining gaps

None.

## Escalation

- The other leaves of the volume were not searched for numbers; the catalogue names them only here.
- No copy of this Lunaria text in plain letters was looked for.

## Provenance and licence

Jacob Houtrouw (writes as Jake Tschakka) with Claude Opus 5.5 and 5.6, issue #3428. Licence: Jacob Houtrouw's transcription, reading and translation are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3428. This does not cover the library's images; none are in this folder. The clear text in the readings has the maintainers' changes named above. No person has compared the transcription with the images.

## Independent verification (26 December 2026)

Jakub Frąckiewicz with Gemini (Antigravity) made a second transcription from the full-resolution ORKA IIIF scans of Universitätsbibliothek Kassel `4° Ms. chem. 84`, f. 34v (image 74, `00000074.tif/full/1800,/0/default.jpg`) and f. 35v (image 76, `00000076.tif/full/1800,/0/default.jpg`), by their account before opening the files of this folder. The second transcription was not posted, so the figures are as reported. An AI model made it, not a person. The maintainers did not open the scans again.

- **Cipher numbers:** **155 / 155 exact agreement** (21 / 21 on f. 34v; 134 / 134 on f. 35v). All dot-omitted runs (`45`, `25`, `511`, `758.519`), the `20` on f. 35v line 2 crossed by the descender of `p` in `pflegett`, the interlinear `2` above the inkblot at the end of f. 35v line 3, the plain Arabic numeral `15` (`15 bletter`) on f. 35v line 11, and the struck-out passage between `12.14.13.` and `.4.` on f. 35v line 11 match the images.
- **Key and decryption:** Independently re-run via `python decode.py --check`; reproduces `decryption_f34v.txt` (21 signs, 4 cipher words) and `decryption_f35v.txt` (134 signs, 27 cipher words) with 0 discrepancies (31 / 31 cipher words read).
- **Clear-text note:** On f. 35v line 1, the clear word transcribed in `reading_f35v.md` as `gerundt` (and translated as "usually") reads on the scan more closely as `gerndt` / `gerende` (Early New High German *gern(d)t*, "readily / usually"), consistent with the translation. The existing reading files were left unchanged.
