# Johan Isbrants to Johan de Witt, June 1665

Two Stockholm dispatches of 3 and 14/24 June 1665 carry unglossed cipher passages; 45 of 49 cipher words can be read with the sense of the letter (22 of 22 on 24 June, 23 of 27 on 3 June), and 26 of the 49 follow from the key alone.
On 24 June, Isbrants reports that Ambassador Terlon warned Sweden would not accept the Dutch reading of the Elbing elucidations, and that Sweden's Chancellor said Holland and Sweden would both rather have war than yield — reflecting a leak of Amsterdam's advice.
On 3 June, he writes that Swedish councillors tied to the African Company may resist a settlement knowing Sweden cannot provide treaty aid, and asks De Witt how to block further dealings and treaty ratification with England.

Status: read in part (on the key alone 26 of 49 cipher words, 53.1%: `1665-06-24` 13 of 22, `1665-06-03` 13 of 27; with the words chosen by sense 45 of 49; 26 December 2026).

Craig Vander Galien checked eleven disputed signs by eye, blind, with four hidden control signs (here `1665-06-03` P2 seq 32 = `18`, P8 seq 70 = undecidable `560`/`568`, and hidden control P9 seq 96 = `15`). The rest of the figures and readings were checked only by AI models (internal).

AI disclosure. Google Gemini models found, transcribed and read these passages and reviewed the result; Anthropic Claude organised the work and checked single signs. All model reviews were internal. Craig Vander Galien is responsible for the submission.

