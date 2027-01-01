# cameron1876sc/addition_2026-12-31: Gov. D. H. Chamberlain to Sec. of War J. D. Cameron and Sen. J. J. Patterson, Columbia, S.C., 1 December 1876 (Library of Congress, James A. Garfield Papers, mss219560409, pp. 73, 75, 76, 77)

Status: read (53 of 56 cipher words, 94.6%, and 276 of 279 cipher letters, 98.9%, decoded mechanically with zero smoothing; 52 of 56 words, 92.9%, and 275 of 279 letters, 98.6%, from the blind second reader's first-choice shapes alone; three single-letter clerk scribal slips in the ink — `ocvu -> fotr -> [four]` on p. 73, and `yrddn -> hurrd -> [hurry]` and `qclk -> weag -> [weak]` on p. 76 — each counted as 1 hole; all four texts meet the repository read bar, with the 15-word p. 76 telegram meeting the short-text floor of at most 2 holes in under 40 words).

Consolidation note: all four telegrams use the exact monoalphabetic substitution table of `targets/cameron1876sc` (25 November 1876, NARA RG 107 M473 roll 94, frame 0753), expanding the known table from 21 to 24 of 26 pairs (`i -> v`, `m -> j`, `w -> q` newly attested) and demonstrating from p. 76 that the key card was a two-column lookup sheet that Chamberlain's clerk enciphered in reverse (`Col B -> Col A`) at 11:15 A.M.

## The documents

Library of Congress, Manuscript Division, James A. Garfield Papers, Series 17 (Miscellany, 1849–1881), Subseries 17K (*Telegrams, Dispatches and Codebook, 1876–1879; Election of 1876; Telegraph Dispatches*), `mss219560409`, pp. 73, 75, 76, and 77 (public-domain IIIF scans retrieved from `tile.loc.gov`; linked with SHA-256 checksums and pixel dimensions in `sources.tsv` and not included here). Page 74 of `mss219560409` is a duplicate microfilm exposure of p. 73. Other pages checked in the volume yielded nothing further in this key.

All four items are Western Union Telegraph Company sending blanks headed `Columbia S.C. Dec. 1 1876` and signed in clear text `D. H. Chamberlain`:

1. **`chamberlain-1876-12-01-cameron` (p. 73; duplicate frame p. 74):** Marked `23 W` at upper left (25 cipher words, 135 cipher letters, 22 distinct cipher letters; forward direction), addressed `To Hon. J. D. Cameron, Sec'y of War, Washington D.C.`. Written in dark cursive ink with word commas/periods and two struck-through false starts.
2. **`chamberlain-1876-12-01-patterson-1` (p. 75):** Marked `10 W` at upper left (11 cipher words, 51 cipher letters, 18 distinct cipher letters; forward direction), addressed `To Hon. J. J. Patterson, U.S. Senator, Washington D.C.`. Includes one struck-through false start on line 1.
3. **`chamberlain-1876-12-01-patterson-2` (p. 76):** Timed `11.15 A.M.` at upper left (15 cipher words, 72 cipher letters, 19 distinct cipher letters; **inverse direction**), addressed `To Hon. J. J. Patterson, U.S. Senator, Washington D.C.`. Words are hyphen-separated (`-`); one extra trailing letter after `byvgke` is struck through in ink.
4. **`chamberlain-1876-12-01-patterson-3` (p. 77):** Marked `21 Paid` at lower left (5 cipher words, 21 cipher letters, 13 distinct cipher letters; forward direction), addressed `To Hon. J. J. Patterson, U.S. Senator, Washington D.C.`.

No period decipherment or interlinear gloss appears on any of the four manuscript blanks.

## How the cipher works

All four telegrams use the exact two-column monoalphabetic substitution table of `targets/cameron1876sc/key.tsv` (`key.tsv`, Col A plain <-> Col B cipher), with word divisions and punctuation preserved:

- **Forward direction (pp. 73, 75, 77, matching `cameron1876sc`):** Plaintext letters are looked up in Column A and written as Column B (`a -> p`, `b -> t`, `c -> e`, `d -> r`, `e -> s`, `f -> o`, `g -> n`, `h -> k`, `i -> l`, `j -> m`, `k -> g`, `l -> a`, `m -> b`, `n -> d`, `o -> c`, `p -> f`, `q -> w`, `r -> u`, `s -> x`, `t -> v`, `u -> z`, `v -> i`, `w -> y`, `y -> h`); decryption reads Column B back to Column A as listed in `key.tsv`.
- **Inverse direction (p. 76, 11:15 A.M.):** Chamberlain's clerk read the same two-column table backward (`Col B -> Col A`), so decryption applies the exact inverse (`Col A -> Col B`). Every overlapping letter obeys the exact inverse bijection with zero conflicts.

Worked forward line (p. 75, line 1: `Ykpv, Rcsx, vpovx, Rsxfpvek,`):
- `Y -> W`, `k -> h`, `p -> a`, `v -> t` gives `What,`
- `R -> D`, `c -> o`, `s -> e`, `x -> s` gives `Does,`
- `v -> t`, `p -> a`, `o -> f`, `v -> t`, `x -> s` gives `tafts,`
- `R -> D`, `s -> e`, `x -> s`, `f -> p`, `p -> a`, `v -> t`, `e -> c`, `k -> h` gives `Despatch,`

Worked inverse line (p. 76, line 1: `Ncealboy- dcocvtcn- yrddn-`):
- `N -> D`, `c -> e`, `e -> s`, `a -> p`, `l -> a`, `b -> t`, `o -> c`, `y -> h` gives `Despatch-`
- `d -> r`, `c -> e`, `o -> c`, `c -> e`, `v -> i`, `t -> v`, `c -> e`, `n -> d` gives `received-`
- `y -> h`, `r -> u`, `d -> r`, `d -> r`, `n -> d` gives `hurrd-` (`[Hurry]`, single-letter clerk slip `n` for `w`)

These four telegrams newly attest three pairs that were absent from `cameron1876sc`:
- **`i -> v`** (3 times forward on p. 73: `icvs = vote`, `kpis = have`, `xpis = save`; 7 times inverse across 6 words on p. 76: `dcocvtcn = received`, `byvgke = things`, `pdvcgne = friends`, `lgsvfre = anxious`, `ve = is`, `bvjvn = timid` [twice]).
- **`w -> q`** (once forward on p. 75: `wzleg = quick`; once inverse on p. 76: `qclk = weag -> [weak]`).
- **`m -> j`** (twice inverse on p. 76: `efjc = some`, `bvjvn = timid`, fixing `Col A j <-> Col B m`).

They also corroborate all three singletons of `cameron1876sc`: `n -> g` (3 forward: `papubldn = alarming`, `dcvkldn = nothing`, `ulnkv = right`; 4 inverse on p. 76: `byvgke = things`, `pdvcgne = friends`, `lgsvfre = anxious`, `lgn = and`), `f -> p` (5 forward and 1 inverse on p. 76: `pdvcgne = friends`), and `g -> k` (3 forward and 3 inverse on p. 76: `byvgke = things`, `Drkcd = Ruger`, and clerk slip `qclk = weag`). Only two pairs remain unattested (`Col B {j, q} <-> Col A {x, z}`).

`python3 decode.py --check` applies `key.tsv` mechanically (forward to pp. 73, 75, 77; inverse to p. 76) and reproduces `decryption.txt`. `python3 derive_key.py --check` recovers all 24 attested pairs blind from `transcription.txt` alone under `en-modern` (`order=4`, `spaces=True`, joint score `-1.9200` nats/char, 24/24 agreement). `python3 control.py` tests the single 24-letter bijection jointly across all four telegrams against 25 Caesar shifts (beats `25/25`, max `-8.1032`) and 1,000 random bijections (mean `-9.0110 +/- 0.4892`, max `-7.3479`, `z = 14.50`, `0/1000` beats). Statistical validation (`docs/_validate.py`) on the 207 forward tokens (`validation.tsv`, 23 types, 0.0 polyphony) passes (`-2.224` vs random `-7.658`, `z = 8.7`; shuffled refit `-4.334`, `z = 15.3`).

## What was happening

On Friday, 1 December 1876, the dual-legislature crisis in Columbia, South Carolina, reached a flashpoint. Following the disputed 7 November election, both Republican incumbent Governor Daniel H. Chamberlain and Democratic challenger Wade Hampton III claimed victory, and South Carolina's seven electoral votes were crucial to the contested Rutherford B. Hayes vs. Samuel J. Tilden presidential count. After the State Board of Canvassers excluded Edgefield and Laurens counties, rival Republican and Democratic assemblies simultaneously claimed the South Carolina House of Representatives: Republicans organized under Speaker E. W. M. Mackey (`"Have Mackey sustained"`), while Democrats under Speaker W. H. Wallace forced entry into the State House chamber on 30 November and refused to leave (Walter Allen, *Governor Chamberlain's Administration in South Carolina*, 1888).

