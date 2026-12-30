# schofield1863: Maj. Gen. J. M. Schofield route-cipher telegram of 10 August 1863 in an undocumented Department of the Missouri key (NARA RG 94, P2282 roll 0120)

Status: already solved (clear text printed in *Official Records*, Ser. I, Vol. XXII, Part 2, 1888, p. 446; 67 of 69 cipher words, 97.1%, read verbatim without slip normalization; 69 of 69, 100%, placed in the undocumented Department of the Missouri `Africa` 5-column route grid with all 62 message words, all 3 local officer codewords, and the manuscript variant `Connection` resolved; strictest count also treating the two pre-message Row 1 words `him` and `Gallahas` as unresolved opening cells alongside the two verbatim clerk slips `see` and `Mayaville` gives 65 of 69, 94.2%). Route indicator `Africa` is excluded from the cipher-word count, matching `mcclellan1862` and the Book No. 1 telegrams in `eckert1862/addition_2026-12-30`. Key replay (`docs/_replay.py schofield1863 --check`) covers all 69 body words (62 message cells plus the 5 R14 bottom check words and 2 R1 boundary words as empty-value nulls): 67/69 (97.1%) exact, 2 marked (`Mayaville` -> `[Maysville]`, `see` -> `[so]`), 0 unmarked.

## The document

National Archives (US), Record Group 94, Publication P2282 (*Correspondence of Military Commands Utilized in "The War of the Rebellion", 1861-1865*), NAID 1236976, roll 0120, filed under `Clerk, Cypher`, Fold3 images `657753669` (verso docket: `Cypher / Aug 11th 1863`) and `657753670` (Missouri and Western Telegraph Company blank No. 1, addressed to `Cypher Clerk, Fort Leavth` from `St Louis Mo`, `August 10th 1863`, `Rec'd 12th/ 5^40 PM.`, signed `Cypher Clerk`, marked `Paid`). No clear copy or contemporary decipherment is filed beside the telegram on roll 0120. The scans were retrieved via Fold3 and are linked in `sources.tsv` (not included here).

## The key and method

The telegram uses an **undocumented August 1863 Department of the Missouri route-cipher key** built on Anson Stager's alphabetical arbitrary-word template, distinct from every key recorded in Plum (1882) and the Huntington Library Eckert papers (`targets/eckert1862/`):

| Token | Meaning here (10 Aug 1863, Dept. of the Missouri) | Meaning in other Union books |
|---|---|---|
| `Africa` | 5-column route indicator (`up 1, down 4, up 3, down 5, up 2`) | Cipher No. 9 (Plum 1882): Secretary of Treasury |
| `Asia` | Maj. Gen. John M. Schofield | Book E: Dix; No. 9: President Lincoln; No. 10: McClellan; No. 12: Halleck |
| `Abel` | Brig. Gen. John McNeil (`McNeil's`) | Book E: Sumner; No. 9: Secretary of State; No. 10: Halleck |
| `Arctic` | Maj. Gen. James G. Blunt | Book E: Fremont; No. 9: U. S. Wolcott |

The 69 body words divide into five columns of 14 words each, except the final column (`up 2`) which carries 13 words (`69 = 14 + 14 + 14 + 14 + 13`):

- **Row 14 (bottom check row, 5 words):** Every column carries one blind/check word at its foot (`go` at bottom of Col 1, `Bey` at bottom of Col 4, `Lemmons` at bottom of Col 3, `is` at bottom of Col 5, `in` at bottom of Col 2). On upward columns (`up 1, up 3, up 2`) the bottom check word is transmitted first; on downward columns (`down 4, down 5`) it is transmitted last.
- **Rows 1 to 13 (5 x 13 grid):** The 62-word message begins at `R1 C4` (`for H.`) and fills `R2..R13` cleanly across all five columns, ending at `R13 C5` (`signed Asia major general`). The three unused leading cells of Row 1 hold `him` (`R1 C1`, end of `up 1`) and `Gallahas` (`R1 C3`, end of `up 3`), while `R1 C2` (position 70, the end of final `up 2`) was omitted at the end of the transmission (`curtis-`).

Worked example of the route (`up 1, down 4, up 3, down 5, up 2`): the first 14 body words (`go exposed would to not from Case as Connection or troops I. Z him`) begin with bottom blind `go` and ascend Col 1 from `R13` (`exposed`) up to `R2` (`Z`) and `R1 C1` (`him`). The next 14 (`for Scott general to and arctic him driven it send as west major Bey`) descend Col 4 from `R1` (`for`) to `R13` (`major`) and end with bottom blind `Bey`. Reading across Row 2 (`Z Curtis Fort Scott Kansas`) and Row 3 (`I. have ordered general abel`) produces the clear dispatch once `abel`, `arctic`, and `Asia` are substituted.

