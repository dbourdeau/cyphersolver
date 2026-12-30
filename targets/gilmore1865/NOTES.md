# gilmore1865: E. D. Townsend to Maj. Gen. Q. A. Gillmore, 16 June 1865 (Union Cipher Book No. 2, NARA M504 roll 362)

Status: read (71 of 71 cipher words placed in the Book No. 2 route grid or identified as column blind/filler words, with all 18 Book No. 2 code-word occurrences resolved across 16 distinct code words / 15 distinct meanings; 68 of 71 = 95.8% from blind first-choice ink shapes alone before resolving three ambiguous code words by Book No. 2).

## The document

This folder holds one unglossed Union Military Telegraph route-cipher telegram preserved on National Archives microfilm publication M504 (*Telegrams Collected by the Office of the Secretary of War, Unbound, 1860-1870*, RG 107), roll 362, NAID 295631158, frame 0964 (digital object 295632122; microfilm stamp `0950`). It is written on a printed `United States Military Telegraph. HEAD QUARTERS.` form addressed to `Capt J. R. Gilmore Hilton Head -` (with header `Rose`, `Di. 15 - 1865`, bottom-left word count `74 wds`, and signature `T. T. Eckert` for transmission). No clear-text translation accompanies the sheet on M504 roll 362.

## How the cipher works

The message uses **Union Military Telegraph Cipher Book No. 2** (Huntington Library, Thomas T. Eckert Papers, `mssEC 47`), a whole-word column route transposition combined with a printed codebook of arbitrary substitute words for officers, places, dates, times, punctuation, and military terms.

Two opening indicator words specify the grid and route:
- `Volunteers` (`mssEC 47`, p. 8, image 562: `8 Volunteers Columns`) selects the **8-column route** printed on `mssEC 47`, p. 7 (image 561): **up 6, down 7, up 2, down 1, up 8, down 5, up 3, down 4**.
- `plenty` (`mssEC 47`, p. 7, image 561: `Plenty | 8 | Punish`) specifies **8 lines** (rows).