Federal troops in Columbia under Brig. Gen. Thomas H. Ruger had been instructed by Washington not to decide rival legislative titles by military force, and Attorney General Alphonso Taft had wired narrow legal guidance on the limits of federal intervention. Chamberlain's four 1 December cipher telegrams capture the hour-by-hour panic inside the Columbia executive office: asking Senator John J. Patterson in Washington `"What does Taft's despatch mean? We cannot stand it. Answer quick."` (p. 75); warning Secretary of War J. D. Cameron that `"Hayes vote will be lost unless help comes within twenty [four] hours. Have Mackey sustained; nothing else will save us"` (p. 73); acknowledging a reply at 11:15 A.M. while complaining that `"Our friends are anxious and some [weak]. Ruger is timid."` (p. 76); and finally wiring `"Thanks. Hurry up. All right."` (p. 77). The originals were later gathered into Rep. James A. Garfield's 1876 election papers (Subseries 17K) during the 1878–1879 congressional investigations into election telegrams.

## Transcription doubts

Two separate visual transcriptions were made from 1-bit black-and-white horizontal line strips of the full-resolution LOC scans; the second reader worked blind, without knowledge of the key, dates, or correspondents, and recorded every letterform allowed by the ink (`work/readers.tsv`). Image-only count from the blind reader's first-choice shapes alone: 52 of 56 cipher words (92.9%) and 275 of 279 cipher letters (98.6%). Settling the one overlap-obscured shape (`lgsvfre` pos 6) under the separately established key brings the strict mechanical count to 53 of 56 words (94.6%) and 276 of 279 letters (98.9%), with all three clerk slips counted as holes.