`python3 decode.py --check` rebuilds `decryption/657753670.txt` and verifies all counts. `python3 derive_key.py --check` exhaustively scores all 3,840 five-column routes (`5! x 2^5`) on the raw ciphertext alone (zero codewords applied) with an external cross-cell word-bigram LM built from `lang/corpora/en-gutenberg.txt`: the true route (`z = 4.03`) and its vertical row-mirror (which preserves every within-row word pair) occupy ranks 1 and 2 of all 3,840 routes. The vertical orientation is fixed by the opening address (`for H. Z. Curtis`) at Row 1 and the closing signature (`signed Asia major general`) at Row 13. `python3 control.py` runs the full 3,840-route control (both raw and with the three codewords), companion character 5-gram scoring (`lang/lm.py` `en-modern`, `z = 1.27`), and 900 random routes at alternative column counts (4, 6, and 7 columns).

## What it says

Writing from St. Louis on 10 August 1863 to Maj. Henry Z. Curtis (assistant adjutant general on Blunt's staff at Fort Scott, Kansas), Maj. Gen. John M. Schofield states that he has ordered Brig. Gen. John McNeil's troops to move to Bentonville or Maysville, Arkansas, and open communication with Maj. Gen. James G. Blunt so as to aid him if driven back from Fort Gibson; he refuses to send McNeil's force all the way to Fort Gibson because that would leave Southwestern Missouri exposed.

The cipher sheet preserves one minor lexical variant relative to the 1888 printed edition (`Connection` where *Official Records* prints `communication`) and two verbatim clerk/telegraphic slips (`see` for `so`; `Mayaville` for `Maysville`). On line 5, the receiving clerk reflexively wrote `Fort Gibson` (having just copied `Gibson` twice on line 4), heavily crossed out `Gibson`, and wrote `Gallahas` beside it; on line 6, the clerk omitted `general` after `Missouri` and inserted `^general` interlinearly with a caret.

## Transcription doubts

Two separate visual transcriptions were made from grayscale crops of `657753670`; the second reader worked blind without key, route, or printed text and listed every letter shape allowed by the ink (`work/readers.tsv`). The blind pass caught the verbatim ink slip `see` (where a key-guided skim had read `so`) and confirmed `Connection`, `^general`, and the crossed-out word on line 5. Reconciled against enlarged crops:

- L1 W4 (`would`) - read: `would`; blind reader listed `moved / woned / moned / woved` because the cursive `ul` is compressed before `d`, and `would` fits `as this would leave`; checked: image, decode, transcription
- L2 W5 (`Z`) - read: `Z`; blind reader listed `G / J / Z / Q / g`, and enlarged crop shows a Spencerian cursive capital `Z` distinct from capital `G` in `Gibson`, matching `H. Z. Curtis`; checked: image, decode, transcription
- L5 W4 (`Gallahas`) - read: `Gallahas`; blind reader listed `Gallahes / Gallahis / Gallohes / Gallohis / Gallaher / Gallahus`, pre-message boundary word at `R1 C3`; checked: image, decode, transcription
- L5 W10 (`see`) - read: `see`; clear `s-e-e` in ink confirmed on enlarged crop, preserved verbatim as a telegraphic/clerk slip for `so` (`so as to aid him`); checked: image, decode, transcription
- L6 W5 (`this`) - read: `this`; blind reader read `his` in light ink, and enlarged crop shows the faint crossed `t` stem before `his` matching `as this would leave`; checked: image, decode, transcription
- L7 W3 (`with`) - read: `with`; blind reader read `write`, and enlarged crop shows `with` with an unclosed `h` loop and horizontal `t`-bar matching `Connection with general arctic`; checked: image, decode, transcription
- L7 W4 (`Mayaville`) - read: `Mayaville`; blind reader listed `Mayoville / Mayaville / Maysville`, and enlarged crop shows an open-top oval `a` matching the `a` in `May`, preserved verbatim as a clerk slip for `Maysville`; checked: image, decode, transcription

## Remaining gaps

- **Pre-message Row 1 boundary words `him` (R1 C1) and `Gallahas` (R1 C3), with R1 C2 omitted** (blocker: no-key-material). Their position in the unused leading cells before `for H.` matches check/filler words, though without the lost 1863 Department of the Missouri cipher book it cannot be ruled out that they served as an opening date or office arbitrary.
- **Verbatim clerk/telegraphic slips (`see` for `so`, `Mayaville` for `Maysville`) and variant `Connection`** (blocker: needs-physical-access). The St. Louis sending sheet or Fort Leavenworth deciphered fair copy (not filed on P2282 roll 0120) would settle whether these arose during encipherment or telegraphic reception.

## Prior art

The clear dispatch was printed in *The War of the Rebellion: A Compilation of the Official Records of the Union and Confederate Armies*, Series I, Vol. XXII, Part 2 (Washington, 1888), p. 446. Neither the cipher telegram on P2282 roll 0120 nor the August 1863 Department of the Missouri key (`Africa`, `Asia`, `Abel`, `Arctic`) appears in Plum (1882) or the Huntington Library Eckert papers (`targets/eckert1862/`). Not checked: unpublished Department of the Missouri telegraph books in NARA RG 393.

## Provenance and licence

Contributed by Andrew Beling, with AI agents, 29 December 2026, CC BY 4.0. No person has collated the transcription against the Fold3 scans yet.
