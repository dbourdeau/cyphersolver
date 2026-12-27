# Notes — `swet1921no557` (Cat. #11193)

Status: no write-up (one of the SWET radiograms; see targets/swet1921). Read (`36 / 37 = 97.30%` strict literal cipher words; `181 / 182 = 99.45%` exact Russian dinomes; `0` unknown `?` pairs; `0.0%` unmarked editorial differences).

## Summary of Breakthrough
1. **Novel 23-column SWET transposition Order `057` recovered ciphertext-only:**
   `[13, 19, 21, 10, 14, 20, 5, 2, 15, 6, 11, 1, 3, 12, 0, 4, 7, 17, 16, 9, 22, 18, 8]`
   Not present in `targets/swet1921/pool.tsv`, `targets/swet1921_latin/orders.tsv`, `targets/anchar1921/wires.json`, or any of the 67+ known 1921 Soviet orders in the repository.
2. **First documented hybrid `SWET-RU` + `ANCHAR`-decimal-indicator wire:**
   - Early 3rd-digit indicator stream: `50557` (`a`) and `09954` (`c`).
   - Late indicator groups (`g75`, `g76`): `33314` (`e`) and `28867` (`b`).
   - Under standard `targets/swet1921/decimal.txt`, these fail (`817`/`747` and `564`/`854`).
   - Under the **`ANCHAR` decimal indicator table** (`targets/anchar1921`), every previously attested pair matches **5/5**: `50, 28 -> 0` (matching `N454`, `N534d46`, `M46-1127_B`, `N297`, `N582`, `N1141`), `55 -> 5` (matching `N838d` paired with `11 = 5`), `09 -> 3` (matching `N1142`), and `31 -> 6` (matching `M45-0627_03`, `N582`), simultaneously establishing three new `ANCHAR` indicator homophones (`86 = 5`, `33 = 3`, `95 = 6`) and decoding both ends consistently to **Order `057`** and **exact payload length `364` digits** (`365` unwrapped digits minus terminal `0` fill from final group `41820`).
   - Yet the transposed payload itself decrypts cleanly under the **unchanged frozen `SWET-RU` dinome table** (`targets/swet1921/key.tsv`, SHA-256 `7d0a1868a08539f8b746fefc1df974ae98434e368f90f1a91cf604d671d90423`).
   - Notably, the immediately preceding dispatch `#11194` (no. 556 of 22 June 1921, `CAW-WBH I.301.8.660` part 1, PDF p. 27, which `#11193` explicitly continues via `прод. номера пять пять шесть.` and which continues onto PDF p. 29 via exact 2-group overlap `75851 59104`) also carries non-SWET early indicators (`89980 51128`, where `12 = 1` in `ANCHAR`).
3. **Two-witness forensic collation (`collation.tsv`):**
   - **Witness A (`witness_a_p26.txt`, PDF p. 26, folio 25, Grudziądz, `kapr. Kowalski`):** Cleanly preserves `g05=91743`, `g14=52105`, `g34=01092`, `g38=63359`, `g72=62025`, and `g41.3=5`, but jumped directly from `g43` (`31130`) to `g54` (`17322`), omitting 10 consecutive payload groups plus counter `00050`, wrote `0075` for `00075`, and garbled `g01=04560`, `g41=73592`, `g63=47537`.
   - **Witness B (`witness_b_p28.txt`, PDF p. 28, folio 27, `starszy szeregowiec Kowalski`):** Preserves all 11 groups omitted by Witness A (`10367 14226 66929 09213 41240 61043 00050 94942 41442 23213 23908`), fixes `g01=64560`, `g41.4-5=29`, and `g63=45751`, but inserted an extraneous premature duplicate `01812` on row 2, dropped one digit in `0092`, and miswrote `g05=81743`, `g14=52102`, `g38=03359`, `g41.3=9`, `g72=52025`.
   - Both raw manuscripts are preserved verbatim; every collated digit comes directly from Witness A or Witness B. One residual 1921 copy slip in `g46` (`66929`, present only in Witness B, digit 3 written `9` instead of `5` -> `93=п` in `инфорпции` for `53=ма` in `информации`) is preserved verbatim.

