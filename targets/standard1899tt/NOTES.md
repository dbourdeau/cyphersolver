# Personal notice signed T. T. in The Standard (London), 11 April 1899 (`standard1899tt`)

Status: read (1 Jan 2027). One notice, 23 cipher words, 88 cipher letters. The key gives 20 of 23 words exactly (87.0%). Counting only words in which the image alone fixes every letter, 10 of 23. Key state: recovered from the ciphertext alone. No earlier reading was found.

## The notice

| Issue of *The Standard* | Place | Cipher words | Exact under the key | Fixed by the image alone | State | Read before us |
|---|---|---:|---:|---:|---|---|
| Tuesday 11 April 1899, no. 23,334 | p. 1, col. 2 | 23 | 20 (87.0%) | 10 | read | no |

- "Posted long ... H to your house. Try find out who has it. ... Very anxious. How can I write you. Question postman. Ever. T. T." Something long, most likely a letter, was posted to the house and did not reach the right person. Only the closing words are in clear. Who T. T. was is not known.

## How the cipher works

Every letter is moved by the same number of places in the alphabet. To read, move each cipher letter four letters forward (l = p, k = o, w = a); the sender moved each letter four letters back. Word division, capitals and punctuation are kept, and the words in `{...}` are printed in clear.

## The key

`derive_key.py` tries all 25 shifts and 26 reversed alphabets on the cipher letters alone and scores them with the repository's English letter model. `shift_+4` comes first at -2.5235 per letter; the next, `revslide_18`, has -6.8097. `control.py`: 5000 random keys on the same letters reach at most -5.58782 (mean -7.84154, z 7.92, p 0.0002). `docs/_validate.py`: pass.

## Words that are not what the key gives

- `lne` (11 April 1899): the key gives *pri*, the reading has *[pri]*. Printed so; not a word by itself. Perhaps short for a longer word, perhaps a misprint.
- `Owga` (11 April 1899): the key gives *sake*, the reading has *[Sake]*. Printed so; the key gives Sake, which has no sense here. Perhaps a misprint or a name.
- `ukz` (11 April 1899): the key gives *yod*, the reading has *yo[u]*. z (plain d) printed for q (plain u); ukqn in line 1 is right.

## Transcription doubts

Two AI copies were made from the archived page scan. The second reader saw only the cut notice, not the key, the reading or the first copy. The two copies agree in every letter. The second reader was asked to list every letter for which the image allows more than one shape (`work/readers.tsv`); in each case the printed letter is the one both readers chose, and the key confirms it except in the words listed above.

- 11 April 1899 - read: as in `transcription_1899-04-11.txt`; checked: image (3x crop), blind second copy, decode. More than one shape possible: P of LKOPAZ, h and c of hkjc, l of lne, q of kqp, k of sdk, d of dwo, O of Owga, n of Ranu, e and q of wjtekqo, e of snepa, z of ukz, q of Mqaopekj, l and j of lkopiwj.

## Remaining gaps

- lne (key: pri) and Owga (key: Sake), two words whose sense is not clear - blocker: too-short. Both were checked on the enlarged scan. A repeat of the notice, or another notice by T. T., would settle them.
- ukz, one wrong letter in the print - blocker: too-short. The intended word (you) is plain from the sense; a second printing would settle it.
- 3 cipher letters that do not occur - blocker: no-key-material. Their values follow from the one shift rule.

## Escalation

- [x] siblings: this repository was searched; the neighbouring issues of the newspaper were not.
- [n/a] clear-pages: no clear copy is known.
- [x] known-keys: not needed; the key comes from the ciphertext alone.
- [x] print: this repository and the web were searched on 1 January 2027; no earlier reading was found. Palmer (2005) was not compared.
- [x] key-rebuild: the key is one rule (`derive_key.py --check`).
- [x] retry: the three open words were checked again on the enlarged scan and by a blind second copy.

## Prior art

Searched this repository's targets, catalogue and pull requests and the web for the cipher words and the deciphered phrases on 1 January 2027; no earlier reading found. The neighbouring issues of the newspaper were not searched for further notices. Not compared: J. Palmer (Tony Gaffney), The Agony Column Codes & Ciphers (2005), which prints many solved Victorian newspaper notices.

## Sources and licence

`sources.tsv` gives the Newspapers.com image address, pixel size and SHA-256 of each archived page scan. The newspaper text is out of copyright; no scan is committed here. Transcriptions, scripts and readings are contributed under CC BY 4.0.

## Checks

- `derive_key.py --check`, `decode.py --check` and `control.py` run from this folder; `docs/_replay.py standard1899tt --check` reproduces the count with 0 unmarked differences.
- Independent AI check; no person has compared the readings with the scans.

## Credit

Andrew Beling, with AI agents, 29 December 2026 to 1 January 2027 (pull request #6088).
