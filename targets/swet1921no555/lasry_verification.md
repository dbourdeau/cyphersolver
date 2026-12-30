# Verification of George Lasry's readings (30 December 2026)

The list gives one message for this folder: NARA RG 59 M316 roll 41 frame 0875, Kopp to Chicherin, no. 242 of
16 April 1921 (ww1ciphers m/9352). It is a German text on the Latin SWET table. It is not no. 555 of 22 June 1921
(CAW I.301.8.660/2 pp. 94-95), the only message of this target. It shares only the column order 021. It came onto the
list through catalogue 669, the parent entry of the whole M316 file.

What was checked: this repository holds only the first and last five groups of no. 242
(`research/hunt_2026-12-22/nara_other/messages.json`, entry 041-0875). They agree with his. His full group list was
decrypted here with [order_021.txt](order_021.txt) (28 columns), with the Latin table from
`targets/swet1921_latin/key.tsv`, and with the SWET procedure of [replay.py](replay.py): indicator digits dropped
from the first ten groups, the late indicator pair and the 25-group counters removed, and 930 payload digits. The
result agrees with his letters in 99.1% of characters. So his decryption is consistent with the order and table
held here. The body exists only in his transcription, however, and the message is not part of this target.

| Message | Ours before | His claim | Verified after (this target) |
|---|---:|---|---:|
| no. 242, M316-041-0875 | not in this target | 198 groups read | 0 |
| no. 555 (this target) | 90/99 words | not on his list | 90/99, unchanged |

fraction_read is unchanged (0.909). The maintainer may want to move this message to its own target or to
`swet1921_latin` and transcribe it from the film.
