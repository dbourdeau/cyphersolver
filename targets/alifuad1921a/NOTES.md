# Ali Fuad's Moscow telegrams, March-April 1921 (Key A, CAW-WBH I.301.8.658/1; catalogue 6915)

Status: in progress. The Key A table (`key_A.tsv`) is a candidate: every telegram here was used to build it, and no unused Key A sheet is known (CAW 658/1-3 searched). Strict counts: `A-2244` reaches 13 of 16 words exact as received (81.25%); the five longer or noisier intercepts are labelled `decoded, not read` under the strict zero-repair rule, 107 of 281 words = 38.08% overall.

## Summary

Six Ottoman Turkish diplomatic telegrams from the Ankara government's embassy in Moscow (Ambassador Ali Fuad Cebesoy), intercepted by Polish radio intelligence between 24 March and 12 April 1921 and preserved in Central Military Archive (CAW-WBH) file I.301.8.658, part 1 (14 PDF pages across 9 radio-intercept witnesses). They use **Key A** of the embassy's three-digit letter cipher (digits 1-9 only, 0 absent; homophonic substitution over the Ottoman Arabic-script alphabet with explicit word-divider groups), distinct from Key B (`alifuad1921`, February-March 1921).

Combining our independent transcription with yrasool's independent CC BY 4.0 transcription posted on PR #1978 (28 Dec 2026) and aligning the three second receptions (`A-285h` on p. 18 with `6915`, `A-2582a` on p. 60 with `A-2582`, and `A-0411b` on p. 124 with `A-0411a`) yields a settled 52-group Key A table (`key_A.tsv`), a `read in part` text of `A-2244` (13/16 words exact), and partial strict decodings of four longer noisy intercepts (plus the 24-slot unread fragment `A-0325x`).

## Counts (strict zero-repair bracket rule, `replay.py`)

| reading | documents | cipher words | holes | strict read share |
|---|---|---:|---:|---:|
| `reading/6915_A-285h.md` | 6915, A-285h | 105 | 73 | 0.3048 |
| `reading/A-2582_A-2582a.md` | A-2582, A-2582a | 88 | 53 | 0.3977 |
| `reading/A-2244.md` | A-2244 | 16 | 3 | 0.8125 |
| `reading/A-0412.md` | A-0412 | 45 | 25 | 0.4444 |
| `reading/A-0411a_A-0411b.md` | A-0411a, A-0411b | 23 | 16 | 0.3043 |
| `reading/A-0325x.md` | A-0325x | 4 | 4 | 0.0000 |
| all | 9 witnesses (6 telegrams) | 281 | 174 | 0.3808 |

Single-slip repair word counts are omitted from the headline figures: under 200 shuffled keys preserving the 52 key groups and frequencies, dictionary matching with one single-group slip produces more than 10% one-slip matches by chance (10%-25% on fixed runs/spans and 20%-58% when unspaced runs are segmented), so only words exact as received are counted.

## Validation and questioned-value check (`checks/heldout_results.json`)

The 43 core Key A groups were built across earlier December 2026 transcriptions of these sheets (including `A-0412` p. 22, `A-0411a` p. 123, and `6915` p. 56), with a genuine blind holdout on 12 December 2026 where a machine fit trained without either copy of `A-2582` covered 434 of its 545 groups and beat all 2,000 shuffled keys.

On 28 December 2026, after blind scan collation against yrasool's transcription, a frozen split (`checks/key_A_decision.json`) used the decision pages (`6915` pp. 54, 58; `A-2582a` p. 60; `A-2582` pp. 61, 63, 65; `A-2244` p. 74; `A-0412` p. 20; `A-0325x` p. 51) to lock proposals for the **11 previously questioned values** (`793, 136, 314, 724, 657, 687, 571, 673, 832, 835, 671`) before scoring them once on the reserved pages (`A-0412` p. 22, `A-0411a` p. 123, `6915` p. 56) under an Ottoman 4-gram character-and-space model (BOUN treebank + 4 OpenITI books). Because the 43 core values already drew on those pages (e.g., `971=ف` on p. 22 and `739=_` on p. 123), the reserved pages are held out only for the 11 questioned values (the full-key permutation score `-2.8063` vs `0/2,000` random/fixed-space shuffles is an in-sample consistency check for the 43 core groups):

