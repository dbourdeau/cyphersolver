# `felicista1922` — Bajío Felicista Network 9×9 Homophonic Grid (Feb–Mar 1922, CEHM-Carso DCXXI.4: `#10770`, `#10771`, `#10772`)

Status: **read in part**. Of 122 cipher words, 105 are counted as read. The count excludes every emendation, the surname beside Guízar, the obscured ending and the doubtful conjunction in the address.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Summary

Three Felicista letters from the Bajío/Michoacán network (León, Zamora, Irapuato, February–March 1922; Berber, Ochoa, Fernández, Torres) share a proposed **81-cell 9×9 two-digit homophonic table** using digits `1..9` (zero never appears). The 27-letter Mexican Spanish alphabet (`a..i`, `j l ll m n ñ o p q`, `r..z`) is divided into three 9-letter blocks assigned to row triples `{4,7,9}`, `{2,3,6}`, `{1,5,8}`, and all three blocks share the **exact same 9-column permutation `5, 4, 6, 2, 8, 7, 1, 9, 3`**.

## Internal check

The split and key were saved locally before the recorded decode. This was an internal comparison without a public pre-measurement timestamp. Agreement is with the proposed reading. No independent reference plaintext was used. The initial grid assigns all 283 groups in the two comparison letters. With the glossed run removed, none of 10,000 common column permutations scores as well on the remaining 272 groups. Only 70 of 81 cells occur in the transcription. Among the unused groups are all three values for ñ.

The fit used the word separators, clear context and recurring groups of #10771. The first 11 groups of #10770 have a partial gloss. The recorded 320 groups in #10771 exclude an obscured suffix of about four groups. The 603-group test therefore measures the transcribed groups only. Agreement with proposed corrections cannot measure exact letter accuracy.

Count one word for *ase[gure]*. The counts exclude 4 of 19 words in #10770, 9 of 67 in #10771 and 4 of 36 in #10772. The two unaltered spellings *conprometido* and *exijen* are retained.

## Interlinear traces on #10771 (write-up check, 15 Dec 2026)

Both pages of #10771 carry faint pencil writing between the number lines, erased or inked over. This corrects the statement that only #10770 has a gloss. On page 1, under the first cipher block, are dark blots, one per group for part of the second line, and under the start of the third line four marks that resemble m, i, e, n (the key gives 32-78-91-31 = m, i, e, n). On page 2, small marks stand above groups 41, 15, 28 and 31: those over 41 and 31 resemble e and n, which the key gives; those over 15 and 28 do not read as y and q. These are readings of an enlarged public viewer image by one AI model that already knew the proposed text, so they are not counted as a check of the key. They were not transcribed and played no part in the recorded recovery. A better photograph (higher resolution or raking light) might recover more.

## Second copy (issue #4065, 25 Dec 2026)

A second copy, made before this folder was opened, agrees in all 178 groups of #10772 and in 46 of the 47 groups of the first two passages of #10770. The one difference is a correction: the 20th group of `10770_R2` is 47, not 49. The second figure has this writer's open 7, as in 47 of the first passage. An AI agent of the maintainers looked at the scan and agrees. The key then gives *cuarenta* with no repair, and the count goes from 104 to 105 of 122 words. #10771 was not copied again.

Copy and check: Brice Dudout, with Claude agents. No person has compared the groups with the scans.

## Transcription doubts

- `10771_R3a` right end (`p2_L1`, under CEHM watermark) — read: `ase[gure]` (4 groups obscured by watermark); checked: image, decode; watermark obscures the last 4 pairs of line 1 on page 2, so the reading `gure` is kept bracketed as a hole.
- `10771_R3b` pos 14–16 (`67-77-34` under watermark in `Jalisco`) — read: `67-77-34` (`jal`); checked: image, decode; faint strokes remain legible under the translucent watermark and decode cleanly to `jalisco`.
- `10772_R1` — read: 36, 52, 84, 88. Checked: image, decode. The four edits fit the row or column pattern. The cause of each discrepancy is uncertain.
- `10770_R2` pos 20 (*cuarenta*) — read: 47; checked: image, decode; first copied as 49, corrected after a second copy (issue #4065).
- `10770_R5` pos 1 (`99` in `{c/a}partado`) — read: `99`; checked: image, decode, second copy; the reading requires a change of 99 to 97.

- `10770_R6` pos 10 — read: 55 or 56. Checked: image, decode, transcription. The local copy reads 55 (y). A second reader saw 56 (x) between the surnames.

## Remaining gaps

- `10771_R3a` end of page 2 line 1 (`ase[gure]`, ~4 groups) — blocker: illegible; obscured by the lettering of the CEHM digital watermark on `DCXXI.4.409.1.0002.jpg`.
- `10771_R2` surname `Cahbenaz` (`99-77-75-44-91-61-47-58`) — blocker: too-short; groups are clear on the scan and likely represent a writer-garbled form of *Cárdenaz* (beside Guízar), but without a second occurrence of this name the exact intended spelling stays bracketed.

- #10770 R2, R4, R5, #10771 R1, R2, R3b, R4 and #10772 R1 — blocker: too-short. Repairs marked within words have no second copy.
- #10770 R6 — blocker: illegible. The second digit of the conjunction remains ambiguous.

## Escalation

- [x] siblings: checked neighboring Fondo DCXXI.4 items (`#10770`, `#10771`, `#10772` all share this 9×9 key; `#10742` uses the Ariza table, while `argumedo1921` and `wellington1922b` use other Felicista keys).
- [x] clear-pages: checked both pages of all three items; `10770_R1` has a legible partial pencil gloss (`Michoacán Jalisco`); #10771 has faint erased or blotted interlinear traces that are not legible on the viewer images (see "Interlinear traces").
- [x] known-keys: tested `argumedo1921`, `wellington1922`, `wellington1922b`, and the Ariza table; none matches this 81-cell 9×9 grid.
- [x] print: checked the CEHM catalogue, repository searches and Narváez (2015), §§2–3. See PRIOR_ART.md for the unchecked 2019 book.
- [x] key-rebuild: checked the shared column order, including the proposed assignments in unused cells.
- [x] retry: checked the watermark and questionable digits. The reading files distinguish repairs from mechanical output. Write-up check 15 Dec 2026: scans of #10771 and #10770 reopened; #10770 page 1 confirms the gloss, page 2 reads "que es lo indicado para el sobre" after the name in run 6 (reading and translation corrected).

## AI Disclosure

Gemini and Claude assisted with the transcription, decipherment and draft. Codex checked samples and ran separate controls. These are internal reviews. No maintainer reading grade is supplied.
