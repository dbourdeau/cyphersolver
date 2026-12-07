# dorffler1689: Simon Dörffler to King Charles XI of Sweden, Warsaw, 17 May 1689 (catalogue 1773)

**Status:** Read in part (13 of 139 cipher words are holes, read share 0.906, under the 0.95 bar) with the known original Riksarkivet key (`key_original.json`, transcribed by Mike German / Steps Ventures, CC BY 4.0) and independently blind-verified by an independent AI session (the contributor's tooling) on fresh high-resolution Riksarkivet IIIF crops (`VERIFY.md`).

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
4. `R09`: `57.136.16.34` (`qwact`; the verifier reads `18` = `qwaet`) where the 1689 Stockholm clerk left `- - - - -`; likely a slip for *bewacht* (`67.136.16.22.34`) or *bewart* (`67.136.58.34`), kept explicitly uncertain (`[?bewacht]`).
5. `R10`: `87.113.27.106.54` (`genimman`) for *genommen* (`113` for `114` *no*, `106` for `107` *me*).
6. `R12`: `14.25.32.58` (`alrr`) for *alter* (`32` missing leading `1` of `132` *te*), and `112` (`ne`) for `111` (`na`) in *nahmens*.
7. `L04`: `1.162` (written `1162` = null `1` + `162` *durch*, or doubled initial `1`).
8. `L05`: `283.143.47` (`creditzig`) — digit transposition of `238` (*sieben*) for *siebenzig* (70,000 gulden).

Seven tokens at the inner binding of `503L` (`132~`, `122~`, `35~`, `87~`, `122~`, `211~`, `131~`) are partly clipped by the gutter and marked in brackets.

## Historical Significance

In May 1689, following the collapse of the Palatine marriage negotiations for Prince Jakub Sobieski (blamed in the clear opening on Louis XIV's devastation of the Palatinate), Dörffler uses cipher to report a **secret domestic and financial rift between King John III Sobieski and Queen Marie Casimire (*Marysieńka*)**—a couple celebrated in popular historiography for their romantic correspondence. According to Warsaw court whispers, the Queen had secretly siphoned off a vast sum—rumored at **300,000 thalers**—from the royal treasury stored at **Marienburg (Malbork)**, bribing the treasury officer (who then fled), without the King yet knowing the full scale of the loss. Simultaneously, the royal steward (*Oeconomus*) of Marienburg, a German former tailor named **Ehrenhard** promoted to an office once held by senators, had lost over **70,000 gulden** through imprudent grain sales—prompting Sobieski's intended audit trip to Prussia, which the Queen actively worked to block. Dörffler adds that the Queen was expected to deploy part of the diverted Marienburg funds at the provincial *sejmiki* (*Landtage*) to buy the support of the leading Polish nobles (*Capita Nobilitatis*).

## Contributor

Transcribed, decoded, and prepared by **minimumnz** (<https://github.com/minimumnz>), with independent blind verification by an independent AI session (the contributor's tooling). Original key transcription by **Mike German (Steps Ventures)** (CC BY 4.0).

## Checked here (maintainer review, round 20, 7 Dec 2026)

- `key.tsv` equals `research/dudout_dorffler1773/original_key/key_original.json` on all 334 values.
- `decode.py` re-run on a copy reproduces `decryption_1689-05-17.txt` byte for byte; the transcription holds 414 code groups, 128 distinct (the `{}` bridges left out, the `~` marks dropped).
- Images `R0003596_00502` and `00503` viewed at 1800 px (Riksarkivet IIIF): the 13 + 11 cipher lines with the Stockholm clerk's interlinear decipherment above them; the gloss agrees with the reading where legible (*Geld Säcken*, *Reisauss genommen haben*), the clerk's dashes after *Schatz* are on 502, the gloss is clipped with the digits at the right gutter of 503, and the clear close (*Warschau d. 17. Maji 1689*) is on 503 left. The R02 digits agree with the transcription. The other lines were not recounted digit by digit.
- Class: the contributor called it "read"; counted by the README rules it is **read in part**. Cipher words: 139 (the reading has 155 words, 16 are clear bridges). Holes by words: 7 with a group clipped at the gutter (*S[te]lle*, *Senato[re]s*, *Verka[u]f*, *[Re]uision*, *Land[ta]gen*, *[ge]than*, *[von]*, the tilde groups of the transcription), *[sieben]zig* (283 for 238, two digits transposed, not clipped); *ga[r]*, *gemach[t]*, *ge[nomme]n*, *al[te]r* (letters or a digit missing in Dörffler's enciphering, so not one-digit slips); *[?bewacht]*: 13, so 126 of 139 = 0.906. *wied* for *wird* (225 for 223) and 112 for 111 in *nahmens* are one-digit slips against the surviving period key, seen on the image, and count as read. The gutter holes may close on a flatter scan or the volume.
- The model name and version of the contributor's verifying tool and a local file path were removed from `NOTES.md` and `VERIFY.md`; `profile.json` credits the tool generically.

## Transcription doubts

- 18 or 16 (R09, `57.136.16.34`, the verb after *Schatz*) - read: 16, giving *qwact*, proposed [?bewacht]; checked: image (the Stockholm clerk left dashes over these four groups, the blind second pass reads 18, *qwaet*, [bewart?]), decode (neither value gives a word); unresolved, a hole
- 23? (R03, `107.54.23.28.21...`) - read: 23 (i) in *Misverstandnus*; checked: image (the blind second pass queries the digit), decode, interlinear gloss (*Misverständnuß*); sure
- 2[3/8]4 (R07, `211.234.106...`) - read: as transcribed; checked: image (blind second pass: 3 or 8), decode (234 and 284 both fit *Thalern*), interlinear gloss; sure, the word is *Thalern* either way
- 283 (L05) - read: 238 (*sieben*) in *siebenzig*, two digits transposed; checked: image (the digits are as transcribed), decode (283 gives *credit*), interlinear gloss (the gloss supplies the sum, as the blind second pass notes); hole, two digits changed
- 1162 (L04) - read: null 1 then 162 (*durch*); checked: image (written 1162), decode (162 durch, 1 is a null); sure
- 225 (R02) - read: 223 (*wird*); checked: image (the 502 view shows 225), decode (*wied*), key (one digit); sure under the one-digit rule
- seven groups at the 503 gutter (`132~ 122~ 35~ 87~ 122~ 211~ 131~`) - read: partial words *S[te]lle* and so on, see Checked here; checked: image (clipped at the binding at 1800 px), decode (the groups spell the end of the word, the lost letters are supplied from the sense and the gloss); holes

## Remaining gaps

- Seven gutter-clipped groups on image 503 and the lost letters of *S[te]lle*, *Senato[re]s*, *Verka[u]f*, *[ge]than*, *[Re]uision*, *[von]*, *Land[ta]gen* - blocker: needs-physical-access (a flatter scan or the volume; the page curves into the binding and the interlinear gloss is clipped there too)
- *ga[r]*, *gemach[t]*, *ge[nomme]n*, *al[te]r*, *[sieben]zig*, where the enciphering dropped a letter or changed two digits - blocker: no-key-material (the key gives the surviving letters; the rest is supplied from the sense)
- The verb after *Schatz* on R09 (*[?bewacht]* or *[bewart?]*) - blocker: illegible (the Stockholm clerk left dashes too, and the two passes differ on one digit)
- A person's check of the 414 groups against the images - blocker: needs-physical-access (transcription by AI sessions only)

## Escalation

- [x] siblings: 19/102 and the neighbouring volumes 19/100 (1772) and 19/103 hold more Dörffler despatches; the 6 Dec 1682 despatch is read in `targets/dorffler1682/`; the others stay open
- [x] clear-pages: the despatch has clear bridges and a clear close; the Stockholm interlinear decipherment is on the page and agrees where legible; it was consulted for the digits and not transcribed as a text
- [x] known-keys: the original key (Chifferklaver vol. 3, III:20) is the key applied
- [x] print: the contributor's web searches found no edition; not repeated here
- [x] key-rebuild: not needed, the original key reads the cipher
- [x] retry: the clipped and slipped words were retried against the key and the gloss (see Transcription doubts); they stay holes

## Credits

Key: Mike German (Steps Ventures), transcription of the original key, CC BY 4.0. Transcription, decipherment, the eight encipherer slips, reading and translation: minimumnz, with AI sessions (PR #1438); contemporary decipherment: the Stockholm chancery.