- **Joint replacement test of the 8 promoted questioned values on the reserved pages:** `136, 314, 571, 671, 687, 724, 793, 832` beat **2,000 of 2,000** uniform draws and **2,000 of 2,000** frequency-weighted replacement draws.
- **Promoted (8 of 11 + `348=ظ`):** `832=ه` (rank 1/32, +38.61), `793=_` (rank 1/32, +11.80), `571=ك` (rank 1/32, +9.29), `136=ب` (rank 2/32, +9.56), `687=ش` (rank 2/32, +6.32), `671=ع` (rank 3/32, +9.26), `314=پ` (`ت[و]اپسه` on p. 22 + exact `یاپلمش` on p. 20), `724=چ` (`[چ]یچرینه` on p. 22 + exact `چیقارلمامسی` on p. 74), and `348=ظ` (three independent decision telegrams: `انتظامسزلق`, `منتظر`, `ظنندهیم`, LM rank 3/32, +8.39; also `A-285h` p. 18 `انتظامه`).
- **Excluded from the counted key:** `835` (rejected as a Morse-1 reception slip of `735=ه`: occurs only in telegram 285, scores rank 19/32 on p. 56, and aligns directly against `735` on `6915` pos 367 vs `A-285h` pos 95 in `حكومت ده`), `657` (`ح`) and `673` (`ل`) (singletons), and single-telegram leads (`826`, `356`, `569`, `954`, `412`).

## Collation and second receptions

- **Blind scan collation (`collation_yrasool.tsv`, 62 rows across 6 shared sheets):** 1,691 exact agreements; 53 transcription disagreements/indels and 10 witness-flagged tokens re-read blind on native unwatermarked WBH scans (`pdfimages -j`). Major fixes: split fused `789561 -> 789 561` (`A-0412` p. 22 L5, restoring `موسقووایه` intact) and `934623 -> 934 623` (p. 22 L11); excluded scribbled-out `~???~` (p. 22 L7), bringing `A-0412` to **exactly 270 groups** matching its Polish `270 gr` header; excluded 9 struck-through groups and archive folio `674` on `6915`; excluded 3 struck-through groups and archive folio `679` on `A-2582`; corrected `357`/`35?` to `351` on `A-2582` p. 63 L4; and recovered `354` (`_`) under red crayon on `6915` p. 54 L10 via red-channel extraction.
- **Second receptions (`collation_*.tsv`):** `A-285h` (p. 18) overlaps 238 aligned rows of `6915` (pp. 56-58) and rescues 28 damaged or missing positions; `A-2582a` (p. 60) overlaps 44 positions of `A-2582` (p. 61) and rescues 6 positions (`روسیهدن`, `صوك`); `A-0411b` (p. 124) overlaps 42 full groups of `A-0411a` (p. 123) and rescues 1 damaged group.

## Transcription doubts

- 3?4 / 374 (A-2244, p. 74, row 4 group 7) and 5?3 / 563 (A-0411a, p. 123, tape 5 group 6): yrasool's consensus keeps `3?4` and `5?3` (the two passes differed; see `transcription/yrasool/`). Craig Vander Galien reads 374 and 563. The collated files in `transcription/` follow Craig's readings.
- 471/971 (A-0412, p. 22 L13 slot 138) - read: 471; checked: image, decode, transcription; open V-top and horizontal bar into stem match adjacent 465 on the native scan, though narrow enough that cramped 971 (ف in `س[ف]ا[...]`) cannot be wholly excluded; stays marked in the reading.
- 891/89? (6915, p. 54 L4 slot 37) - read: 891; checked: image, decode, transcription; dot at i-dot height above short vertical tick matches the hand's dotted 1; non-key group (probably slip of 895=ا in unread context).
- 1?3/??3 (6915, p. 54 L6 slot 57) - read: ??3; checked: image, decode, transcription; two operator uncertainty dots before 3 with no i-dot above the first mark; left unread in `با[لخاص]ه`.
- 354/??? (6915, p. 54 L10 slot 107) - read: 354; checked: image, decode, transcription; red-channel image removes red crayon circle and shows clear 354 (`_` after `مناقلات`) under a grey-pencil mark; flagged for human visual confirmation.
- 823/8?3 (6915, p. 58 L16 slot 739) - read: 8?3; checked: image, decode, transcription; overwritten middle digit in closing block after 3050 gr shows both curved base of 2 and crossbar of 7; non-key closing token.
- 834/934 (A-285h, p. 18 L24 slot 240) - read: 834; checked: image, decode, transcription; final group of p. 18 shows two closed loops matching 884 above it with a faint paper stain behind the lower loop; non-key group.

