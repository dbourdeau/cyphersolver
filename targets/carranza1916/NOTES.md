# carranza1916: Venustiano Carranza, Alvaro Obregon and others, 37 telegrams in the BZBK table (April-May 1916)

Status: read in part (1676 of 1850 cipher words, 90.6%, 174 holes; under the 95% bar, every unread piece with an outside blocker). 5527 and 5653: 179/194 (92.3%, `docs/_replay.py` count), key recovered from the ciphertext alone. 34 further telegrams merged on 15 December 2026 from the staging folder `carranza1916-fapecft`: 1491/1647 (90.5%, `replay_added.py`), deciphered with that key, unchanged. 5785 (Enríquez to Obregón, 11 May) added on 17 December 2026 from akmathes's PR #1893: 6/9, read with the key unchanged (section below). `docs/_replay.py` on all of them together: 1709 of 1863 words exact (91.7%), 154 marked, 0 unmarked (it splits words differently from the per-telegram audits); 9360 of 9515 units exact.

## Archival Sources and Adjacent-Folio Vetting

- **Document 1 (`#5527`, Training):** FAPECFT, Archivo Fernando Torreblanca, Fondo Alvaro Obregon, inventory 73, fols. 42-44, UNM Digital Repository item 499 (`unm_fapecft_499.pdf`, `12,000,244` bytes, `49` pages, SHA-256 `c8e9f35ad8088885e2c0e1f147b03f9d22a8dcc0e1c4885ed771a00dd7b14610`). Adjacent leaves `fols. 39-41` and `45-47` were rendered at 300 DPI and inspected visually: all are unrelated clear telegrams, and `fols. 42-44` carry no contemporary clerk decipherment (`plaintext.location: ["none"]`, `attack: "ciphertext-only"`).
- **El Colegio de Mexico Parallel Copy (`#5527`):** Inspected `fce_0011_0073.pdf` (`12,343,183` bytes, `49` pages, SHA-256 `ae3f23e8e642b42654299764e4a464954fd4bdd17170befd753195f61c250474`, from `https://repositorio.colmex.mx/pdf_viewer/m039k697f?locale=es#page=42`) at 300 DPI and 20x side-by-side (`reports/colmex_vs_unm_comparison.png`). It is an unwatermarked parallel digitization of the exact same received Ciudad Juarez copy (FAPECFT inv. 73, fols. 42-44, identical page geometry), independently confirming `35` (`han`) on fol. 42 L1, `45` (`preciso`) on fol. 43 L7, marginal overtype `99` (`e`) on fol. 43 L17-18, and all remaining received wire/encoding slips.
- **Document 2 (`#5653`, Quarantined Holdout):** FAPECFT, Archivo Fernando Torreblanca, Fondo Alvaro Obregon, inventory 75, fols. 35-36, UNM Digital Repository item 501 (`unm_fapecft_501.pdf`, `18,328,451` bytes, `96` pages, SHA-256 `7b6e986cf7bea79e59335fbb67c84b1b4a45325d7217874663dcd96c80824e54`), downloaded only after Layer-1 DigiCert RFC 3161 key freeze (`Dec 11 10:06:54 2026 GMT`). Scope is strictly Obregon's independent coded addendum after the closed quotation of Luis Gutierrez's embedded report on f. 35 (whose clear original is on ff. 83-88). Adjacent leaves `fols. 33-34` and `37-38` contain no contemporary decipherment for Obregon's addendum (`plaintext.location: ["none"]`).

## Historical Context

During the May 1916 Ciudad Juarez / El Paso conferences between Secretary of War General Alvaro Obregon and U.S. Army Chief of Staff General Hugh L. Scott over the Punitive Expedition, First Chief Venustiano Carranza wired Obregon on 2 May 1916 (`#5527`) relaying Eliseo Arredondo's assurance from Washington that Scott was authorized to negotiate U.S. troop withdrawal, instructing Obregon to propose a maximum 15-day gradual withdrawal schedule so Constitutionalist forces could garrison vacated border positions, insisting on a formal written record (*acta*), and introducing envoys Lic. Amador and Lic. Samuel Belden. Two days later (`#5653`, 4 May 1916), Obregon forwarded General Luis Gutierrez's Chihuahua battlefield report with a private coded addendum warning Carranza not to show the report to General Scott because the anti-bandit campaign in Chihuahua had been a failure that would embarrass Mexico before the U.S. government, while noting that Scott had offered him a report on General Pershing's operations.

## Cipher Mechanism

Mexican Constitutionalist 4-band shifted-alphabet numerical substitution cipher (`carranza1915` family), using all 100 two-digit codes `01-99` plus `00` (= `100`):

- Band 1 (`01-26`): starts at `B` (`01=b, ..., 25=z, 26=a`)
- Band 2 (`27-52`): starts at `Z` (`27=z, 28=a, ..., 52=y`)
- Band 3 (`53-78`): starts at `B` (`53=b, ..., 77=z, 78=a`)
- Band 4 (`79-99, 00=100`): starts at `K` (`79=k, ..., 94=z, 95=a, ..., 99=e, 00=f`)

## Post-Freeze Transcription Corrections to `transcription.txt`

Frozen `transcription_5527.txt` (SHA-256 `b7bf5b2e...`), `transcription_5653.txt`, `key_v1.tsv`, and all files in `verification/` remain 100% untouched byte-for-byte. A 20x high-contrast pre-merge re-check (`reports/review_recheck_f42_f43.png`) identified two faint typewriter digits in `#5527` that were corrected in combined `transcription.txt` only:

1. **`fol. 43, line 7` (`es preciso`):** `15 46 99` -> `15 45 99` (`45 = r`, flat top bar of `5` confirmed at 20x -> `preciso` exact).
2. **`fol. 42, line 1` (`no se han`):** `04 36 95` -> `04 35 95` (`35 = h`, open-left bowl of `5` matching `fol. 42` reference `5`s and distinct from closed-left `6`s at 20x -> `han` exact).

## Apparatus of Marked Units and Telegraph/Encoding Slips (14 Marked Units across 15 Marked Words in `reading.md`)

All differences between mechanical key output and diplomatic Spanish are explicitly bracketed in `reading.md` (`0` silent, `0` dropped, `0` unread in `replay.json`):

### 1. Omitted Letters (Left Out in Encoding or Typing, Not 1-Digit Substitutions)
| Run | Doc | Folio | Mechanical | Diplomatic | Note |
|---|---|---:|---|---|---|
| D1_R01 | #5527 | 42 | `confrencias` | `conf[e]rencias` | Missing `e` in `conferencias` |
| D1_R11 | #5527 | 44 | `ua` | `u[n]a` | Missing `n` in `una` |
| D1_R12 | #5527 | 44 | `lienciado` | `li[c]enciado` | Missing `c` in `licenciado` |

### 2. Marginal Overtype / Extraneous Cipher Group
| Run | Doc | Folio | Received Code | Mechanical | Diplomatic | Note |
|---|---|---:|---|---|---|---|
| D1_R09 | #5527 | 43 | `99` | `e` | `se acercara [a] la linea` | Spurious marginal overtype `99` (`e`) typed below `06` at start of fol. 43 line 18; deleted with adjacent `[a]` bracket (`delm` -> `marked` in `replay.json`) |

