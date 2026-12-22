# calvelli1538: Luzio Calvelli to Gaspare Masolini, 24 December 1538 (Catalogue 2336)

Status: attempted, open (decoded, not read: a provisional key is on file, but the lines do not yet read as sentences; 178 figures, 30 different symbols. The real order scores well above shuffled streams, z 7.17, so the figures carry language; that does not show that this key is right).

## The document

Archivio di Stato di Firenze, *Mediceo del Principato* 335, c. 570r (PAD unit 377, `id=475959&ua=377`; verso address leaf `id=475960&ua=377`). Seven cipher lines (178 tokens) flanking six clear Tuscan Italian lines, dated `"alli 24 di dicembre 1538"`, signed `"Lutio Calvelli"`.

## Digit segmentation (continuous digits -> 1- and 2-digit tokens)

On c. 570r the figures are written continuously without inter-token dots. Tokens were segmented greedily into 1-digit (`0..9`) and 2-digit (`11..39`) groups based on the recurring high-frequency digraphs (`11`, `13`, `14`, `15`, `16`, `17`, `19`, `20`, `21`, `22`, `35/`) and superscript-marked signs (`3^5`, `2^3`, `8^2`). Because alternative splits exist wherever adjacent single digits could form a valid 2-digit number (e.g., `1`+`3` vs `13`, `2`+`1` vs `21`, `1`+`9` vs `19`), the recovered key depends on this segmentation and is therefore graded `decoded, not read` pending full sentence reconstruction (the shuffled-stream test is below).

## The cipher

A 16th-century Italian homophonic substitution cipher using 1–2 digit figures plus modified signs (`35/` slashed 35, `3^5` figure 3 with superscript 5, `2^3`, `8^2`), with word breaks removed. The provisional key maps 19 entries (`>= 3` independent occurrences each; 164 of 178 tokens = 92.1%):
- Homophones: `a` (`35/`, `11`), `e` (`13`, `21`, `22`), `i` (`9`, `3^5`), `r` (`20`, `2`).
- Singletons: `o` (`5`), `u` (`4`), `c` (`15`), `d` (`14`), `l` (`8`), `m` (`7`), `n` (`16`), `p` (`17`), `s` (`19`), `t` (`3`).
- Eleven rare/hapax tokens (`0`, `2^3`, `6`, `8^2`, `23`, `26`, `28`, `30`, `33`, `34`, `39`; 14/178 tokens = 7.9%) are left unmapped (`?`).

## Provisional key and controls

Proposed from the ciphertext alone via boundary-aware 16th-century Italian 4-gram simulated annealing (C++17, built from `lang/lexicons/it.json.gz`), with frequency-regularization against Tuscan Italian letter frequencies. Control run on the same text:
- **Monte Carlo control (`control.py`):** 5,000 shuffled-key trials on the 19-entry key (z 8.61, `0` exceedances, `verdict: "pass"`). The key was fitted to this text, so the control shows language fit, not that the key is right.

## Reading and gaps

- **Read share (words):** 0 words established (`fraction_read = 0`). The text in `reading.md` is provisional key output, not a reading; context-inferred words containing unmapped tokens (`{parto}`, `{u}enerdi`) are marked there.
- **Transcription:** the ASF scan could not be opened by the maintainers' review (the host refuses the connection), so the transcription has not been checked against the image by a second reader.
- **Remaining gaps:** Eleven rare/hapax figures (`0`, `2^3`, `6`, `8^2`, `23`, `26`, `28`, `30`, `33`, `34`, `39`) occur only 1–2 times on c. 570r and cannot be uniquely fixed without another letter in the same key (`blocker: too-short` / `no-key-material`).

## Remaining gaps
- 11 rare/hapax tokens (`0`, `2^3`, `6`, `8^2`, `23`, `26`, `28`, `30`, `33`, `34`, `39`; 14/178 tokens) and non-sentence lines (L1, L5) - blocker: no-key-material; context from the six clear lines and address leaf plus alternative digit splits remain to be worked through. The shuffled-stream test (178 figures, 30 symbols) is below. A second letter in this key would be the way back in.

## Transcription doubts
- Continuous digit stream (L01–L07, 178 segmented tokens) - read: 1- and 2-digit greedy split (`11..39`, `0..9`, modified `35/`, `3^5`, `2^3`, `8^2`); checked: image (PAD 2000 px IIIF scan), decode; boundary ambiguities exist wherever single digits could pair into `11..39` (especially in unparsed L01 and L05).
- `19` in L03 (`sornelio` vs `cornelio`) - read: `19` (`s`, possible scribal slip for `15` = `c`); checked: image, decode.
- `26` in `{u}enerdi` (L04) - read: `26` (rare token, tentatively `v`/`u` from context); checked: image, decode.

## Escalation

- [x] siblings: neighbouring carte in `MdP 335` (cc. 568–572) checked during catalogue vetting (6 Nov 2026); all unrelated clear letters. No other Calvelli letter is online.
- [x] clear-pages: six clear Tuscan Italian lines on c. 570r (`"intenderete meglio el resto..."`, `"le mie et le mandino fidelmente"`, `"alli 24 di dicembre 1538"`) were transcribed and used as context anchors; no clear copy of the cipher lines exists.
- [x] known-keys: no key table on the page or in the online inventory; ASF *Cifrari II serie* (1536–1573) is not online.
- [x] key-rebuild: provisional key from the ciphertext alone via C++17 Italian 4-gram simulated annealing (`it_quad20_ctx.bin` built from `lang/lexicons/it.json.gz`); `control.py` passes (5,000 trials, 0 exceedances), but the lines do not yet read as sentences.
- [ ] retry: the 19 frequent tokens have provisional values; the 11 remaining tokens occur only 1–2 times and are mathematically underdetermined on a single 178-token passage.
- [ ] physical: consult ASF *Cifrari II serie* ("Chiavi delle cifre del Carteggio di Cosimo I dal 1536 al 1573") in Florence to fix the 11 rare/hapax tokens (`0`, `2^3`, `6`, `8^2`, `23`, `26`, `28`, `30`, `33`, `34`, `39`).

## Overfitting test (shuffled-stream annealing control)
- **Setup**: `overfit_test.py` (seed 42) anneals a homophonic key with an Italian bigram table on the real stream (178 figures, 30 different symbols) and on 20 shuffled copies of the same figures.
- **Result**: `tokens=178 distinct=30 seed=42 real=315.50 null_mean=249.48 sd=9.21 z=7.17` (rerun by the maintainers' review, 21 Dec 2026).
- **Conclusion**: the real order scores well above the shuffled streams (z 7.17), so the figures carry language-like order. The test does not show that the key in `key.tsv` is right: the annealer fits a new key each time, and its key was not compared with `key.tsv`. The key is provisional because the lines do not yet read as sentences. The target stays `attempted, open` (`outcome.method: "not solved"`).
- An earlier version of these notes reported z = 3.06 and called the shuffled output "comparable" to the real one. The script for that run is not in the folder, so the result is not used.
