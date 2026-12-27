# Queen Christina of Sweden to Captain Lorenzo Adami, Hamburg, 30 November & 28 December 1666 (Riksarkivet, Ericsbergsarkivet Vol. 283, A0040364)

Status: read (strict mechanical replay: 127/127 tokens mapped = 100.0%, including 2 explicit nulls `91` and `92`; 9/9 cipher passages read in full; 33/34 cipher words strictly clean = 97.1%; Letter 14 alone 13/14 = 92.9%, one hole, read by the floor for short texts; Letter 16 20/20, 34/34 = 100% clear in sense, with a single verified clerk-on-paper digit slip in Letter 14 R4 `72` for `12` in `manie{+e}re`).

Contributed by Viktor Kvant (with AI-assisted sessions), applying Queen Christina's and Cardinal Decio Azzolino's published *CIFRA GRANDE* table (Carl Bildt, 1899, Appendices pp. 500–505, verified directly against facsimile scans) unchanged to two previously unstudied, unglossed original letters in Riksarkivet Ericsbergsarkivet Vol. 283 (`A0040364`).

## Source and images
Stockholm, Riksarkivet, Ericsbergsarkivet, *Autografsamlingen, Svenska kungliga autografer, kronologiskt*,
`SE/RA/720266/01/Vol. 282-302/283` (IIIF `https://lbiiif.riksarkivet.se/arkis!A0040364/manifest`):
- **Letter 14 (`e283-1666-11-30`):** Hamburg, 30 November 1666, images `224–227` (cipher runs R1–R4 on image `225`; signed *Christina Alessandra* with a long autograph postscript; address leaf image `227`: *"A Lorenzo Adami Cap.no della Nra Guardia, Stokolm"*).
- **Letter 16 (`e283-1666-12-28`):** Hamburg, 28 December 1666, images `230–231` (cipher runs R5–R9 on image `230`; signed *Christina Alessandra*; address leaf image `231`: *"A Lorenzo Adami Cap.no della Nra Guardia, Stokolm"*).

**No image or derivative is included in this repository**; the Riksarkivet Public Domain Mark 1.0 scans and Internet Archive facsimile of Bildt (1899) were used for study only. Both letters are completely unglossed on the manuscript (Letter 14 carries contemporary 2-digit tick marks under R1–R4 made during encipherment or reception, but no plaintext words written over them).

## Historical context
In late 1666 Queen Christina was staying in Hamburg preparing her second journey to Sweden while her captain of the guard, Lorenzo Adami, acted as her confidential agent in Stockholm. In Letter 14 (30 November 1666), Christina instructs Adami to signal to supporters who truly want her permanent return to Sweden (*"la mia venuta et continua dimora in Svezia"*) that she would comply if granted freedom of conscience and the exercise of her Catholic religion, urging him to distinguish carefully between persons (*"persone"*) and use two different ways of persuading (*"due maniere diverse"*). Four weeks later, in Letter 16 (28 December 1666), she sharply rejects Adami's optimism that Swedish attitudes have softened (*"loro siano mutati di [sentimenti]"*), warning that the Grand Chancellor — Magnus Gabriel De la Gardie (*"il Gr. Cancelliere"*) — has always been opposed to her interests and always will be (*"contrario alli miei interessi"*), that she will never believe otherwise (*"lo crederò mai"*), and instructing Adami: *"ma dissimulate et mostrate di credergli"* ("but dissemble and pretend to believe him").

## The system and key
Queen Christina and Cardinal Decio Azzolino's *CIFRA GRANDE* (`key.tsv`, transcribed directly from the facsimile tables in Carl Bildt, *Christine de Suède et le cardinal Azzolino: lettres inédites (1666–1668)*, Paris, Plon, 1899, Appendices pp. 500–505, Internet Archive `christinedesude02bildgoog`):
- Digits `4` and `9` never appear in active plaintext codes; `4` and `90–93, 95–99` serve as explicit nulls (`91` at end of R1, `92` at end of R6); `49` = full stop, `94` = paragraph start.
- Two-digit homophonic Italian alphabet (`12–87`, 2–3 homophones for frequent letters, shared `u/v` on `71, 83`) plus 27 high-frequency two-digit syllables (`00 al` through `88 to`).
- Three-digit nomenclator entries for proper names and offices (`758 = Svezia`, `868 = Gr. Cancelliere`).
- No word division inside cipher runs; digits run continuously on the manuscript and are segmented uniquely because `4` and `9` mark nulls and 3-digit nomenclator entries (`758`, `868`) begin with digits that cannot form valid 2-digit prefixes at those positions.

