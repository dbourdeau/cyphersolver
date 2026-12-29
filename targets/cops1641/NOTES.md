# States General to Secretary Henrico Cops at Constantinople, 11 November 1641

**Status: already solved (contemporary clear minute faces the cipher); key recovered and verified.** 84 of 87 cipher words (96.6%) — and 425 of 428 cipher letters (99.3%) — decode mechanically under the recovered 4-shift polyalphabetic rule and 5 nomenclator codes; the clear minute of the same letter gives the other three, so all 87 count as read; these three carry shared single-letter encipherer slips across both manuscript witnesses. **No first reading is claimed:** this folder recovers the previously undocumented 1641 four-shift cyclic cipher key and provides the ink-faithful transcription collated across both archival witnesses.

Contributed by **Andrew Beling (ajbeling)** with AI agents, 29 December 2026.

## Sources

- **Witness A (fair secret register):** Nationaal Archief, The Hague, Staten-Generaal (**NL-HaNA 1.01.02**), **inv. 4563**, scans **0564–0565** (p. 549): the contemporary clear minute stands on scan 0564 (left) directly facing the enciphered dispatch on scan 0564 (right) and scan 0565 (left), followed by the Latin *Summa Articulorum* of Transylvania.
- **Witness B (resolution draft):** **NL-HaNA 1.01.02**, **inv. 3908**, scan **0175** (right): an independent contemporary cipher draft of the same dispatch, which resolves two faults in Witness A: `otkrqd` (*chyfer*, clean without blot in Witness B `0175R.03` vs `o[blot]krqd` in Witness A `0564R.04`) and `frrpxre` (*seecker*, clean in Witness B `0175R.03–04` vs `frrpxrr` in Witness A `0564R.05`).

## How the cipher works

The cipher combines a **four-shift cyclic Caesar alphabet** over the 24-letter Dutch/Latin alphabet (`a b c d e f g h i k l m n o p q r s t u w x y z`, with `i = j` and `u = v`) with Constantinople embassy nomenclator numbers:

- Four explicit graphic indicator signs switch between four consecutive shifts modulo 24, cycling in fixed order **`[S11] (+11) -> [S12] (+12) -> [S13] (+13) -> [S14] (+14)`** four complete times (16 consecutive segments) across the dispatch:
  - `[S11]` (crossed stroke): shift `+11` (`a -> m`, `e -> q`, `n -> z`, `t -> f`)
  - `[S12]` (barred W): shift `+12` (`a -> n`, `e -> r`, `n -> a`, `t -> g`; reciprocal involutory shift)
  - `[S13]` (barred o): shift `+13` (`a -> o`, `e -> s`, `n -> b`, `t -> h`)
  - `[S14]` (crossed m): shift `+14` (`a -> p`, `e -> t`, `n -> c`, `t -> i`)