### 3. Single-Code Substitutions (Telegraph / Encoding Slips)
| Run | Doc | Folio | Received -> Intended | Mechanical -> Diplomatic | Digit Distance |
|---|---|---:|---|---|---|
| D1_R07 | #5527 | 43 | `46 (s)` -> `36 (i)` | `ret[i]ren` | 1 (`4`->`3`) |
| D1_R08 | #5527 | 43 | `79 (k)` -> `69 (r)` | `reti[r]en` | 1 (`7`->`6`) |
| D1_R11 | #5527 | 44 | `42 (o)` -> `32 (e)` | `fu[e]rzas` | 1 (`4`->`3`) |
| D1_R11 | #5527 | 44 | `78 (a)` -> `70 (s)` | `americana[s]` | 1 (`8`->`0`) |
| D1_R12 | #5527 | 44 | `63 (l)` -> `65 (n)` | `asu[n]to` | 1 (`3`->`5`) |
| D1_R12 | #5527 | 44 | `42 (o)` -> `43 (p)` | `[p]ara` | 1 (`2`->`3`) |
| D1_R12 | #5527 | 44 | `64 (m)` -> `63 (l)` | `l[l]evando` | 1 (`4`->`3`) |
| D1_R12 | #5527 | 44 | `97 (c)` -> `95 (a)` | `[a]` | 1 (`7`->`5`) |
| D1_R12 | #5527 | 44 | `43 (p)` -> `53 (b)` / `26 (a)` -> `36 (i)` | `tam[b][i]en` | 1 (`4`->`5`), 1 (`2`->`3`) |
| D1_R12 | #5527 | 44 | `70 (s)` -> `72 (u)` | `[u]tilice` | 1 (`0`->`2`) |
| D1_R12 | #5527 | 44 | `42 (o)` -> `32 (e)` | `s[e]rvicios` | 1 (`4`->`3`) |
| D2_R04 | #5653 | 35 | `75 (x)` -> `76 (y)` | `[y] nos pondriamos` | 1 (`5`->`6`) |

## Pre-Registered Cross-Document Holdout and Statistical Validation

1. **Layer-1 Pre-Holdout Key Freeze:** `protocol/key_v1.tsv` (`B, Z, B, K`), `transcription_5527.txt`, `lexicon_v1.txt`, and training-only calibration were hashed in `verification/PRE_HOLDOUT_SHA256SUMS.txt` and stamped via DigiCert RFC 3161 (`Dec 11 10:06:54 2026 GMT`, `openssl ts -verify -> Verification: OK`) before `#5653` was downloaded.
2. **Layer-2 One-Shot Cross-Document Holdout (`verification/RESULT_v1.json`):** `MANIFEST_v1.sha256` was frozen with DigiCert RFC 3161 and evaluated one-shot by `tools/holdout/measure.py` on unseen `#5653` (`171` tokens, `8` runs): `lex = 0.7018` vs 9,999 shuffled-key controls (`mean = 0.0706`, `best = 0.2398`, `z = +15.83`, `p = 0.0001`, `0/9,999` at or above, `VALIDATED`). `tools/holdout/check.py carranza1916` returned `result: valid`.
3. **Repository Validation and Exhaustive 456,976-Key Proof:** `docs/_validate.py carranza1916` returned `verdict: pass` (score `-2.229`) on all 980 tokens; `--control` returned `verdict: fail`. Exhaustive enumeration of all `26^4 = 456,976` 4-band keys proves `BZBK` is global `#1` on both `#5527` and combined `#5527 + #5653`. Across 1,000 matched 4-cycle negative controls: token-order shuffle `z = +23.21` (`o2`) / `+30.81` (`o5_ns`), 81-code label permutation `z = +16.82` (`o2`) / `+29.88` (`o5_ns`), `0/1,000` (`p = 0.001`).
4. **Reading Audit (`docs/_check_reading.py`):** Moving the English apparatus table out of `reading.md` into `NOTES.md` allows `docs/_check_reading.py` to evaluate `reading.md` directly as Spanish prose (`shape: reading`). Any residual hole rate in `reading.md` comes solely from in-word `[...]` slip brackets splitting words (`conf[e]rencias` -> `conf` + `rencias`).

## The 34 further telegrams (merged 15 December 2026)

Credit: transcriptions, readings and translations by Craig Vander Galien with AI tools (PRs #1861, #1883).

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5526](telegrams/5526/reading.md) | 1916-05-02 | Álvaro Obregón → Venustiano Carranza | 14 | 1 | 92.9% | [English](telegrams/5526/translation.md) |
| [5658](telegrams/5658/reading.md) | 1916-05-05 | Álvaro Obregón → Venustiano Carranza | 15 | 3 | 80.0% | [English](telegrams/5658/translation.md) |
| [5659](telegrams/5659/reading.md) | 1916-05-05 | Álvaro Obregón → Venustiano Carranza | 51 | 0 | 100.0% | [English](telegrams/5659/translation.md) |
| [5753](telegrams/5753/reading.md) | 1916-05-07 | Álvaro Obregón → Venustiano Carranza | 25 | 0 | 100.0% | [English](telegrams/5753/translation.md) |
| [5777](telegrams/5777/reading.md) | 1916-05-10 | Álvaro Obregón → Venustiano Carranza | 100 | 9 | 91.0% | [English](telegrams/5777/translation.md) |
| [5894](telegrams/5894/reading.md) | 1916-04-28/29 | Venustiano Carranza → Álvaro Obregón | 21 | 6 | 71.4% | [English](telegrams/5894/translation.md) |
| [5895](telegrams/5895/reading.md) | 1916-04-29 | Álvaro Obregón → Venustiano Carranza | 58 | 4 | 93.1% | [English](telegrams/5895/translation.md) |
| [5896](telegrams/5896/reading.md) | 1916-04-29 | Álvaro Obregón → Venustiano Carranza | 57 | 2 | 96.5% | [English](telegrams/5896/translation.md) |
| [5525](telegrams/5525/reading.md) | 1916-05-02 | Francisco R. Serrano → Venustiano Carranza | 13 | 3 | 76.9% | [English](telegrams/5525/translation.md) |
| [5528](telegrams/5528/reading.md) | 1916-05-02 | Baldomero Almada → Venustiano Carranza | 46 | 0 | 100.0% | [English](telegrams/5528/translation.md) |
| [5646](telegrams/5646/reading.md) | 1916-05-01 | Venustiano Carranza → Álvaro Obregón | 22 | 9 | 59.1% | [English](telegrams/5646/translation.md) |
| [5647](telegrams/5647/reading.md) | 1916-05-01 | Álvaro Obregón → Venustiano Carranza | 12 | 3 | 75.0% | [English](telegrams/5647/translation.md) |
| [5648](telegrams/5648/reading.md) | 1916-05-01 | Álvaro Obregón → Venustiano Carranza | 45 | 1 | 97.8% | [English](telegrams/5648/translation.md) |
| [5649](telegrams/5649/reading.md) | 1916-05-03 | Venustiano Carranza → Álvaro Obregón | 54 | 4 | 92.6% | [English](telegrams/5649/translation.md) |
| [5650](telegrams/5650/reading.md) | 1916-05-03 | Álvaro Obregón → Venustiano Carranza | 360 | 23 | 93.6% | [English](telegrams/5650/translation.md) |
| [5654](telegrams/5654/reading.md) | 1916-05-04 | Álvaro Obregón → Venustiano Carranza | 71 | 8 | 88.7% | [English](telegrams/5654/translation.md) |
| [5655](telegrams/5655/reading.md) | 1916-05-04 | Álvaro Obregón → Venustiano Carranza | 29 | 5 | 82.8% | [English](telegrams/5655/translation.md) |
| [5656](telegrams/5656/reading.md) | 1916-05-04 | Venustiano Carranza → Álvaro Obregón | 70 | 18 | 74.3% | [English](telegrams/5656/translation.md) |
| [5657](telegrams/5657/reading.md) | 1916-05-04 | Venustiano Carranza → Álvaro Obregón | 51 | 2 | 96.1% | [English](telegrams/5657/translation.md) |
| [5660](telegrams/5660/reading.md) | 1916-05-05 | Álvaro Obregón → Venustiano Carranza | 19 | 0 | 100.0% | [English](telegrams/5660/translation.md) |
| [5662](telegrams/5662/reading.md) | 1916-05-05 | Venustiano Carranza → Álvaro Obregón | 11 | 2 | 81.8% | [English](telegrams/5662/translation.md) |
| [5664](telegrams/5664/reading.md) | 1916-05-05 | Álvaro Obregón → Venustiano Carranza | 12 | 0 | 100.0% | [English](telegrams/5664/translation.md) |
| [5751](telegrams/5751/reading.md) | 1916-05-06 | Álvaro Obregón → Venustiano Carranza | 63 | 5 | 92.1% | [English](telegrams/5751/translation.md) |
| [5752](telegrams/5752/reading.md) | 1916-05-06 | Venustiano Carranza → Álvaro Obregón | 74 | 11 | 85.1% | [English](telegrams/5752/translation.md) |
| [5764](telegrams/5764/reading.md) | 1916-05-08 | Venustiano Carranza → Álvaro Obregón | 25 | 6 | 76.0% | [English](telegrams/5764/translation.md) |
| [5769](telegrams/5769/reading.md) | 1916-05-09 | Álvaro Obregón → Venustiano Carranza | 38 | 0 | 100.0% | [English](telegrams/5769/translation.md) |
| [5780](telegrams/5780/reading.md) | 1916-04-01 | Álvaro Obregón → Venustiano Carranza | 25 | 0 | 100.0% | [English](telegrams/5780/translation.md) |
| [5781](telegrams/5781/reading.md) | 1916-04-01 | Álvaro Obregón → Venustiano Carranza | 69 | 0 | 100.0% | [English](telegrams/5781/translation.md) |
| [5892](telegrams/5892/reading.md) | 1916-05-02 | Álvaro Obregón → Venustiano Carranza | 41 | 0 | 100.0% | [English](telegrams/5892/translation.md) |
| [5897](telegrams/5897/reading.md) | 1916-04-30 | Venustiano Carranza → Álvaro Obregón | 28 | 10 | 64.3% | [English](telegrams/5897/translation.md) |
| [5898](telegrams/5898/reading.md) | 1916-04-30 | Álvaro Obregón → Venustiano Carranza | 48 | 3 | 93.8% | [English](telegrams/5898/translation.md) |
| [5970](telegrams/5970/reading.md) | 1916-04-28 | Unconfirmed sender → Álvaro Obregón | 63 | 18 | 71.4% | [English](telegrams/5970/translation.md) |
| [UNM 507 f.33](telegrams/unm507f33/reading.md) | 1916-05-10 | Álvaro Obregón → Venustiano Carranza | 14 | 0 | 100.0% | [English](telegrams/unm507f33/translation.md) |
| [UNM 507 f.80](telegrams/unm507f80/reading.md) | 1916-05-10 | Álvaro Obregón → Venustiano Carranza | 3 | 0 | 100.0% | [English](telegrams/unm507f80/translation.md) |

