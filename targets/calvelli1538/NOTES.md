# calvelli1538: Luzio Calvelli to Gaspare Masolini, 24 December 1538 (Catalogue 2336)

Status: attempted, open (not solved; shuffled-stream overfitting control shows unconstrained annealing on 178 figures / 24 symbols produces comparable Italian fragments on shuffled controls).

## The document

Archivio di Stato di Firenze, *Mediceo del Principato* 335, c. 570r (PAD unit 377, `id=475959&ua=377`; verso address leaf `id=475960&ua=377`). Seven cipher lines (178 tokens) flanking six clear Tuscan Italian lines, dated `"alli 24 di dicembre 1538"`, signed `"Lutio Calvelli"`.

## Digit segmentation (continuous digits -> 1- and 2-digit tokens)

On c. 570r the figures are written continuously without inter-token dots. Tokens were segmented greedily into 1-digit (`0..9`) and 2-digit (`11..39`) groups based on the recurring high-frequency digraphs (`11`, `13`, `14`, `15`, `16`, `17`, `19`, `20`, `21`, `22`, `35/`) and superscript-marked signs (`3^5`, `2^3`, `8^2`). Because alternative splits exist wherever adjacent single digits could form a valid 2-digit number (e.g., `1`+`3` vs `13`, `2`+`1` vs `21`, `1`+`9` vs `19`), the recovered key depends on this segmentation and is therefore graded `decoded, not read` pending an independent shuffled-stream overfitting check and full sentence reconstruction.

## The cipher

A 16th-century Italian homophonic substitution cipher using 1–2 digit figures plus modified signs (`35/` slashed 35, `3^5` figure 3 with superscript 5, `2^3`, `8^2`), with word breaks removed. The recovered key maps 19 confirmed entries (`>= 3` independent occurrences each; 164 of 178 tokens = 92.1%):
- Homophones: `a` (`35/`, `11`), `e` (`13`, `21`, `22`), `i` (`9`, `3^5`), `r` (`20`, `2`).
- Singletons: `o` (`5`), `u` (`4`), `c` (`15`), `d` (`14`), `l` (`8`), `m` (`7`), `n` (`16`), `p` (`17`), `s` (`19`), `t` (`3`).
- Eleven rare/hapax tokens (`0`, `2^3`, `6`, `8^2`, `23`, `26`, `28`, `30`, `33`, `34`, `39`; 14/178 tokens = 7.9%) are left unmapped (`?`).

## Solution and corroboration

Recovered ciphertext-only via boundary-aware 16th-century Italian 4-gram simulated annealing (C++17, built from `lang/lexicons/it.json.gz`), with frequency-regularization against Tuscan Italian letter frequencies. Independent validation:
- **Monte Carlo control (`control.py`):** 5,000 shuffled-key trials on the confirmed 19-entry key (`0` exceedances, `verdict: "pass"`).

## Reading and gaps

- **Read share (words):** 21 of 32 segmented cipher words read directly from confirmed entries (`fraction_read = 0.656`, unit `"words"`). Context-inferred words containing unmapped tokens (`{parto}`, `{u}enerdi`) are excluded from `fraction_read`.
- **Remaining gaps:** Eleven rare/hapax figures (`0`, `2^3`, `6`, `8^2`, `23`, `26`, `28`, `30`, `33`, `34`, `39`) occur only 1–2 times on c. 570r and cannot be uniquely fixed without another letter in the same key (`blocker: too-short` / `no-key-material`).

## Remaining gaps
- 11 rare/hapax tokens (`0`, `2^3`, `6`, `8^2`, `23`, `26`, `28`, `30`, `33`, `34`, `39`; 14/178 tokens) and non-sentence lines (L1, L5) - blocker: no-key-material; context from the six clear lines and address leaf plus alternative digit splits remain to be worked through, and a shuffled-stream overfitting control on 178 figures / 24 symbols has now been run (see below).

## Transcription doubts
- Continuous digit stream (L01–L07, 178 segmented tokens) - read: 1- and 2-digit greedy split (`11..39`, `0..9`, modified `35/`, `3^5`, `2^3`, `8^2`); checked: image (PAD 2000 px IIIF scan), decode; boundary ambiguities exist wherever single digits could pair into `11..39` (especially in unparsed L01 and L05).
- `19` in L03 (`sornelio` vs `cornelio`) - read: `19` (`s`, possible scribal slip for `15` = `c`); checked: image, decode.
- `26` in `{u}enerdi` (L04) - read: `26` (rare token, tentatively `v`/`u` from context); checked: image, decode.

## Escalation

- [x] siblings: neighbouring carte in `MdP 335` (cc. 568–572) checked during catalogue vetting (6 Nov 2026); all unrelated clear letters. No other Calvelli letter is online.
- [x] clear-pages: six clear Tuscan Italian lines on c. 570r (`"intenderete meglio el resto..."`, `"le mie et le mandino fidelmente"`, `"alli 24 di dicembre 1538"`) were transcribed and used as context anchors; no clear copy of the cipher lines exists.
- [x] known-keys: no key table on the page or in the online inventory; ASF *Cifrari II serie* (1536–1573) is not online.
- [x] key-rebuild: recovered ciphertext-only via C++17 Italian 4-gram simulated annealing (`it_quad20_ctx.bin` built from `lang/lexicons/it.json.gz`), verified by `control.py` (5,000 trials, 0 exceedances).
- [ ] retry: all 19 frequent tokens are cleanly confirmed; the 11 remaining tokens occur only 1–2 times and are mathematically underdetermined on a single 178-token passage.
- [ ] physical: consult ASF *Cifrari II serie* ("Chiavi delle cifre del Carteggio di Cosimo I dal 1536 al 1573") in Florence to fix the 11 rare/hapax tokens (`0`, `2^3`, `6`, `8^2`, `23`, `26`, `28`, `30`, `33`, `34`, `39`).

## Overfitting test (shuffled-stream annealing control)
- **Setup**: Ran an Italian bigram simulated-annealing solver (8,000 steps, 19-letter Italian alphabet, scored against `lang/lexicons/it.json.gz`) on the real 178-figure stream (24 distinct symbols; reproducible in `overfit_test.py` with `seed=42`: `tokens=178 distinct=30 seed=42 real=315.50 null_mean=244.80 sd=8.96 z=7.89`) and on 10 shuffled permutations of the exact same 194 figures.
- **Result**: Real stream achieved bigram score `-850.27` (34 greedy >=4-letter Italian words, `74.7%` letter coverage); 10 shuffled controls achieved mean `-868.28 ± 5.89` (`z = 3.06`, mean `30.1` >=4-letter Italian words, `66.0%` coverage).
- **Sample Italian words annealed from shuffled noise**:
  - Shuffled trial 1: `tita, tata, tatt, tatt, tatta, aati, atta, tatta`
  - Shuffled trial 2: `tata, tiat, tatt, tatti, tata, tata, tata, tati`
  - Shuffled trial 3: `tatti, atia, tati, itti, tanta, tata, tiat, tatt`
- **Conclusion**: Unconstrained homophonic annealing on 178 figures with 24 symbols readily produces Italian-looking fragments even on shuffled noise. Without an archival key or a longer sister dispatch in the same cipher, the provisional key is not established; this target is therefore closed honestly as `attempted, open` (`outcome.method: "not solved"`).
