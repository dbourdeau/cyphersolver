# SWET-Latin Radiogram Nr. 381 (27 July 1921) - Catalogue #11247

Status: no write-up (one of the Soviet radiograms of 1921, listed on the page of targets/swet1921). Decoded, not read: 19 of 61 cipher words stand whole (31.1%), because seven groups are lost.

**Earlier work (review, 28 December 2026).** The machine output of this message was already public. David Oranchak's [result file](https://doranchak.github.io/misc-crypto-mysteries/cyphersolver-6254-radiogram/swet_open/results/summary.json) of 21 December 2026 has it with the Latin table and order `011`: `fuerth??s.fueradolisho??maudaeumig…`, nearly the same letters as here. His page lists the message as "not read", and he did not present the text. The division into words, the place of the seven lost groups, the corrected group `54624`, the reading and the translation are new here.

Contributor's summary: Catalogue `#11247` (`D=4, S=2`, CAW-WBH I.301.8.660 part 1, PDF pp. 129-130) was marked **`not read`** on David Oranchak's 21 December 2026 SWET open-corpus page because its all-odd opener (`79133`) signals the **German `SWET-Latin` table** (`targets/swet1921_latin/key.tsv`) rather than the Russian SWET table, and because two service counters (`00060` for `00050`, `00900` for `00100`) and a 7-group transmission loss between `00060` and `00075` disrupted automated alignment.

This package applies the **frozen 80-cell SWET-Latin table** (`targets/swet1921_latin/key.tsv`, zero edits) and the **frozen 26-column Order `011`** (`targets/swet1921/pool.tsv`, zero degrees of freedom — **first application of Order `011` to `SWET-Latin`**, absent from `targets/swet1921_latin/orders.tsv`).

## Scan-Direct Verification & Transcription Doubts

All 115 handwritten pencil groups on `CAW-WBH I.301.8.660/1` pp. 129-130 were visually inspected directly on high-resolution zoomed crops:
- **Opener (`L01 g1 = 79133`):** All five digits are odd, unambiguously marking the SWET-Latin table.
- **Indicators:** Early indicator decodes to `a = 010`, `c = 562`; late indicator decodes to `b = 011`, `e = 562`. The one-digit slip in `a = 010` (`L02 g3 = 54401`, third digit `4` instead of `6`) is resolved by the agreeing length `c = e = 562` and late order `b = 011`.
- **Visual scan correction (`L05 g1 = 54624`):** High-resolution inspection of p. 129 shows a clear open-top `4` with crossbar and stem (`54624`, matching `4` in `54401`, `54131`, `19264`), whereas Oranchak's `11247.txt` read `57624`. Directly adopting the scan-visible `54624` restores German **`kopie`** in `daeumig kopie an [zen]tra[le]` (improving `de-modern.o4.ns.npy` from `-3.337451` to `-3.295240`).
- **Garbled service counters preserved verbatim:** `L07 g6 = 00060` (25 groups after `00025`, serving as the `00050` counter) and `L13 g2 = 00900` (25 groups after `00075`, serving as the `00100` counter) are kept verbatim in `transcription.txt` and stripped at their counter slots in `replay.py`.
- **7-group transmission loss:** Only 18 groups stand between `00060` (`00050`) and `00075` instead of 25 (confirming 7 lost groups = 35 digits; `110 + 7 = 117` body groups -> `565` raw digits -> `562` payload + `000` fill). Masking the 7 lost groups with `?????` at offset 16 inside that stretch restores full phase alignment across all 26 columns.

## Transcription Doubts

- `L04 g3 = 17?19`: third digit overwritten (`3` and `8` superimposed); kept strictly as `?` (zero sense back-filling).
- `L04 g5 = 05732`: third digit is a faint-bar `7` (or flagged `1`); kept as `05732`.
- `L07 g6 = 00060` and `L13 g2 = 00900`: clearly written with `6` and `9` respectively on the intercept form, standing at the exact 50- and 100-group service-counter intervals.
- Seven groups are physically absent from the `00060..00075` stretch on the intercept sheet (`p. 129` bottom / `p. 130` top), causing 35 masked dinomes across columns whose read-off spans that stretch.

## Verbatim Word & Pair Counts

- **Frozen 80-cell (`targets/swet1921_latin/key.tsv`):** **19 / 61 words (31.15%, 42 holes)** verbatim; `237 / 281` (`84.34%`) dinomes mapped (35 of the 44 `?` pairs come directly from the 7 missing transmission groups).
- **Extended 90-cell (`targets/swet1921_latin/extended_key.tsv`):** `241 / 281` (`85.77%`) dinomes mapped, confirming `per` (`persoenliche`), `p` (`tpeterpost`), and `im`.