- `r` in `lgsvfre-` (p. 76, L3.W09, pos 6) - read: `r` (`anxious`); checked: image, decode, transcription; Pass 1 read `r` while the blind reader read `v` (`lgsvfve-`) because the long descending tail of `y` from `byvgke` on the line above cuts straight across the left shoulder of the letter; zoomed crop shows `{r, v}` are both visually allowed, and the separately established inverse key (`r -> u` vs `v -> i`) gives `anxious` over `anxiis`
- `v` in `ocvu,` (p. 73, L3.W13, pos 3) - read: `v` (`fotr -> [four]`, clerk slip counted as 1 hole); checked: image, decode, transcription; both readers confirm an open V-shape with no descending `z` loop (contrast `z` in `kczux,` immediately to its right); kept verbatim as `ocvu` and marked `[four]` in `reading.md`
- `n` in `yrddn-` (p. 76, L1.W03, pos 5) - read: `n` (`hurrd -> [hurry]`, clerk slip counted as 1 hole); checked: image, decode, transcription; both readers confirm two rounded arches matching `n` in `dcocvtcn-` and `pdvcgne-` rather than `w`; kept verbatim as `yrddn` and marked `[Hurry]` in `reading.md`
- `k` in `qclk-` (p. 76, L3.W12, pos 4) - read: `k` (`weag -> [weak]`, clerk slip counted as 1 hole); checked: image, decode, transcription; both readers confirm the hand's print `K` glyph matching `Drkcd-` immediately to its right rather than `h`; kept verbatim as `qclk` and marked `[weak]` in `reading.md`
- `v` in `icvs.` (p. 73, L2.W04, pos 3), `d`/`n` in `dcvkldn,` (p. 73, L4.W18, pos 1 and 7), `v` in `fpvv=` (p. 73, L5.W24, pos 4), `o` in `vpovx,` (p. 75, L1.W03, pos 3), `N`/`o` in `Ncealboy-` (p. 76, L1.W01, pos 1 and 7), and `l` in `ldc-` (p. 76, L2.W08, pos 1) - read: `v`, `d`/`n`, `v`, `o`, `N`/`o`, `l`; checked: image, decode, transcription; in every case the blind reader's first choice matches Pass 1 and the key (minor visual alternatives noted in `work/readers.tsv`)

