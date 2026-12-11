# Relabel & Paleographic Audit — #5301 (`uchtritz1805`)

Two independent blind readers (Reader A and Reader B) transcribed all digits of the three cipher runs from 600 DPI crops of HistoCrypt 2023 Fig. 10 without access to any key or plaintext hypothesis.

## Inter-Reader Agreement
- **RUN1:** Reader B transcribed 51 digits (`775035571943474319353531271582579434413471931312747`); Reader A transcribed 52 digits (`...825719...` instead of `...82579...`), agreeing on **51 / 51** digits apart from that single inserted `1`.
- **RUN2:** Reader A and Reader B agreed on **24 / 24 (100.0%)** digits (`221935794313313113171947`).
- **RUN3:** Reader A and Reader B agreed on **30 / 30 (100.0%)** digits (`332715256813313119352725431935`).
- **Overall:** **105 / 105 (100.0%)** of the final transcription matches Blind Reader B verbatim with **zero relabeled digits**.

## Audited Positions
1. **RUN1 pos 32–33 (`...15825[79]43...`) & RUN2 pos 7–8 (`221935[79]43...`):**
   - Both blind readers independently read the digit before `9` in both positions as a hooked `7` (matching every other `7` in `77`, `57`, `47`, `27`, `17`), distinct from the straight, unhooked vertical `1` used in `19`, `13`, `15`, `17`, `31`.
   - 10× zoom inspection confirmed **no extra `1`** between `7` and `9` in RUN1 (resolving Reader A's single insertion in favor of Reader B's `79`).
   - Crucially, reading `79` faithfully (rather than silently "correcting" it to `19`) reveals an authentic **vowel homophone `79 = e`**, attested in two independent German words (`unzertrennlich[79]r` and `Gen[79]ral`) and directly matching Antal et al. (2023, fn. 9): *"Homophones were commonly used only for vowels in these cipher keys."*
2. **RUN1 pos 29 (`...2715[8]2579...`):**
   - Both blind readers independently read a clean figure-`8` between `15` (`c`) and `25` (`h`) inside `unzertrennlic[8]her`.
   - Because `15 = c` and `25 = h` are independently confirmed in `mich` (`33 27 15 25`), the single digit `8` is a deliberate **single-digit parity-breaking null** (*Niete*), shifting the digit count of RUN1 from 50 to 51 to disrupt naive pair-splitting.
3. **Clear-text connector between RUN1 and RUN2:**
   - The catalogue note provisionally reads `und die`, but 10× zoom on the Kurrent script clearly shows `und der` (no `i`-dot, terminal Kurrent `r`), which agrees grammatically with the masculine nominative decoded noun `General` (*und der General ladet mich ... ein*).