## Transcription, adjudication, and replay
Two isolated blind AI readers (`transcription/passA.txt` and `transcription/passB.txt`, zero key or Bildt contact) transcribed all 254 raw digits across R1–R9. They differ at **three places**, all before a 0: R1 pos 33, R4 pos 19 and R9 pos 3, where Pass A leaves `[2/1]` open and Pass B has a plain `2` (`20 = gli`). The final text has `1` (`10 = di`), chosen by the shape of the figure at 10× zoom and by the sense (*dimora*, *diverse*, *dissimulate*). All other digits agree. Two features were flagged by the readers:
  1. Christina's secretary writes `1` before `0` (`10 = di`, six occurrences across R1, R4, R5, R9) with a narrow slanted downstroke and short horizontal foot, which Pass A independently noted as visually distinct from the broad arched `2` before `0` at the end of R9 (`20 = gli` in `58520.`).
  2. A small ink blot over the upper stroke of R4 pos 16 (`[5/3]` in Pass A, `[5/9]` in Pass B), resolved cleanly as `5` (`85 = r` in `maniere`) at 10× zoom.
- One genuine clerk-on-paper digit slip is preserved **verbatim** in `transcription_letter14.txt`: in R4 pos 13–14, the clerk wrote a clear horizontal top bar over `1`, producing `72` (`t`) instead of `12` (`e`) in `manie{+e}re`. `verify_replay.py` decodes it mechanically as `duemanitrediuerse` without silent alteration.

## Prior work checked (25 Dec 2026)
- Cyphersolver (`origin/main` at `8c3eb5033e1`): 0 matches in `targets/`, `catalogue.json`, or `research/` for `A0040364`, Vol. 283, or Lorenzo Adami.
- Carl Bildt, *Christine de Suède et le cardinal Azzolino: lettres inédites (1666–1668)* (Paris, 1899): prints the *CIFRA GRANDE* key table (pp. 500–505) and Christina's correspondence with Azzolino, but does not contain these two Hamburg letters to Lorenzo Adami.
- J. Arckenholtz, *Mémoires concernant Christine* vols. 2-4: Brice Dudout (review of PR #4175, 26 Dec 2026) searched the machine-read text; Adami is named, these two letters were not found (not an exhaustive search).
- Web searches for `"Lorenzo Adami"` with `"30 novembre 1666"`, `"28 dicembre 1666"`, `"continua dimora in Svezia"`, `"ma dissimulate et mostrate di credergli"`, and `"A0040364"`: no prior decipherment or printed text of the cipher passages found.

## Transcription doubts
All transcription passes (blind Pass A, blind Pass B, and 10× zoom adjudication checks) were performed by AI sessions without an independent human eye-check of every individual digit.
- `[1/2]0` (Letter 14 R1 pos 33, R4 pos 19; Letter 16 R5 pos 27, R9 pos 3 & 35) - read: `10` (`di`); checked: image, decode, transcription; Pass A independently noted all six positions before `0` share a narrow slanted downstroke + short rightward foot distinct from the broad arched `2` in R9 final `20` (`gli`); 10× zoom confirms `10`.
- `1[1/2]` (Letter 14 R1 pos 19–20) - read: `11` (`et`); checked: image, decode, transcription; both blind passes flagged `1[1/2]` on the same narrow footed `1` stroke before `03` (`con`); 10× zoom confirms `11`.
- `8[5/3]` / `8[5/9]` (Letter 14 R4 pos 15–16) - read: `85` (`r` in `maniere`); checked: image, decode, transcription; small upper ink blot flagged by both blind passes; visible lower curve sweeps left as `5`, confirmed at 10× zoom (and digit `9` never occurs in active CIFRA GRANDE codes).
- `72` (Letter 14 R4 pos 13–14) - read: `72` (`t`, kept verbatim; clerk slip for `12` = `e` in `manie{+e}re`); checked: image, decode, transcription; both blind passes agreed unconditionally on `72`, and 10× zoom shows an unmistakable horizontal bar forming `7`.

## Remaining gaps
- One single-letter clerk-on-paper slip in Letter 14 R4 (`72` = `t` written for `12` = `e` in `manie{+e}re`) - blocker: illegible; the figure `72` is crisp on the scan and kept verbatim, but written wrong on paper by the secretary; no second copy of Letter 14 exists in Vol. 283 (`A0040364`).

## Escalation
- [x] siblings: swept all digitised Queen Christina letters in Riksarkivet Ericsbergsarkivet Vol. 283 (`A0040364`, 50+ scanned leaves checked); only Letters 14 (`img 225`) and 16 (`img 230`) carry bare Italian *CIFRA GRANDE* passages.
- [x] clear-pages: checked all surrounding leaves of both letters (`images 224–227` and `230–231`); no clear copy or contemporary interlinear decipherment accompanies either letter.
- [x] known-keys: verified Queen Christina & Cardinal Azzolino's published *CIFRA GRANDE* table directly against facsimile scans of Bildt (1899), Appendices pp. 500–505; applied completely unchanged (`127/127` tokens mapped).
- [x] print: checked Bildt (1899) full text and web sources for Christina's Nov–Dec 1666 letters to Lorenzo Adami; no printed decipherment of these cipher passages found.
- [x] key-rebuild: not needed (published *CIFRA GRANDE* key applies unchanged).
- [x] retry: 10× zoom verification of every blind ambiguity completed; deterministic replay (`verify_replay.py`) and statistical validation (`docs/_validate.py`) verified.
