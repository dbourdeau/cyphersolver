# Catalogue 2391 (Corsi, ASF MAP CXXXVII): tidy the fields that still disagree with doc 622 being a copy of 623, 3 Dec 2026 (Malcolm McBratney)

A small follow-up for catalogue 2391. Nothing in `catalogue.json` is edited here: the proposed field changes are in
`catalogue_corrections.json`, for the maintainer to apply or not. Checked against `main` at upstream commit 8b048e9
(2 Dec 2026).

The checks were done with AI tools (Claude, by Anthropic) under Malcolm McBratney's direction, and no person checked
each record by hand. Tags: [sourced] = quoted or taken from the named file; [measured] = read from the files in this
repository by the AI agent; [derived] = our inference; [unverified] = not checked.

## What is already right

The main point is already in the catalogue, and the credit for it is not ours to take. The integration check of
16 Nov 2026 in `targets/corsi1513/NOTES.md` (made before PR #698 was merged) found that doc 622 is a copy of 623:

- [sourced] NOTES.md, "Integration check (16 Nov 2026)", "Doc 622": "Image `A0001335` (c. 630r): headed "Copia di
  l[ette]ra delli xvi di 9[bre?] ...". Its clear text follows 623's (c. 631r, `A0001339`) from the first line ... So
  622 is a copy of 623 (16 Nov 1513), not of a letter of 29 Jan 1514."
- [sourced] `targets/corsi1513/PRIOR_ART.md`, row 6: "Doc 622 is a copy of the letter in 623, not a separate letter."

[measured] Entry 2391 at 8b048e9 (`as_of` 2026-11-27) already carries this in `shelfmark` ("622 (c. 630, copy of
623)"), `folio_note` ("622: copy of 623"), `known` ("Doc 622 is a copy of 623") and a correction note at the end of
`vetting.seen.cipher`. No field still says 29 Jan 1514 as the date of 622's original.

## What still disagrees

1. **The date of 623 in `folio_note`.** It reads "623 (dated "xvi ... 1513", st. fior. = early 1514)".
   - [sourced] `targets/corsi1513/blind/BLIND_NOTES.md`, A0001342 (verso of 623): "In Madrilli(?) xvj nobr. 1513".
   - [sourced] NOTES.md, the Flodden section: "(The 16 Nov source notes placed 623 in "early 1514"; the verso reads
     16 Nov 1513.)"
   - [derived] The Florentine year began on 25 March, so a November date carries the same year in Florentine and
     modern style. "xvj nobr. 1513" is 16 Nov 1513 either way, which also fits 622's heading "delli xvi di 9[bre?]".
     The place "Madrilli(?)" is the blind reader's doubtful reading [unverified].
2. **Doc 627 in `folio_note`.** It says "about 7 lines" and does not mention the decipherment.
   - [sourced] `vetting.seen.cipher`, correction of 16 Nov 2026: "its cipher is about 4.5 lines, not 6", with "a
     five-line decipherment of its cipher block below the signature, in another hand".
   - [measured] `targets/corsi1513/doc627/transcription_627.txt` has 5 rows, the last of 4 signs ("w x g q7").
3. **`vetting.seen.cipher` contradicts itself.** It still opens with "No interlinear or marginal decipherment on any
   leaf" and corrects that in a note at the end. A reworded text is proposed that keeps the 6 Nov observation, the
   16 Nov corrections and their dates.
4. **`vetting.key_check` and `vetting.key_in_volume`** still say "No key tried" and name only docs 626 and 636.
   [sourced] NOTES.md, Method step 2: the key of `targets/corsi1513` was "built from the contemporary decipherment at
   the foot of doc 627 (c. 635r)". Per the README Conventions a key in the volume does not block a lead with no known
   decipherment, and the verdict stays `open`: 620, 621, 622, 623, 628 and 633 carry no decipherment of the time
   [sourced: entry `status`].
5. **`why`** lists the duplicate ciphertexts as "620/621, 627/628". 622/623 is a third pair [sourced: as above].

## What this does not do

- 622's cipher has not been collated sign by sign against 623 (NOTES "Remaining gaps": "Blocker: not-attempted").
  The ASF image server did not answer from our cloud machine on 3 Dec 2026, and we did not look at the images again
  for this note.
- No reading is claimed or changed. Entry `outcome`, `known` and `open` are left as they are.

## Files

- `catalogue_corrections.json`: the proposed field values for entry 2391.
