# Maury to Beauregard, 13 November 1864

Dabney Herndon Maury warned General G. T. Beauregard that a Signal Corps member had gone into Memphis on sick leave knowing the cipher keyword and signals. The original is a South-Western Telegraph Company form in the Rosenbach's *The telegraphic history of the Civil War, 1861–1865*, AMs 434/16. Its address names Beauregard, its signature reads “D H Maury Maj Genl Comdg” and the headings name Mobile and Tuscumbia. The scan filename says “Brent”; the manuscript and the museum's item citation agree on Beauregard. [Rosenbach exhibit and transcription](https://civilwar.rosenbach.org/?p=4372) · [Manuscript](https://civilwar.rosenbach.org/wp-content/uploads/2011/04/Telegram111364MaurytoBrent10mp_thumb.jpg)

The meaning was known in 1864. On November 14 Beauregard informed Adjutant and Inspector General S. Cooper that Maury reported a member of the Signal Corps with the “cipher key word and signals” had gone into Memphis. This separately dated summary confirms the message and the offices involved. It omits the sick leave and uses a different spelling of “cipher.” Faint interlinear handwriting on the November 13 telegram predates our work. The date and identity of its writer are unknown. In 2014 the Rosenbach published a transcription, gave Signal Corps, cypher and keyword, and placed an additional gloss at the fourth cipher group. [Official Records, series I, volume XLV, part I, p. 1206](https://archive.org/details/cu31924077743031/page/1206/mode/1up) · [Rosenbach](https://civilwar.rosenbach.org/?p=4372)

| Group | 2014 exhibit | Corrected transcription | Continuous COMPLETEVICTORY |
|---|---|---|---|
| 1 | UWSCLPVSMHU | UWSCLPVSMXU | SIGNALCORPS |
| 2 | VMGFGF | VMGFGF | CYPHER |
| 3 | WTJAHVY | WTJAHVY | KEYWORD |
| 4 | IPN | IPW | AND |
| 5 | GZEPOAH | GZEPOXH | SIGNALS |

The brackets in transcription.txt and decryption.txt are editorial markers for cipher groups. Line breaks in the message follow the sheet. The reading supplies modern capitalization, word division and punctuation. A lower-right administrative docket is transcribed by the exhibit as “37 wpd 1480”. Faint marginal docketing and interlinear handwriting are outside the transmitted message.

## Transcription doubts

- H/X (group 1, letter 10) - read: X; checked: image, decode, transcription; the looped crossing matches the X at the start of the signature line. A second AI reader saw X independently before seeing the key or exhibit.
- N/K/W (group 4, letter 3) - read: W; checked: image, decode, transcription; the final upturn resembles W elsewhere on the sheet. The independent reader allowed K or W. W gives AND under the key; K gives ANR and the exhibit's N gives ANU.
- A/X (group 5, letter 6) - read: X; checked: image, decode, transcription; the final two signs continue on the signature line. Both readers distinguish the crossed X from the H immediately following it.
- A/H (group 3, letter 4) - read: A; checked: image, decode, transcription; the second reader initially read H, then saw the narrower top. The first reader and the exhibit read A. A gives KEYWORD; H gives KEYDORD.
- U/W/K, L and M/W (group 1, letters 2, 5, 9 and 11; group 2, letter 2) - read: W, L, M, U and M; checked: image, decode, transcription; the second reader marked these forms tentative. The exhibit and the first reader agree, and each gives the expected letter under the key.
- W, J, Y, I/D and Z (group 3, letters 1, 3 and 7; group 4, letter 1; group 5, letter 2) - read: W, J, Y, I and Z; checked: image, decode, transcription; the second reader flagged these forms. The exhibit, the first reader and the key agree.

## Verification

Run `python3 check.py` in this directory. All 34 corrected cipher letters re-encrypt exactly. Three of the museum's letters differ. The 34/34 count measures re-encryption; the independent image reader retained the uncertainties above. A third AI reader ran the replay twice and compared the two Xs and the W to examples on the manuscript after seeing the proposed reading.

On November 22 Maury sent an independently preserved telegram to Richard Taylor. The museum gives an earlier decoded copy as well as the cipher. Applying the same key and starting position to the first nine groups matches 47/57 letters. One position later the key matches 1/57, MANCHESTERBLUFF matches 6/57, and 1,000 shuffled versions of COMPLETEVICTORY match at most 20/57. The tenth cipher group on the website has twelve letters while the decoded copy has fourteen. The continuation is obscured in the exhibit image, so the source of the length discrepancy remains open. This comparison concerns the 57-letter prefix only. A second copy of this telegram in the Brent Collection (Louisiana State Museum, LSM 8932.1 item 96; Andrew Beling, PR #1663) has the same twelve letters, so the two letters of REINFORCEMENTS were already missing in 1864; see `targets/maury1864b`, which also reads Maury's telegram to Taylor of 19 November 1864 with the same key. [Rosenbach, Maury to Taylor](https://civilwar.rosenbach.org/?p=4379)


## Contributors’ reading observations

Andrew Beling’s AI readers recorded these observations on 6 December 2026.

- [reading.md](reading.md) — The warning is complete in three sentences. A member of the district Signal Corps has gone into Memphis on sick leave and knows the cypher key word and signals. The five deciphered groups fit the surrounding clear writing.

## 30 Dec 2026: Five August 1864 Meridian telegrams in COMPLETEVICTORY, NARA RG 109 Ch. II Vol. 6 (Andrew Beling, with AI agents)

Folder [`addition_2026-12-30/`](addition_2026-12-30/README.md). Method: **read with known key** (`COMPLETEVICTORY`, offset 0).

- Five Meridian cipher telegrams of Maj. Gen. Dabney H. Maury (20-30 August 1864, to Cooper, Gardner, Bragg, Jefferson Davis, and Forrest) from NARA RG 109 Ch. II Vol. 6 (`NAID 12497590`, frames 0137, 0142, 0143; 68 cipher words, 326 cipher letters), transcribed twice (second reader blind; `addition_2026-12-30/work/readers.tsv`). All five clear texts are already printed in *Official Records* Ser. I Vol. 39 Pt. 2 (pp. 784, 801-802, 807) without noting the cipher or keyword (`python3 targets/maury1864/addition_2026-12-30/decode.py --check`; `control.py` `z = 22.53`, `0/2000` random keys; 313/326 letters = 96.0% exact after settling blind-listed alternatives, 297/326 = 91.1% from blind first-choice shapes alone).
- Also documents the **cancelled offset-12 draft to Forrest on MS p. 237** (frame 0143), where the clerk began enciphering at offset 12 of `COMPLETEVICTORY`, cancelled the line, and re-enciphered from offset 0.
- **Remaining gaps (30 Dec 2026):** 13 single-letter clerk slips plus omitted final `S` of `MEMPHIS` in `6-0137b` (blocker: `needs-physical-access`, receiving-office sheets needed); no person has checked the NARA scans yet (`needs-human-review`).

