# The Gowna police telegram, 12 May 1920

Status: read in part.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Larry Beck, working with ChatGPT, recovered a reciprocal substitution from the damaged sheet. INTERVAL reproduces the alphabet after omitting J, but the issued keyword is unknown. Historical examples were known before the search. The 19 revised rows decode exactly with the filed key. The collation gives 42 sure words of 43 body words, or 42 of 45 counting the unknown edge groups. The day remains doubtful. The telegram describes vehicles connected to the Gowna barracks fire. The separate GHQ reply describes a whiskey-store plan. Both records should be shown together. The two complete copies open with different groups (Longford ONB, Granard QPG) and close with NVB and N?B; the page of 26 Nov 2026 says so. [Military Archives, IE-MA-CP-03-21](https://www.militaryarchives.ie/uploads/MAC-002/IE_MA_CP_03_21.pdf#page=9)

Source submission and review: https://github.com/dbourdeau/cyphersolver/issues/829

## Transcription doubts

- Damaged copy lines 2 and 4 - read: GYQOQ/EYQOQ and QUWK/RUWK; checked: image as described by the contributor or prior review, decode; The contributor and prior manuscript review differ on two letters; both spellings are recorded and neither changes the collation.
- Day word in both complete copies - read: OENTH; tenth is conjectural; checked: image as described by the contributor or prior review, decode; Both copies reproduce the same letters. The opening and closing groups are also unresolved.
- Other torn or faint characters - read: the witness-level question marks in transcription.tsv; checked: image as described by the contributor or prior review, decode; The contributor’s fresh image-by-image reading kept them marked. The exact output and the other witnesses are filed alongside it.
- closing group, middle letter (Granard form, PDF p. 13, line 6, last three letters) - read: S, so YSO as on the Longford form, where the file has Y?O; checked: image, decode; added 6 Dec 2026. Set beside the s of "bsw" six letters earlier in the same line at one enlargement, and again after binarizing (blue against yellow, background divided out, Sauvola threshold), it is the same closed, rounded lobe; the e of this hand is an open loop. An e was the other letter considered. The table still gives NVB, no word.
- closing group (Longford form, PDF p. 12, line 6, last three letters) - read: YSO as filed; checked: image, decode; added 6 Dec 2026. The y is clear; the s and o lie under a stain and are read by their outline.
- opening groups (Longford form, PDF p. 12, and Granard form, PDF p. 13, line 1, letters 1-3) - read: BYO and ALG as filed; checked: image, decode; added 6 Dec 2026. Both are clear, and the two forms truly differ in all three letters. The table gives ONB and QPG, no words.
- last group (damaged sheet, PDF p. 11, line 7, second group) - read: W, K, then the two upper strokes of a letter, where the file has W??; checked: image, decode; added 6 Dec 2026. The foot of the K and all below are lost. The writer's own letters from elsewhere on the sheet were laid over the two strokes: Y and X fit, V less closely, and a W or U cannot be shut out; round and single-stroke letters do not fit. So the image allows Y and does not prove it. WKY is how the last group begins on both forms.
- day group, second letter (Longford form, PDF p. 12, line 2, and Granard form, PDF p. 13, line 3) - read: B on both, as filed; checked: image, decode; added 6 Dec 2026. The letter is plain on both forms and is not the x that TENTH needs; the hand writes its x three letters later in the same group. On the damaged sheet the group would stand first on line 3, and the paper is gone there.

## Remaining gaps

- opening and closing groups - blocker: open-codes; The different complete copies preserve edge groups with no settled framing value. Added 14 Dec 2026: by the rule G.H.Q. Intelligence gave its brigades in January 1921, the first three and last three letters of a police letter cipher are dummies (section below); if that rule held in May 1920, these are not text and leave the count.
- day of the month - blocker: illegible; Both complete copies give OENTH. Context suggests tenth.

## Escalation

- [x] siblings: The two intact forms and damaged sheet were compared.
- [x] clear-pages: The correspondence preceding the forms was read alongside the ciphertext.
- [x] known-keys: Historically documented reciprocal alphabets informed the search.
- [x] print: The contribution cites Hughes, Archer and Sharkey; the issued keyword was not established.
- [x] key-rebuild: The reciprocal table was reconstructed from the fragment.
- [x] retry: The 19 revised lines were replayed and the collation checked.

## 6 Dec 2026: the edge groups, the day word and the keyword (Brandon Murphy - zoomequipd, with Claude)

Neither open gap is closed. This section records what was checked and what it leaves standing. The checks are in `addition_2026-12-06/` (`edges.py`, `results.txt`, `edge_readings.tsv`); the steps and the dead ends are in `WORKLOG.md`. The images of PDF pp. 11-13 were looked at; none is copied here.

### The edge groups

- The letters are read. The opening is BYO on the Longford form and ALG on the Granard form, both clear. The closing is YSO on the Longford form, and on the Granard form the letter left open is read as s by comparison with another s in the same line; `transcription.tsv` still has `Y?O` and is not changed. See the lines added under "Transcription doubts".
- Their place is fixed. The damaged sheet is written in groups of five, six to a line, and all 31 of its surviving pieces fall on the line that a message of 38 groups gives them (26 of them fit nowhere else); its whole groups match the Longford text group for group. The two forms are written without spaces, and their count of 190 is weaker by itself: the Longford count takes one letter as lost at the torn edge of line 1, and the Granard form has one letter too many (MOTNOR) and one too few (LAGE for LARGE). The grouping of the damaged sheet is what shows the message was 38 groups of five: the first group is three edge letters and DE, the last is ED and three edge letters. The Granard form also sets its first five letters, "algkw", off by a space. The edge letters are part of the cipher text as the police handed it in, not telegraph service marks. Neither form has an entry in its "Words" box.
- The third copy ends the same way, as far as it survives: its last line holds two groups, and the second begins W, K and a letter that can be Y. Its opening group is torn away.
- The third copy had its own address. One line of running hand above the cipher reads "to Castlepollard & G[..]a[..]rd" (Granard by what is left [?]). This heading was not recorded before. With the Longford form (to Ballymahon) and the Granard form (to Drumlish, Ballinamuck, Ballymahon) that makes three sendings of one cipher text.
- What changes with the opening: only the office of origin written on the form (Longford, Granard). The key, the date, the text and the closing are the same. Two copies cannot show whether the opening follows the sending office, the addressee or nothing at all; this is a lead, not a value.
- The printed sources are silent. Sharkey (Bureau of Military History WS 1100, p. 9) and Archer (WS 819, p. 18) describe the key and how it was changed; neither says anything of letters added at the ends of a message. Both passages were read in the statements.
- One neighbouring file gives a lead. IE-MA-CP-05-02-33 (the correspondence of the intelligence officer at Mullingar with headquarters, 1921, 132 pages) and IE-MA-CP-05-02-34 (49 pages) were gone through page by page at small size, and the pages that speak of police cipher were read. Neither holds a cipher text in groups. But on PDF p. 62 of the first (13 May 1921) the officer copies out a police message "To Carrick-on-Shannon from M'gar" as his key read it, ending "If so forward formulated charg— PLCVT etc.", and adds: ""PLCVT . . . . ." These were the letters following CHARG—. Nothing could be made out of them." So a year later, in the papers of the same brigade, a police message read with "our key" also ended in letters that made no word. Whether that key was the right one for the whole message cannot be told from the page. It differs from Gowna: there are five letters or more, and the last word is left short. Two more stretches inside his messages gave no words either (the same page, and p. 68, 20 May 1921), so letters without sense are not found only at the ends. A cipher written in running hand inside a letter could have been missed at that size.
- The two files on either side of this one, IE-MA-CP-03-20 (30 pages, 1920) and IE-MA-CP-03-22 (3 pages), were gone through at small size: letters of two other brigades to headquarters, no telegram form and no cipher. The files of group 03 are kept by brigade, so a second police telegram of May 1920 would have to come from another brigade's file. The rest of the group was not searched.

The groups stay unread. The gap line above stands as it is.

### The day word

- The B is not a doubtful letter. It is plain on both forms, so the day word is not illegible: the message itself has OENTH. The damaged sheet has lost the group.
- OENTH is one letter from TENTH and two from NINTH; every other ordinal up to twelfth is three or more away. The damaged sheet shows 38 full groups, so a longer word (seventh, eleventh) would need letters dropped by the person who wrote the cipher, before the groups were made.
- If the O is right and the writer of the cipher dropped two letters before grouping, the text was "morning of tenth"; the count of groups cannot rule that out, and it gives the same day.
- TENTH needs cipher X where the forms have B. In Morse X is `-..-` and B is `-...`, one element apart; of the six letters one element from B, only X gives a word. This holds only if the message went by Morse, which the forms do not say. Both forms have the B, so the slip is older than both.
- The date of the fire was looked for outside the telegram. Two rounds of searching (Bureau statements, newspapers online, local histories) found nothing that names the day. One source was then found, on 6 Dec 2026: Military Archives, Military Service Pensions Collection, Brigade Activity Reports, MA/MSPC/A/69 (West Cavan Brigade, 1 Midland Division), page 31 of the 49 of the archive's PDF, a typed list headed OPERATION and DATE: "E. Burning in Gowna Barracks - 9th.or10th./5/'20". Read at 200 dpi. The page before it (p. 30) is the West Cavan Brigade Committee's certificate that the records "have been compiled in conference with the Battalion & Company Officers", with an office stamp of 1937, so the list is about seventeen years later than the fire. It was found through the archive's entry "Activity in Gowna/Lough Gowna, Cavan" (https://brigade-activities.militaryarchives.ie/operation/activity-in-gowna-lough-gowna-cavan/, read from a Wayback copy), which gives no date itself and links the catalogue record of the file.
- What it gives. The fire is held to one of two days, and the day conjectured from the cipher is one of them. 9 May 1920 was a Sunday and the 10th a Monday; the telegram is dated Wednesday the 12th. TENTH is one letter from OENTH and NINTH two, so the list agrees with the conjecture and leaves one rival, which the cipher favours less. It does not decide between the two: a list certified in 1937 that says "9th or 10th" is not a text of the time. A report of that week would decide; none is cited here.
- Where to look next: the Anglo-Celt (Cavan) of 15 May 1920 has a column "From Day to Day" on p. 5 that dates the week's events, barracks attacks among them; K. Hegarty-Thorne cites it for other places ("Early May upheaval during the Irish War of Independence", IrishCentral, 1 May 2020, which does not mention Gowna). The paper is behind a paywall and was not seen.
- The cipher is not changed by this. Both forms have B, so the message has OENTH, and "tenth" remains the correction of one wrong letter.

The reading stays [?tenth], and the count stays 42 of 45. What has changed is that a source outside the telegram now holds the day to the 9th or the 10th.

### The keyword

- Sharkey's printed rows, CUMBERLANDFGH over ZYXWVTSQPOKIH, come out letter for letter when CUMBERLAND is treated as INTERVAL is here: the word, then the unused letters without J, the row reversed underneath, the thirteenth letter standing for itself.
- The 12 pairs can be laid in a row of this kind in 4,096 ways, each calling for its own string of letters as the word, so only a word list can choose among them. 234,454 English words were tried. INTERVAL is the only one without a repeated letter that gives the filed table. With repeated letters dropped, INTERVALE and five rare words (INTERVARIETAL, INTERVEINAL, INTERVENTRAL, INTERVENTRALIA, INTERVITAL) give it too.
- Dropping a repeated letter is attested for this police and district: IE-MA-CP-05-02-33, PDF p. 51 (28 April 1921), "Letter cipher for here is "maxwel" = MAXWEL, the name of the D.I. here." So Archer's rule that no letter was repeated may describe the row and not the word, and a name or a phrase cannot be shut out by a word list.
- INTERVAL is the only ordinary word that fits. That the police issued it is still an inference from the table, not a record.

## 14 Dec 2026: the edge letters are dummies by the period rule (Andrew Beling, with AI agents)

The three letters at each end of the message (BYO / ALG at the opening, YSO at the close) fit the rule that I.R.A. G.H.Q. Intelligence gave its brigades for this police cipher. Nothing in the reading changes; only the status of the edge letters.

- **G.H.Q. Intelligence to O/C Tipperary No. 1 Brigade, 22 Jan 1921** (Collins Papers IE-MA-CP-05-02-18, PDF p. 6, typed): "In these letter ciphers, the first three letters and the last three letters are invariably dummies, and the divisions in the words make no difference. These divisions exist for Post Office purposes of charging." The same letter gives the keyword of the month (PORTSAID) and how to set the alphabet out. [link](https://www.militaryarchives.ie/uploads/MAC-002/IE_MA_CP_05_02_18.pdf#page=6)
- **The same rule, again, in G.H.Q.'s letter of 26 Feb 1921** to the same brigade (keyword PERSIAN GULF, PDF p. 14): "the first three letters and the last three letters are always dummies".
- **Patrick Mulcahy** (Clare, 1920-21; Bureau of Military History WS 1468, p. 8) describes a stock R.I.C. train-warning message read "after crossing out the first three letters (which were always 'dead')".
- **A worked case in the same system:** `targets/nenagh1921` (R.I.C., 16 May 1921), where the solved key gives the opening and closing triples as pzp and xpz, no words, and the 102 letters between them read straight through.
- **What this does not show:** the rule is stated for 1921, and Gowna is May 1920. The Granard and Longford forms open differently (BYO, ALG) and close alike (YSO). That fits letters chosen at random by whoever enciphered each sending, but it does not prove it. G.H.Q.'s 9 Mar 1921 layout table (PDF p. 18: PERSIANGULFBC over ZYXWVTQOMKHDC, the thirteenth letter standing for itself) is the construction already used here for INTERVAL.

If the rule is accepted, the two edge units leave the count: 42 of 43 words, with the day word the only hole. The count is left to the maintainers.
