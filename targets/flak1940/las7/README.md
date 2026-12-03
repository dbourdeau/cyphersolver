# flak1940/las7: the keys of 28 May 1940 and of the second message of 9 April 1940 (issues #1152 and #1153)

Sent by Seiji Sakurai from the GitHub account `las7` in two issues of 1 Dec 2026 (https://github.com/dbourdeau/cyphersolver/issues/1152,
https://github.com/dbourdeau/cyphersolver/issues/1153), as text: for each message the transcription of the cipher form, the
two keys, the decryption, a reading, a German text and an English translation. The credit is Seiji Sakurai (GitHub `las7`), as
the author asked from this account on both issues on 2 Dec 2026 (decision by Daniel Bourdeau, 3 Dec 2026); the second account
named in the issues is not linked, and the folder keeps the account name. The `*_issue.md` files are the issues as filed. By the
issues, the keys were found with the contributor's own known-plaintext search for double transposition (simulated annealing
on a word template from the clear copy, then a column-rotation polish), "written and run with Claude (Anthropic) as an AI
assistant". The plain texts are on the reel as the recipient's clear copies (frames 0906 and 1120), so no unknown text was
read: what is new is the two pairs of keys.

## Files

| File | Content |
|---|---|
| `keys.txt` | the two pairs of keys, as the issues give them |
| `<day>_transcription.txt` | the contributor's transcription of the cipher form (indicator group left out) |
| `<day>_decryption.txt` | what the key gives from that transcription (the project's check), with the letter its word wants beneath |
| `<day>_reading.md`, `<day>_translation.md` | the contributor's radio text with word division and German, and the English, copied from the issue |
| `<day>_issue.md` | the issue as filed |
| `check.py` | the project's check; `python check.py` re-runs it (uses `../houtrouw/decode.py`) |

`1940-04-09b` is the second message of 9 April 1940, so named because its key is not the 9 April key of `../houtrouw/keys.txt`.

## The two messages

| Message | Frames (cipher / clear copy) | Letters (indicator + text) | Letters that do not make their words | Keys A / B |
|---|---|---|---|---|
| 28 May 1940, Luftgaukommando VII to Flugabwehrkommando Schwarzwald (GSMU 0163, 28.5. 2000) | 0905 / 0906 | 5 + 187 | 1 (FUEWF for FUENF, letter 46) | 26 / 23 |
| 9 April 1940, second message, Luftgaukommando VII to Flugabwehrkommando Schwarzwald (GSMU 074, 9/4 0040, enciphered 00:30) | 1121 / 1120 | 5 + 186 | 1 (STRIX for STRIQ, letter 120) | 21 / 18 |

28 May: the 4th platoon of Reserve Fla.-M.G. [company] 305 is released for other duties, and its new employment is to be
reported (Lg.Kdo. VII, Ia op 2, Nr. 3067/40 g.Kdos.). The next day's message (`../houtrouw/1940-05-29_translation.md`) reports
the same platoon moving from Hechingen and ready to fire since 18.40 on 28 May.

Second message of 9 April: light flak cover is to be put at once on the substation ("UMSPANNWERK X TINGEN", which the
contributor renders Tiengen) and its execution reported (L.G.Kdo. VII, Ia/Ia op 2, Nr. 1961/40 g.Kdos.). The form is headed
"1. TEIL", but the text ends with the closing G.KDOS. and the serial number, so the message is complete in this part. The
contributor's suggestion that the key is that of 8 April (the message was enciphered at 00:30 on 9 April) is a conjecture: no
8 April key is on file to test it.

## What the project checked (2 Dec 2026)

- Both keys are permutations (26/23 and 21/18 columns). With the decoder of `../houtrouw/decode.py`, each transcription gives
  the contributor's decryption letter for letter (187 and 186 letters, 0 differences); a separate double-transposition script
  written by the reviewer, enciphering his plaintexts with the keys, reproduced both cipher transcriptions with 0 differences.
  The convention is that of the folder: written under A first, then B; the column numbered 1 read first.
- The published 9 April key (23/27, Jacob Houtrouw) gives letter salad on the second 9 April message in either order
  (`TSWXNLRRIROEXXXNNSNF...`, `EOISIKRGQEZSIEIEIGSF...`).
- The key lengths match no other day on file (`../houtrouw/keys.txt`, `../key.txt`, `../dudout/key_0604.txt`).
- Both readings were read as German sentences against the letters the key gives (Claude (AI agent) for Daniel Bourdeau,
  maintainer review): every word stands; the one letter in each that does not make its word is declared by the contributor.

Not checked: the transcriptions against the NARA images of frames 0905 and 1121, and the clear copies on frames 0906 and 1120.
The issues do not say the transcriptions were fixed before the key search, so a 0-difference fit cannot exclude letters
adjusted to fit. No trigram control was run: the plaintext is fixed by the clear copy and the key reproduces it exactly.
