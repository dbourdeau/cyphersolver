# Two personal notices headed OBSERVER in The Standard (London), January and February 1880 (`standard1880observer`)

Status: read in part (1 Jan 2027): the notice of 4 February is read, that of 7 January is read in part. Two notices, 27 cipher words, 109 cipher letters. The key gives 22 of 27 words exactly (81.5%). Counting only words in which the image alone fixes every letter, 6 of 27. Key state: recovered from the ciphertext alone. No earlier reading was found.

## The notices

| Issue of *The Standard* | Place | Cipher words | Exact under the key | Fixed by the image alone | State | Read before us |
|---|---|---:|---:|---:|---|---|
| Wednesday 7 January 1880, no. 17,305 | p. 1, col. 2 | 10 | 6 (60.0%) | 1 | read in part | no |
| Wednesday 4 February 1880, no. 17,329 | p. 1, col. 2 | 17 | 16 (94.1%) | 5 | read | no |

- **7 January 1880.** "Thanks for yours. Write to Mrs Kinkmlan, 52, Corunna Road, Battersea Park. Do send me a pound." House number, road and district are in clear; the surname is enciphered, and so is the name of the road.
- **4 February 1880.** "Ill again with bronchitis. Do send me a pound or two to go on, and write soon."
- The two notices are four weeks apart, under one heading and in one key, and ask the same person for money twice. Who OBSERVER and the sender were is not known.

## How the cipher works

Every letter is moved by the same number of places in the alphabet. To read, move each cipher letter one letter back (b = a, c = b, a = z); the sender moved each letter one letter forward. Word division, capitals and punctuation are kept, and the words in `{...}` are printed in clear.

## The key

`derive_key.py` tries all 25 shifts and 26 reversed alphabets on the cipher letters alone and scores them with the repository's English letter model. `shift_+25` comes first at -2.8273 per letter; the next, `revslide_23`, has -6.3454. `control.py`: 5000 random keys on the same letters reach at most -4.7482 (mean -7.00712, z 6.78, p 0.0002). `docs/_validate.py`: pass.

## Words that are not what the key gives

- `XSJTFUP` (7 January 1880): the key gives *wriseto*, the reading has *wri[t]eto*. T (plain s) printed for U (plain t); "write to" set as one word.
- `LJOLNMBO` (7 January 1880): the key gives *kinkmlan*, the reading has *[Kinkmlan]*. A surname; the key gives Kinkmlan, which is not a known name, so it is left open.
- `FP` (7 January 1880): the key gives *eo*, the reading has *[d]o*. F (plain e) printed for E (plain d); the notice of 4 February has EP.
- `IQPVOE` (7 January 1880): the key gives *hpound*, the reading has *[a]pound*. I (plain h) printed for B (plain a); "a pound" set as one word.
- `CSPODLJUJT` (4 February 1880): the key gives *bronckitis*, the reading has *bronc[h]itis*. L (plain k) printed for I (plain h), or the sender's spelling.

## Transcription doubts

Two AI copies were made from the archived page scan. The second reader saw only the cut notice, not the key, the reading or the first copy. The two copies agree in every letter. The second reader was asked to list every letter for which the image allows more than one shape (`work/readers.tsv`); in each case the printed letter is the one both readers chose, and the key confirms it except in the words listed above.

- 7 January 1880 - read: as in `transcription_1880-01-07.txt`; checked: image (3x crop), blind second copy, decode. More than one shape possible: the I of UI, G of GPS, P and last B of DPSVOOB, F, O and E of TFOE, F of NF, Q, O and E of IQPVOE.
- 4 February 1880 - read: as in `transcription_1880-02-04.txt`; checked: image (3x crop), blind second copy, decode. More than one shape possible: I of XJUI, C, S, O, L and J of CSPODLJUJT, E of EP, F, O and E of TFOE, F of NF, B (single letter), Q and E of QPVOE, S of PS, H of HP, B and E of BOE, F of XSJUF, third letter of TPPO.

## Remaining gaps

- LJOLNMBO (7 January 1880), a surname that the key gives as Kinkmlan - blocker: too-short. Both readers saw these letters. The name is not a known one, so a letter may be misprinted. An 1880 directory or the 1881 census for 52 Corunna Road, Battersea, would settle it.
- XSJTFUP, FP, IQPVOE and CSPODLJUJT, four words with one wrong letter in the print - blocker: too-short. The intended words (write to, do, a pound, bronchitis) are plain from the sense, and two of them stand correctly in the other notice. A second printing of the same notice would settle them.
- 5 cipher letters that do not occur - blocker: no-key-material. Their values follow from the one shift rule.

## Escalation

- [x] siblings: the two notices under this heading are both here; the neighbouring issues were not searched.
- [n/a] clear-pages: no clear copy is known.
- [x] known-keys: not needed; the key comes from the ciphertext alone.
- [x] print: this repository and the web were searched on 1 January 2027; no earlier reading was found. Palmer (2005) was not compared.
- [x] key-rebuild: the key is one rule (`derive_key.py --check`).
- [x] retry: the five open words were checked again on the enlarged scan and by a blind second copy.

## Prior art

Searched this repository's targets, catalogue and pull requests and the web for the cipher words and the deciphered phrases on 1 January 2027; no earlier reading found. The neighbouring issues of the newspaper were not searched for further notices. Not compared: J. Palmer (Tony Gaffney), The Agony Column Codes & Ciphers (2005), which prints many solved Victorian newspaper notices.

## Sources and licence

`sources.tsv` gives the Newspapers.com image address, pixel size and SHA-256 of each archived page scan. The newspaper text is out of copyright; no scan is committed here. Transcriptions, scripts and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`, `decode.py --check` and `control.py` run from this folder; `docs/_replay.py standard1880observer --check` reproduces the count with 0 unmarked differences.
- Independent AI check; no person has compared the readings with the scans.

## Credit

Andrew Beling, with AI agents, 29 December 2026 to 1 January 2027 (pull request #6088).
