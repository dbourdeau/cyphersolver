# gaxiola1925: Obregón, Navojoa, to Fernando Torreblanca, 22 January 1925, no. 47, "Clave Gaxiola C.P."

FAPECFT, Archivo Fernando Torreblanca, Fondo Álvaro Obregón, inventory 800, UNM fapecft item 6726, [PDF p. 8](https://econtent.unm.edu/digital/api/collection/fapecft/id/6726/download#page=8). The scan is linked, not copied.

**Already known in clear.** The same message went out again as no. 11, and its typed decipherment is on [p. 9](https://econtent.unm.edu/digital/api/collection/fapecft/id/6726/download#page=9). What was not explained is no. 47 itself: the office began to decipher it, got nonsense and stopped.

**Read with a known key.** 14 of 14 cipher words, one of them (*correo*) with a one-digit slip. [Spanish](reading.md) · [English](translation.md) · [Transcription](transcription.txt) · [Output](decryption.txt) · [Key](key.tsv)

| Count | All words | Without the name *Sud Pacífico* |
|---|---|---|
| Read, with the key-letter rule and the slip | 14 of 14 | 12 of 12 |
| Read, with the key-letter rule only | 13 of 14 | 11 of 12 |
| From the bare table | 8 of 14 | 6 of 12 |

## Key
The key word is LINA. Daniel Bourdeau (with Codex) published it on 8 December 2026, from UNM 6732, in [research/sweep_2026-12-08_clave_enrique_replay](../../research/sweep_2026-12-08_clave_enrique_replay/README.md). It is also in pencil under the groups of nos. 11 and 47. No new key is claimed.

With letters numbered A = 1 to Z = 27 (Ñ after N), the usual rule is: letter = (rank of key letter + 1) - group. No. 11 follows it: 92 of 92 letters.

No. 47 was enciphered the other way round: letter = group + (rank of key letter - 1). Under LINA in the usual direction it gives the clerk's own pencilled *sahyemgakmahr...*. In the other direction it gives the text of no. 11. [decrypt.py](decrypt.py) replays both.

- Key-letter rule. Where the plain letter is the key letter of its column (I under I, N under N, L under L), the form has the letter's own number (09, 14, 12) and not 01. Six cases, all but one seen in the lines used for fitting; under A the two rules coincide.
- Group 58 is typed 62, outside the alphabet. 22 gives the c of *correo*, marked `{+c}` in the reading; no. 11 confirms the word.

## Why it was sent twice
No. 47 is stamped 22 January and no. 11 is stamped 23 January. That no. 11 replaced an unreadable no. 47 is an inference; no request for a repeat was found on the neighbouring pages opened (6, 7, 9, 10, 11).

## Test
The key fitted on lines 1-3 gives 34 of 36 letters on lines 4-5 (0.944; best of 200 random keys 0.472). The test is not blind, and it departs from its first plan on one point: see [verification/README.md](verification/README.md).

## Limits
- No person has checked the copies or the reading.
- *C.P.* in the heading is not explained.

## Transcription doubts
- `62` (group 58) - read: 62; checked: image, second copy. The typing is clear; the slip is in the message or its transmission.

## Escalation
- [x] siblings - no. 11 on p. 7 replayed with LINA
- [x] clear-pages - p. 9 gives the text
- [x] known-keys - LINA, ANGE and ENRIQUE in the published direction give no sense
- [x] print - two web searches, nothing found
- [n/a] key-rebuild - the key is published
- [x] retry - second blind copy, no difference

## Prior work
On 24 December 2026 no reading of no. 47 was found in this repository (targets, research, catalogue, issues, pull requests), in the public HCPortal register, or in two web searches. DECODE was not searched again: [claveenrique1927](../claveenrique1927/PRIOR_ART.md) records no result there for FAPECFT, Torreblanca, Obregón or Navojoa earlier this month. Cryptiana and printed editions were not searched. No claim of priority.

Source file: UNM 6726 PDF, 18 pages, SHA-256 `79c342c4cab939081bb6d33a2dca8e0c329c2e1f58ec6006c5664728865992d6`, taken on 24 December 2026 from the library's download link by a declared script. Its robots.txt allows this path and names no AI agent. The record gives CC BY-NC-ND 4.0.