After writing the message left to right across an 8 x 8 grid (with 16 distinct Book No. 2 code words substituted across 18 occurrences: `shark` x2, `yacht` x2, plus 14 singletons, yielding 15 distinct meanings because `tulip` and `yacht` are homophones for `Period`), the sender transmitted each column in the p. 7 route order, appending a meaningless check (blind) word at the end of transmitted columns (`town`, `maria`, `quick`, `face`, `from`, `saw`, `house`). Three small sheet irregularities are visible directly in the ink:
1. In transmitted column 2 (grid col 7 down), the message ends at row 8 col 6 (`Bargain` = `Adjutant General`); the clerk filled row 8 col 7 with an interlinear idle word (`govia`, written above a cancelled word) and moved directly to column 3 (`yawl`) without an extra ninth blind word.
2. In transmitted column 4 (grid col 1 down), the word in row 7 col 1 (between `W.` and `receipt`, line 7) was smudged and struck through in ink, reducing the uncancelled body count to 71 (while 2 indicators + 71 uncancelled words + 1 cancelled word equals the clerk's `74 wds` count at bottom left).
3. In transmitted column 6 (grid col 5 down), the clerk wrote `&` before `richard` in row 3 col 5 (`and & richard`).

Two clear proper names in the message coincide with Book No. 2 code words and are read literally from context: `Taylor` (Fort Taylor at Key West, rather than Book No. 2 `Outpost`) and `Richard` (Richard S. McCulloh, rather than Book No. 2 `Embark-ed-ing`).

An unbiased statistical control (`control.py`) compares the Book No. 2 p. 7 route against 1,000 random 8-column orders and up/down directions on the exact same eight chunks using the repository's external English models (`lang/corpora/en-gutenberg.txt` cross-cell word bigrams: z = +1.79, 27/1000 random routes higher; `lang/lm.py` `en-modern` character 5-gram with spaces: z = +2.33, 7/1000 random routes higher). The contemporary printed key (`mssEC 47`, pp. 1, 7-8, 11-26) supplies the exact route, line count, and all 18 code-word occurrences (16 distinct code words) directly from the codebook, separate from the telegram.

## What was happening

Decoded (`reading/362-0964.md`), Assistant Adjutant General Edward D. Townsend wires Maj. Gen. Quincy A. Gillmore (commanding the Department of the South at Hilton Head) at 1:00 p.m. on 16 June 1865:

> Washington, 1 p.m., June 16, for Gillmore. General Newton reports from Key West that he has Thomas A. Harris and Richard S. McCulloh confined in Fort Taylor. The President of the U.S. directs that they be sent in I-R-O-N-S to this city. Forward this to General Newton and acknowledge its receipt. Signed E. D. Townsend, Asst. Adjutant General.

The historical details match post-surrender records from May-June 1865. Following the collapse of the Confederacy, former Confederate Congressman and Missouri State Guard Brig. Gen. Thomas A. Harris and Confederate scientific/incendiary-warfare advisor Prof. Richard Sears McCulloh attempted to flee to Cuba by boat from southern Florida, were captured near Cape Sable, and were detained at Fort Taylor under Maj. Gen. John Newton (commanding the District of Key West and the Tortugas) before transfer north. As was customary in Union cipher practice for sensitive terms not in the codebook, the clerk broke `McCulloh` phonetically across two cells (`mack cloak`), split `acknowledge` (`act knowledge`), and spelled `I-R-O-N-S` one letter per cell across five consecutive grid positions (`I`, `R.`, `D.` [for `O.`], `W.` [for `N.`], `S.`).

## Transcription doubts

Two separate visual transcriptions were made from the NARA scan (first by the main agent, second strictly blind without any codebook or cipher assumptions; recorded in `work/readers.tsv`). The blind reader separately caught three Book No. 2 code words missed on the first pass (`yawl` = `Signed`, `watsons` = `Reports`, `shark` = `General`). Every ink ambiguity and clerk/telegraphic slip is listed below:

- `yacht` (L1 W5) - read: `yacht` (`Period`); checked: image, decode, transcription; initial letter curves like `y` or `z` (`{yacht|zacht}`), confirmed by Book No. 2 p. 25 `Yacht = Period`.
- `govia` (L4 W4) - read: `govia` (idle filler at R8 C7); checked: image, decode, transcription; interlinear replacement written above a heavily crossed-out word (`{govia|goria}`), standing after the signature at R8 C7.
- `yawl` (L4 W5) - read: `yawl` (`Signed`); checked: image, decode, transcription; initial resembles `y`/`z`/`g` and third letter `w`/`u` (`{yawl|yaul|zawl|zaul|gawl|gaul}`), pencil-underlined by the 1865 operator as column 3 start; blind reader gave `yawl` first choice, confirmed by Book No. 2 p. 25 `Yawl = Signed` directly before `E. D. Townsend`.
- `handah` (L6 W2) - read: `handah` (`1. P.M.`, clerk spelling of `Hannah`); checked: image, decode, transcription; fourth letter heavily overwritten in ink (`{handah|haudah|hannah|handeah}`), confirmed by Book No. 2 p. 1 `Hannah = 1. P.M.`.
- `confirmed` (L7 W2) - read: `confirmed` (clerk slip for `confined`); checked: image, decode, transcription; ink clearly shows `confirmed`, read as `confined` in `confined in Fort Taylor`.
- `W.` (L7 W4) - read: `W.` (overwritten initial for `N.` in `I R O N S`); checked: image, decode, transcription; heavily overwritten capital initial (`{W.|M.|N.|Mr.}`) occupying the fourth letter of `I-R-O-N-S`.
- cancelled word (L7 after `W.`) - read: `[cancelled]` (R7 C1); checked: image, decode, transcription; smudged and struck through in ink (visually resembling `Prophet`/`Prospect`), omitted from uncancelled body count.
- `ot` (L8 W3) - read: `ot` (idle filler at R8 C8); checked: image, decode, transcription; pencil-underlined oval plus crossed `t` (`{ot|at|et|it|st}`), standing after `govia` at R8 C8.
- `is` (L8 W4) - read: `is` (clerk slip for `its`); checked: image, decode, transcription; ink clearly shows `is`, read as `its` in `acknowledge its receipt`.
- `D.` (L9 W1) - read: `D.` (clerk/Morse slip for `O.` in `I R O N S`); checked: image, decode, transcription; ink clearly shows `D.`, standing as the third letter of `I-R-O-N-S`.
- `cloak` (L9 W3) - read: `cloak` (second half of phonetic `mack cloak` = `McCulloh`); checked: image, decode, transcription; overwritten letter between `o` and `k` (`{cloak|clock}`).
- `ed.` (L12 W2) - read: `ed.` (`E. D.`); checked: image, decode, transcription; tall narrow initial loop (`{ed.|Ed.|ld.|bd.}`) immediately preceding `townsend` (`E. D. Townsend`).
- `saco` (L13 W1) - read: `saco` (`Fort`); checked: image, decode, transcription; open-topped final `o` (`{saco|sacv|sacr|saer|saeo}`), blind reader gave `saco` first choice, confirmed by Book No. 2 p. 21 `Saco = Fort` (`Fort Taylor`).

Counting strictly from blind first-choice ink shapes alone (treating `yawl`, `handah`, and `saco` as requiring the separately established Book No. 2 table to disambiguate), 68 of 71 cipher words (95.8%) are read directly from the image; with the Book No. 2 key resolving those three shapes, all 71 of 71 cipher words (100.0%) are read.

## Remaining gaps

- **Cancelled word at row 7 col 1 (line 7, after `W.`):** smudged and struck through on the M504 sheet (`Prophet`/`Prospect`?); blocker: `illegible` (cancelled by the 1865 clerk). Checking the sending-office coded ledger copy in Huntington Library `mssEC 19`, p. 357 (cited under `## Not taken` in `targets/eckertsent1864/NOTES.md`), or a fair deciphered copy in the Hilton Head receiving files or Adjutant General's Office letterbook, would show whether any noun stood between `Forward this` and `to General Newton`.
- **Clerk/telegraphic slips (`confirmed` for `confined`, `D.` and `W.` for `O.` and `N.` in `I-R-O-N-S`, `is` for `its`, and header date `15` vs body date `June 16`):** blocker: `needs-physical-access`. Checking the sending-office coded ledger copy in Huntington Library `mssEC 19`, p. 357, or the Hilton Head received decipherment (not filed on M504 roll 362), would confirm the original wording and exact dispatch date.

## Prior art

No prior printed clear text or packaged decipherment of this telegram was found. In this repository, `targets/eckertsent1864/NOTES.md` (lines 49 and 153) cites the sending-office coded copy in Huntington Library `mssEC 19`, p. 357 (`"The Barnard directs"`, listed under `## Not taken`: *"seen in the volunteers' text only and not read here"* — *"16 June 1865, McCulloh and Thomas A. Harris to be sent to Washington in irons"*); it was not decoded or packaged in `eckertsent1864`, and this folder presents the full routed receiving-office NARA M504 cipher sheet rather than a duplicate target. Searches of *The War of the Rebellion: A Compilation of the Official Records of the Union and Confederate Armies* (Series I, Vols. 47/3, 49/1, 49/2; Series II, Vol. 8) and web sources for Townsend, Gillmore, Newton, Thomas A. Harris, Richard S. McCulloh, and Fort Taylor returned historical accounts of Harris and McCulloh's capture at Cape Sable in May 1865, but no printed text of this 16 June 1865 telegram. We welcome corrections if an earlier reading is known.

## Provenance and licence

The telegram scan is a public-domain US federal record from NARA RG 107, M504 roll 362 (`NAID 295631158`, frame 0964; `sources.tsv`). Union Cipher Book No. 2 (`mssEC 47`) is held by the Huntington Library, San Marino, California, and is used via the repository's vocabulary table (`targets/eckert1862/addition_2026-12-23/entree/key_book2_mssEC47.tsv`) and reference inspection of Huntington IIIF images 561-562 (pp. 7-8; not redistributed here). Andrew Beling set the research scope; AI agents located the unglossed M504 telegram, produced two separate visual transcriptions (the second blind), matched it to Book No. 2, and ran the route permutation controls. No person has checked the transcription against the scan yet.