Count on the key alone (maintainers' review, 26 December 2026): most signs stand for four or five letters. A spelled word counts only when the five columns allow no other Dutch word of that length in `lang/lexicons/nl.json.gz`. That holds for *elucidatie*, *advys*, *Amsterdam*, *Terlon*, *ryxcancelaer*; *ryxraden*, *in* (P1), *gelegentheyt*, *aennemen*, *om*. The other 19 spelled words (*van*, *als*, *het*, *selve*, *niet*, *willen*, *met* ...) are chosen by sense. The table below counts them as read.

| document | shelfmark | cipher words read with the sense / all | holes | share | state |
|---|---|---:|---:|---:|---|
| `1665-06-24` (14/24 June 1665) | `NL-HaNA 3.01.17 inv. 2029:0005L` | 22/22 | 0 | 100.0% | read in part (13/22 on the key alone) |
| `1665-06-03` (3 June 1665) | `NL-HaNA 3.01.17 inv. 2029:0003L` | 23/27 | 4 (`551`, `560`/`568`, `18`, `ratific[...]atie`) | 85.2% | read in part |

## The system and the key

- **Five-column cipher used without indicators (`key.tsv`, 153 gloss-attested entries):** Tables `33–37` (108 letter entries on `1–4` and `8–31`) plus 45 three-digit nomenclator codes (`204–603`), all rebuilt directly from contemporary interlinear glosses in Isbrants's later dispatches (`3.01.17 inv. 2029–2030`). In June 1665 Isbrants mixed letters from all five columns without writing column indicators (he added `33:`–`37:` prefixes by December 1665), turning `8–31` into a 4–5-way polyphonic cipher (`1–4` map uniquely to `a`) that De Witt's office left unglossed.
- **Evidence for the key and mechanism:** On the contemporarily glossed dispatch of 12/22 July 1665 (`2029:0012R–0013L`), still written without column indicators, 10 of 10 non-Table-33 letters hit exact entries in Tables `34–37` (`p = 3.54e-09`). On the sealed post-freeze held-out letter `2030:0136L`, the frozen key scored `66/67` exact words (`343/347` letters; `67/67` semantic, single spelling *hyr* vs *hier*) and `1/1` nomenclator (`252 = Bremen`).
- **Polyphonic caveat:** Because each sign in `8–31` maps to 4–5 glossed letters, individual spelled words rely on 17th-century Dutch vocabulary and sentence context rather than a 1-to-1 bijection. On `1665-06-24`, `van elucidatie`, `advys van Amsterdam`, `als`, and `van` rank `#1` under an unbiased DBNL 17th-century Dutch word-lattice decoder; `Terlon` (`#2`) and `als het selve houden` (`#3`) are forced by the surrounding clear Dutch.
- **Prior art and clear copies:** Absent from Fruin/Kernkamp/Japikse, Scheurleer Vols. 1–6, Thurloe, *Urkunden* Vols. 7–8/11–12, Aitzema Vol. 5 (`bsb11055317`), and sampled spreads of `1.01.02 inv. 11133–11134`. Undigitized `1.01.02 inv. 7177`, `inv. 12585.43`, and Japikse (1900) could not be checked online (`prior_solution.exists = "unknown"`).

## Checks

- **Transcription checks:** `1665-06-24` (`82` tokens: `8` in P1–P2 + `74` in P3–P8) matched its pre-key blind lock figure-for-figure in internal blind checks (`Gemini 4 Carbon`). On `1665-06-03`, internal blind checks settled `307` (`Sweden`), `willen`, and `weeren`; Craig Vander Galien's blind eye check confirmed P2 seq 32 is the cipher figure `18` (not clear `is`, unexplained by `key.tsv`) and judged P8 seq 70 undecidable between `560` and `568` (stays unread).
- **Replay and statistical controls:** `docs/_replay.py isbrants1665 --check` reproduces both letters with declared 5-table `POLYPHONY` and `0` unmarked differences. `docs/_validate.py` marks the target `not applicable` because it is polyphonic (`30.1%` off commonest value). Polyphonic-aware DBNL word-lattice controls beat `1,000/1,000` cyclic table shifts and `1,000/1,000` vowel-preserving polyphonic permutations (`z = +5.97 / +6.22` combined, `p = 0.001`).

## Transcription doubts

- `13` (`1665-06-24` P3 seq 16, `2029:0005L` L19) - read: `13` (`e` in `ryxcancelaer`); checked: image, decode, transcription; pre-key lock flagged `13_or_18?`, confirmed `13` by internal blind check on enlarged crop.
- `18` (`1665-06-24` P5 seq 28, `2029:0005L` L20) - read: `18` (`l` in `als`); checked: image, decode, transcription; pre-key lock flagged `18_or_10?`, confirmed `18` by internal blind check.
- `307` (`1665-06-03` P1 seq 12, `2029:0003L` L09) - read: `307` (`Sweden`); checked: image, decode, transcription; pre-key lock flagged `309_or_307_or_305?`, settled as `307` against same-hand `307` control by internal blind check.
- `28,10,18,21,20,30` (`1665-06-03` P7 seq 47–52, `2029:0003L` L14) - read: `28, 10, 18, 21, 20, 30` (`willen`); checked: image, decode, transcription; internal blind check confirmed Isbrants's open-top `8` in `28` and `18`.
- `28` (`1665-06-03` P9 seq 93, `2029:0003L` L19) - read: `28` (`w` in `weeren`); checked: image, decode, transcription; internal blind check confirmed open-top `8` (`28`).
- `560` or `568` (`1665-06-03` P8 seq 70, `2029:0003L` L18) - read: unread hole `[...]`; checked: image, decode, transcription; internal models read open-top `8` (`568`, unglossed), while Craig Vander Galien's blind eye check could not tell between `560` and `568`, so kept unread.
- `18` (`1665-06-03` P2 seq 32, `2029:0003L` L11 before `om volgens`) - read: unread hole `[...]`; checked: image, decode, transcription; Craig Vander Galien's blind eye check confirmed the cipher figure `18` (not clear `is`), which maps to `l/o/z/r` in `key.tsv` (Table 34 slot `18` unglossed) and does not explain a Dutch word here, so kept unread.
- `BLOT` (`1665-06-03` P9 seq 82, `2029:0003L` L18) - read: unread hole `ratific[...]atie`; checked: image, decode, transcription; ink blot obliterates one token between `22` (`c`) and `2` (`a`).

## Remaining gaps

- 19 spelled words that the five columns allow in more than one way - blocker: no-key-material; the writer did not mark the column, and the sense chooses. A clear copy would settle them.
- `1665-06-03` P5 `551` - blocker: open-codes; no contemporary gloss found in `3.01.17 inv. 2029–2030`.
- `1665-06-03` P8 seq 70 (`560` or `568`) - blocker: illegible; Craig Vander Galien's blind eye check judged the final digit undecidable between `560` and `568`, so held unread.
- `1665-06-03` P2 seq 32 (`18` before `om volgens`) - blocker: no-key-material; confirmed as cipher figure `18` by blind eye check, but `key.tsv` (`l/o/z/r`, Table 34 slot `18` unglossed) does not explain a Dutch word here.
- `1665-06-03` P9 seq 82 (`ratific[...]atie`) - blocker: illegible; physical ink blot obliterates one token on `2029:0003L` L18.

## Escalation

- [x] siblings: all glossed sibling letters in `3.01.17 inv. 2029–2030` inspected on 5000 px scans to build `key.tsv` and test `2029:0012R–0013L` and `2030:0136L`.
- [x] clear-pages: checked `inv. 2029–2030` and sampled `1.01.02 inv. 11133–11134`; `1.01.02 inv. 7177` and `12585.43` are undigitized.
- [x] known-keys: checked `beuningen1653`, `nieupoort1655`, `beuningen1666`, and `ysbrandts` April 1666 sliding alphabet; June 1665 uses Isbrants's own 5-column table `33–37`.
- [x] print: searched Fruin/Kernkamp/Japikse, Scheurleer Vols. 1–6, Thurloe, *Urkunden* Vols. 7–8/11–12, and Aitzema Vol. 5 (`bsb11055317`); Japikse (1900) unchecked offline.
- [x] key-rebuild: all 5 letter columns (`108` entries) and `45` nomenclator codes rebuilt from full-size glosses; `551` and `568` never appear glossed in `inv. 2029–2030`.
- [x] retry: 19 doubtful spots checked blind internally and seq 32 / seq 70 checked blind by eye by Craig Vander Galien; the four remaining gaps on `1665-06-03` are open, unexplained, undecidable, or blotted.

## Files

- `key.tsv`: 153 gloss-attested entries across Tables `33–37` and `NOM`.
- `transcription.txt`, `decryption.txt`: cipher passages and per-token polyphonic letter sets.
- `reading.md`, `translation.md`: Dutch reading (`⟦...⟧`) and English translation.
- `replay.py`, `replay.tsv`, `replay.json`, `validation.tsv`: mechanical replay and token pairs.
- `PRIOR_ART.md`, `profile.json`: prior-art audit and structured record.
