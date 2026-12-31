# reynolds1877: Rear Admiral William Reynolds to Secretary of the Navy, Bangkok, 31 January 1877 (Bureau of Navigation 1873 period-4 Vigenere cipher)

Status: read in part (strict exact count: 15 of 26 plaintext words = 57.7%, 11 holes, where every word containing a bracketed telegraphic transmission slip or left binding-gutter clip counts as a hole; 156 of 173 units = 90.2% exact in `docs/_replay.py`, 0 unmarked diffs. Secondary count: 26 of 26 words understood — the sense of the entire sentence is unambiguous once the 9 telegraphic slips at G02, G03, G05, G06, G09, G22, G24, G25, G31 and 2 gutter-clipped letters at G19, G24 are restored in brackets. Across the 32 intact-length cipher groups, 149 of 157 visible letters = 94.9% decode directly after reconciling 3 blind-listed cursive alternatives, 146 of 157 = 93.0% on blind primary shapes alone; across all 35 received groups, 154 of 171 visible letters = 90.1% match at fixed 5-letter group phase).

## The document

This folder holds one undeciphered U.S. Navy cipher cable preserved in National Archives Record Group 45, microfilm publication M89 (*Letters Received by the Secretary of the Navy from Commanding Officers of Squadrons*, roll 263, Asiatic Squadron, Vol. 270, Jan. 1 - Dec. 28, 1877), NAID 312053890, frames 0061 (`objectId 312053951`, page 1: G01-G28) and 0060 (`objectId 312053950`, page 2: G29-G35). Written on two Western Union Telegraph Company Atlantic Cable Message blanks addressed `To Secretary Navy / Received at Washn D C / Feby 1877`, the message opens with the plaintext reference `Cypher Letter bureau Navigation december [2]2. 1873`, followed by 35 cipher groups, and closes `From Bangkok / Siam January 31 1877 / Reynolds.` (Rear Admiral William Reynolds, commanding the U.S. Naval Force on the Asiatic Station aboard USS *Tennessee*). The telegraph clerk's tally on page 2 records `17 W. / [3]5 Gps / [1]73 Letters / 52 Chgble Singapore Govt Cypher` (matching our 171 visible letters plus 2 initial letters cut off by the bound volume's left binding gutter at G19 and G24).

A Navy Department endorsement stamped `RECEIVED FEB 26 1877 SEC. OFFICE` on frame 0061 reads: `Write to Reynolds that the Dept was unable to decipher his telegram from Bangkok / DONE 27 Feb 77`. In Despatch No. 34 (Yokohama, 20 April 1877, frame 0149, `objectId 312054039`), Reynolds formally acknowledged the Department's 27 February letter informing him that it had been unable to decipher his 31 January Bangkok cipher telegram.

## How the cipher works

The message uses a standard 26-letter A-Z **period-4 Vigenere** cipher (`C = (P + K) mod 26`, `P = (C - K) mod 26`) with the 4-letter keyword **`EVOJ`** (`JOVE` spelled backward; shift vector `[4, 21, 14, 9]`). Reynolds encrypted 174 plaintext letters continuously under `EVOJ` and then partitioned the ciphertext into 34 five-letter transmission groups plus a 4-letter closing group (`G35`, `HRSI -> TION`), so group `g` (0-indexed) always begins at key phase `(5 * g) mod 4`:

```
G01 (phase 0):  C = G  J  B  B  Y    (6, 9, 1, 1, 24)
                K = E  V  O  J  E    (4, 21, 14, 9, 4)
                P = C  O  N  S  U    (2, 14, 13, 18, 20)

G10 (phase 1):  C = B  C  E  I  M    (1, 2, 4, 8, 12)
                K = V  O  J  E  V    (21, 14, 9, 4, 21)
                P = G  O  V  E  R    (6, 14, 21, 4, 17)
```

Because telegraphic relay from Singapore to Washington dropped one letter in G03 (`Grhn`, 4 letters for `GREHS`), dropped one letter in G22 (`Vtem`, 4 letters for `VTCIM`), and inserted one letter while garbling G25 (`Ejlgun`, 6 letters for `EOQNR`), applying `EVOJ` continuously across group boundaries immediately shifts out of phase at G03 and produces unreadable output (`-10.1883`/char on `en-modern` order 4, indistinguishable from random keys at `-10.0711 +/- 0.4487`/char). That phase break explains why the Navy Department clerks could not decipher the telegram in February 1877 even though they held the Bureau of Navigation's December 1873 cipher instructions.

When each group is kept at its fixed 5-letter transmission phase `(5 * g + j) mod 4`, the period-4 Index of Coincidence on the intact groups spikes cleanly to `0.0800` (vs `0.0472` at period 1, `0.0443` at period 3, `0.0464` at period 5, and `0.0668` at harmonic period 8). Pure ciphertext-only recovery in `control.py` using only the repository's external English 4-gram model (`lang/lm.py`, `en-modern`, order 4) uniquely recovers **`EVOJ`** (`[4, 21, 14, 9]`) on both the reconciled transcription (`-4.3635`/char; runner-up `GVOF` at `-7.1617`/char; `z = +12.72`, `0/1000` random keys exceed) and the raw blind primary transcription (`-4.6755`/char; runner-up `EFOJ` at `-7.2703`/char; `z = +11.88`, `0/1000` random keys exceed).

