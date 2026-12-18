# Catalogue 681 follow-up, 17 December 2026

Research base 134f97ab5. This review used published keys, proposed readings and enlarged NARA page images. It is exploratory and non-blind. No grades, read shares or catalogue status are assigned. The overall inventory is incomplete.

- [11 April key test over arbitrary 15-letter keys](key_check.md)
- [Louisiana inventory matches for 17 March and April leads](witnesses.md)
- [Line readings and 9 March recheck](followup.md#the-two-adams-telegrams)
- [Key recovery, repeated signs, key shifts and the January recheck](followup.md)
- [15 March, Taylor to Lee, both copies and full reading](lee.md)
- [March evidence and corrections](#march)
- [April evidence and limits](#april)
- [Four further alignments from January and February](winter.md)
- [Inputs and reproduction](sources.md)
- [14 and 17 February, 22 March, three further alignments](further.md)
- [11 April vocabulary, sign comparisons and reader sheet](april.md)

## Community changes since [#388](https://github.com/dbourdeau/cyphersolver/pull/388)

Brice Dudout added the [21 February pair](https://github.com/dbourdeau/cyphersolver/pull/438) and later [blind sign checks](https://github.com/dbourdeau/cyphersolver/pull/950) with [a further check](https://github.com/dbourdeau/cyphersolver/pull/982). The [November source audit](https://github.com/dbourdeau/cyphersolver/pull/577) and [follow-up](https://github.com/dbourdeau/cyphersolver/pull/660) revisit the January and April readings. Andrew Beling's [#676](https://github.com/dbourdeau/cyphersolver/pull/676) supplies the blind transcripts used here and a new key for the lower 11 April letter. See also [#741](https://github.com/dbourdeau/cyphersolver/pull/741). Peter Kovacs's [#1354](https://github.com/dbourdeau/cyphersolver/pull/1354) proposes the missing nine groups above it. Vincent Johansson's [issue #2535](https://github.com/dbourdeau/cyphersolver/issues/2535) supplies another set of readings. The [integration record](https://github.com/dbourdeau/cyphersolver/pull/2575) keeps the comparison separate. Agreement between aided decodes does not establish independent transcription.

## March

All offsets count only the cipher letters, starting at zero. A phase is the offset modulo 15. Within-group letter numbers start at one. The original November reconstructions remain available unchanged.

### 8 March to D. W. Adams, vol. 196 frame 0053, p. 101

**The offset statement in the 17 December integration note needs correction.** The preceding group MWCWG reads ROADS at 68, as both blind readers recorded. That leaves 73 letters before the disputed word, hence phase 13. There are two distinct questions.

| Input under COMPLETE VICTORY | Phase | Direct output |
|---|---:|---|
| JKRGOYQZFMW, #2535 as posted | 12 | VTTEAMBOBTS |
| Same | 13 | SMPSCJFVMIB |
| JKRGOYQZEMW, reader A2 and November alignment | 12 | VTTEAMBOATS |
| JRGOYQZEMW, with K set aside | 13 | STEAMBOATS |

Phase 12 aligns the **suffix** because 12 + 11 and 13 + 10 both give phase 8 for NPWG → SHUN. It never gives a clean first word. Johansson explicitly lists a stray K and F for E. Applying those two edits at his phase 13 reproduces the entire segment through COLUMBUS GA. His index 7 for E corresponds to the shortened group, raw index 8. At (5970,3415)–(7205,3595) I see separate K and R and a lower-right mark on the E/F shape. A1 offers P/F, A2 reads E. Keep the eleven marks in the transcript. The earlier pencil STEAM BOATS provides independent context within this letter, with unknown date and author.

Trying all 15 phases and 11 single omissions, omitting K at phase 13 is the unique best fit for either E or F. The E version needs no other repair. K at phase 13 and R at 14 both give T, which could reflect a repeated letter, though its cause is unknown. An additional check with no word supplied found only one ten-letter output divisible into one or two period vocabulary items, STEAMBOATS. The split STEAM BOATS and the unhelpful STEAMBOAT S produce the same letters.

**EACH ENGINE is a local restart.** The exact string TLGAIIOKGS in the November record is also A1's first choice. The implied key from the proposed words is PLETEVICTO, positions 3–12. The only one- or two-token reading for this string across all phases of COMPLETE in the five-volume vocabulary is EACH ENGINE. A2's TIGHIIOKGS gives no such reading. Changing just L to I gives EXCH ENGINE, where EXCH occurs once in the OCR. The clear text calls for “some indispensable part of … is taken away”.

| Cipher | Expected phase | Best local phase | Local output |
|---|---:|---:|---|
| EHZLKDIE | 10 | 10 | COLUMBUS |
| VL | 3 | 3 | GA |
| TLGAIIOKGS | 5 | 3 | EACHENGINE |
| GBOBJ | 0 | 0 | ENCMY |
| YLMIO | 5 | 5 | USING |
| VASD | 10 | 10 | THEM |

The anomalous word starts at precisely the same key position as GA. Continuing that local count gives PDMNX JAIPK ASQK. Keeping the total count puts the next word back at the start of the key and gives ENCMY USING THEM, where ENEMY needs Q for O. Reusing GA's starting position for one group accounts for the pattern. Omitting GA from the count throughout would spoil the ending. The reason for the local restart remains unknown.

### 9 March to Adams, vol. 196 frame 0056, p. 107

**Read ON in place of the November conjecture IN.** A1 and A2 both record PH in group 6. In Dudout's [sheet C, question 9](../dudout/sign_check_2411/sheet-C-results.tsv) the reader picked P as a distractor against I and J. PH at 24 under COME RETRIBUTION gives ON exactly. Thus “unless there are MORE CARS ON MOBILE and MONTGOMERY [?ROAD] than needed”. This is separate from the clear or/on problem in the Levy letter below.

For groups 8–11 combine the F and L shape calls from sheet C and ZCNF from both readers. The sign before Z is partly lost. Reading it as R gives YSEX ZFUFLR RZCNF HD → MONT GOMERY JLPLR VZ. The only two exact single removals in 255 phase/site trials are the two consecutive Rs across the dash. Both give MONTGOMERY ROAD TR, beginning at 32. Taking the extra R at the preceding phase gives YROAD. The TR continues ANSPORTATION across the line. ROLLING STOCK checks again at 60.

The image distinguishes what the arithmetic cannot. In equal-size boxes, pixels 60 gray levels darker than the local median number 763 for the last R of ZFUFLR, 269 for the next sign, and 1,012 for Z. The ordering holds at 40 and 80 too. The light sign is consistent with a cancelled repetition, damage or weak ink. Keep it visible and mark the exclusion. Its origin cannot be determined from contrast. OEIV → CARR would need OEIW for CARS. Both blind readers had YIV → UPE. The [further image comparison](followup.md#the-two-adams-telegrams) supports YLV → USE.

### 13 March to Secretary of War, vol. 196 frame 0064, p. 123

The [T04 ink readings](../blind_2026-11-15/reading_tables.md), taking A1's L in QZWL, give **67/72** at the existing offsets. The outstanding words are ZRIG, JOMMANDING, RESERVER, EXHREME and CLD. The filed CLBO for BRIG includes a correction. Look at [p. 123](https://catalog.archives.gov/medialive/22/4850/45485022/content/dc-metro/rg-109/596501-confederate-record-books/chapter-02-volume-196/chapter-2-volume-196-0064.jpg), (4400,2980)–(7280,3540), next to [A1's observations](../blind_2026-11-15/transcriptions/readerA1_transcription.tsv#L131). Four pencil marks deserve attention.

| Ink site | Pencil evidence | Effect if taken as a substitution |
|---|---|---|
| ALBO, x5750 | C above a crossed A | CLBO gives BRIG |
| RPGFIBQKBS, x4575 | Faint K or cross above R | K gives COMMANDING |
| IMTYKDSE, x6610 | Barred sign over final E, possibly F | F gives RESERVES, exact later as IILVZWYL |
| TTE, x5470 | Very faint bars between QZWL and first T | F gives OLD |

The last three are hypotheses. Retain T in GLTVVQX and TTE per [sheet C](../dudout/sign_check_2411/sheet-C-results.tsv). EXTREME requires GLFVVQX. An apparent “Repeated 24th Mch” in pencil under the approval at (4390,3980)–(5830,4330) suggests another date to check. I found no duplicate in the adjacent March 24 pages examined in vol. 11. Neither the date nor the purpose of the pencil annotations has been established.

An independent title check is possible. [OR I/49/1 p. 987](https://archive.org/details/warofrebellion014901rootrich/page/987/mode/1up) prints a different Meridian letter of 17 February addressed to Brig. Gen. W. L. Brandon, commanding Mississippi reserves. This supports BRIG GEN BRANDON COMMANDING MISS RESERVES without supplying the message itself. See [personnel.out](personnel.out).

### 13 March to Maury, vol. 196 frame 0065, p. 125

**All three remaining discrepancies have the same letter pair.** Use the [T05 blind readings](../blind_2026-11-15/reading_tables.md) with [sheet B](../dudout/sign_check_2411/sheet-B-results.tsv) and the original November FF in FFJJFX, comparing the [image](https://catalog.archives.gov/medialive/22/4850/45485022/content/dc-metro/rg-109/596501-confederate-record-books/chapter-02-volume-196/chapter-2-volume-196-0065.jpg) at (4400,854)–(7260,1720). The result is 84/87 directly, with T at 49 in TR, 52 in GTZUB and 79 in TJ. Sheet B questions 1, 11 and 15 support these Ts, including a change from the I in GIZUB. The readable words would be “If he CAN GET RID OF THOMAS [?ON] [?NORTH] will be able to use THEM effectively in RELIEVING INVESTMENT [?OF] MOBILE”.

Each T is under an R in COME RETRIBUTION. The direct output is C all three times. Try replacing this one ciphertext value under R by any of the 26 letters, keeping the two other Ts, at 0 and 60 under C. Only F makes all three strings vocabulary words. NORTH alone determines the choice since it is the only N_RTH in the seven volumes. It predicts ON and OF as well. The result agrees in all 87 places **after three corrections**. This is a consistency check on the existing reading. In particular, the FR, GFZUB, FJ in Johansson's ledger are reconstructed here.

At 82 the same pairing O with R gives the expected F in MOBILE, so there is no systematic replacement at every occurrence. In other telegrams, the November FORCE in JTVVV (8 March, offset 79), POINT in ITQON (12 March, 127) and OLD in TTE (13 March, 52, also [sheet C q08](../dudout/sign_check_2411/sheet-C-results.tsv)) have the same discrepancy. COMMUNICAT and COURIER on 12 March have genuine T under R. No change to the key, no general substitution rule and no way to assign the error to a specific person. [Script](march.py) and [output](march.out) include counterexamples and comparison sites.

### 17 March to Taylor, vol. 196 frame 0071, p. 136

Both blind transcripts have GHVHTQ then AVP on the next line. At (850,3740)–(1460,4100) there are three distinct signs, with no secure fourth. At offset 70 COME gives MONTGO MJL. The exact re-encryption of MONTGOMERY is GHVHTQAQVP. Dropping Q in position 8 is the sole solution among 150 phase and omission trials. This is also the gap listed by Johansson. Of 2,762 distinct ten-letter strings in the comparison corpus, only MONTGOMERY works at this offset with any single ciphertext omission. MONTGOMRY without a key advance would end ADC, contrary to AVP.

The useful diplomatic reading is MONTGOM[E]RY with one key position unrepresented. The arithmetic does not show when the loss occurred. No later group tests the phase. Keep SELMA doubtful as well, since sheet B confirms N where the key would need U.

## April

### 10 April to Maury, vol. 11 frame 0045, p. 86

The reading STORES ALSO is already proposed in [Beling's discussion of T09](../blind_2026-11-15/README.md). Our November image choices EX FVWJ JMNH give ST ORDS BLTO at 47. The necessary EX FVXJ IMMH differs in three places, W/X, J/I and N/M. Each is one alphabet position away. Earlier TROOPS and SHOULD likewise each need F in place of E. The separate PORTION conjecture requires a three-position change. Johansson uses IMMH. Both blind readers recorded JMMH (BLSO), while JMNH is the integrated reading. See the [follow-up](followup.md) for the new image comparison.

Among 8,700 distinct consecutive 6+4 token pairs in the comparison volumes, two tie at three differences and none is closer. STORES INTO needs a seven-place change and leaves the sentence unfinished. Only STORES ALSO satisfies the one-place condition throughout. This check was chosen after seeing the reading. The three occurrences of STORES ALSO include punctuation breaks, so they are vocabulary evidence only. Proposed ending “and [?PORTION] OF THE [?STORES] [?ALSO]. Expect to hear from Genl Taylor on the subject soon.” No direct copy located.

### 11 April upper, vol. 11 frame 0046, p. 88

**The clear name is very probably Mr Fresenius.** Both [B1, line 86](../blind_2026-11-15/transcriptions/readerB1_transcription.tsv#L86) and [B2, line 87](../blind_2026-11-15/transcriptions/readerB2_transcription.tsv#L87) wrote it before it was left blank in the filed reading. Johansson also has the surname. The clearest evidence is the previous day's [frame 0044, upper right, p. 85](https://catalog.archives.gov/medialive/54/1270/12127054/content/arcmedia/dc-metro/596501-confederate-record-books/chapter-02-volume-011/rg-109-chapter-2-volume-11-0044.jpg) at (3910,340)–(6830,1300). Surget tells the same addressee he has directed Mr Fresenius, superintendent of the M & O Railroad at Mobile, to see him immediately, ascertain his wants and give necessary orders without regard to schedule. The 11 April follow-up says “Have you seen Mr Fresenius? Order him to run the trains according to your requirements.” Compare [OR I/39/2 p. 710](https://www.csa-railroads.com/Essays/Orignial%20Docs/OR/OR%20Series%201%2C%20Vol.%2039%2C%20Part%202%2C%20Page%20710.htm), which addresses J. P. Fresenius as assistant superintendent in 1864. No initials are supplied in our text. The proposed Goodman occurs earlier and is a separate question.

**A check on group length independent of the proposed English.** Compare [Kovacs's transcription](../fr0046a_2026-12-06/v11-0046a-maury_transcription.txt) with the extra C reported by two readers after M. The faint pencil counts on the upper message have less certain placement than those on the lower one. B1 mentions “15” twice around B, once below F of JBFXA, once at CS and once above the third sign of ZOVN. The between-line marks can equally be read against the line below. The table gives the 15th, 30th, 45th, 60th and 75th positions as group.letter.

| Upper group 6 | 15 | 30 | 45 | 60 | 75 |
|---|---|---|---|---|---|
| M | 5.1 B | 9.3 V | 12.1 Z | 15.2 S | 19.3 V |
| MC | 5.1 B | 9.2 F | 11.3 F | 15.1 C | 19.2 O |

The mark around x1195 above group 9 is over V, the mark near x1710 over CS is on the S side and the mark near x1110 over ZOVN is above V. At 45 a faint mark near Z is less certain. These locations favor the shorter running count by group 9, with 39 counted signs in groups 5–13. They cannot distinguish a flourish from an intentionally uncounted character, or rule out another segmentation error. The date, purpose and author of the marks are unknown. They might come from a later decipherer.

With M and the seven proposed choices, the reading is “brought OUT [?A] [?CARLOAD] [?OF] PRIVATE FREIGHT FOR MR GOODMAN”. Keep this as Kovacs's proposal. The two possible I forms have distinct hooks at the left and separate upper loops, unlike the simpler I forms in groups 9 and 10. C at both places gives CARLOUD IF. The ledger's GAVEFIE yields CJRLOAD without repair. The three Ws resemble group 2's suggested W, itself conjectural. The Ts resemble F/J. Comparisons with clear M in Maury, Mobile and Mr do not settle the trailing loop. Frame 0077 has a different style of capitals. No new blind certification is claimed. The proposed reading is internally convincing, with unresolved signs.

### 11 April lower, same page

The new key RALLY TO THE FRONT is Beling's. With the maintainer's T and Q retained at 20 and 77 and the other adopted letters, the output contains WIVL and CLOQK. WILL needs J and CLOCK needs C. The M at the fold is still uncertain. Retain the filed 21/23. In a temporary copy I reran the November verification with the system dictionary. Both result files match byte for byte. Both helpers score 11/22 or 12/25 and miss the frozen thresholds 15 and 17. The 22-group controls score at most 5. This verifies the reported test including its failure.

### A further boundary check, vol. 196 frame 0022

The clear “of” after “sale” has a dark irregular stroke crossing the word. A correction is plausible. FNDIMBCA gives OF COTTON exactly at 142. Later the apparent clear “can” shows no comparable crossing, following TSNKWOWTV → COUTONCAN at 169. Keep the second repetition in the transcript and distinguish the normalized print. The dating conflict remains.