## Statistical Controls (`control.py`, `control_results.json`)
All controls use strictly external frozen `targets/swet1921/{key.tsv, contacts.tsv, dvp.u32.gz}` (zero `#11193` leakage):
1. **5,000 uniformly random width-23 column permutations (fixed-order null):**
   - Frozen SWET PMI + DVP 4-gram (`SWET-TB`): observed **`+1.3353`** vs null mean `-1.8983` (`sd = 0.1506`, max `-1.3571`), **`z = +21.47`**, **`0 / 5,000`** (`p < 0.0002`).
   - Pure external DVP SSSR 4-gram log-prob alone: observed **`-2.3706`** vs null mean `-4.3040` (`sd = 0.1579`, max `-3.7179`), **`z = +12.24`**, **`0 / 5,000`** (`p < 0.0002`).
2. **20 search-matched SA refit controls on group-shuffled ciphertext streams (`W = 23`, 12 restarts × 300,000 iterations each):**
   - `SWET-TB`: observed **`+1.3353`** vs refit max **`-0.5566`** (mean `-0.6861`, `sd = 0.0403`), **margin `+1.8920` nats/dinome**, **`0 / 20`**.
   - Pure external DVP 4-gram: observed **`-2.3706`** vs refit max **`-3.3583`** (mean `-3.5269`, `sd = 0.1065`), **margin `+0.9876` nats/char**, **`0 / 20`**.
3. **Anti-overfitting blind check on raw uncollated Witness B (`p. 28`) alone (zero Witness A substitutions):**
   - `SWET-TB = +1.1131` (**`z = +19.99`**, `0 / 5,000`, margin `+1.6697` above all 20 SA refits); pure DVP 4-gram `-2.6272`; already yields `31 / 37` intact Russian words verbatim.

## Remaining gaps
- *инфорпции* for *информации* (group 46, only in witness B) - blocker: illegible; one wrong figure on the only copy of this group.
- Not checked by the review of PR #4334: the figures against the scans, and the comparison of the indicators with the ANCHAR table.

## Escalation
- [x] **siblings:** Identified `#11194` (dispatch 556, p. 27 + p. 29 overlap `75851 59104`) as the directly preceding wire continued by `#11193` (`прод. номера пять пять шесть.`), and cross-checked `targets/swet1921`, `targets/swet1921_latin`, and `targets/anchar1921`.
- [x] **clear-pages:** Verified both manuscript reception sheets (`p. 26` and `p. 28`), clear headings, running counters (`00025`, `00050`, `00075`), and signatures (`Lutowinow`, `kapr. Kowalski`, `starszy szeregowiec Kowalski`).
- [x] **known-keys:** Applied frozen `targets/swet1921/key.tsv` unchanged; confirmed none of the 67+ known transposition orders fit; recovered novel width-23 Order `057` via two-stage PMI + DVP 4-gram simulated annealing; identified the `ANCHAR` decimal indicator table on a `SWET-RU` dispatch.
- [x] **print:** Verified zero published plaintext in DVP SSSR Vol. IV, Soviet–German Relations Vol. II, DECODE, Cryptiana, and Lasry's corpus (`PRIOR_ART.md`).
- [x] **key-rebuild:** Recovered the complete 23-column transposition permutation (`Order 057`) ciphertext-only and verified it under 5,000 fixed-order random permutations and 20 full search-matched SA refits.
- [x] **retry:** Visually audited high-resolution zoom crops of every disputed group (`g01`, `g05`, `g14`, `g34`, `g36`, `g38`, `g41`, `g44`, `g46`, `g63`, `g72`), confirming `g36 = 38773`, `g44 = 10367`, and `g46 = 66929`.
- [ ] **physical:** A third independent intercept (e.g. NARA M316 or Soviet outgoing copy) would confirm the single residual 1921 slip `g46.3` (`9` for `5` in `инфор[ма]ции`) and potentially supply the second half of preceding dispatch `#11194` (no. 556).

## Credits & Licence
- **Researcher:** João Costa (`joaocpst-code`, `https://github.com/joaocpst-code`), Independent Researcher.
- **AI Assistance:** Antigravity (Gemini Neon).
- **Upstream credits:** Craig Vander Galien (`targets/swet1921` dinome table, contacts, and DVP 4-gram model; `targets/anchar1921`); Daniel Bourdeau (`cyphersolver` catalogue entry `#11193`).
- **Zenodo DOI:** `https://doi.org/10.5281/zenodo.25670140` (`https://zenodo.org/records/25670140`)
- **Licence:** CC BY 4.0 (no copyrighted archival scan images are redistributed).