## Remaining gaps

- 678: no value yet (counts in `checks/keya_counts.json`) - blocker: open-codes
- Radio reception errors and non-key groups throughout `6915`, `A-2582`, `A-0412`, `A-0411a`, `A-0411b` and the tail of `A-2244` (11%-20% of full groups are garbled in transmission, predominantly one-digit Morse slips) - blocker: needs-physical-access; only one or two noisy Polish radio copies survive in CAW 658/1, and uncorrupted text exists only in offline Turkish editions or archives (Aslan & Toker 2015, TİTE/ATASE, TNA HW 12).
- Interference outages (`GAP` / `przeszkoda` / `niemożliwy`) and truncated openings/endings across `6915`, `A-2582`, `A-0411a/b`, `A-0412`, `A-2244`, and `A-0325x` - blocker: illegible; never received on the Polish sheets.
- Unresolved rare groups and singletons (`657`, `673`, `826`, `356`, `569`, `954`, `412`) and the 24-slot fragment `A-0325x` - blocker: too-short; too few independent occurrences across distinct telegrams to assign without overfitting.
- Doubtful words (`[?اوچ]`, `[?فاءیقهسی]`, `[?میلیمتره]`, `[?مساعده]`, `[?پك]`, `[?قارشوسنده]`, `[?قسما]`, `[?ساویت]`) - blocker: needs-physical-access; only offline Ankara copies or printed editions can settle them.

## Escalation

- [x] siblings: all 456 pages of CAW I.301.8.658 parts 1-3 were triaged; all 9 Key A witnesses (14 pages) are included and all three second receptions (`A-285h`, `A-2582a`, `A-0411b`) are collated. Not in DECODE.
- [x] clear-pages: every clear routing header, call sign, running count, Polish operator note, Russian mid-message break (p. 54), and signature (`tureckij posol alifuad`, 11 March 1921, no. 285) is transcribed; no Polish decipherment of Key A exists in CAW 658/1-3.
- [x] known-keys: compared Key A with Key B (`alifuad1921`, Feb-Mar 1921) and Key D (July 1921); each uses an independent three-digit homophonic table over digits 1-9 with no digit permutation linking them. No printed key is known (`PRIOR_ART.md`).
- [x] print: searched Google Books Atom feed (17 Turkish/Russian/Polish queries), web sources, TİTE A10 catalogue, *DVP SSSR* IV, Salın (2020), and Cyphersolver vetting records (`PRIOR_ART.md`); offline editions (Aslan & Toker 2015, Cebesoy 1955/2005) and archives (TİTE, ATASE, TNA HW 12) remain inaccessible online.
- [x] key-rebuild: 43 core groups validated prospectively on 12 Dec `A-2582` holdout (0/2,000 shuffles); 28 Dec frozen decision/reserved split tested the 11 questioned values (8 promoted at 0/2,000 uniform and frequency-weighted replacement draws; `835` rejected as a Morse-1 slip of `735`; singletons `657`/`673` excluded) and promoted `348=ظ` across three independent telegrams.
- [x] retry: every disagreement between our transcription and yrasool's CC BY 4.0 transcription was re-read blind on native unwatermarked WBH scans (`collation_yrasool.tsv`), including red-channel crayon removal on p. 54; all three second receptions were aligned position by position; only strict zero-repair word counts are claimed after 200-shuffled-key repair controls.

## Files