## What was happening

Decoded (`reading/bangkok-1877-01-31.md`), Rear Admiral Reynolds cables Secretary of the Navy George M. Robeson from Bangkok (relayed from Singapore on 5 February 1877) in the final month of the Grant Administration:

> Consul says Siamese Government has not received from Government United States acknowledgment of acceptance of collection after exhibition at Centennial nor acknowledgment of acceptance for exhibition.

Siam had sent a large collection of Siamese artifacts and natural products to the 1876 Centennial International Exhibition in Philadelphia, intending to present the collection to the United States after the exhibition closed. While visiting Bangkok aboard USS *Tennessee*, U.S. Consul David B. Sickels told Reynolds that the Siamese Government had still received neither an acknowledgment of its collection for exhibition nor an acknowledgment of its post-exhibition gift. Reynolds's follow-up mail Despatch No. 12 (USS *Tennessee*, Singapore, 5 February 1877, received 24 March 1877, NAID 312053890, frames 0096-0097) corroborates the exact diplomatic episode in prose, noting that he had telegraphed the Department in cipher on arriving at Singapore in case the outgoing Administration wished to act before leaving office.

## Transcription doubts

Two separate visual transcriptions were produced from the NARA scans (first by the main agent, second strictly blind without any key, period, or plaintext context; recorded in `work/readers.tsv`). On the 32 intact-length groups (157 visible letters plus 2 gutter-clipped initial letters at G19 and G24), 146 of 157 visible letters (93.0%) decode directly on the blind reader's first-choice shapes alone; reconciling 3 cursive alternatives explicitly listed by the blind reader before decoding (`G08 u/n -> n`, `G21 Y/y/g -> G`, `G27 Q/O/A/U -> O`, plus `G03 J/G -> G` in shortened 4-letter G03) brings exact letter agreement to 149 of 157 (94.9%) across the intact groups and 154 of 171 (90.1%) across all 35 received groups. Every visual ambiguity, binding-gutter clip, and telegraphic slip is listed below:

- `e` (G02 pos 4, `Ggjen`) - read: `e` (telegraph/clerk slip for `c`, decoding `a` -> `[y]` in `says`); checked: image, decode, transcription; clear open-loop `e` in ink, kept verbatim and bracketed in reading.
- `G` (G03 pos 1, `Grhn`) - read: `G` (`S` in `Siamese`); checked: image, decode, transcription; blind reader gave `J` with alternative `G` (`{J/G}`); key selects `G`.
- `hn` (G03 pos 3-4, `Grhn`) - read: `hn` (4-letter group missing transmitted `e` between `r` and `h`, with final `n` for `s`, decoding `ds` -> `[ame]` in `Siamese`); checked: image, decode, transcription; kept verbatim and bracketed in reading.
- `Ni` (G05 pos 1-2, `Nibvi`) - read: `Ni` (telegraph slip for `IM`, decoding `jn` -> `[er]` in `Government`); checked: image, decode, transcription; left edge of pos 1 touches gutter (`[N/U/M/H]`), kept verbatim as `Ni` and bracketed in reading.
- `g` (G06 pos 3, `Ihgen`) - read: `g` (telegraph/clerk slip for `q`, decoding `x` -> `[h]` in `has`); checked: image, decode, transcription; clear closed-oval `g` in ink, kept verbatim and bracketed in reading.
- `n` (G08 pos 5, `Lidjn`) - read: `n` (`e` in `received`); checked: image, decode, transcription; blind reader gave `u` with cursive alternative `n` (`{u/n}`); key selects `n`.
- `ry` (G09 pos 4-5, `Hafry`) - read: `ry` (telegraph slip for `xq`, decoding `iu` -> `[om]` in `from`); checked: image, decode, transcription; clear `ry` in ink, kept verbatim and bracketed in reading.
- `?` (G19 pos 1, `?lijt`) - read: `?` (initial capital `B` physically cut off by left binding gutter, decoding `?` -> `[n]` in `acceptance`); checked: image, decode, transcription; remaining 4 letters `lijt` decode `ceof` verbatim.
- `G` (G21 pos 1, `Gowxr`) - read: `G` (`c` in `collection`); checked: image, decode, transcription; blind reader gave `Y` with alternative `g` (`{Y/y/g}`); key selects `G`.
- `em` (G22 pos 3-4, `Vtem`) - read: `em` (4-letter group missing transmitted `i` and slipping `c` -> `e`, decoding `vi` -> `[ter]` in `after`); checked: image, decode, transcription; kept verbatim and bracketed in reading.
- `?` (G24 pos 1, `?xdew`) - read: `?` (initial capital `R` physically cut off by left binding gutter, decoding `?` -> `[i]` in `exhibition`); checked: image, decode, transcription.
- `e` (G24 pos 4, `?xdew`) - read: `e` (telegraph/clerk slip for `c`, decoding `q` -> `[o]` in `exhibition`); checked: image, decode, transcription; clear cursive `e` in ink, kept verbatim and bracketed in reading.
- `jlgun` (G25 pos 2-6, `Ejlgun`) - read: `jlgun` (6-letter garbled telegraph group for `EOQNR`, pos 1 `E -> a` exact, pos 2-6 decoding `oxxqs` -> `[t Cen]` in `at Centennial`); checked: image, decode, transcription; kept verbatim and bracketed in reading.
- `O` (G27 pos 1, `Ourjf`) - read: `O` (`a` in `Centennial`); checked: image, decode, transcription; blind reader gave `Q` with alternative `O` (`{Q/O/A/U}`); key selects `O`.
- `k` (G31 pos 4, `Tjgks`) - read: `k` (telegraph/clerk slip for `x`, decoding `p` -> `[c]` in `acceptance`); checked: image, decode, transcription; clear `k` in ink, kept verbatim and bracketed in reading.