### What they say

- **5526** (1916-05-02, Álvaro Obregón → Venustiano Carranza). Acting on Carranza's previous coded wire, Obregón says he is writing to General Calles to instruct him to remain in command of the forces in Sonora until further orders. The verb for remaining is damaged by one letter.
- **5658** (1916-05-05, Álvaro Obregón → Venustiano Carranza). Obregón reports that General [Scott] has just told him he received instructions from his government for the new conference. The name, the verb meaning “has just” and part of “received” have damaged letters. The second encrypted passage reads “the new conference” intact.
- **5659** (1916-05-05, Álvaro Obregón → Venustiano Carranza). Obregón asks Carranza to make every effort to decide the memorandum so that he can present it early the next morning. Delay, he says, gives the press scope for false interpretations and puts him personally in a painful, false position. He closes by asking Carranza to attend to his plea. The word beginning the last cipher interval is incomplete.
- **5753** (1916-05-07, Álvaro Obregón → Venustiano Carranza). Obregón reports that he has ordered General Treviño to march to Torreón and General Calles to leave that night for Sonora to take command of that state's troops. The statement records orders he says he issued.
- **5777** (1916-05-10, Álvaro Obregón → Venustiano Carranza). Francisco S. Elías arrived that afternoon from New York. From what he had heard and seen on the journey, Elías had expected to find that war had already broken out. Obregón reports alarm along the route and newspaper extras announcing the outbreak of hostilities. A list of border towns is damaged. He says Scott told Licenciado Amador that he would hold the conference and then leave the border whatever the outcome, considering his commission finished. Obregón fears excitement in the United States will grow if the talks end without a definitive result. The belief that war had begun is attributed to the traveler and to press reports.
- **5894** (1916-04-28/29, Venustiano Carranza → Álvaro Obregón). Carranza reports that someone has left for Sonora to take charge of the state's government. The damaged name is consistent with [Adolfo de la Huerta]. Carranza tells Obregón to arrange the military command so General Elías Calles can also come on Obregón's return. The addressee and the destination Sonora are legible. The proposed identification rests on damaged letters.
- **5895** (1916-04-29, Álvaro Obregón → Venustiano Carranza). Obregón describes the opening meeting at the Ciudad Juárez customs house. Scott came with Funston and two staff officers. Obregón lists Treviño, Serrano and Consul García on his side, with García as official interpreter. Scott had brought his own interpreter. Obregón reports that Scott insisted the American troops should remain in Mexico and presented this as President Wilson's opinion. Obregón says he argued for withdrawal, considered prolonged occupation dangerous and maintained that the military problem against Villa had ended. The passage describing subsequent pursuit is damaged. The close appears to arrange for the talks to resume the following day.
- **5896** (1916-04-29, Álvaro Obregón → Venustiano Carranza). Obregón acknowledges reports of a landing of supplies and equipment for the enemy near Acapulco and of a possible attack on the port by Salgado, who is expecting another consignment. He acknowledges orders to the transports Guerrero, Carranza and Pacífico. The Guerrero had instructions to load the remaining artillery at Guaymas and take it to Manzanillo. Obregón asks for a change so the Guerrero can complete that service before going on watch. These are reported intentions and intelligence.
- **5525** (1916-05-02, Francisco R. Serrano → Venustiano Carranza). After quoting the public press notice, Serrano says Obregón wants to speak with Carranza as soon as the conference ends, and that it has been very interesting. It is read with BZBK; the three words that use sign 98 for e are holes.
- **5528** (1916-05-02, Baldomero Almada → Venustiano Carranza). Almada says he has returned from El Paso as Obregón's messenger. The conference with Scott has lasted six hours and will probably continue for another hour. Obregón wants to speak by telegraph with Carranza afterward. The clear heading calls this Clave General Obregón.
- **5646** (1916-05-01, Venustiano Carranza → Álvaro Obregón). Carranza answers Obregón's cipher message of the previous day: while the international question with the United States is unsettled, Calles is to keep the command of the Sonora forces; once a satisfactory arrangement is reached he is to be replaced there and come with Obregón to Mexico City to confer with Carranza.
- **5647** (1916-05-01, Álvaro Obregón → Venustiano Carranza). Obregón acknowledges Carranza's cipher message of the day before: in the conferences with General Scott he will insist on the withdrawal of the American forces, and he notes that Arredondo has received the same instructions.
- **5648** (1916-05-01, Álvaro Obregón → Venustiano Carranza). Obregón reports that by noon Scott had said nothing about resuming the conferences, and that American forces had kept entering Mexico by Columbus, some two thousand more men during the days of the conferences.
- **5649** (1916-05-03, Venustiano Carranza → Álvaro Obregón). Carranza answers Obregón's message transcribing the memorandum on the withdrawal of the American forces: before he gives instructions, Generals Gutiérrez and Pershing are to report to Obregón and to Scott on their operations in pursuit of Villa, stating how often Villa was beaten by either force, separately or together, and Obregón is to send him the reports.
- **5650** (1916-05-03, Álvaro Obregón → Venustiano Carranza). Obregón's long report of 3 May to Carranza on the Scott negotiations: he never meant to give the minute the rank of a treaty, only that the United States should publish it as a declaration and begin withdrawing; he defends the penultimate clause by quoting the English text of the preceding one, argues that the withdrawal itself would be a victory, insists that no treaty be signed, and asks Carranza to send the memorandum back with his changes.
- **5654** (1916-05-04, Álvaro Obregón → Venustiano Carranza). Obregón explains that the conference with Scott two days earlier was private, and that they agreed privately to submit a draft of declarations to both governments, without the form of an official agreement, since accepting conditions for the American withdrawal would sanction the invasion; the declarations could be made by the two governments or by Scott and himself.
- **5655** (1916-05-04, Álvaro Obregón → Venustiano Carranza). Obregón reports sending Serrano and a second man whose name appears to be Baldomero Almada to ask Scott for a report. Scott said he would prepare it and send it. The recovered words for operations and for the American expedition contain errors. The day of the month is covered on the sheet and comes from the dossier.
- **5656** (1916-05-04, Venustiano Carranza → Álvaro Obregón). Carranza forwards to Obregón his answer to Calles: the appointment of Adolfo de la Huerta as governor of Sonora is not a dismissal; Carranza needs Calles in another important state of the centre, as proof of his confidence, and wants him to come and confer, with Obregón, once the international conferences are settled.
- **5657** (1916-05-04, Venustiano Carranza → Álvaro Obregón). Carranza explains why he wants Scott to report on Pershing's operations: if no agreement is reached the report can be used diplomatically, or Scott's refusal will show; he insists on these points and on changing the memorandum, since it will be the basis of the American answer to his pending note on the withdrawal of the troops.
- **5660** (1916-05-05, Álvaro Obregón → Venustiano Carranza). Obregón says an effort continues to remove Consul García from his office. He tells Carranza that preventing it would be another act of justice. Both cipher passages read throughout.
- **5662** (1916-05-05, Venustiano Carranza → Álvaro Obregón). In reply to the warning about Consul García, Carranza says he will remain in El Paso since there is no reason to remove him. The proper article before Paso and the word for removal contain errors. Compare the separate outgoing wire 5660.
- **5664** (1916-05-05, Álvaro Obregón → Venustiano Carranza). Obregón forwards Scott's report on the American operations against the Villistas and adds, in cipher, that General Luis Herrera spoke so enthusiastically of the effectiveness of the American movements that Obregón, as a Mexican, felt mortified.
- **5751** (1916-05-06, Álvaro Obregón → Venustiano Carranza). Obregón quotes Carranza's suspicion that the memorandum was inspired by the American government and protests, hurt, that after a twelve-hour conference Carranza does not credit his report and thinks him an unwitting instrument of Scott and his government.
- **5752** (1916-05-06, Venustiano Carranza → Álvaro Obregón). Carranza explains that by saying the American government inspired the memorandum he meant its essence: the time limit for the withdrawal and the right to suspend it if incidents occurred, which Obregón had tried and failed to obtain from Scott; the memorandum is to be drawn up as it stands.
- **5764** (1916-05-08, Venustiano Carranza → Álvaro Obregón). Carranza, told of Pershing's message to Funston, warns that such an incident would justify, under the memorandum, suspending the American withdrawal, and that his enemies will try to make the bands attack Mexican or American troops so that the Americans stay and the people turn against the government.
- **5769** (1916-05-09, Álvaro Obregón → Venustiano Carranza). In his own passage after Herrera's report, Obregón tells Carranza he keeps receiving complaints of outrages by Murguía's forces; Scott too has reliable news of them, including that on occupying a town they hanged its civil authorities; Obregón has written to Murguía to stop the excesses and asks Carranza to act as well.
- **5780** (1916-04-01, Álvaro Obregón → Venustiano Carranza). Obregón says his talks with General Scott have yet to resume because Scott has been conferring with Washington since Saturday night. The sheet is typed April 1. That date conflicts with the late-April start of the documented border conferences. This edition preserves the date on the sheet and leaves its correction open.
- **5781** (1916-04-01, Álvaro Obregón → Venustiano Carranza). Obregón reports that, by reliable unofficial sources, Scott came authorised only for military matters of the Chihuahua campaign, not to negotiate the American withdrawal, which belongs to the State Department; he thinks his mission should be considered ended.
- **5892** (1916-05-02, Álvaro Obregón → Venustiano Carranza). Obregón reports that by 11 a.m. nothing had been said about resuming the conferences; he will wait until eleven the next day and then ask Scott when the talks can resume.
- **5897** (1916-04-30, Venustiano Carranza → Álvaro Obregón). Carranza tells Obregón to insist in the conferences with Scott on the withdrawal of the American forces, and says he is instructing Arredondo to act in the same sense before the American [government].
- **5898** (1916-04-30, Álvaro Obregón → Venustiano Carranza). Obregón acknowledges the appointment of Adolfo de la Huerta to govern Sonora; Adolfo and Huerta are recovered from two cipher intervals. He discusses who should receive Calles's forces, refers to Calles's return to Sonora, and asks whether he should leave before the international dispute is resolved. The letterhead supplies the date.
- **5970** (1916-04-28, Unconfirmed sender → Álvaro Obregón). A Chapultepec telegram (the signature is cut off) reports that the enemy landed arms, ammunition and equipment near Acapulco, that Salgado expects more supplies to attack the port, and that the war transports Jesús Carranza and Pacífico have been ordered to patrol the coast from Manzanillo to Salina Cruz.
- **UNM 507 f.33** (1916-05-10, Álvaro Obregón → Venustiano Carranza). Obregón asks Carranza's approval to keep Amador in Ciudad Juárez for a few days while the international question is settled. The original says en esta, meaning here. The place comes from the clear dateline.
- **UNM 507 f.80** (1916-05-10, Álvaro Obregón → Venustiano Carranza). Obregón acknowledges Carranza's instruction and says he will refrain from making the declarations in question. The recovered words give only the verb phrase. The independent BZBK table predicts it. The short internal fit selects a different table.