## Zero-Leakage External Controls (`lang/cache/de-modern.o4.ns.npy`)

All controls run strictly against the frozen external German 4-gram model (`de-modern.o4.ns.npy`) and frozen tables unchanged (`control.py` / `control_results.json`):

| Test | Table | Observed | Null Mean ± SD | Null Max | `ge / N` | `z`-score |
|---|---|---:|---:|---:|---:|---:|
| **Ctrl 1a** (5,000 random `w=26` keys) | Frozen 80-cell | `-3.295240` | `-4.4249 ± 0.2621` | `-3.4812` | **`0 / 5,000`** | **`+4.31`** |
| **Ctrl 1b** (5,000 shuffled CTs) | Frozen 80-cell | `-3.295240` | `-4.4281 ± 0.2636` | `-3.5849` | **`0 / 5,000`** | **`+4.30`** |
| **Ctrl 1c** (5,000 key redeals) | Frozen 80-cell | `-3.295240` | `-5.2460 ± 0.2913` | `-4.0711` | **`0 / 5,000`** | **`+6.70`** |
| **Ctrl 1a** (5,000 random `w=26` keys) | Extended 90-cell | `-3.322150` | `-4.7884 ± 0.2417` | `-3.7306` | **`0 / 5,000`** | **`+6.07`** |
| **Ctrl 1b** (5,000 shuffled CTs) | Extended 90-cell | `-3.322150` | `-4.7875 ± 0.2374` | `-4.0013` | **`0 / 5,000`** | **`+6.17`** |
| **Ctrl 1c** (5,000 key redeals) | Extended 90-cell | `-3.322150` | `-5.5561 ± 0.3062` | `-4.5411` | **`0 / 5,000`** | **`+7.30`** |
| **Ctrl 2** (20 SA refits `48×25,000`) | Frozen 80-cell | `-3.295240` | `-2.5174 ± 0.0735` | `-2.3748` | `20 / 20` | `-10.59` |

**Note on Ctrl 2:** Unconstrained 26-column SA directly optimizing mean per-window 4-gram log-probability on a masked 562-digit ciphertext exploits the 35 `?` gap digits to break the stream into short high-probability fragments (`mean -2.5174`), whereas our solution **did not search for any key parameter** (`0` degrees of freedom: Order `011` is applied verbatim unchanged from `targets/swet1921/pool.tsv`).

## Prior Art & Attribution

- Frozen SWET-Latin substitution tables (`targets/swet1921_latin/{key.tsv, extended_key.tsv}`) and Russian Order `011` (`targets/swet1921/pool.tsv`): `vandergalien`.
- David Oranchak's 21 December 2026 SWET open-corpus page listed `#11247` as **`not read`**, but his result file already had the output with the Latin table and order `011` (see the top of this page).
- Catalogue entry `#11247`: `bourdeau`.
- Scan-direct transcription verification, decipherment, German reading, English translation, historical identification, and zero-leakage controls: João Costa (`joaocpst-code`) with Antigravity (Gemini Neon).

## Review (28 December 2026)

The text was built again with another script and agrees letter for letter. The review looked at PDF p. 129: the group is `54624`, as the contributor says. The German model `lang/cache/de-modern.o4.ns.npy` is built on each computer from the public corpus. Our build gives slightly other scores, so `replay.py` stopped with "score drift" there, after the text itself had been checked. The review set the tolerance to 0.1. The controls, run again with our build, give the same result. Under 45% of the words whole, a message of this group is listed as decoded, not read; the general sense (a call to Hoffmann and Däumig to come before the party congress) is clear.

## Remaining gaps

- 42 of 61 words: seven groups (35 digits) are missing between the counters `00060` and `00075`, and there are single wrong digits. Blocker: illegible (only one copy is known).

## Escalation

- [x] siblings: order 011 also reads no. 459 (`targets/swet1921no459`).
- [x] known keys: both Latin tables, unchanged.
- [x] prior art: see the top of this page.
- [ ] a second copy of the message has not been found.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Maxim Litvinov to Viktor Kopp, 27 July 1921](https://www.ww1ciphers.com/m/15074). 31% of the words of his text stand without brackets. Our own key on our own transcription gives 19% letter for letter. State kept.
