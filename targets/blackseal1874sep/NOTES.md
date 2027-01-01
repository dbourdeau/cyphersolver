# The Times, Black Seal personal notice, 15 September 1874 (catalogue 10608)

Status: read in part; every gap is blocked from outside. 33 of 38 words (86.8%); key RICE recovered from the ciphertext by emelele (issue #2414), notice read from the page by Andrew Sabo (issue #3468). The sense is not in doubt; 5 words hold a letter that no reading of the print shows.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The notice

The Times (London), Tuesday 15 September 1874, p. 1, col. 2, fourth notice, in the personal column under the heading BLACK-SEAL. The writer sent a letter to Neuchatel under cover to the postmaster, who has forwarded it to Herr von H. at Beja-Lisbon, and asks for letters as usual until 17 September and then registered to Littlemore, Oxford.
Other notice in the same key: `targets/blackseal1874aug`. One page covers both: `docs/blackseal1874.html`.

## The key

Repeating Vigenere, A = 0, key RICE, from the first letter to the last without a restart. The earlier version of this folder had fitted restarts: they came from letters lost or wrong in the OCR. Numbers are written as letters, a = 1 (b i = 29, q = 17).

## The letters

Three readings are in `witnesses.tsv`:
- reading A, 23 December 2026, made from the Times Digital Archive scan before decoding;
- reading B, 24 December 2026, made from the same scan without sight of the key, the text or reading A;
- the OCR of the Ciphers of the Times corpus, as quoted in issue #2414 (`ciphertext.txt`).

A and B are by the same AI model, so they are not fully independent. The scan is black and white, with small letters 7 to 8 pixels high. `transcription.txt` takes the letter that fits the key if one of the three has it, and marks the others with [ ]: 5 of 181 letters. So the key had a part in the choice of the letters.

## How much is read

`python decode.py --check`: 33 of 38 words. Holes: under, cover, address, September, Littlemore.
The earlier count was 16 of 38 (18 December 2026, from the OCR alone).

## Not checked

No image of the page was seen for this project: the Times Digital Archive needs a library login. No person is recorded as having compared the letters with the print. Jean Palmer (Tony Gaffney), The Agony Column Codes & Ciphers (2005), was not seen by anyone here, so no claim to be first is made.

## Transcription doubts

- under - read: the letter in [ ] in `transcription.txt` is supplied; checked: image, decode; the readings of the scan show another letter
- cover - read: the letter in [ ] in `transcription.txt` is supplied; checked: image, decode; the readings of the scan show another letter
- address - read: the letter in [ ] in `transcription.txt` is supplied; checked: image, decode; the readings of the scan show another letter
- September - read: the letter in [ ] in `transcription.txt` is supplied; checked: image, decode; the readings of the scan show another letter
- Littlemore - read: the letter in [ ] in `transcription.txt` is supplied; checked: image, decode; the readings of the scan show another letter

## Remaining gaps

- under, cover, address, September, Littlemore: one or more letters in each - blocker: needs-physical-access; the scan is too coarse, the original paper or a greyscale scan would settle them
- Palmer 2005 may hold a reading - blocker: needs-physical-access; printed book, not seen

## Escalation

- [x] siblings - `blackseal1874aug` has the same key and was read together with this notice; the notice of 30 September 1874 is in clear and by the same writer, according to Andrew Sabo
- [x] clear-pages - none belongs to the notice
- [x] known-keys - RICE, no earlier solution found
- [x] print - web searches found nothing; Palmer 2005 not seen
- [x] key-rebuild - done: one key, no restart
- [x] retry - a second reading of the scan was made without sight of the first

## Credit

emelele, with OpenAI Codex (issue #2414): the key. Andrew Sabo (Sydney), with Claude (issue #3468, CC BY 4.0, code MIT): the readings of the page, the key without restarts and the full text. Catalogue entry: the maintainers' sweep of 13 December 2026.
