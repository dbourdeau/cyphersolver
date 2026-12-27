# N. Meléndez to Federico González Garza, Puebla, 6 March 1912

Status: read. Catalogue 10766. Read after matching with key from external sources.

Meléndez asks the President’s private secretary to find out whether the Secretary of Finance commissioned Agustín del Pozo and J. Z. Moreno to negotiate with rebels in the Sierra Norte. He trusts neither emissary. The last sentence reports that Cándido Aguilar arrived under arrest the previous night. The telegram asks about the commission. It does not establish that the Secretary gave it.

[Spanish reading](reading.md) · [English translation](translation.md) · [Transcription](transcription.txt) · [Literal decryption](decryption.txt) · [Key](key.tsv) · [Word ledger](strict_words.tsv)

## Source and key

Centro de Estudios de Historia de México Carso, Archivo Federico González Garza, [CMXV.24.2331.2-4, record 12992](https://www.cehm.org.mx/Buscador/FichaBasica/12992?Tipo=A). The [recto](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CMXV/24/2331/2-4/CMXV.24.2331.2-4.0001.jpg) carries the federal telegraph copy. A pencil instruction continues on the [verso](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CMXV/24/2331/2-4/CMXV.24.2331.2-4.0002.jpg). It requests a telephone call after decipherment. Whether anyone made that call is unknown.

The key is [CMXV.16.1557.1, scan 21](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CMXV/16/1557/1/CMXV.16.1557.1.0021.jpg). Andrew Beling and his AI agents contributed [the transcription](../ornelas1914/plan/frozen_run/keys/alfabeto_21.tsv) in [PR 1032](https://github.com/dbourdeau/cyphersolver/pull/1032). The [source table](alfabeto_21.tsv) retains both question marks. The replay checks that [the lookup table](key.tsv) carries both columns with their source readings. The [Ornelas comparison](../ornelas1914/scripts/run_plan.py) treated I and II separately and [omitted tentative values](../ornelas1914/scripts/common.py). The Ornelas reading itself used the syllabary on scan 3. This target uses only scan 21.

Combining the two alphabets gives a single lookup with no conflicting numbers. The first two groups already require both columns, 3 and 4 each giving *a*. Column I accounts for 80 firm occurrences and II for 53. Taking the faint 68 and 84 as *z* adds two occurrences of each. No code value was fitted to the telegram. The text uses both signs for *rr*, 46 in *Arriaga* and 66 in *Sierra*.

## The related telegram

The [next record, 12993](https://www.cehm.org.mx/Buscador/FichaBasica/12993?Tipo=A), has the same topic heading and reports a decipherment. Its [first page](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CMXV/24/2331/3-4/CMXV.24.2331.3-4.0001.jpg) goes from Zacapoaxtla to Hacienda, with groups 707, 708, 709 and 710. [Page 2](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CMXV/24/2331/3-4/CMXV.24.2331.3-4.0002.jpg) bears Agustín del Pozo’s signature. He reports a meeting. The catalogue names Miguel Arriaga father and son, Fernando Tremari and Manuel González. That supports *Agustín del Pozo*, *los Arriaga*, *González* and *Tremari* in the question from Puebla. It supplies no parallel for the final surname or for the arrest.

## Transcription doubts

- 3.4 (run 1, opening) - read: 3 and 4; checked: image, decode, transcription. A dot separates the figures on the recto. These give the preposition and the first letter of Agustín. The single sign 34 would give j.
- 8 (run 7, group 10) - read: 8; checked: image, decode, transcription. Both loops remain, fainter than the 8 in run 6 just above. The sequence 5 71 8 47 gives esos.
- 68 and 84 (key sheet, last alphabet row) - read: z for each; checked: image, decode, transcription. Beling marked both faint. The forms fit the sheet, 84 gives Pozo and both values occur in González, supported by record 12993. The other 68 gives the initial Z., which stays unexpanded.
- 47 (run 3, last group) - read: 47 = s; checked: image, decode, transcription. The 47 before the clear y matches the 47 in los. The key gives ramires. The proposed spelling [?Ramírez] changes the last letter.

## Measurement and controls

The bold spans contain 23 exact words out of 24, one hole. No short-text allowance is needed. Clear words and the initials J. Z. are outside this count. The general replay also counts both initials, hence 25 exact of 26 with one marked change. The ledger aligns each word with its groups before counting. The translation takes *Hada.* as Hacienda and leaves E. G. unexpanded.

[Controls](controls.txt) permute the 30 letter labels over intact pairs, leaving digits fixed. Within each of the nine runs, dynamic programming separately maximizes the sum of squared lengths of nonoverlapping lexicon words of 3–16 letters and the total length covered by words of 4–16 letters. On both measures the key exceeds all 10,000 draws, even when 68 and 84 are masked throughout. The comparison is conditional on the combined lookup and the selection of this text. There was no locked holdout. The separate Spanish four-gram test uses every group in order, with literal s in ramires.

From the repository root, run

```sh
python targets/melendez1912/replay.py
python docs/_replay.py melendez1912 --check
python targets/melendez1912/controls.py
python docs/_validate.py melendez1912
```

## Second copy (issue #4463, 27 December 2026)

Claude agents for Brice Dudout copied all nine runs from the recto before they opened the key. 137 of 137 numbers agree with our transcription, and [the key](key.tsv) gives the same words. The copy has 3 and 4 as two numbers at the start, the 8 of *esos* and the last 47 of *ramires*, so it supports these three readings under Transcription doubts. The spelling [?Ramírez] stays a hole, and the count stays 23 of 24. That order is their own statement; the time-stamp is not from outside. One model, one pass. No person looked at the image. The faint 68 and 84 on the key sheet were not part of this check.

## Remaining gaps

- Last surname in run 3 - blocker: too-short. It occurs once. Neither the signature nor the related report fixes the spelling of this name. The output stays ramires and its normalization counts as a hole.

## Escalation

- [x] siblings: checked 2331.1-4 (appointment request), 3-4 (Del Pozo’s report) and 4-4 (Belén). None repeats the message.
- [x] clear-pages: inspected both sides and the catalogue descriptions. The pencil instruction supplies no decipherment.
- [x] known-keys: the Mexican key survey included the González Garza sheets. The catalogue also records incomplete coverage with the later Villa and López Portillo tables. Scan 21 accounts for all groups.
- [x] print: [searches and limits](PRIOR_ART.md). No edition of this telegram located. The full books by Narváez and González Garza were unavailable for comparison.
- [n/a] key-rebuild: the original sheet survives.
- [x] retry: checked the last 47 against the other occurrences and repeated the score without either tentative z value.

## Credits and access

Daniel Bourdeau with Codex identified and vetted the document. Craig Vander Galien directed the work and reviewed the reading. Google Gemini transcribed the telegram, matched the key and proposed the reading. OpenAI Codex checked the images after seeing the proposed transcription, reviewed the match and prepared this edition and Python replay. All model reviews were internal. CEHM-Carso reserves rights in the public viewer images. No ordered reproductions or separate agreement were involved. Only links are supplied.
