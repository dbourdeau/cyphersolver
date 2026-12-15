# caprile1519 / dudout: R1128 (9 Mar 1519) read in part (Brice Dudout, 3 Dec 2026)

Contributed folder. Daniel Bourdeau's `NOTES.md`, `profile.json` and files of this target, and Michael Brackx's `brackx/`
folder, are not changed. Status proposed for R1128: **read in part** (sure words only: 68.0 % of the readable part, about 30.2 % of the whole
letter; read by sense 81.3 % and about 38.5 %; 95 % bar not met; counts as amended in maintainer review, 3 Dec 2026).

## Files
| file | what |
|---|---|
| `R1128_reading.md` | reading as sentences with classes, English translation, justification of every probable and restored word, count |
| `R1128_decryption.txt` | unedited key output, line by line |
| `R1128_transcription.txt` | full cipher block, 9 lines, 286 columns (readable part C10 + faded part C11 with Fable's pass F integrated) |
| `R1128_key_K08cifA.json` | key (our K08 plus one cell, 9/n = fa, from the ASMo 19th-c. key sheet) |
| `decode_r1128.py` | standalone decoder: `python decode_r1128.py R1128_key_K08cifA.json R1128_transcription.txt` reproduces the decryption |
| `R1128_pass_F_fable.tsv` | Fable's blind pass F of the faded zone (2 Dec 2026), frozen (SHA-256 35ea4374...8e7e9); remarks in French as Fable wrote them |
| `R1128_F_eq_B_journal.tsv` | the 36 + 1 columns where F and Opus pass B agree, and what was done with each (French headers) |

## How the key was obtained
A syllabary grid: the small upper sign gives the vowel and an index, the base sign a consonant group chosen by that index
(base 7 single letters, base q doubled consonants, bracket-L signs code words). Values by EM alignment of columns against
the 1882 decipherments of the sibling letters (R1129/3b, R1130/4c, R1131/5c, R1132/6c, R1133/7c, R1134/8c), seeded with values
from Daniel's `pairX/` segments and his transcriptions `t1133_full.txt` and R1131 (credited). Frozen by SHA-256 before each
test. Check on R1135 (10a) against its 1882 copy 10b, 200 shuffled keys: 0.771 of characters right, best shuffled key 0.334;
words 0.583, rank 1 of 201. R1135 had served in earlier rounds, so this is a check, not a clean held-out validation.
Amendment of 25 Nov 2026: one cell, 9/n = fa, from the ASMo archivists' key sheet (Cifrario b. 8 fasc. 4, new photographs);
not revalidated.

## How the transcription was made
- Readable part: our own column transcription from the Vestigia and DECODE images (Oct 2026, upper sign and base paired by our
  own convention), with Brice's answers on sign-shape sheet C09.
- Faded right half: new ASMo photographs, transcribed blind three times: two Opus passes (A, B) with an arbitration C (25 Nov),
  then an **independent reading by Fable (Anthropic API)**, pass F (2 Dec). Fable had the blind kit only: no key, no reading, no
  other pass. On the control line 9, F scores 5/13 by rank (one extra column on an ink blot) and 12/13 in sequence; our
  pre-registered rule would have downgraded it, but Brice decided on 3 Dec to treat Fable's readings as independent inputs:
  F = B means two independent readers agree. Brice's own choices on sign sheets take precedence over both.

## Prior work, credited
- Daniel Bourdeau: target, record map, first transcription `t1519.txt`, the 1519 sibling transcriptions and segments used to train
  the key.
- Michael Brackx (issue #121, `brackx/`): his fitted fragment of R1128 (v30) has "uno al[tro], per il che non mi è [pa]rso tempo"
  and "alquanto farò"; our readings of these words come from our own key and transcription (dated working notes of 26-28 Oct and
  25 Nov 2026) and agree with his. We did not use his repairs or values as input.
- The 1882 ASMo decipherments (Vestigia b/c copies) and the archivists' key sheet (Cremonini 2017, ASMo Cifrario b. 8 fasc. 4).

No image is included. DECODE and ASMo images were used for private study only.
