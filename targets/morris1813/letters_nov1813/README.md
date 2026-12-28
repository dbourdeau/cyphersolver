# Two letters of November 1813: Sanlucar, 8 November, and Puerto de Santa Maria, 26 November

Anthony Morris to James Monroe. Copied line by line by Joshua Farrow with Google Gemini (issue #4114, 27 December 2026, CC BY 4.0). No person has checked the copies.

A clear copy of each letter was made at the time (NARA RG 59, M31 roll 14, frames 0020-0025), so the contents were never unknown. The two letters test the code sheet. They are not in the counts of the fifteen texts (5,095 of 5,179 words).

| letter | coded copies | groups | groups with a value on the sheet | cipher words | words that the sheet does not give |
|---|---|---:|---:|---:|---|
| 8 November | M31 roll 14 frames 0032 and 0033 top (used here); M37 roll 2 frame 0390; M37 roll 2 frames 0393-0394 | 752 | 752 | 517 | secretary (*secret-army*), victim (*ui-ct-ic*), for (*endous*), British (*bury*; 877 is right in both M37 copies) |
| 26 November | M37 roll 2 frame 0391 left (used here); M37 roll 2 frame 0394; M31 roll 14 frames 0033 bottom and 0034 | 299 | 299 | 202 | independence (*in-depart-ence*), Rota (*ro-T*), but or & (*buy*), towards (*town-s*; right in the two other copies), Hackley (*H*, a short form) |

`python decode.py` writes `decoded_8nov.txt` and `decoded_26nov.txt` from the `transcription_*.tsv` files and prints these figures. Row 981 is taken as *are* (`../NOTES.md`). Most slips are the next row of the sheet. They stand in all three coded copies, except *bury* and *town-s*, which stand in one.

- `{..}` in the transcription: cut or faded at the edge of the page, taken from another coded copy. The third column is the clear copy.
- Morris ends sentences with 365 (!), where the sheet has 364 for the full stop.
- 8 November has 981 (*are*, line 5) and 984 (*are*, line 40) in one letter.
- 26 November, line 15: the clear copy has "communications"; the coded copies have no plural mark.

Checked by the review (an AI agent): the script, the group counts and the slips. Not checked again: the frames, except 0032 and 0020 for line 5 (26 December 2026), and the differences between the three coded copies, which are in the issue.