- `transcription/yrasool/<doc>_pass1.txt`, `_pass2.txt`, `_consensus.txt`: yrasool's two independent passes and their consensus for 7 of the 9 witnesses (PDF pages on the first line; `*` = the two passes differ, `?` = digit not agreed or not legible), CC BY 4.0. `A-2582a` (p. 60) and `A-0325x` (p. 51) were not transcribed by yrasool.
- `transcription/<doc>.txt`: collated transcriptions of all 9 witnesses (crediting yrasool's CC BY 4.0 sheets on `6915`, `A-285h`, `A-2582`, `A-0412`); `ciphertext/<doc>.txt`: groups only.
- `decryption/<doc>.txt`: `key_A.tsv` applied group by group, unedited.
- `collation_6915_A-285h.tsv`, `collation_A-2582_A-2582a.tsv`, `collation_A-0411a_A-0411b.tsv`: position-by-position second-reception alignments.
- `collation_yrasool.tsv`: blind scan resolution of all 62 disagreements and flags across the 6 shared sheets.
- `reading/<entry>.md`: Reading (Ottoman Arabic script), Transliteration, Translation, and notes.
- `key_A.tsv`: the 52 settled Key A groups with counts, grades, evidence, and mechanically verified examples; `validation.tsv`: every group mapped to its folded Arabic value.
- `replay.py`: adapter for `docs/_replay.py`; run alone it recounts the readings against `profile.json`.
- `checks/`: frozen decision table, reserved-sheet LM/replacement results, diagnostic counts, and edition files.
- `SHA256SUMS`: SHA-256 hashes of the data files and scripts (LF endings; `profile.json` and `NOTES.md` excluded).

## Credits

- **Taken from Craig Vander Galien's branch** (`CraigVG/cyphersolver`, branch `alifuad1921a`, CC BY 4.0), unchanged except for the first line of each `transcription/<doc>.txt` (PDF pages) and this NOTES.md: `key_A.tsv`, `replay.py`, `replay.json`, `replay.tsv`, `validation.tsv`, `PRIOR_ART.md`, `profile.json`, `ciphertext/`, `transcription/<doc>.txt`, `decryption/`, `reading/`, `checks/`, and the four `collation_*.tsv` files. Added by yrasool: `transcription/yrasool/` and the edits to NOTES.md (Status, credits, this list, the two doubts above). `SHA256SUMS` regenerated.
- **Key A table** (`key_A.tsv`): Craig Vander Galien, licensed **CC BY 4.0** (PR #1978, 29 Dec 2026).

- **yrasool** (GitHub `yrasool`, PR #1978, 28 Dec 2026): independent transcription of `6915` (pp. 54, 56, 58) and pp. 18, 20, 22, 61, 63 under **CC BY 4.0**. The same day yrasool compared a blind fit of Key A, made before our table was posted, with the table (74% to 85% of the compared groups have the same letter on the telegram left out of the fit; shuffled letters average 6-7%), and found `348=ظ` independently. The fit used the same telegrams and a similar method, so it supports the table but is not a test on new text (see `PRIOR_ART.md`). Later that day yrasool also posted a blind transcription of pp. 74, 123 and 124, made without the key table: 292 of its 294 groups are identical to ours, and the other two have one digit left open and fit ours.
- Craig Vander Galien (`vandergalien`): Key A recovery, independent transcription, blind scan collation, second-reception alignments, questioned-value verification, readings, and translations (AI-assisted).
- Daniel Bourdeau (`bourdeau`): new cipher, catalogue `6915` (sweep of CAW-WBH I.301.8.658, 8 Dec 2026).
- Language data: UD Ottoman Turkish BOUN treebank (Özateş et al., CC BY-SA 4.0); OpenITI corpus.

## AI disclosure

This work was done with AI models under Craig Vander Galien's direction; he is responsible for it. Initial transcription, key recovery, and readings used Anthropic Claude and Google Gemini models; blind scan collation against yrasool's CC BY 4.0 transcription, questioned-value testing, prior-art searches, and target packaging used Google Gemini 4 Neon, followed by an adversarial internal review and blind re-reading on Google Gemini 4 Carbon. All reviews to date are internal project reviews; no reader of Ottoman Turkish outside the project has checked the readings. Human review: none so far.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.658/1, p. 54, 24 March 1921](https://www.ww1ciphers.com/m/15584). 42% of the words of his text stand without brackets. Not measured against our own text: there is none of this message, or it does not align. State kept.
