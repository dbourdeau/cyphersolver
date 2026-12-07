# dorffler1689: Simon Dörffler to King Charles XI of Sweden, Warsaw, 17 May 1689 (catalogue 1773)

**Status:** Read with the known original Riksarkivet key (`key_original.json`, transcribed by Mike German / Steps Ventures, CC BY 4.0) and independently blind-verified by OpenAI Codex (`gpt-6.2-astra`) on fresh high-resolution Riksarkivet IIIF crops (`VERIFY.md`).

This target responds to the maintainer's 2 Dec 2026 note in `research/dudout_dorffler1773/original_key/README.md` (*"With the key held, 19/100-103 become candidates for a reading with the known key; no target has been opened"*).

## Document & Provenance

- **Sender:** Simon Dörffler (Swedish Resident in Poland)
- **Recipient:** King Charles XI of Sweden
- **Date & Place:** Warsaw, 17 May 1689
- **Archive:** Riksarkivet (Stockholm), *Diplomatica Polonica*, `SE/RA/2115/I/19/102` (`R0003596`), images `00502` (right) and `00503` (left)
  - Image 502: <https://sok.riksarkivet.se/bildvisning/R0003596_00502>
  - Image 503: <https://sok.riksarkivet.se/bildvisning/R0003596_00503>
  - IIIF manifest: <https://lbiiif.riksarkivet.se/arkis!R0003596/manifest>
  - Licence: Riksarkivet Public Domain Mark (no images committed; linked only).
- **Contemporary witness:** As noted in `catalogue.json` (#1773), this despatch carries a contemporary Stockholm chancery interlinear decipherment in pale ink above most cipher lines. Crucially, however, our direct mechanical decoding with the original key reproduces the full text independently, exposes eight specific encipherer slips by Dörffler, and explains why the 1689 Stockholm clerk left a five-dash blank (`- - - - -`) on line `R09` (`57.136.16.34`, decoding literally to `qwact`/`qwaet` — a double slip for *bewacht* or *bewart*).

## Key Attribution

- **Original key:** *Clavis Positiva et Resolutiva mit Resident Dörfler*, Riksarkivet, Stockholm, Chifferklaver vol. 3, folder III:20 (`1680- S. Dörfler (a=14)`), ordered copy RA-FF 2026/100525 (24 Nov 2026).
- **Transcription credit:** Mike German (Steps Ventures), <https://github.com/steps-re/dorffler-cipher> (`data/key_original.json`, commit `5916c9a`, CC BY 4.0), copied from `research/dudout_dorffler1773/original_key/key_original.json` (sha256 `c75edf5c2b34e9442dfdc3bd050c8b578627dc32816f8923372ee134999b7db2`) into `key.tsv`.
- **System:** 334 numeric codes (`14–39` and `40–65` homophonic a–z; `66–145` syllabary `ba..zu`; `146–249` high-frequency German words and numbers; `250–348` diplomatic/military nomenclator). Nulls: `1–13`, `155`, and `>=349`.

## Prior-Print Check

Web searches for Simon Dörffler's 17 May 1689 despatch (`"Simon Dörffler" OR "Dörfler" "Marienburg" "1689" "Ehrenhard" OR "dreymahl hundert tausend" OR "Geldsäcken"`) returned no published edition or transcript.

## Encipherer Slips & Gutter Completions

Applying `decode.py` mechanically to `transcription_1689-05-17.txt` yields continuous 1689 German across all 24 cipher lines, with eight minor encipherer slips documented transparently in `reading_1689-05-17.md`:
1. `R02`: `225.17` (`wied`) for `223.17` (*wird*).
2. `R07`: `86` (`ga`) missing final `r` (*gar*).
3. `R08`: `ge.ma.c.h` missing final `t` (*gemacht*).
4. `R09`: `57.136.16.34` (`qwact`; Codex reads `18` = `qwaet`) where the 1689 Stockholm clerk left `- - - - -`; likely a slip for *bewacht* (`67.136.16.22.34`) or *bewart* (`67.136.58.34`), kept explicitly uncertain (`[?bewacht]`).
5. `R10`: `87.113.27.106.54` (`genimman`) for *genommen* (`113` for `114` *no*, `106` for `107` *me*).
6. `R12`: `14.25.32.58` (`alrr`) for *alter* (`32` missing leading `1` of `132` *te*), and `112` (`ne`) for `111` (`na`) in *nahmens*.
7. `L04`: `1.162` (written `1162` = null `1` + `162` *durch*, or doubled initial `1`).
8. `L05`: `283.143.47` (`creditzig`) — digit transposition of `238` (*sieben*) for *siebenzig* (70,000 gulden).

Seven tokens at the inner binding of `503L` (`132~`, `122~`, `35~`, `87~`, `122~`, `211~`, `131~`) are partly clipped by the gutter and marked in brackets.

## Historical Significance

In May 1689, following the collapse of the Palatine marriage negotiations for Prince Jakub Sobieski (blamed in the clear opening on Louis XIV's devastation of the Palatinate), Dörffler uses cipher to report a **secret domestic and financial rift between King John III Sobieski and Queen Marie Casimire (*Marysieńka*)**—a couple celebrated in popular historiography for their romantic correspondence. According to Warsaw court whispers, the Queen had secretly siphoned off a vast sum—rumored at **300,000 thalers**—from the royal treasury stored at **Marienburg (Malbork)**, bribing the treasury officer (who then fled), without the King yet knowing the full scale of the loss. Simultaneously, the royal steward (*Oeconomus*) of Marienburg, a German former tailor named **Ehrenhard** promoted to an office once held by senators, had lost over **70,000 gulden** through imprudent grain sales—prompting Sobieski's intended audit trip to Prussia, which the Queen actively worked to block. Dörffler adds that the Queen was expected to deploy part of the diverted Marienburg funds at the provincial *sejmiki* (*Landtage*) to buy the support of the leading Polish nobles (*Capita Nobilitatis*).

## Contributor

Transcribed, decoded, and prepared by **minimumnz** (<https://github.com/minimumnz>), with independent blind verification by OpenAI Codex (`gpt-6.2-astra`). Original key transcription by **Mike German (Steps Ventures)** (CC BY 4.0).
