# Personal notice signed AMY in The Standard (London), 11 November 1887 (`standard1887amy`)

Status: read (1 Jan 2027). One notice, 15 cipher words, 65 cipher letters. The key gives 15 of 15 words exactly (100.0%). Counting only words in which the image alone fixes every letter, 11 of 15. Key state: recovered from the ciphertext alone. No earlier reading was found.

## The notice

| Issue of *The Standard* | Place | Cipher words | Exact under the key | Fixed by the image alone | State | Read before us |
|---|---|---:|---:|---:|---|---|
| Friday 11 November 1887, no. 19,761 | p. 1, col. 2 | 15 | 15 (100.0%) | 11 | read | no |

- "Darling, you are my world. To see you is life. At present only miserable existence.—AMY." The signature is in clear. Who AMY and the darling were is not known.

## How the cipher works

Every letter is moved by the same number of places in the alphabet. To read, move each cipher letter one letter back (b = a, c = b, a = z); the sender moved each letter one letter forward. Word division, capitals and punctuation are kept, and the words in `{...}` are printed in clear.

## The key

`derive_key.py` tries all 25 shifts and 26 reversed alphabets on the cipher letters alone and scores them with the repository's English letter model. `shift_+25` comes first at -1.8382 per letter; the next, `revslide_23`, has -6.5036. `control.py`: 5000 random keys on the same letters reach at most -4.38895 (mean -7.01, z 7.71, p 0.0002). `docs/_validate.py`: too short (fewer letters than the test needs).

## Words that are not what the key gives

None.

## Transcription doubts

Two AI copies were made from the archived page scan. The second reader saw only the cut notice, not the key, the reading or the first copy. The two copies agree in every letter. The second reader was asked to list every letter for which the image allows more than one shape (`work/readers.tsv`); in each case the printed letter is the one both readers chose, and the key confirms it except in the words listed above.

- 11 November 1887 - read: as in `transcription_1887-11-11.txt`; checked: image (3x crop), blind second copy, decode. More than one shape possible: u of Bu (u or n), second u of qsftfou, c of njtfsbcmf, u of fyjtufodf.

## Remaining gaps

- 6 cipher letters that do not occur - blocker: no-key-material. Their values follow from the one shift rule.

## Escalation

- [x] siblings: this repository was searched; the neighbouring issues of the newspaper were not.
- [n/a] clear-pages: no clear copy is known.
- [x] known-keys: not needed; the key comes from the ciphertext alone.
- [x] print: this repository and the web were searched on 1 January 2027; no earlier reading was found. Palmer (2005) was not compared.
- [x] key-rebuild: the key is one rule (`derive_key.py --check`).
- [n/a] retry: every word is given by the key.

## Prior art

Searched this repository's targets, catalogue and pull requests and the web for the cipher words and the deciphered phrases on 1 January 2027; no earlier reading found. The neighbouring issues of the newspaper were not searched for further notices. Not compared: J. Palmer (Tony Gaffney), The Agony Column Codes & Ciphers (2005), which prints many solved Victorian newspaper notices.

## Sources and licence

`sources.tsv` gives the Newspapers.com image address, pixel size and SHA-256 of each archived page scan. The newspaper text is out of copyright; no scan is committed here. Transcriptions, scripts and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`, `decode.py --check` and `control.py` run from this folder; `docs/_replay.py standard1887amy --check` reproduces the count with 0 unmarked differences.
- Independent AI check; no person has compared the readings with the scans.

## Credit

Andrew Beling, with AI agents, 29 December 2026 to 1 January 2027 (pull request #6088).
