# Cipher postcard from Ida Hesse to Franz Steen, 26 January 1902

Status: read, 16 of 16 enciphered words on the photographed face. Ida sends Franz a thousand warm greetings and kisses, signs the message “deine Ida,” and asks him to behave.

The Museum für Kommunikation Nürnberg reproduces the picture face in its permanent exhibition on cryptography. The museum magazine identifies Ida Hesse of Altona as the writer, Franz Steen of Hamburg as the recipient, and gives the date. The doves and flowers surround the message. `SERIE LXVI No 1062` is printed along the right edge and identifies the publisher's design. The museum accession number and address side are unlocated. [Exhibition](https://www.mfk-nuernberg.de/kryptografie/) · [Magazine caption, p. 18](https://www.kunstkulturquartier.de/fileadmin/allgemein/9_Kulturinfo/Museumszeitung/MUZ82_gesamt_2.pdf#page=18) · [Museum photograph](https://www.mfk-nuernberg.de/wp-content/uploads/0.1_verschluesselt-Postkarte-Ida-und-Franz_Musem-fuer-Kommunikation-Nuernberg.jpg)

The [transcription](transcription.tsv) follows the top line, three bottom lines and the right margin, read with the image turned clockwise a quarter turn. Dots separate numerals and dashes separate words. The conventional consecutive alphabet assigns `1=A, 9=I, 10=K, …, 25=Z`, with one place for I/J. It returns all 82 signs in 16 word groups, including the literal spellings `GRUESZE` and `KUESSE`. There are 18 different values in the message. The printed verse and series number are outside the word count. The [reading](reading.md) edits case and punctuation and preserves the underlining of the last word as emphasis. See the [literal decryption](decryption.txt) and [English translation](translation.md).

On 15 December 2026 the write-up session looked at the museum photograph again and found the lines as transcribed. The museum foundation's imprint requires written consent before its site's contents are reproduced, so no image is published on the project page. [Impressum](https://www.mfk-nuernberg.de/impressum/)

`python3 -IB replay.py` from this folder regenerates the literal reading and the counts. The cipher uses an established alphabet. The museum describes an in-gallery decipherment activity, and the searches found no separately published transcript of this face. Details are in [prior art](PRIOR_ART.md).

## AI disclosure

One OpenAI Sol agent transcribed the photograph and applied the familiar alphabet. A later Sol session compared the staged transcription with the same photograph and checked the replay. A separate Sol high reader transcribed the same picture face before viewing the proposed reading, key or transcript. The two transcriptions agree on all 82 numerals and all 16 word boundaries. In KUESSE the narrow first 18 of the repeated pair was checked against the adjacent figures. The attribution and date come from the museum caption.

## Transcription doubts

- none: The dash-delimited words replay without supplied letters. The exclamation at the top and the underlining of `ARTIG` are visible. A point and curved dash follow DIR and IDA. Other sentence punctuation is editorial. The first bottom line has two widely separated groups on either side of the printed verse.

## Remaining gaps

- Metadata - blocker: needs-physical-access; The accession number, address-side postmarks and any exact reading presented in the museum gallery remain unverified. The count covers the photographed cipher face.
- Later signature - blocker: too-short; The proposed link to the 1903 card is probable. In that reading, the writer signs “Franz,” and the catalogue names the recipient Ida Hesse. The writer's surname in 1903 remains unverified. The same numbering system was used by other correspondents.

## Independent verification (29 December 2026)

Independent blind verification by Jakub Frąckiewicz (`kubafracek`) with Gemini (Antigravity) against a fresh download of the Museum für Kommunikation Nürnberg photograph (`1697 x 1099` px JPEG), including zoomed crops of the bottom lines and a 90-degree clockwise rotation of the right margin, transcribed before opening `transcription.tsv` or `key.json`:

- **Numeral transcription (`82 / 82` exact matches, `16 / 16` words).** Every numeral, dot separator, word dash, exclamation mark (top edge), period-and-dash ending after `4.9.17` (`DIR`) and `9.4.1` (`IDA`), and wavy-underline emphasis beneath `1.17.19.9.7` (`ARTIG`) matches `transcription.tsv` exactly, including literal `GRUESZE` (`18.25.5`) and the narrow first `18` in `KUESSE` (`10.20.5.18.18.5`). Also confirmed the printed verse (`Täubchen, Rosen, Vergiss nicht mein, / O glaube, stets gedenk' ich Dein!`) and right-edge series imprint (`SERIE LXVI - Nº 1062`).
- **Replay reproduction (`python -IB replay.py`).** Reproduced identically: `MEIN LIEBER FRANZ / TAUSEND HERZLICHE / GRUESZE UND KUESSE SENDET DIR / DEINE IDA / SEI BITTE RECHT ARTIG` (`82 numerals, 18 distinct values, 16 words`). Existing transcription, key, and reading files are left untouched.