- Five nomenclator numbers stand for key diplomatic entities (`12` = *den Duijtschen Keijser*, `86` = *Sweeden*, `106` = *van*, `120` = *Vranckrijck*, `206` = *den Heere Prince*); `12` and `206` match the Constantinople embassy nomenclator already documented in `targets/haga1635/codes.tsv` (Henrico Cops was Ambassador Cornelis Haga's secretary and successor at the Porte).
- Four short Dutch words (`hebben`, `ende`, `sonder`, `t'welck`) are left in clear between cipher segments on both witnesses.

Concrete example (scan 0564R, lines 25–27, after clear *sonder*):
- `[S11] (+11)`: `zaotfmze pqeqz efmqf uz tqf yuzefqz faf` -> *nochtans desen staet in het minsten tot*
- `[S12] (+12)`: `rrawpu fhofwqwe hna tryg bss cerfgngwr hna frpbhef hna` -> *eenich subsidir [= subsidie] uan gelt off prestatie uan secours uan*
- `[S13] (+13)`: `iczqy` -> *uolck*

## What was happening

On 14 September 1641, Secretary Henrico Cops in Constantinople had forwarded a summary of articles (*Summa Articulorum*, copied in Latin on scan 0565L) put forward on behalf of Prince George I Rákóczi of Transylvania proposing an alliance with France, Sweden, and the Dutch Republic to open war against the Habsburg Emperor during the Thirty Years' War. After consulting Stadholder Frederick Henry, the States General instruct Cops on 11 November 1641 to keep the negotiation alive (*onderbouwen*) and encourage the Prince in his designs, while strictly avoiding any commitment of Dutch money subsidies or military forces. All details come from the dispatch itself.

## Checks and reproduction

- `python3 targets/cops1641/derive_key.py` verifies the 4-shift key recovered on Block 1 against held-out Block 2: **220 of 222 letters (99.1%)** match the facing clear minute (the two mismatches are the two shared Block-2 encipherer slips), against a mean of **4.2%** (maximum **17.1%**) across 500 shuffled controls.
- `python3 targets/cops1641/decode.py --check` decodes `transcription.txt` with `key.tsv`, verifies `decryption.txt` byte-for-byte, and confirms **84 of 87 cipher words (96.6%)**.
- `python3 docs/_replay.py cops1641 --check` verifies mechanical replay with 0.0% unmarked.
- AI agents transcribed both witnesses letter-by-letter from zoomed crops of Nationaal Archief scans. No person has checked the images.

## Transcription doubts

- `otkrqd` (*chyfer*, 564R.04) and `frrpxre` (*seecker*, 564R.05) - read from Witness B (`inv. 3908` scan `0175R.03–04`), where both are completely legible without blot or error; Witness A (`inv. 4563` scan `0564R.04–05`) has a small ink blot over `t` (`o[blot]krqd`) and writes `frrpxrr`.
- Three shared single-letter encipherer slips appear identically on both witnesses and are counted as holes:
  - `trpbasrqrerreqe` (564R.10, decodes to *geconfedereerdr*): final `e` written for `r` (reciprocal `+12` swap `e <-> r`).
  - `xddexwtbtaitc` (564R.23, decodes to *hoophgemelten*): fourth letter `e` written for `r` (`c`).
  - `fhofwqwe` (564R.26, decodes to *subsidir*): final `e` written for `r` (reciprocal `+12` swap `e <-> r`).
- `cbrsfpciksb` (564R.22) decodes mechanically to *onderbouwen*, matching `onderbouwen` in the facing clear minute (`0564L`, line 18).
- Secretary-hand `r` resembles modern `2` throughout the hand; its letter identity is confirmed mechanically across all four shift tables.

## Remaining gaps

- Three shared single-letter encipherer slips present on both witnesses (`trpbasrqrerreqe`, `xddexwtbtaitc`, `fhofwqwe`) - blocker: `needs-physical-access`; both copies descend from the same 1641 States General clerk's encipherment, and only the sent original could differ.
- Nomenclator codes `86` (*Sweeden*), `106` (*van*), and `120` (*Vranckrijck*) rest on the facing clear minute of this single letter (`12` and `206` are independently attested in `haga1635`) - blocker: `no-key-material`; no surviving 1641 Cops code sheet was found.

## Escalation

- [x] siblings: collated both contemporary witnesses (`inv. 4563` scans 0564–0565 and `inv. 3908` scan 0175); Witness B resolves the `otkrqd` blot and `frrpxre` copyist slip in Witness A.
- [x] clear-pages: contemporary clear minute faces the cipher on `inv. 4563` scan 0564L.
- [x] known-keys: compared nomenclator codes against `haga1635/codes.tsv` (`12` and `206` match; the four-shift letter cipher is distinct from Haga's symbol cipher).
- [x] print: checked repository targets and catalogue; no prior publication of this key found.
- [x] key-rebuild: recovered all four consecutive mod-24 shifts and tested on held-out Block 2 (`derive_key.py`, 220/222 = 99.1%).
- [x] retry: re-audited every cipher letter of both witnesses on zoomed line strips.