## Remaining gaps

- Two initial capital letters lost in the bound volume's left binding gutter (`G19 pos 1`, `G24 pos 1`) - blocker: needs-physical-access; both letters (`B -> n` in `accepta[n]ce`, `R -> i` in `exhib[i]ti[o]n`) are uniquely fixed by context (26 of 26 words understood) but count as holes under the strict word count (15 of 26 = 57.7%); inspecting the physical bound volume in NARA RG 45 or Reynolds's retained Asiatic Squadron letterbook copy would confirm the unclipped left margin.
- Telegraphic transmission slips across nine received groups (`G02`, `G03`, `G05`, `G06`, `G09`, `G22`, `G24`, `G25`, `G31`) - blocker: needs-physical-access; all 26 words are understood in context, but words containing supplied letters count as holes under the strict word count (15 of 26 = 57.7%); locating Reynolds's outgoing cipher draft in the Asiatic Squadron letterbooks or the Singapore telegraph office copy would confirm the exact transmitted 174-letter stream (`GREHS`, `IMBVI`, `VTCIM`, `EOQNR`, etc.).

## Escalation

- [x] siblings: checked neighbouring frames on NARA M89 roll 263 (NAID 312053890), finding Reynolds's prose Despatch No. 12 (frames 0096-0097) and acknowledgment Despatch No. 34 (frame 0149), with no second cipher telegram or duplicate copy of this cable
- [x] clear-pages: checked frame 0061 and frame 0060 endorsements; the Navy Department explicitly recorded that it was unable to decipher the telegram on 27 February 1877
- [x] known-keys: checked repository targets and Bureau of Navigation references; no archival key sheet for `Cypher Letter bureau Navigation december [2]2. 1873` was found online, so the key was recovered ciphertext-only
- [x] print: searched the repository, GitHub, and web sources for Reynolds's 31 January 1877 Bangkok cable, NAID 312053890, and keyword `EVOJ`; no prior decipherment or printed text found
- [x] key-rebuild: standard period-4 Vigenere keyword `EVOJ` (`[4, 21, 14, 9]`) is uniquely recovered (`z = +12.72`, `0/1000` random beats); all 11 remaining word holes are telegraphic transmission errors or binding-gutter clips in the surviving telegram, not missing key values
- [x] retry: every doubtful letter and transmission slip was re-checked against enlarged crops and a blind second-reader transcription (`work/readers.tsv`)

## Prior art

The U.S. Navy Department explicitly failed to decipher this telegram in February 1877 (`fr=0061`: `Write to Reynolds that the Dept was unable to decipher his telegram from Bangkok / DONE 27 Feb 77`; acknowledged by Reynolds in Despatch No. 34, `fr=0149`, 20 April 1877). Reynolds's separate mail Despatch No. 12 (Singapore, 5 February 1877, `NAID 312053890`, frames 0096-0097) summarizes the Siamese Centennial collection issue in prose in different words and confirms that he sent a cipher telegram from Singapore, but neither quotes the telegram's wording, deciphers the ciphertext, nor names the cipher keyword `EVOJ`. Searches of the cyphersolver repository, GitHub, and web sources for Rear Admiral William Reynolds's 31 January 1877 Bangkok cipher cable, NAID 312053890, and keyword `EVOJ` returned no prior decipherment or publication. We welcome corrections if an earlier reading is known.

## Provenance and licence

All scans are public-domain US federal records from NARA Record Group 45 (`sources.tsv`: M89 roll 263, Asiatic Squadron Vol. 270, NAID 312053890, frames 0061, 0060, and 0149). Andrew Beling set the research scope; AI agents located the undeciphered Bangkok cable on NARA M89 roll 263, produced two separate visual transcriptions (the second blind), recovered the period-4 Vigenere keyword `EVOJ` purely ciphertext-only via external LM search, diagnosed the transmission phase breaks that defeated the 1877 Navy Department clerks, and ran the statistical controls. No person has checked the transcription against the scan yet.
