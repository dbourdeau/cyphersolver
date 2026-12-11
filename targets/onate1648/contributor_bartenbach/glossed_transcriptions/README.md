# Glossed letters of OSUNA,CT.8,D.5: blind transcriptions (Charles Bartenbach V, with Claude)

These are the transcriptions behind key v8 of catalogue 4135 (issue #1551). The review of 9 Dec 2026 could not re-open them,
because they were not in the folder. Each glossed letter was read blind by two independent readers (separate Claude
instances, from the PARES images only, with no access to any key or to the other reading). Each reader wrote two files
per frame: `fNNN_cipher.txt`, one manuscript line per line in the notation of `4135_v8/transcription/`, with
`<clear: ...>` for clear text, and `fNNN_margin.txt`, the clerk's marginal decipherment as written. The readings are
as the readers wrote them, with two exceptions: a `# mode: tokens` header line was added to the cipher files of
readers A-L, and the sign labels of readers A and B were harmonised (see that folder's
README). The readers' disagreements are left as they are. Each folder's README gives the token agreement between
its two readers (`python -m cipherlab compare`).

Frames 46, 71 and 78 are the clear ends of their letters: no cipher, and empty margin files. So 34 of the 37 frames
carry cipher with the clerk's gloss; with the held-out frames 41-42 (`../heldout_f041-042/`), 36 glossed frames are
transcribed in all. Line references to these frames in our comments on #1551 and in later posts give the frame and
the margin-file line; `key_v8.json` and `NOTES_4135_v8.md` cite cipher-file lines.

| folder | frames | readers | model |
|---|---|---|---|
| `osuna_ct8_d5_letters/` | 43-46, 83-88 | G, H / I, J | Claude Opus 5.5 |
| `osuna_ct8_d5_f055-060/` | 55-60 | A, B | Claude Opus 5.5 |
| `osuna_ct8_d5_f067-071/` | 67-71 | C, D | Claude Opus 5.5 |
| `osuna_ct8_d5_coloma_f073-078/` | 74-78 (Coloma copy, the 4135 hand) | K, L | Claude Opus 5.5 |
| `osuna_ct8_d5_f010-011/` | 10-11 (Oñate to Philip IV, 3 July 1648) | Q, R | Claude Fable |
| `osuna_ct8_d5_glossed_b1/` | 33, 101, 102, 108 | S, T | Claude Fable |
| `osuna_ct8_d5_glossed_b2/` | 112, 113, 137, 138, 139 | U, V | Claude Fable |

Frames 41-42 are in `../heldout_f041-042/`. Frames 10, 11, 33, 101, 102, 108, 112, 113 and 139 are cited as witnesses
in CraigVG's 4136 key (`../../contributor_vandergalien/KEY_EVIDENCE.tsv`), so these frames are evidence for 4135,
not held-out tests. Frames 137-138 are mentioned in that file but not used as evidence; we do not offer
them as held-out either. The images are not included; they are PARES unit 3939460.

Licence: CC BY 4.0. Credit: Charles Bartenbach V (GitHub: @cmerchant98), with Claude.
