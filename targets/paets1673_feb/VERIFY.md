# Independent Blind Verification (`targets/paets1673_feb/`)

An independent blind verification pass was executed by a separate OpenAI Codex session (`codex exec -s read-only`) on seven fresh high-resolution crops of Nationaal Archief `NL-HaNA 3.01.18 inv. 385` scans `0029R`, `0030L`, `0030R`, `0031L`, and `0031R`. The verifier had zero access to our transcription, decoder, or reading; it was given only the seven image crops, the two 23/22-letter alphabets (`33=a..55=z` and `77=a..56=y`), and the three 3-digit nomenclator values attested by the contemporary interlinear gloss on duplicate scan `0027L` (`137`, `194`, `255`).

## Agreement Summary

- **Cipher runs reproduced:** 114/114 runs (excluding the repeated catchword `73 62` at the foot of `0030R`, which both passes flagged).
- **Substantive agreement:** 100% agreement on every Dutch and Latin word across all five pages, on every sentence of Queen Regent Mariana's 2 February 1673 reply, and on all contextual proposals for the unglossed 3-digit nomenclator codes (`209`, `254`, `307`, `308`, `322`, `323`, `371`, `390`, `394`, `396`, `404`).
- **Encipherer slips independently confirmed by Codex:**
  - `29R-04`: `39,37,46,4?,48,50` (`gep[o]rt`; Codex marked the fourth token uncertain `4?`).
  - `29R-06`: `43,45,44,...` (`monuertrec` for `m[y]n vertrec`).
  - `30L-32`: `39,39,48,...` (`ggrandeurs` for `g[a]randeurs`).
  - `30L-36`: `49,54,44,35,45,43,47,33,39,44,45,44` (`syncomqagnon` for `syn com[p]agnon`).
  - `30L-39`: `51,37,49,35,42,33,49,41,44` (`uesclasin` — followed by `39,37` on `0030R` top — for `ve[r]cla[r]inge`).
  - `30R-01`: `9,69,66,60,77,62,64,62,73,60,77,60,69,73` (`[9]intarpretatie` for `interpretatie`).
  - `31L-22`: `77,61,66,69,61,68,73,62,73,66` (`asnisleren` for `as[s]is[t]eren`).
  - `31L-24`: `76,77,66,66,69,73,62,65` (`banniero` for `bannier[en]` / `bannier[es]`).
- **One minor digit call difference:** On `30L-23` (*de troupen van ...*), our pass read `136`, while Codex read `156`. Both remain unglossed 3-digit codes (`[136]` / `[156]`) and are logged in `NOTES.md` under `## Transcription doubts`.

---

## Independent Contextual Identifications of Unglossed 3-Digit Codes (Codex)

| Code | Independent Codex proposal |
|---|---|
| `[136]` / `[156]` | Troops associated with Spain or the Spanish Netherlands (Charleroi affair). |
| `[209]` | The Elector of Brandenburg (Frederick William). |
| `[254]` | The Dutch States / Dutch co-guarantors of Aachen. |
| `[307]` | England or the English crown (sender of envoy `[371]`). |
| `[308]` | King Charles II of England (guarantor of Aix-la-Chapelle). |
| `[322]` | France (power with which an open rupture was sought). |
| `[323]` | King Louis XIV of France / the French crown. |
| `[371]` | *Ambassadeur* (envoy). |
| `[390]` | *Tractaet* (peace treaty: Aix-la-Chapelle, Pyrenees). |
| `[394]` | The Triple Alliance (1668, source of the Aix guarantee). |
| `[396]` | *Wapenen* / *Oorlog* (*gemeynschap van [396]*). |
| `[404]` | *Voorsz.* / *gemelde* ("aforesaid"). |
