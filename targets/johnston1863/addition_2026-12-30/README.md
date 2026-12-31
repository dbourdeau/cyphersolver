# Seven NARA RG 109 telegrams in MANCHESTERBLUFF: Pemberton (Vicksburg, Feb-Apr 1863) and Buckner (East Tennessee, Jun-Jul 1863) (30 December 2026)

Andrew Beling, with AI agents. Existing files in `targets/johnston1863/` are unchanged.

Method: **read with known key** (Confederate War Department 15-letter Vigenere keyword `MANCHESTERBLUFF`, offset 0).

## 1. Pemberton Vicksburg campaign telegrams (`pemberton/`, 5 telegrams, 54 of 61 words)

Five telegrams from Lt. Gen. John C. Pemberton preserved in NARA RG 109 Ch. II Vols. 57 (`NAID 18220719`) and 60 (`NAID 19082026`), transcribed twice (second reader blind; `pemberton/work/readers.tsv`) and decoded with `MANCHESTERBLUFF` (`python3 targets/johnston1863/addition_2026-12-30/pemberton/decode.py --check`; `control.py` `z = 19.48`, `0/2000` random keys).

Under the strict rule that a word with a corrected letter is a hole unless a clear copy of the same message gives it:

| ID | Date | Recipient | Clear copy in *OR* | Cipher words | Strict count | State | First break? |
|---|---|---|---|---:|---|---|---|
| `57-0241-gardner` | 28 Feb 1863 | Maj. Gen. F. Gardner | *OR* I/15 p. 999 | 18 | 18/18 (100.0%, 0 holes) | `read` | No |
| `60-0073a-stevenson` | 3 Apr 1863 | Maj. Gen. C. L. Stevenson | *OR* I/24/3 p. 713 | 11 | 11/11 (100.0%, 0 holes) | `read` | No |
| `60-0073b-loring` | 3 Apr 1863 | Maj. Gen. W. W. Loring | None found | 13 | **8/13 (61.5%, 5 holes)** | **`read in part`** | **Yes (first break)** |
| `60-0106-stevenson` | 11 Apr 1863 | Maj. Gen. C. L. Stevenson | None found | 7 | **5/7 (71.4%, 2 holes)** | **`read`** (short-text floor) | **Yes (first break)** |
| `60-0132-johnston` | 17 Apr 1863 | Gen. J. E. Johnston | *OR* I/24/3 p. 756 + MS foot | 12 | 12/12 (100.0%, 0 holes) | `read` | No |
| **Total (Pemberton)** | | | | **61** | **54/61 (88.5%, 7 holes)** | | **`60-0073b` and `60-0106` only** |

- **First break scope:** `"first break"` is meant **for `60-0073b` (Pemberton to Loring, 3 Apr 1863) and `60-0106` (Pemberton to Stevenson, 11 Apr 1863) only**, neither of which appears in *Official Records* Ser. I Vol. 24 Pt. 3. All 61 cipher words across the five telegrams are understood in context (254/272 letters = 93.4% mechanical exactness; 260/272 = 95.6% accounting for the April 3 clerk's 6 systematic unenciphered plaintext `A` letters).

## 2. Buckner East Tennessee telegrams (`buckner/`, 2 telegrams, 24 of 25 words)

Two telegrams from Maj. Gen. Simon Bolivar Buckner to Brig. Gen. W. W. Mackall preserved in NARA RG 109 Ch. II Vol. 235 (`NAID 24621771`, frames 0067 and 0089; MS pp. 63 and 85), transcribed twice (second reader blind; `buckner/work/readers.tsv`) and decoded with `MANCHESTERBLUFF` (`python3 targets/johnston1863/addition_2026-12-30/buckner/decode.py --check`; `control.py` `z = 16.50`, `0/2000` random keys). Both clear texts are already printed in *Official Records* Ser. I Vol. 23 Pt. 2 (pp. 885-886 and 906) without noting the cipher or keyword; this addition documents the archival cipher originals, the 4-letter raw key-echo `UFFM` (positions 57-60 of `235-0067-jun25`, decoding to `AAAA`), and the interlinear caret correction `HANPGYX` (`235-0089-jul11`).

- `235-0067-jun25` (25 Jun 1863): **11 of 12 cipher words (91.7%, 1 hole `UFFM`)**, `read` by short-text floor (`floor_used: true`).
- `235-0089-jul11` (11 Jul 1863): **13 of 13 cipher words (100.0%, 0 holes)**, `read`.

## Remaining gaps

- **Pemberton `60-0073b` (5 holes) and `60-0106` (2 holes)** (blocker: `needs-physical-access`): receiving-office sheets at Fort Pemberton and Vicksburg would confirm the clerk slips and April 3 unenciphered `A` letters.
- **Buckner `235-0067-jun25` raw key-echo `UFFM`** (blocker: `needs-physical-access`): both visual readers confirm `UFFM` in ink; *OR* I/23/2 p. 886 omits any word before `tomorrow`; Mackall's received copy would settle the intended time word.
- **Human verification** (blocker: `needs-human-review`): no person has yet compared the transcriptions against the NARA scans.
