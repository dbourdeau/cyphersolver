# Kaliningrad bottle post • shared transposition key

Two photographed notebook sheets found at Baltiysk in 2015 contain part of *Einheitslied* (Herbert Keller, words, André Asriel, music). Anton Zaytsev identified the song, transcribed both sheets, proposed the square layout and interpreted the marks. Craig Vander Galien recovered the order in which the writer filled the cells. Norbert proposed block transposition and Thomas suggested 13 × 13 squares in 2017. [Discussion and attribution](https://github.com/dbourdeau/cyphersolver/issues/1402) · [Key edition, sources and search](https://doi.org/10.5281/zenodo.24912058)

## Decipherment

The complete [transcription v3.4](../contributor_antalez/transcript_v3.4.txt) supplies the copy order. Count letters across line breaks, keeping marks with their letters and counting the looped f2 once. End S1–S6 after observed letters 166, 335, 497, 666, 835 and 978 respectively. These are Zaytsev's proposed sizes. Cutting at underlines gives different boundaries. The last short fragment follows the squares.

Start at the upper left and snake horizontally through the 13 rows. On each pass take the first available cell, then advance 2, 3, …, 12, 1 places cyclically through the list frozen at the start of that pass. Stop at the end, remove the selected cells and restart. On pass 11 the third advance is 5. Number the visited cells consecutively. The writer copied the filled square left to right on every row. The key search compared counting schedules against verse wording in S2. S4 and S5 also informed the choice of the exceptional advance.

[alignment.tsv](alignment.tsv) gives the corrected permutation in copy order for every square, including absent cells. All coordinates are one-based. Line and letter locate the observed sign in v3.4. The two flags compare it at the stated plaintext index against the published and reconstructed references. Missing cells have neither a source coordinate nor a score. Reproduce with Python 3.10+ from this folder (network access for the hash-checked [song source](https://lieder-aus-der-ddr.de/einheitslied/)):

```sh
python3 verify.py > /tmp/kaliningrad-alignment.tsv && diff -u alignment.tsv /tmp/kaliningrad-alignment.tsv
```

| Square | Contents | Observed | Published regular | Published corrected | Reconstructed regular | Reconstructed corrected |
|---|---|---:|---:|---:|---:|---:|
| S1 | Title and opening of verse 1 | 166 | 155 | 161 | 155 | 161 |
| S2 | Verse 1 continued | 169 | 104 | 104 | 164 | 168 |
| S3 | End of verse 1 and opening of verse 2 | 162 | 43 | 49 | 152 | 158 |
| S4 | Verse 2 continued | 169 | 66 | 66 | 157 | 163 |
| S5 | End of verse 2 and first word of verse 3 | 169 | 18 | 17 | 158 | 164 |
| S6 | Verse 3 continued, ending mid-verse | 143 | 5 | 5 | 119 | 124 |
| Both sheets | | 978 | 391 | 402 | 905 | 938 |

Both references prepend the title, ignore spaces and punctuation, and preserve umlauts. Each addition or omission shifts all following positional comparisons until the displacement cancels. To assess each proposed wording, the verifier reverses that edit alone with the other edits and the key fixed. The resulting matches out of 978 are:

| Proposed editorial reading | Evidence when reversed |
|---|---|
| Expand *unsrer* to *unserer* before *Kinder* at each occurrence | 295 matches with the shorter spelling |
| Read *useem* at the verse 2 position printed *unserm* | 468 with the printed form. The alignment supports the shorter sequence, while its intended spelling remains uncertain. |
| Read *dammt* in verse 2 | 937 with the printed umlaut. The single letter supplies the entire difference. |
| Repeat the verse 2 invocation a third time after *Wir rufen* | 598 with two invocations |
| Omit *alle* at the verse 3 occurrence before *guten* | 862 with the word present |
| Repeat the verse 3 invocation a third time after *Wir rufen* | 895 with two invocations |
| Supply one unknown position inside *erringen* at S6 index 125 | S6 drops from 124 to 89 matches out of 143 without it. Its cell is physically absent. |

These comparisons use wording inferred from the same sheets. They measure positional support and give no independent identification of a missing sign.

## Transcription doubts

- Final n (S6, penultimate plaintext position) - read: n in v3.4. The proposed join to the separate fragment requires H and a shared e. The score retains n. The fragment falls outside the 978 letters.
- Damaged second sheet - read: v3.4 throughout. The 40 observed disagreements are individually marked in the reconstructed column. This contribution proposes no replacement transcription of those signs. The proposed row-7 insertion/deletion in S6 is excluded.

## Remaining gaps

The alignment preserves 36 absent cells across S1, S3 and S6. Their expected positions locate gaps in a transposition, without establishing the number of unread words. The letter counts do not establish the project's 95% word threshold. The song remains under copyright. This submission supplies a key and positional evidence only. A sentence reading, English translation and a reviewer's reading_review would be needed for a reading claim.

## Attribution and AI disclosure

Zaytsev's v3.4 transcription is licensed CC BY 4.0. The verifier adapts Vander Galien's MIT-licensed edition code. Claude planned the investigation and selected results. Gemini found the key and ran the null tests. Codex independently reproduced the key, reviewed the claims and prepared these contribution files. Craig Vander Galien directed the work and takes responsibility for the edition.
