# calvelli1538: Luzio Calvelli to Gaspare Masolini, 24 December 1538 (Catalogue 2336)

Status: read in part (19 Dec 2026; contributed by Feng-Yi (Hamilton) Wang (`agp1p7`) with AI assistance (Gemini)).

## The document

Archivio di Stato di Firenze, *Mediceo del Principato* 335, c. 570r (PAD unit 377, `id=475959&ua=377`; verso address leaf `id=475960&ua=377`). Seven cipher lines (178 tokens) flanking six clear Tuscan Italian lines, dated `"alli 24 di dicembre 1538"`, signed `"Lutio Calvelli"`.

## The cipher

A 16th-century Italian homophonic substitution cipher using 1–2 digit figures plus modified signs (`35/` slashed 35, `3^5` figure 3 with superscript 5, `2^3`, `8^2`), with word breaks removed. The recovered key maps 19 confirmed entries (`>= 3` independent occurrences each; 164 of 178 tokens = 92.1%):
- Homophones: `a` (`35/`, `11`), `e` (`13`, `21`, `22`), `i` (`9`, `3^5`), `r` (`20`, `2`).
- Singletons: `o` (`5`), `u` (`4`), `c` (`15`), `d` (`14`), `l` (`8`), `m` (`7`), `n` (`16`), `p` (`17`), `s` (`19`), `t` (`3`).
- Eleven rare/hapax tokens (`0`, `2^3`, `6`, `8^2`, `23`, `26`, `28`, `30`, `33`, `34`, `39`; 14/178 tokens = 7.9%) are left unmapped (`?`).

## Solution and corroboration

Recovered ciphertext-only via boundary-aware 16th-century Italian 4-gram simulated annealing (C++17, built from `lang/lexicons/it.json.gz`), with frequency-regularization against Tuscan Italian letter frequencies. Independent validation:
- **Monte Carlo control (`control.py`):** 5,000 shuffled-key trials on the confirmed 19-entry key (`0` exceedances, `verdict: "pass"`).
- **Historical corroboration:** Line 3 decodes directly to `col capitano sornelio di camerino` (`19` for `s`, likely a scribal slip for `15` = `c`); independent scholarship (Stefano Dall'Aglio, *The Duke's Assassin*, Yale UP, 2015) attests *Captain Cornelio di Camerino* in Medici service in this exact period.

## Reading and gaps

- **Read share (words):** 21 of 32 segmented cipher words read directly from confirmed entries (`fraction_read = 0.656`, unit `"words"`). Context-inferred words containing unmapped tokens (`{parto}`, `{u}enerdi`) are excluded from `fraction_read`.
- **Remaining gaps:** Eleven rare/hapax figures (`0`, `2^3`, `6`, `8^2`, `23`, `26`, `28`, `30`, `33`, `34`, `39`) occur only 1–2 times on c. 570r and cannot be uniquely fixed without another letter in the same key (`blocker: too-short` / `no-key-material`).

## Remaining gaps
- **11 rare/hapax tokens (0, 2^3, 6, 8^2, 23, 26, 28, 30, 33, 34, 39; 14/178 tokens) unmapped** (`blocker: no-key-material`): 

## Transcription doubts
- `MdP 335 c. 570r`: Transcribed from 2000 px public IIIF scan (PAD id=475959&ua=377).

## Escalation

- [x] siblings: neighbouring carte in `MdP 335` (cc. 568–572) checked during catalogue vetting (6 Nov 2026); all unrelated clear letters. No other Calvelli letter is online.
- [x] clear-pages: six clear Tuscan Italian lines on c. 570r (`"intenderete meglio el resto..."`, `"le mie et le mandino fidelmente"`, `"alli 24 di dicembre 1538"`) were transcribed and used as context anchors; no clear copy of the cipher lines exists.
- [x] known-keys: no key table on the page or in the online inventory; ASF *Cifrari II serie* (1536–1573) is not online.
- [x] print: checked `catalogue.json` entry 2336, DECODE, Tomokiyo, and Lasry; no published decipherment found. Historical corroboration for Captain Cornelio di Camerino found in Dall'Aglio (2015).
- [x] key-rebuild: recovered ciphertext-only via C++17 Italian 4-gram simulated annealing (`it_quad20_ctx.bin` built from `lang/lexicons/it.json.gz`), verified by `control.py` (5,000 trials, 0 exceedances).
- [n/a] retry: all 19 frequent tokens are cleanly confirmed; the 11 remaining tokens occur only 1–2 times and are mathematically underdetermined on a single 178-token passage.
- [ ] physical: consult ASF *Cifrari II serie* ("Chiavi delle cifre del Carteggio di Cosimo I dal 1536 al 1573") in Florence to fix the 11 rare/hapax tokens (`0`, `2^3`, `6`, `8^2`, `23`, `26`, `28`, `30`, `33`, `34`, `39`).