## 5785, from PR #1893 (merged 17 December 2026)

Credit: transcription, reading and translation by akmathes (Allen Matheson) with AI tools, PR #1893 (head 93691b94c) and issue #1885; integrated and reviewed here by an AI agent for the maintainers (scan not reopened).

| Telegram | Date | From → to | Cipher words | Holes | Read | English |
|---|---|---|---:|---:|---:|---|
| [5785](telegrams/5785/reading.md) | 1916-05-11 | Ignacio C. Enríquez → Álvaro Obregón | 9 | 3 | 66.7% | [English](telegrams/5785/translation.md) |

- **5785** (1916-05-11, Ignacio C. Enríquez → Álvaro Obregón; FAPECFT inv. 82 f. 45, [UNM item 508, PDF p. 45](https://econtent.unm.edu/digital/api/collection/fapecft/id/508/download#page=45)). Enríquez, signing as interim governor of Chihuahua (service no. 17, catalogue entry 5785), acknowledges Obregón's message of the day before and asks to be told when Obregón passes on his way south: he would like the honour of accompanying him to Mexico City, where he needs to discuss matters of great importance. The cipher carries *me permita honor [acompañarle] a México* and *ir [a tratar]*; the rest is clear.

akmathes first read 5785 with 57 values of his own fitted on 5650 (a weak test on its own: 3 of 1,000 shuffles as high); 55 of them equal BZBK, which was published in PR #1857 before his issue, and BZBK gives his later literal at 38 of 40 signs and z for the two 94s his table left open. So 5785 is read here with BZBK unchanged (read with known key) and his table is an independent check ([controls](telegrams/5785/CONTROLS.md); his tables and replays in `telegrams/5785/akmathes/`). His *ir [a] tr[a]tar* is written *ir [a tratar]* here, since this folder brackets whole words; by this folder's count the bracket is two holes (akmathes counted 8 words and 2 holes, leaving out the supplied *a*).

## The key (added telegrams)

The four rows begin at signs 01, 27, 53 and 79 and count forward through A–Z, with wraparound, from the letters B Z B K. Published by impossiblebearclaw in PR #1857 (5527 and 5653). It was recovered independently in PR #1861 from 5527 and returned again by separate exhaustive searches on each of the eight telegrams of that PR (722.5 nats ahead of the runner-up together). Here it is applied unchanged as a known key. 00 is the 100th sign (F).

Method: read with known key. The [key](key.tsv) lists all 100 signs; [controls](CONTROLS.md) gives the held-out and planted tests.

## 5525 and sign 98 (added telegrams)

PR #1883 read 5525 (Serrano to Carranza, 2 May) with a table BZBL that differs from BZBK only in the fourth row. The difference rests on one sign: 5525 uses no fourth-row sign other than 98, three times, each where the sense wants *e* (*conferenciar*, *inmediatamente*, *interesante*); BZBK gives 98 = *d*. In the other BZBK telegrams 98 reads *d* in nine words (*Arredondo*, *mortificado*, *suspenderían*, *reanudadas*, *terminado*, *sábado*, *comunicado*, *mando*, *retirada*), and once, in 5662 (*dl* for *El*), a BZBK writer also used 98 for *e*. One sign in one telegram cannot show a separate table, and the 5662 case shows the same d/e confusion inside BZBK. So 5525 is placed here under BZBK, 98 = *e* is recorded as a variant of this telegram, and the three words that use it are counted as holes (blocker too-short: a variant seen in one telegram only). The BZBL fit led BZBK by only 3.6 nats on the training signs. The per-telegram controls of 5525 are the original frozen BZBL fit, kept unchanged as a record.

## How to read the texts (added telegrams)

Each telegram folder has the transcription (`transcription.txt`), the literal output of the table run by run with a word audit (`decryption.tsv`), the Spanish reading (`reading.md`) and an English translation (`translation.md`). In the reading, ⟦ ⟧ encloses what was sent in cipher; the words between the spans were sent in clear. Spaces, accents and punctuation are editorial. Square brackets mark every word that is not the table’s exact output: a slip, a damaged sign, lost letters. In the word audit a bracket gives the literal letters first and the reading after a vertical bar.

Counting: each cipher word counts once. A word split across a page break, a torn edge or the boundary with clear text is one word (in the audit its second part starts with +). Abbreviations whose letters are the table’s output count as read. Each bracketed word is a hole; a bracket covering several words counts that many. Losses whose extent cannot be measured are listed under Remaining gaps and are not counted. `python3 targets/carranza1916/replay_added.py` recomputes every count.

Full cipher bodies: 5646, 5647, 5648, 5649, 5650, 5654, 5656, 5657, 5664, 5751, 5752, 5764, 5769, 5781, 5892, 5897, 5970 were transcribed in full on 2026-12-11. Two vision models (Gemini 4 Neon and GPT-6.2 Sol) transcribed each page independently; their agreement is given in each `transcription.txt` header; every disagreement was settled on the scan or with the table and the sense, and the sign that remains in doubt is marked `?`. The earlier collated excerpts are kept in each telegram’s `frozen/VERIFIED_PASSAGES.txt`.

## Related folders (added telegrams)

The other telegrams of PR #1893 are in `alvarado1916` (Marte), `alvarado1920` (Palermo), `washington1916`, `garcia1916`, `cabrera1916` (Cabrera–Amador) and `castro1916` (5783). The other telegrams of PRs #1861 and #1883 are in `castro1916` (UTLH), `millan1916` (ZFLH), `pablogonzalez1916` (JKGM), `pesqueira1916` (CEED), `trevino1916` (RBHD), `murguia1916` (OHQT), `estrada1916` (RDTU), `villarreal1920` (COEN), `zertuche1920` (DTOR), `gonzalez1916` (QJSV). Each folder holds one table.

## Sources and rights (added telegrams)

The originals are in the Fondo Álvaro Obregón of the Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT). The University of New Mexico provides the facsimiles and names FAPECFT as the rights holder, with the digital surrogates under CC BY-NC-ND 4.0. Each reading links its folio; the images are linked, not copied. [UNM collection and rights record](https://econtent.unm.edu/digital/api/singleitem/collection/fapecft/id/504).

## Prior-art search (added telegrams)

Cyphersolver pull requests in all states were searched for every catalogue number, for the archive, the correspondents and the places; the 1918 *Libro Rojo* was compared passage by passage. No earlier reading of these telegrams was found. Narváez’s *Criptografía diplomática, política y militar en México, 1813–1926* (2019) and the relevant volumes of Fabela’s *Documentos históricos de la Revolución mexicana* have not been checked in full; a matching plaintext there would change the priority of the reading concerned. [Searches and results](PRIOR_ART.md).

## Reproduce (added telegrams)

```sh
python3 targets/carranza1916/replay_added.py
python3 docs/_replay.py carranza1916 --check
python3 targets/carranza1916/verify_controls_1861.py /path/to/gutenberg-files
python3 targets/carranza1916/verify_controls.py /path/to/gutenberg-files
```

The control scripts need NumPy and the three Project Gutenberg files listed in [sources.tsv](sources.tsv).

## Credit and AI disclosure (added telegrams)

Readings, translations and transcriptions by Craig Vander Galien, made with AI tools under his direction: OpenAI Codex (sign transcription, key fitting, readings and translations), Anthropic Claude (checks against the images, the regrouping by key, the hole counts), and Gemini 4 Neon with GPT-6.2 Sol as two separate transcribers of the full cipher bodies. Responsibility for the readings rests with Craig Vander Galien. The key BZBK is impossiblebearclaw’s (PR #1857).

## Merge and reading check (15 December 2026)

The maintainers' session moved the staging folder's telegrams, frozen inputs, controls and prior-art searches here, joined the replay (`replay.py` calls `replay_added.py`) and the pairs file (`validation.tsv`), and re-ran `docs/_replay.py`, `docs/_validate.py`, `docs/_reading_verdict.py` and `replay_added.py`. The added telegrams were read as Spanish sentences against their English translations (`reading_review` in `profile.json`, by an AI model; the scans were not compared again). The files recorded in `SHA256SUMS.txt` that now differ (`replay.py`, `replay.json`, `replay.tsv`, `validation.tsv`) were changed by this merge; the manifest is left as the record of the original submission. The control scripts were not re-run here (they need the Project Gutenberg texts).

## Remaining gaps

- 15 marked telegraph/encoding slip and omission words across `#5527` (14 words) and `#5653` (1 word) - blocker: needs-physical-access; both UNM/FAPECFT (`id/499`) and El Colegio de Mexico (`fce_0011_0073.pdf`) digitize the same received Ciudad Juarez copy (FAPECFT inv. 73), so distinguishing encoding omissions from telegraph wire errors requires physical access to Carranza's outgoing Mexico City draft.
- 5526: permanecnr (permanecer) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5658: scojt (Scott), acaga (acaba) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5658: recib?o (recibió) - blocker: illegible; a damaged, faint, overtyped or doubtful sign on the only scan; listed under Transcription doubts where the digit itself is in doubt
- 5777: recojida (recogida), excitaciqn (excitación), atravezo (atravesó), publicaddo (publicando), terminanada (terminada), exitacion (excitación) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5777: ?n (en), nog?lesdoc??astucs?n - blocker: illegible; a damaged, faint, overtyped or doubtful sign on the only scan; listed under Transcription doubts where the digit itself is in doubt
- 5777: s - blocker: illegible; letters lost where the paper is torn, punched or cut on the only copy
- 5894: gogierno (gobierno), ep (el) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5894: qdolfo?ev?huerta (Adolfo de la Huerta?) - blocker: illegible; a damaged, faint, overtyped or doubtful sign on the only scan; listed under Transcription doubts where the digit itself is in doubt
- 5894: 1 loss of paper or text marked [gap] in the transcription and 1 unread stretch marked […] in the reading (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5895: fral (Gral.), que (de?) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5895: cita??s (citados?), co?tinuarlas (continuarlas) - blocker: illegible; a damaged, faint, overtyped or doubtful sign on the only scan; listed under Transcription doubts where the digit itself is in doubt
- 5896: pezkrechos (pertrechos), instruccines (instrucciones) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5525: conferdnciar (conferenciar), inmediatamentd (inmediatamente), interesantd (interesante) - blocker: too-short; sign 98 used for e, seen in this telegram only; too little text to establish the variant
- 5646: quene (quede), cuestiol (cuestión), perq (pero), sg (se), atreglo (arreglo) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5646: i?iernacional (internacional) - blocker: illegible; a damaged, faint, overtyped or doubtful sign on the only scan; listed under Transcription doubts where the digit itself is in doubt
- 5646: ob (ob…), +iene (…tiene), satisfac (satisfac…), +?rio (…torio), substitu (substitu…), +o (…ido) - blocker: illegible; letters lost where the paper is torn, punched or cut on the only copy
- 5646: 5 losses of paper or text marked [gap] in the transcription and 3 unread stretches marked […] in the reading (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5647: coneerencias (conferencias), insisistire (insistiré), ce (de) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5647: 1 loss of paper or text marked [gap] in the transcription (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5648: essa (esa) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5648: 1 loss of paper or text marked [gap] in the transcription (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5649: percins (Pershing), rendidq (rendido), oporaciones (operaciones), vlla (Villa) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5649: 1 loss of paper or text marked [gap] in the transcription (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5650: intenciol (intención), o, dil (del), consciduciowalist (Constitutionalist), teerritory (territory), fueras (fuerzas), americananas (americanas), dijijire (dirigiré), dificuldes (dificultades) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5650: consideram?s (consideramos) - blocker: illegible; a damaged, faint, overtyped or doubtful sign on the only scan; listed under Transcription doubts where the digit itself is in doubt
- 5650: g?bierno (gobierno), inte?rupción (interrupción), american? (americano), ?e (de), car?uchos (cartuchos), q?e (que), ?ntaremente (enteramente), pre??ntara (presentara), ?e (me), ?obre (sobre), ?uena (buena), in?ención (intención), u? (un) - blocker: illegible; letters lost where the paper is torn, punched or cut on the only copy
- 5650: 1 loss of paper or text marked [gap] in the transcription (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5654: do, lq (la), tensdo (tenido), aceptaz (aceptar), condicions (condiciones), invasin (invasión) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5654: g?bierno? (gobiernos), gr?l (Gral.) - blocker: illegible; a damaged, faint, overtyped or doubtful sign on the only scan; listed under Transcription doubts where the digit itself is in doubt
- 5654: 1 loss of paper or text marked [gap] in the transcription (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5655: msnde (mandé), baldomeso (Baldomero), almadz (Almada), opeaciones (operaciones), efpedicion (expedición) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5656: eombramiendiento (nombramiento), sevoz (señor), pyra (para), hadido (habido), destittitucion (destitución), aptikudes (aptitudes), darlwuqa (darle una), mab (más), venqa (venga), kahlar (hablar), internaclnales (internacionales) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5656: ?el (del), deeeseesr?o (de ese estado), ne?ecaio (…) - blocker: illegible; a damaged, faint, overtyped or doubtful sign on the only scan; listed under Transcription doubts where the digit itself is in doubt
- 5656: huert (Huerta) - blocker: illegible; letters lost where the paper is torn, punched or cut on the only copy
- 5656: 2 losses of paper or text marked [gap] in the transcription and 1 unread stretch marked […] in the reading (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5657: uu (un), memocanfum (memorándum) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5657: 1 loss of paper or text marked [gap] in the transcription (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5662: dl (El), remosion (remoción) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5664: 1 loss of paper or text marked [gap] in the transcription (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5751: inndudable (indudable), inslirado (inspirado), conclucion (conclusión), hormular (formular), incociente (inconsciente) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5751: 1 loss of paper or text marked [gap] in the transcription (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5752: deby (debía), ec (el), em (el), ietirada (retirada), prtendido (pretendido), quy (que), plzo (plazo), ln (lo), juzgn (juzgo), pnr (por), aa (a) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5752: 1 loss of paper or text marked [gap] in the transcription (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5764: inckdente (incidente), motsvaria (motivaría), ma (la), ur (pro…), +curaran (…curarán), pueylo (pueblo), desconteto (descontento) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5764: 1 loss of paper or text marked [gap] in the transcription (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5769: 1 loss of paper or text marked [gap] in the transcription (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5781: 1 loss of paper or text marked [gap] in the transcription (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5892: 1 loss of paper or text marked [gap] in the transcription (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5897: insisty (insista), gn (en), geseral (General), uetirada (retirada), amnricanas (americanas), ptoceda (proceda), enl (en el), misma (mismo) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5897: sent? (sentido…) - blocker: illegible; letters lost where the paper is torn, punched or cut on the only copy
- 5897: 2 losses of paper or text marked [gap] in the transcription and 1 unread stretch marked […] in the reading (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5898: ordensndome (ordenándome), atompane (acompañe), callee (Calles) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5970: tengk (tengo), conocipiento (conocimiento), enemiuo (enemigo), armamjntt (armamento), prisionemok (Prisioneros), ctmbates (combates), pmrtrechos (pertrechos), pestrechos (pertrechos), qye (que), transortes (transportes), guerrero (guerreros), jesvs (Jesús), caruanza (Carranza), sblgan (salgan), estricha (estricta), vigllancia (vigilancia) - blocker: needs-physical-access; slip with no parallel: every sign is legible and the table gives a wrong letter; only another copy of the telegram (the other office’s copy, not among these scans) could show whose slip it is
- 5970: ac?pslco (Acapulco) - blocker: illegible; a damaged, faint, overtyped or doubtful sign on the only scan; listed under Transcription doubts where the digit itself is in doubt
- 5970: reconcodo (Recodo?) - blocker: no-key-material; the letters are the table’s output but the name is not identified
- 5970: 1 loss of paper or text marked [gap] in the transcription (extent unknown, not counted) - blocker: illegible; the paper is torn or the line is cut on the only copy, so the number of lost words cannot be measured
- 5785: acolpanzrln (acompañarle), trztar with a supplied a (a tratar) - blocker: needs-physical-access; slip with no parallel: the signs are legible as transcribed and the table gives other letters; no second copy of the telegram is among the scans

## Escalation

- [x] siblings: adjacent folios `fols. 39-41, 45-47` in UNM item 499 and `fols. 33-34, 37-38` in UNM item 501 checked visually; no contemporary decipherment found. El Colegio de Mexico parallel copy (`fce_0011_0073.pdf`) inspected at 20x and confirmed to be an unwatermarked scan of the same received copy. Added telegrams: compared the other telegrams of the same correspondence in the Obregón papers, documentary duplicates and retransmissions; no second copy of these telegrams was found among the scans.
- [x] clear-pages: clear Spanish telegram headers, framing, and signatures transcribed verbatim alongside all 21 coded runs. Added telegrams: read the clear passages around each cipher run and the archival abstracts for the decipherment of the time; none gives the cipher passages.
- [x] known-keys: existing Mexican 1911-1917 repository keys tested on `#5527` (none matched verbatim; `carranza1915` identified the 4-band shifted-alphabet family). Added telegrams: tested the seven previously studied four-row tables and every table of this correspondence on each telegram.
- [x] print: catalogue `#5527` and `#5653` vetting records no prior decipherment in print or online. Write-up check, 11 Dec 2026: a web search for a clear text of the 2 May telegram (15-day period, *acta*, Amador, Belden) found general accounts only; the Libro Rojo instructions the catalogue names are dated 6 May, not 2 May. Added telegrams: searched the 1918 *Libro Rojo* (Cándido Aguilar), FRUS 1916, Cyphersolver and GitHub; the full Narváez (2019) and Fabela volumes are not available to us (see Prior-art search).
- [x] key-rebuild: 4-band shifts `(B, Z, B, K)` recovered from `#5527` alone and verified one-shot on quarantined `#5653`. Added telegrams: an exhaustive search of all 456,976 row starts on the training signs; the reserved signs and planted passages tested the result.
- [x] retry: pure algebraic 4-band key verified with `docs/_replay.py --check`, `docs/_validate.py`, `tools/holdout/check.py`, and exhaustive 456,976-key matched controls. Added telegrams: replayed every run under the table; the transcriptions were checked against the scans, with the doubtful signs listed under Transcription doubts; each remaining hole has the blocker given above.

## Transcription doubts

- sign 13 of 5785 (run 1, *honor*) — read: 42 = o, as in akmathes's selected pass; a separate pass of his reads 12 (m); checked: image, decode, second transcription (akmathes); 42 gives *honor*.
- second digit of `35` (fol. 42 line 1, `no se han`) - read: `35` = h, giving `han`; checked: image, decode, transcription; doubtful, faint. At 400 dpi on UNM 499 p. 42 (PR #1857 review, 11 Dec 2026) the digit is an open-left bowl like the `5` of `95` beside it, not a closed-left `6`; the first reading, `36` (i), would give `ian`, not `han`; the Colmex copy of the same received telegram shows the same digit.
- `45` (fol. 43 line 7, `es preciso`) - read: `45` = r; checked: image, decode, transcription; flat top bar of the `5` at 20x, the decode gives `preciso`, and the Colmex copy agrees.
- marginal `99` (fol. 43 lines 17-18, typed below `06`) - read: `99` = e, a spurious overtype, deleted with the adjacent `[a]`; checked: image, decode, transcription; seen at 20x on UNM and on the Colmex copy; the sentence reads without it.
- none: otherwise in 5527 and 5653, because the dual independent blind transcription agreed on 809 of 809 tokens for `#5527` and 171 of 171 for `#5653`, and 12.5x pre-decode audit plates (`reports/pre_decode_audit_5527.png`, `reports/pre_decode_audit_5653.png`) locked the frozen files before any cryptanalysis.
- ?? (5658, f.1, interval 1, sign 40) — read: ?; checked: image, decode; original digits unresolved.
- 0? (5777, f.76, interval 11, sign 1) — read: ?; checked: image, decode; original digits unresolved.
- 2? (5777, f.77, interval 13, sign 4) — read: ?; checked: image, decode; original digits unresolved.
- 0? (5777, f.77, interval 13, sign 11) — read: ?; checked: image, decode; original digits unresolved.
- ?9 (5777, f.77, interval 13, sign 12) — read: ?; checked: image, decode; original digits unresolved.
- ?? (5777, f.77, interval 13, sign 19) — read: ?; checked: image, decode; original digits unresolved.
- 5? (5894, f.9, interval 3, sign 14) — read: ?; checked: image, decode; original digits unresolved.
- 9? (5894, f.9, interval 3, sign 17) — read: ?; checked: image, decode; original digits unresolved.
- 0? (5895, f.41, interval 14, sign 5) — read: ?; checked: image, decode; original digits unresolved.
- ?4 (5895, f.41, interval 14, sign 6) — read: ?; checked: image, decode; original digits unresolved.
- ?? (5895, f.41, interval 14, sign 14) — read: ?; checked: image, decode; original digits unresolved.
- 72 (5646, p.1, line 5, group 5) - read: 72; checked: image, decode, transcription; the second digit is overtyped and both witnesses left it open; the image shows 7 and an overstruck 2, and *un* needs 72 (u)
- 26 (5646, p.1, line 8, group 11) - read: 26; checked: image, decode, transcription; overtyped 2/8, witness A 26 and witness B 86; *capital* needs 26 (a)
- ?5 (5646, p.1, line 3, group 1) - read: ?5; checked: image, decode; the first digit is cut off at the left edge; the word stays a hole
- ?6 (5646, p.1, line 6, group 1) - read: ?6; checked: image, decode; the first digit is cut off at the left edge; the word stays a hole
- 55 (5648, p.41, line 2, group 15) - read: 55; checked: image, decode, transcription; the second digit is overtyped (5/6) and the witnesses differ (5 and 6); *mediodía* needs 55 (d)
- 17 (5648, p.41, line 4, group 9) - read: 17; checked: image, decode, transcription; the first digit is overtyped; both witnesses read 17 and *reanudación* needs 17 (r)
- 58 (5648, p.41, line 7, group 13) - read: 58; checked: image, decode, transcription; the excerpt of PR #1883 had 55; the scan and both witnesses show 58, which gives *seguido*
- 33 (5649, p.31, line 2, group 11) - read: 33; checked: image, decode, transcription; the second digit is overtyped (3/5) and the witnesses differ (33 and 35); *fuerzas* needs 33 (f)
- 60 (5649, p.32, line 2, group 3) - read: 60; checked: image, decode, transcription; the first digit is blotted; 60 is the only sign ending in 0 that gives the i of *persiguiendo*
- 4? (5650, p.59, line 2, group 1) - read: 4?; checked: image, decode; the second digit is under a punch hole; *gobierno* stays a hole
- ?? (5650, p.60, line 2, after group 4) - read: ??; checked: image, decode; a whole group is under a punch hole (the r of *interrupción*); added to the transcription, left unread
- 6? (5650, p.62, line 2, group 1) - read: 6?; checked: image, decode; the second digit is under a punch hole
- ?? (5650, p.62, line 2, after group 5) - read: ??; checked: image, decode; a whole group is under a punch hole (the d of *de*); added, left unread
- 66 and 46 (5650, p.63, line 1, groups 2 and 9) - read: 66, 46; checked: image, decode, transcription; faint carbon, both witnesses left them open; the faint strokes fit 66 and 46, which give *todos* and *consideramos*
- ?? (5650, p.63, line 1, group 16) - read: ??; checked: image, decode, transcription; too faint to read; *consideramos* stays a hole
- ?1, ?2, ?? (5650, p.64, line 2) - read: ?1, ?2, ??; checked: image, decode; first digits under punch holes; the three words stay holes
- 4?, ?4, ?0 (5650, p.65, line 2) - read: 4?, ?4, ?0; checked: image, decode; digits under punch holes
- ?8, ?3, ?? (5650, p.66, line 1) - read: ?8, ?3, ??; checked: image, decode; digits under punch holes
- ?1 (5650, p.66, line 8, group 2) - read: ?1; checked: image, decode, transcription; the first digit is unclear and the witnesses differ; *un* stays a hole
- 60 (5650, p.67, line 2, group 9) - read: 60; checked: image, decode, transcription; the first digit is faint; *convenientes* needs 60 (i)
- 15 (5650, p.67, line 7, group 7) - read: 15; checked: image, decode, transcription; a pencil stroke crosses the group; the witnesses read 1 and ?; *para* needs 15 (p)
- struck groups (5650, p.64 line 1 after 99, p.66 last line after 64, p.67 lines 6 and 10) - read: left out; checked: image, decode; the typist overstruck a wrong group; the text reads on without it (*millones de*, *modificaciones*, *habla*, *ánimo*)
- 42 67 (5650, p.67, last line) - read: 42 67; checked: image, decode; typed without the space, as 4267; *propuesto* needs both groups
- ?4, ?8 (5654, p.45, line 1, groups 5 and 12) - read: ?4, ?8; checked: image, decode, transcription; the first digits have faded away and one witness left them out; *gobiernos* stays a hole
- ?3 (5654, p.45, line 1, group 18) - read: ?3; checked: image, decode, transcription; the first digit has faded away; no a of the table ends in 3, so *Gral.* stays a hole
- 17 04 (5654, p.45, line 2, after como) - read: 17 04; checked: image, decode; typed without the space, as 1704; *representantes* needs both groups
- 71 (5654, p.45, line 2, last group) - read: 71; checked: image, decode; the 45 after it is the stamped folio number, not a group
- 56 (5656, p.75, line 6, group 21) - read: 56; checked: image, decode, transcription; overtyped, the witnesses read 56 and 58/56; *Huerta* needs 56 (e)
- ?3, ?5, ?0 (5656, p.75, lines 6, 8 and 9, group 1) - read: ?3, ?5, ?0; checked: image, decode, transcription; the first digit is cut off at the left edge; the words stay holes
- struck groups (5656, p.75, last line, after 95) - read: left out; checked: image, decode, transcription; two groups crossed out by the receiving clerk, with 84 pencilled below; the word they stood in is a hole
- 87 (5656, p.77, line 2, group 1) - read: 87; checked: image, decode, transcription; the left half of the first digit is cut; witness A 37 or 87, B 87; *satisfactoriamente* needs 87 (s)
- 65 (5656, p.77, line 5, group 1) - read: 65; checked: image, decode, transcription; the left half of the first digit is cut; witness A 55 or 65; *conmigo* needs 65 (n)
- 45 86 (5656, p.77, line 1, after 78) - read: 45 86; checked: image, decode; typed without the space, as 4586; *se arreglaran* needs both groups
- struck groups (5657, p.90, line 3 after 29 and line 6 before 04) - read: left out; checked: image, decode; crossed out by the receiving clerk; the text reads on without them (*base*, *está*)
- 60 (5657, p.90, line 6, group 9) - read: 60; checked: image, decode, transcription; clear on the scan (a witness read ?6); *pendiente* needs 60 (i)
- 95 (5664, p.73, line of the postscript, group 25) - read: 95; checked: image, decode, transcription; overtyped 95/96, the witnesses 5? and ?; *mexicano* needs 95 (a)
- struck group (5664, p.73, after 05 in *efectividad*) - read: left out; checked: image, decode; crossed out by the typist; *efectividad* reads on without it
- 72 (5751, p.15, line 12, group 7) - read: 72; checked: image, decode, transcription; the witnesses split it into two lone digits (?7 ?2); the scan shows one group 72, which gives *que*
- p.31 (5752) - read: from the scan; checked: image, decode, transcription; witness A repeated three lines of p.30 at the top of p.31 and garbled the rest; p.31 is transcribed from the scan, where witness B and the decode agree
- 31 20 69 (5752, p.31, line 5) - read: 31 20 69; checked: image, decode; typed 31.20L69, a stray L between the groups; *durante* needs 20 69
- 04 (5764, p.72, line 4, group 2) - read: 04; checked: image, decode, transcription; overtyped, the witnesses read 4 and 4/6 as a lone digit; *empiece* needs 04 (e)
- struck group (5764, p.71, line 5, before 14) - read: left out; checked: image, decode; crossed out by the receiving clerk; *suspensión de* reads on without it
- 06 (5769, p.57, line 10, group 20) - read: 06; checked: image, decode, transcription; overtyped, the witnesses read 6 and 0 as lone digits; *Murguía* needs 06 (g)
- 13 (5769, p.57, line 18, group 8) - read: 13; checked: image, decode, transcription; overtyped 13/18, the witnesses 3 and 3/8; *exhortándolo* needs 13 (n)
- 14 95 (5769, p.57, line 18, after 80) - read: 14 95; checked: image, decode; typed without the space, as 1495; *exhortándolo a* needs both groups
- 41 (5781, p.9, line 2, group 1) - read: 41; checked: image, decode, transcription; the typed group is blotted and 41 is pencilled in the margin; *fuentes* needs 41 (n)
- struck group (5781, p.9, line 10, after 78) - read: left out; checked: image, decode; overstruck by the typist; *facultades* reads on without it
- 12 56 (5781, p.9, line 15, group 1) - read: 12 56; checked: image, decode; typed 12ñ56; *departamento* needs both groups
- 0? (5897, p.24, last line, group 6) - read: 0?; checked: image, decode; the last line is cut at the bottom edge of the sheet; the rest of the line is lost
- 66 (5970, p.70, line 4, group 16) - read: 66; checked: image, decode, transcription; the witnesses read 6 and 6 with a mark; the scan shows 66, *inmediato*
- ?8 (5970, p.70, line 5, group 5) - read: ?8; checked: image, decode, transcription; only the 8 is typed or legible; 28 and 78 both give a, but the sign stays open; *Acapulco* is a hole
- 41 (5970, p.70, line 7, group 18) - read: 41; checked: image, decode, transcription; overtyped 2/4, the witnesses 4 and 2/4 with a lone 1; *recientes* needs 41 (n)
- 45 (5970, p.71, line 4, group 7) - read: 45; checked: image, decode, transcription; overtyped 05/45, witness A 05, B 45; *propósito* needs 45 (r)
- 54 (5970, p.71, line 8, group 13) - read: 54; checked: image, decode, transcription; overtyped 14/54; *estricta* needs c, which only 54 of the two gives