## Remaining gaps

- **Clerk scribal slip on p. 73 (`ocvu` -> `fotr` -> `[four]`)** - blocker: needs-physical-access; both readers confirm `ocvu` in the ink on the sending blank (missing `z` descender); counted honestly as 1 hole (24/25 = 96.0% exact on p. 73); a received War Department clear copy in NARA or Cameron papers would be needed to confirm whether the slip was corrected on receipt.
- **Two clerk scribal slips on p. 76 (`yrddn` -> `hurrd` -> `[hurry]` and `qclk` -> `weag` -> `[weak]`)** - blocker: needs-physical-access; both readers confirm `yrddn` and `qclk` in the ink on the sending blank (in addition to the clerk inverting the two-column key sheet for this entire 11:15 A.M. telegram); both are counted honestly as holes (13/15 = 86.7% exact on p. 76, meeting the short-text floor of at most 2 holes in fewer than 40 cipher words); Patterson's received copy would be needed to verify the clear wording on receipt.
- **Two remaining unattested alphabet pairs (`Col B {j, q} <-> Col A {x, z}`)** - blocker: too-short; neither pair occurs across the 25 November and 1 December 1876 telegrams (24 of 26 pairs now attested); another message in the same key containing plaintext `x`/`z` (forward) or `j`/`q` (inverse) is needed to fix the final two pairs.

## Prior art

- **Page 73 (`chamberlain-1876-12-01-cameron`):** A prior reading of this telegram was printed in February 1879 during the Potter Committee investigation of 1876 election telegrams — e.g., *Bellefonte Centre Democrat* (Bellefonte, Pennsylvania), 27 February 1879, p. 4, which quotes `"Gov. Chamberlain at Columbia telegraphed to... J. Donald Cameron at Washington: 'situation alarming Hayes vote will be lost unless help comes within twenty-four hours have Mackey sustained nothing else will save...'"` and adds `"there were more dispatches from the same... calling for help and urging hurry"`. That 1879 newspaper printing was found only during post-decipherment prior-art checks and was not used to transcribe or decode the manuscript; our work adds the LOC manuscript transcription, the three closing words (`"See Pattersons despatches"`), documentation of the `ocvu` clerk slip, and the link to the `cameron1876sc` key table.
- **Pages 75, 76, and 77 (`chamberlain-1876-12-01-patterson-1/2/3`):** Checked *The Cipher Dispatches* (New-York Tribune Extra No. 44, 1879; Internet Archive `cipherdispatches01reid`, 0 hits), Walter Allen (1888), and web/newspaper searches for the cipher groups and decoded phrases (`"What does Taft's despatch mean"`, `"Ruger is timid"`, `"friends are anxious and some weak"`, `"Thanks hurry up all right"`): no verbatim prior reading was found, though the 27 February 1879 *Centre Democrat* summarized unnamed companion dispatches as `"calling for help and urging hurry"`, and the full printed Potter Committee testimony (45th Congress, 3rd Session, House Mis. Doc. 31, 1879) was not searchable in full online. No prior reading was found; we welcome corrections if an earlier reading is known.

## Provenance and licence

Contributed by Andrew Beling, with AI agents, 31 December 2026, CC BY 4.0. Transcriptions, key verification, and controls were performed by AI agents (using `decode.py`, `derive_key.py`, `control.py`, and `docs/_replay.py`). No person has compared the transcriptions against the Library of Congress scans yet.
