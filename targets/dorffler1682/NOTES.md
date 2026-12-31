# dorffler1682: Simon Dörffler to King Charles XI of Sweden, seven cipher passages in six despatches, Kraków and Warsaw, 6 December 1682 to 14 February 1690 (catalogue 1772 and 1773; Diplomatica Polonica 19/100-103)

**Status:** read in part. Deciphered with Dörffler's original key (*Clavis Positiva et Resolutiva mit Resident Dörfler*, Riksarkivet, Chifferklaver vol. 3, III:20; `key.tsv`, transcribed by Mike German / Steps Ventures, CC BY 4.0, with `key_corrections.tsv`, 223 *wie*, 225 *wir*). Seven cipher passages counted: 682 of 696 cipher words read with the clerk's words (0.980; all seven read since 30 December 2026), 663 by the key alone (0.953). Five passages meet the 0.95 bar on their own (6 Dec 1682, images 304 and 303; 18 June 1683, image 386; 9 Dec 1684, 19/101 image 209; 14 Feb 1690, 19/103 image 17); two do not (17 May 1689, 127 of 140, 0.907; 22 July 1689, 113 of 121, 0.934). The read bar asks every document to be read, so the target as a whole is read in part although the overall share is over 0.95. Every hole has an outside blocker (the writer's enciphering errors, the binding, an illegible verb); see `## Remaining gaps`.

30 December 2026: 17 May, 22 July, 14 January, 25 March and 15 April 1689 and 9 March 1685 set to read by the rule of issue #4889 (words written over the cipher at the time count). The folder stays read in part for the other pages: 6 December 1682 (images 301-304), 5 March 1683 (image 327), 4 October 1682 and three letters of 1697.

**Merged 10 Dec 2026 (the maintainer's decision):** `targets/dorffler1689/` (catalogue 1773: the despatches of 17 May 1689, 22 July 1689 and 14 February 1690) was merged into this folder, because both folders were deciphered with the same key, and one key gives one folder, one profile, one results record and one page. The folder name and the page slug stay `dorffler1682` (the earlier and larger set); `docs/dorffler1689.html` is now a moved-page stub pointing here. What moved: the 17 May 1689 transcription, decryption, reading and translation (under their dated names, alongside the 1682 ones), `p540/` and `v103p17/` unchanged, the blind verification (now part 2 of `VERIFY.md`), and the NOTES and profile, merged below. `key.tsv` and `key_corrections.tsv` were byte for byte the same in both folders and are kept once. The two `decode.py` differed only in the handling of gutter-clipped groups (`~`) and the file names; one `decode.py` now decodes both top-level despatches and reproduces both stored decryptions byte for byte (checked at the merge, as were the five subfolder decoders and `work/verify.py` scripts). Before the merge, this folder was classed read (373 of 385, 0.969) and `dorffler1689` read in part (290 of 311, 0.932).

## Recount of seven passages with the clerk's line (30 Dec 2026)

Proposed by Brice Dudout, with Claude agents. The maintainers' answer in issue #4889: a word counts as read when it is written over the cipher at the time. The tables and counts elsewhere in these notes are by the key and are left as they were. The clerk's words are taken from the records already in this repository: the folder's own notes, the CLERK sections of readers A and B (`work/blind/A.txt` and `B.txt` of each folder), and Mike German's transcription of the clerk's line (`research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl`, lines tagged G). Only image 468 was opened. These seven are not the seven passages of the table below.

| Passage | Cipher words | By the key | With the clerk's words | Holes left |
|---|---|---|---|---|
| 14 Jan 1689 (`p418/`) | 38 | 35 (34 without the one-digit slip) | **37 (0.974)** | *leydet* |
| 22 July 1689 (`p540/`) | 121 | 113 (105 without the one-digit slips) | **120 (0.992)** | *selbst* |
| 25 May / 4 June 1697, D1 (`storren1697/`) | 41 | 38 | **39 (0.951)** | *gezweifelt*, *besten* |
| 9 March 1685 (`v101p277/`) | 210 | 192 | **206 (0.981)** | end of *ledigen*, *schlecht*, *gerechnet*, *eine* |
| 17 May 1689 (images 502, 503) | 140 | 127 | **139 (0.993)** | *bewacht* |
| 25 March 1689 (`p468/`) | 143 | 124 | **143 (1.000)** | none |
| 15 April 1689 (`p483/`) | 212 | 176 | **203 (0.958)** | *wurde*, *ihnen*, *Kayserlich*, *Churfürstlicher*, *abgenommen*, group 295 (three words), *zwar* |

| Passage | Hole | The clerk's word over it | Where it is recorded |
|---|---|---|---|
| p418 | `35.8.18.2.3`, opening | *allhiesigen* | `p418/reading_1689-01-14.md`; German: "allhiesigen ChurBrandenburgischen Ministri" |
| p418 | `9~`, *Span[he]im* | *Spanheim* | German: "hingegen seinen Abgesandten den Spanheim nicht" |
| p418 | `10~`, *[le]ydet* | the two records differ: *leydet* in `p418/reading_1689-01-14.md`, *logiret* in German; kept as a hole | |
| p540 | `123`, `117` | *wie*, *König* | German: "wie auch der König" |
| p540 | *letxrn* | *letzten* | German: "gegen die beyden letzten ReichsTage" |
| p540 | *minirte* | *Minister* | `p540/README.md` only (a word at seven of the eight holes); German has only "der Kayser:" there |
| p540 | `31?` in the fold | *Hollsteinschen* | German: "conduite in der Hollsteinschen Sache" |
| p540 | *tgctaten*, *gehodan* | *tractaten*, *gehoben* | German: "glucklich vollzogene tractaten ist gehoben worden" |
| p540 | *zwischenst* | none | |
| D1 | `233` | *gemelte drey* | `storren1697/README.md` |

- **D1 hangs on one word.** 233 is *zwey* in the key and the clerk wrote *gemelte drey*; *drey* is 234, one digit away. If the clerk's word is not taken there, D1 stays at 38 of 41. Whether the clerk has words over *gezweifelt* and *besten* is not recorded here (images `R0003658_00030` and `00031`).
- D5 has the clerk's *zur neuen* over `165.112.35.44.28`. That would give 33 of 37, still short, and it is not entered.

### The four longer passages, hole by hole

A word fills a hole only if the clerk wrote that word whole, in its place. Where there are three records (A, B, German), at least two must have it and none may have a different word. A paraphrase or an abbreviation leaves the hole. Endings and spelling are not compared.

**9 March 1685 (`v101p277/`), 18 holes, 14 filled.** A, B and German all have the word at each of the 14.

| Holes | The clerk's line |
|---|---|
| *gar*, *Methode* | "gar wohl die methode so anderer Potentaten" |
| *verantworten*, *Spesen*, *wolte* | "auch nicht verantworten"; "vergeblichen spesen"; "verleiten wolte" |
| *darauss*, *würde*, *rathsamsten* | "darauß erfolgende inconvenientien zu verhüten, würde ... rathsambsten sein" |
| *Alliirten*, *Brandenburg*, *ein* | "mit seinen Alliirten, dem Churfürsten zu Brandenburg"; "ein Corpo von Acht" |
| *bey*, *de*, *Printz* | "bey Königs Michaels"; "Mademoiselle de Bourbon"; "den Printz Jacobum" |
| *schlecht* | hole: A "schliesse(?)", B "schlechts(?)", German "schlecht" |
| *gerechnet* | hole: A "gereichend(?)", B "gereichen", German "gerechnet" |
| *eine* | hole: A and B "keine", German "eine" |
| end of *ledigen* | hole: the word begins on the facing page, and the records of this page do not have it |

**17 May 1689, 13 holes, 12 filled.** There is one record only, German's.

| Holes | The clerk's line |
|---|---|
| *gar*, *gemacht*, *genommen* | "man will gar"; "solle blind ge- macht"; "reiß auß genommen haben" |
| *alter*, *Stelle*, *Senatores* | "sein alter diener"; "welche stelle vor"; "leüte und Senatores" |
| *Verkauf*, *siebenzig*, *gethan* | "verkauff des Getraids"; "siebentzig tausendt gulden"; "gethan." |
| *Revision*, *von*, *Landtagen* | "revision zu thun"; "die Königin von"; "auf den Landtägen" |
| *bewacht* | hole: five dashes |

**25 March 1689 (`p468/`), 19 holes, 19 filled.** A, B and German agree on 15: *Sarnowski, gehaltenen, gegen, Littausche, hielte, gäntzlich, einzugehen, an, König, endlich, succumbiren, müssen, succurriren, Geld, Vermögen*. At the other four they differ, and a model agent that knew the sense looked at image `R0003596_00468`, enlarged. No person has checked it.

| Hole | Records | On the image |
|---|---|---|
| *schwer* | A "seiner seithen(?)", B and German "schwer" | "in die länge zu schwer fallen" |
| *unter* | A "unter ihnen", B not read, German "unter seinen" | "wann die unter seinem" |
| *Commendo* | A "commencirende", B "commen..", German "commens-" | "commendo", its last letter at the edge of the blot, then "stehende division" |
| *untergedruckt* | A "unterdrucket(?)", B "mehrer gedruckt(?)", German "untergedruckt" | "das jus vetandi untergedruckt" |

**15 April 1689 (`p483/`), 36 holes, 27 filled.**

| Holes | The clerk's line |
|---|---|
| *solle* | A and B "solle", German "soll" |
| *heftig*, *Landtagen* (R12), *auf*, *werden* | "hefftig wieder ihn"; "werden sie auf den Landtägen" (B: "werden?") |
| *Favoriten*, *lassen*, *im* | "Die Favoriten des Hoffes laßen sich"; "im Felde" |
| *Mittel*, *Untercantzlers*, *Inthronisation*, *bewerckstelligen* | "durch dieses Mittel, des verstorbenen Unter Cantzlers"; "die inthronisation ... zu bewerckstelligen" |
| *von*, *Siradien*, *Cron*, *Schatzmeister*, *Zamoyski*, *Medicis* | "Ministri von"; "Siradien"; "der Cron Schatzmeister Zamoyskj, welchem von den Medicis" |
| *langes*, *Leben*, *versprochen*, *Seite*, *fast* | "kein langes Leben versprochen wird, seine Seite halten, fast der eintzige" |
| *conjunctim*, *Arme*, *subsidio*, *praevaliren* | "conjunctim unter die Arme gegriffen"; "geldt subsidio"; "praevaliren solte" |
| *wurde* | hole: A not clear, B "werde", German "würde" |
| *ihnen* | hole: A and B "ihnen", German "nun" |
| *Kayserlich*, *Churfürstlicher* | holes: abbreviated, "Kayserl. und Churfürstl." |
| *abgenommen* | hole: A "abzunehmen", B "abnehme", German "abgenommen" |
| 295, in the key *E. K. Mt.*, three words | hole: the clerk has "und" |
| *zwar* | hole: the clerk has "ob" |

The bar for `p483/` is 202 of 212, so it passes by one word. It would fail if two of the 27 were refused; *solle* and *werden* are the weakest.

## The count (measured at the merge, 10 Dec 2026)

Cipher words read, by the read-bar rules (strict count; clear words left out; one-digit slips inside a word against the surviving period key counted as read; a whole-word group one digit off counted as a hole). Each row was measured when its passage was reviewed, and rechecked at the merge: the cipher words of the subfolders from `work/words.txt` (holes are the words marked `?`, plus the whole-word groups that `verify.py` takes as slips: one on p386, two on p540), those of the two top-level passages from the reading files (words by whitespace less the clear bridges; holes are the bracketed words, less *n[a]hmens*, a one-digit slip). Groups: the transcriptions with the `{}` bridges removed and split on the dots (`docs/_check_profile.py --measure` on that form).

| Passage | Groups | Cipher words | Holes | Read |
|---|---|---|---|---|
| 6 Dec 1682, 19/100 image 304 right | 268 | 94 | 0 | 94 (1.0) |
| 6 Dec 1682, 19/100 image 303 right (`p303/`) | 352 | 122 | 6 | 116 (0.951) |
| 18 June 1683, 19/100 image 386 right (`p386/`) | 352 | 123 | 5 | 118 (0.959) |
| 9 Dec 1684, 19/101 image 209 right (`v101p209/`) | 138 | 46 | 1 | 45 (0.978) |
| 17 May 1689, 19/102 images 502 right, 503 left | 414 | 140 | 13 | 127 (0.907) |
| 22 July 1689, 19/102 images 540 right, 541 left (`p540/`) | 340 | 121 | 8 | 113 (0.934) |
| 14 Feb 1690, 19/103 image 17 right (`v103p17/`) | 119 | 50 | 0 | 50 (1.0) |
| **All seven** | **1,983** (213 distinct) | **696** | **33** | **663 (0.953)** |

The two former targets: 1682-1684, 373 of 385 (0.969); 1689-1690, 290 of 311 (0.932).

This target responds to the maintainer's 2 Dec 2026 note in `research/dudout_dorffler1773/original_key/README.md` (*"Catalogue 1772 (19/100, 1680-1683) and 1773 (19/102, 1686-1689) record this key in vetting.key_held. With the key held, 19/100-103 become candidates for a reading with the known key; no target has been opened"*).

## Document & Provenance

### 6 December 1682 (Kraków; 19/100, catalogue 1772)

- **Sender:** Simon Dörffler (Swedish Resident in Poland)
- **Recipient:** King Charles XI of Sweden
- **Date & Place:** Kraków (*Crakaw*), 6 December 1682 (dated on `R0003594_00305` left)
- **Archive:** Riksarkivet (Stockholm), *Diplomatica Polonica*, `SE/RA/2115/I/19/100` (`R0003594`), image `00304` (right) [closing & date on image `00305` left]
  - Image 304: <https://sok.riksarkivet.se/bildvisning/R0003594_00304>
  - Image 305: <https://sok.riksarkivet.se/bildvisning/R0003594_00305>
  - IIIF manifest: <https://lbiiif.riksarkivet.se/arkis!R0003594/manifest>
  - Licence: Riksarkivet Public Domain Mark (no images committed; linked only).
- **Contemporary witness:** Carries a contemporary Stockholm chancery interlinear decipherment in pale ink above the cipher lines. Direct mechanical decoding with `key.tsv` reproduces all 23 lines (268 tokens) independently and corrects earlier automated transcription errors (such as `261` *Brandenburg*, previously misread as `201` *ohn*, and `165` *er* in *erreget*, previously misread as `105` *lu*).

### 17 May 1689 (Warsaw; 19/102, catalogue 1773)

- **Sender:** Simon Dörffler (Swedish Resident in Poland)
- **Recipient:** King Charles XI of Sweden
- **Date & Place:** Warsaw, 17 May 1689
- **Archive:** Riksarkivet (Stockholm), *Diplomatica Polonica*, `SE/RA/2115/I/19/102` (`R0003596`), images `00502` (right) and `00503` (left)
  - Image 502: <https://sok.riksarkivet.se/bildvisning/R0003596_00502>
  - Image 503: <https://sok.riksarkivet.se/bildvisning/R0003596_00503>
  - IIIF manifest: <https://lbiiif.riksarkivet.se/arkis!R0003596/manifest>
  - Licence: Riksarkivet Public Domain Mark (no images committed; linked only).
- **Contemporary witness:** As noted in `catalogue.json` (#1773), this despatch carries a contemporary Stockholm chancery interlinear decipherment in pale ink above most cipher lines. Crucially, however, our direct mechanical decoding with the original key reproduces the full text independently, exposes eight specific encipherer slips by Dörffler, and explains why the 1689 Stockholm clerk left a five-dash blank (`- - - - -`) on line `R09` (`57.136.16.34`, decoding literally to `qwact`/`qwaet` — a double slip for *bewacht* or *bewart*).

The other despatches (18 June 1683, 9 Dec 1684, 22 July 1689, 14 Feb 1690) are described in their own sections below.

## Key Attribution

- **Original key:** *Clavis Positiva et Resolutiva mit Resident Dörfler*, Riksarkivet, Stockholm, Chifferklaver vol. 3, folder III:20 (`1680- S. Dörfler (a=14)`), ordered copy RA-FF 2026/100525 (24 Nov 2026).
- **Transcription credit:** Mike German (Steps Ventures), <https://github.com/steps-re/dorffler-cipher> (`data/key_original.json`, commit `5916c9a`, CC BY 4.0), copied from `research/dudout_dorffler1773/original_key/key_original.json` (sha256 `c75edf5c2b34e9442dfdc3bd050c8b578627dc32816f8923372ee134999b7db2`) into `key.tsv`.
- **System:** 334 numeric codes (`14–39` and `40–65` homophonic a–z; `66–145` syllabary `ba..zu`; `146–249` high-frequency German words and numbers; `250–348` diplomatic/military nomenclator). Nulls: `1–13`, `155`, and `>=349`.

## Prior-Print Check

- 6 December 1682: Web searches for Simon Dörffler's 6 December 1682 Kraków despatch returned no published edition or transcript. *Svenskt Biografiskt Lexikon* notes only that Dörffler relocated to Kraków in 1682 and began using a cipher key in October 1682.
- 17 May 1689: Web searches for Simon Dörffler's 17 May 1689 despatch (`"Simon Dörffler" OR "Dörfler" "Marienburg" "1689" "Ehrenhard" OR "dreymahl hundert tausend" OR "Geldsäcken"`) returned no published edition or transcript.
- The other despatches: see their sections (the contributor's Google Books and archive.org searches, none repeated here).

## Historical Significance

The contributors' framing, kept as written; the page marks what the sources do not carry.

### 6 December 1682

Written from Kraków in December 1682—just two months after Dörffler began encrypting his despatches and nine months before King John III Sobieski led the relief of Vienna (September 1683)—this despatch captures **Great Power diplomatic disinformation on the eve of the Great Turkish War**. Rumors had been circulating in Poland of an imminent Swedish–Polish alliance and Swedish war preparations against Muscovy (`304L`). Dörffler diagnoses the rumors as a deliberate *Eclat* engineered jointly by **Austria** (to alarm **France** and **Brandenburg**) and **Poland** (to pressure **Muscovy** ahead of the *Tractatus Pacis perpetuae* negotiations, which culminated in the 1686 Eternal Peace). He observes that if Warsaw genuinely (*tout de bon*) sought a Swedish alliance, they would have dropped him a discreet hint instead of staging public leaks—especially while *"almost incessantly one courier (`Goniec`) after another arrives from Moscow to spy out what Poland has in mind."*

### 17 May 1689

In May 1689, following the collapse of the Palatine marriage negotiations for Prince Jakub Sobieski (blamed in the clear opening on Louis XIV's devastation of the Palatinate), Dörffler uses cipher to report a **secret domestic and financial rift between King John III Sobieski and Queen Marie Casimire (*Marysieńka*)**—a couple celebrated in popular historiography for their romantic correspondence. According to Warsaw court whispers, the Queen had secretly siphoned off a vast sum—rumored at **300,000 thalers**—from the royal treasury stored at **Marienburg (Malbork)**, bribing the treasury officer (who then fled), without the King yet knowing the full scale of the loss. Simultaneously, the royal steward (*Oeconomus*) of Marienburg, a German former tailor named **Ehrenhard** promoted to an office once held by senators, had lost over **70,000 gulden** through imprudent grain sales—prompting Sobieski's intended audit trip to Prussia, which the Queen actively worked to block. Dörffler adds that the Queen was expected to deploy part of the diverted Marienburg funds at the provincial *sejmiki* (*Landtage*) to buy the support of the leading Polish nobles (*Capita Nobilitatis*).

## Contributor

The despatches of 6 Dec 1682 (image 304 right, PR #1439) and 17 May 1689 (PR #1438): transcribed, decoded, and prepared by **minimumnz** (<https://github.com/minimumnz>), with independent blind verification by an independent AI session (the contributor's tooling). Images 303 and 386 of 19/100, image 209 of 19/101, images 540-541 of 19/102 and image 17 of 19/103: **Andrew Aymeloglu** (GitHub: @aaymeloglu), with Claude (PRs #1561, #1639, #1734, #1640, #1750). Original key transcription by **Mike German (Steps Ventures)** (CC BY 4.0).

## 6 December 1682, image 304 right: checked here (maintainer review, round 20, 7 Dec 2026)

- `key.tsv` equals `research/dudout_dorffler1773/original_key/key_original.json` on all 334 values (nulls 1-13, 155, 349 up are in `decode.py`).
- `decode.py` re-run on a copy reproduces `decryption_1682-12-06.txt` byte for byte; the transcription holds 268 code groups, 100 distinct (the `{}` bridges left out).
- Image `R0003594_00304` viewed at 1600 px (Riksarkivet IIIF): 23 numeric lines on the right page and the Stockholm clerk's interlinear decipherment above them; the gloss agrees with the reading where legible (nunmehr auf den schluss damit stünde, Politique, Brandenburg, raison, tout de bon, per indirectum, Gesantschafft, rebus sic stantibus, Goniec). Digits were not recounted line by line, and image 305 (date line and clear closing) was not viewed; the closing paragraph of the translation is the contributor's.
- Class "read" (this passage, image 304 right; the left page of the opening is not read): 94 cipher words (127 words less 33 clear, counted by whitespace, E. K. Mt. as three words; 13 clear bridges), none a hole; the one emended group (line 1, 15 on the image against the 16 the sense wants, `sc[h]lus`) is a one-digit slip against the surviving period key (README Conventions, 14 Nov 2026) and counts as read under that rule although the image shows 15 (the key value 16 is supplied by the rule, not confirmed on the image).
- The model name and version of the contributor's verifying tool, and a local file path, were removed from `NOTES.md` and `VERIFY.md`; `profile.json` credits the tool generically.

## 17 May 1689: encipherer slips and gutter completions

Applying `decode.py` mechanically to `transcription_1689-05-17.txt` yields continuous 1689 German across all 24 cipher lines, with seven minor encipherer slips (an eighth, R02, withdrawn in round 32 when 223 and 225 were found exchanged) documented transparently in `reading_1689-05-17.md`:
1. `R02`: `225.17` (`wied`) for `223.17` (*wird*). **Withdrawn in round 32 (9 Dec 2026):** `key.tsv` has 223 and 225 exchanged (see "The key: 223 and 225" below); with `key_corrections.tsv` (225 *wir*), `225.17` is *wird* as written, so this is not a slip.
2. `R07`: `86` (`ga`) missing final `r` (*gar*).
3. `R08`: `ge.ma.c.h` missing final `t` (*gemacht*).
4. `R09`: `57.136.16.34` (`qwact`; the verifier reads `18` = `qwaet`) where the 1689 Stockholm clerk left `- - - - -`; likely a slip for *bewacht* (`67.136.16.22.34`) or *bewart* (`67.136.58.34`), kept explicitly uncertain (`[?bewacht]`).
5. `R10`: `87.113.27.106.54` (`genimman`) for *genommen* (`113` for `114` *no*, `106` for `107` *me*).
6. `R12`: `14.25.32.58` (`alrr`) for *alter* (`32` missing leading `1` of `132` *te*), and `112` (`ne`) for `111` (`na`) in *nahmens*.
7. `L04`: `1.162` (written `1162` = null `1` + `162` *durch*, or doubled initial `1`).
8. `L05`: `283.143.47` (`creditzig`) — digit transposition of `238` (*sieben*) for *siebenzig* (70,000 gulden).

Seven tokens at the inner binding of `503L` (`132~`, `122~`, `35~`, `87~`, `122~`, `211~`, `131~`) are partly clipped by the gutter and marked in brackets.

## 17 May 1689: checked here (maintainer review, round 20, 7 Dec 2026)

- `key.tsv` equals `research/dudout_dorffler1773/original_key/key_original.json` on all 334 values.
- `decode.py` re-run on a copy reproduces `decryption_1689-05-17.txt` byte for byte; the transcription holds 414 code groups, 128 distinct (the `{}` bridges left out, the `~` marks dropped).
- Images `R0003596_00502` and `00503` viewed at 1800 px (Riksarkivet IIIF): the 13 + 11 cipher lines with the Stockholm clerk's interlinear decipherment above them; the gloss agrees with the reading where legible (*Geld Säcken*, *Reisauss genommen haben*), the clerk's dashes after *Schatz* are on 502, the gloss is clipped with the digits at the right gutter of 503, and the clear close (*Warschau d. 17. Maji 1689*) is on 503 left. The R02 digits agree with the transcription. The other lines were not recounted digit by digit.
- Class: the contributor called it "read"; counted by the README rules it is **read in part**. Cipher words: 140 (the reading has 155 words, 15 are clear bridges). Holes by words: 7 with a group clipped at the gutter (*S[te]lle*, *Senato[re]s*, *Verka[u]f*, *[Re]uision*, *Land[ta]gen*, *[ge]than*, *[von]*, the tilde groups of the transcription), *[sieben]zig* (283 for 238, two digits transposed, not clipped); *ga[r]*, *gemach[t]*, *ge[nomme]n*, *al[te]r* (letters or a digit missing in Dörffler's enciphering, so not one-digit slips); *[?bewacht]*: 13, so 127 of 140 = 0.907. *wied* for *wird* (225 for 223; superseded in round 32: with 223 and 225 exchanged, 225 is *wird* as written, not a slip) and 112 for 111 in *nahmens* are one-digit slips against the surviving period key, seen on the image, and count as read. The gutter holes may close on a flatter scan or the volume.
- The model name and version of the contributor's verifying tool and a local file path were removed from `NOTES.md` and `VERIFY.md`; `profile.json` credits the tool generically.

## Image 303 right, the page before (PR #1561, Andrew Aymeloglu, 9 Dec 2026)

The right-hand page of image 303 is the earlier part of the same despatch of 6 Dec 1682 (its last group, 94 ho, is
completed by the first group of image 304 left; same subject, same key). Andrew Aymeloglu (GitHub: @aaymeloglu) filed it as
a new folder `dorffler1682p303`; the round-28 review merged it here as document `1682-12-06-p303`, files in `p303/`
(his notes as `p303/README.md`, method in `p303/VERIFY.md`, the blind passes, edits and person's check in `p303/work/`).

- **What it says:** Dörffler finds it thought-provoking that the Imperial resident Zierowsky keeps the negotiation of an
  alliance with Poland so secret, while Count Oxenstierna, Swedish plenipotentiary at the Imperial court, reports that
  when the Brandenburg envoy "Monsieur Krakau" was in Vienna the Imperial ministers gave out freely and openly that a
  triple alliance of the Emperor, Sweden and Poland was concluded, which alarmed the French minister "Sebbeuille". The
  identifications (Zierowsky, Gabriel Oxenstierna, Lorenz Georg von Krockow, the marquis de Sébeville) are the
  contributor's and were not checked against a reference work.
- **Method:** two blind AI passes of the 27 lines (332 of 352 groups alike), a third on the disputed lines, majority rule
  fixed and the text frozen and hashed before decoding; a fourth blind pass on a wider crop for the line starts; the key
  (`p303/key.tsv`, byte for byte this folder's `key.tsv`) applied unchanged. A person (the contributor) read 15 doubted
  places from crops with no candidate reading (`p303/work/human.tsv`).
- **Count:** 122 cipher words, 110 as the key gives them, 6 read with a one-digit slip, 6 holes (sews, nuret, fl,
  gehestall, b, gitt). The six slips (34→32 *Orth*, 149→119 *Plenipotentiarius*, 63→64 *frey*, 62→82 *offentlich*,
  34→32 *Minister*, 129→139 *worden*) meet the 14 Nov 2026 rule (original period key, one digit, the word's other groups
  from the key; the digit seen as written by every reader, or not told on the image), so they count as read:
  **116/122 = 0.951**, the page is read. Both pages together: 210/216 = 0.972.

### Checked here (round 28, 9 Dec 2026)

- `python3 p303/work/verify.py` passes (hash of the frozen text, every edit against it, the word list equal to the key
  output, the counts); `p303/decode.py` reproduces `p303/decryption_1682-12-06.txt`.
- Image `R0003594_00303` viewed at full size (Riksarkivet IIIF, 3616 x 2676). The Stockholm clerk's interlinear
  decipherment is complete above the lines: *an seinen ohrt gestellet seyn lasse*, *nichts suche noch verlange als daß
  Ew. Königl.*, *secrete*, *Plenipotentiarius am Kayserlichen*, *eine triple alliance zwischen dem Kayser Ew. Königl.
  Mtt. und Pohlen geschlossen und so weit als klar und richtig wäre*. It confirms the reader alternatives listed as
  probable below (noch, verlange, secrete, eine, triple, and [An]), so they are not counted as holes, and it gives the
  intended words at three holes (seyn for *sews*, und for *b*, weit for *gitt*), which stay holes because the cipher
  as written does not give them. Digits were not recounted line by line.
- No printed edition of the despatch was searched for by the contributor; `dorffler1682`'s web search (no edition) stands.

## Image 386 right, the despatch of 18 June 1683 (PR #1639, Andrew Aymeloglu, 9 Dec 2026)

The right-hand page of image 386 is the closing page of Dörffler's despatch from Warsaw of 18 June 1683 (19/100, the
same volume and key as the despatch of 6 Dec 1682). Andrew Aymeloglu (GitHub: @aaymeloglu) filed it as a new folder
`dorffler1683p386`; the round-32 review merged it here as document `1683-06-18-p386`, files in `p386/` (his notes as
`p386/README.md`, method in `p386/VERIFY.md`, the blind passes, edits and counts in `p386/work/`). The earlier pages of
this despatch, which name the man whose advice is reported, are not read.

- **What it says:** Sapieha, the Lithuanian Master of the Horse, has signed with a clause refusing Swedish troops passage
  through Lithuania. Dörffler reports advice that Charles XI give out he is coming to Poland's help against the Turk, so
  that John III can bring the Lithuanians to allow the march; once in Poland the troops would be said to have to turn back
  against Brandenburg and Denmark, and under that pretext the expedition to Prussia could go forward.
- **Method:** two AI passes of the page (345 of 352 groups alike), a third on the disputed lines, majority rule fixed and
  the text frozen and hashed before decoding; `key.tsv` with `key_corrections.tsv`. Mike German's one-pass
  transcription agrees on 343 of 352 groups. No person compared the transcription with the image.
- **Count:** 123 cipher words (E. K. Mt. as three, clear words left out), 114 as the key gives them, 4 with a one-digit
  slip inside a word (*Clausul* 170 for 130, *Littawer* 193 for 103, *Geschrey* 37 for 38, *dem* 47 for 77), 5 holes
  (*ttausche*, *dortern*, *spargire*, *sake*, and *ta*, where 231 *ein* would be a whole-word slip): **118/123 = 0.959**,
  the page is read. `p386/work/counts.json` gives 0.967 because `verify.py` counts the whole-word group 131 as a slip; the
  rule does not take it, so it is a hole here.

### Checked here (round 32, 9 Dec 2026)

- `python3 p386/work/verify.py` passes; `p386/decode.py` reproduces `p386/decryption_1683-06-18.txt`.
- Image `R0003594_00386` viewed at full size (Riksarkivet IIIF, 3840 x 2744). The clerk's line reads *Littowsche
  Stallmeister Sapieha sich mit dieser clausul* over R01, *Littower desto leichter* over R11, *das Geschrey* over R14 and
  *da werde ich vernehmen, wie der König gesinnet sey* over R19. The slip digits 193 (R11) and 47 (R16) are as
  transcribed; 130 or 170 (R02) cannot be told on the image and counts either way. The five reader alternatives marked
  probable are the readings that give the word, and Mike German's transcription agrees at four (the fifth, 40 or 48 in
  *damahls*, gives the word either way), so they are not counted as holes.
- The 223/225 exchange: accepted (see "The key: 223 and 225").
- Print: the contributor's Google Books and archive.org searches found no edition (p386/README.md).

## 19/101 image 209 right, the despatch of 9 December 1684 (PR #1734, Andrew Aymeloglu, 10 Dec 2026)

The right-hand page of image 209 of volume 19/101 (R0003595, 1684-1685) is the first page of Dörffler's despatch from
Kraków of 9 December 1684, and holds its one cipher passage (7 lines, 138 groups); the despatch closes in clear on image
211 left. Andrew Aymeloglu (GitHub: @aaymeloglu) filed it as a new folder `dorffler1684`; the round-34 review merged it
here as document `1684-12-09-v101p209`, files in `v101p209/` (his notes as `v101p209/README.md`, method in
`v101p209/VERIFY.md`, the blind passes, counts and the witness of image 206 in `v101p209/work/`). Volume 19/101 has no
catalogue entry; the key is the one this folder reads, so the page belongs here (one key, one folder) and not in a
folder of its own. A despatch of the same day to the Chancellor (image 206 right) carries the same passage; it was
transcribed separately as a witness and gives the same 138 groups.

- **What it says:** the court has moved the day the ordinary post leaves Lemberg; it is held that this is done so that
  the correspondence of the foreign ministers staying at Lemberg is somewhat delayed and the court has the advantage,
  because the court is unwilling that what is done at Jaworów or Żółkiew comes out in Vienna at once.
- **Method:** two blind AI passes of image 209 (first readings alike at all 138 groups), two more of image 206, rule
  fixed and text frozen and hashed before decoding; `key.tsv` with `key_corrections.tsv` (only 225 occurs, once, in
  225.17 *wird*). Mike German's one-pass transcription agrees on 132 of 138 groups. No person compared the
  transcription with the image.
- **Count:** 46 cipher words (*so forth* as two, clear words left out), 45 as the key gives them, no slip, 1 hole
  (*correrpondenhabe* for *Correspondence*: 58 for 59 is one digit off, but 172 for 72 has a digit too many, so the word
  stays a hole): **45/46 = 0.978**, the page is read.

### Checked here (round 34, 10 Dec 2026)

- `python3 v101p209/work/verify.py` passes; `v101p209/decode.py` reproduces `v101p209/decryption_1684-12-09.txt`.
- Image `R0003595_00209` viewed at 2000 px (Riksarkivet IIIF). R03 ends `...74.32.122.58.119.28.157.172` as transcribed,
  with *correspondentz* in the interlinear hand above; *Iaworow oder Zolkiew*, *esclatire* and *retardirt werde* stand
  over R04-R07 as the key gives them. The digits were not recounted group by group.
- The hole's blocker is relabelled no-key-material (the writer's enciphering, as in round 32), not illegible: the
  digits are sure on both pages.
- Print: the contributor's Google Books and archive.org searches found no edition (`v101p209/README.md`); not repeated.

## The despatch of 22 July 1689, images 540 right and 541 left (PR #1640, Andrew Aymeloglu, 9 Dec 2026)

All the cipher of Dörffler's despatch from Warsaw of 22 July 1689 (19/102, the same volume and key as 17 May 1689) stands
on the right page of image 540 and the left page of image 541. Andrew Aymeloglu (GitHub: @aaymeloglu) filed it as a new
folder `dorffler1689p540`; the round-32 review merged it into `dorffler1689` (merged here on 10 Dec 2026) as document `1689-07-22-p540`, files in `p540/` (his notes
as `p540/README.md`, method in `p540/VERIFY.md`, the blind passes, edits and counts in `p540/work/`).

- **What it says:** a royal rescript has told Dörffler to go carefully in what touches the Elector of Brandenburg's
  interest at the Polish court and to hold back what he had said in the Elector's favour; he had thought it needless to
  say more, having learned what the lords and the King declared on the security of Ducal Prussia to the Elector's
  ministers at the last diet. Six weeks earlier the Imperial minister at Stockholm, Count Nostitz, had told Baron
  Zierowsky that Brandenburg's conduct in the Holstein affair looked suspect to Sweden; that distrust is now lifted by the
  treaty concluded at Altona. (The identifications of Zierowsky and Nostitz and the Altona settlement are the
  contributor's and were not checked against a reference work.)
- **Method:** two AI passes of both pages, a third on the disputed lines, majority rule fixed and the text frozen and
  hashed before decoding; `key.tsv` with `key_corrections.tsv` (neither 223 nor 225 is written on these pages). Mike
  German's one-pass transcription agrees on 330 of 340 groups. No person compared the transcription with the images.
- **Count:** 121 cipher words, 105 as the key gives them, 8 with a one-digit slip inside a word, 8 holes:
  **113/121 = 0.934**, read in part. The holes: five words garbled in Dörffler's enciphering (*zwischenst* for *selbst*,
  *letxrn*, *minirte*, *tgctaten*, *gehodan*), two whole-word groups one digit off (123 for 223 *wie*, 117 for 317
  *König*; the rule does not take a whole-word group, and Mike German's transcription has 123 and 117 too), and the
  last group of L02 (31 and a digit in the binding fold; 314 is *Holstein*). `p540/work/counts.json` gives 0.95 because
  `verify.py` counts the two whole-word groups as slips; they are holes here.

### Checked here (round 32, 9 Dec 2026)

- `python3 p540/work/verify.py` passes; `p540/decode.py` reproduces `p540/decryption_1689-07-22.txt`.
- Images `R0003596_00540` and `00541` viewed at full size (Riksarkivet IIIF). The last group of L02 shows 31 and an
  upright running into the fold; it cannot be read on the scan, so it stays a hole.
- Every hole has an outside blocker (the writer's own errors, whole-word groups, the fold), so the despatch is read in
  part and written up as such on this target's page.

## 19/103 image 17 right, the despatch of 14 February 1690 (PR #1750, Andrew Aymeloglu, 10 Dec 2026)

The right-hand page of image 17 of volume 19/103 (R0003597) is the closing page of Dörffler's despatch from Warsaw of
14 February 1690 (it opens on image 16 right; images 16 right and 17 left are in clear) and holds its one cipher passage
(7 lines, 119 groups, four of them in the margin). Andrew Aymeloglu (GitHub: @aaymeloglu) filed it as a new folder
`dorffler1690`; the round-34 review merged it into `dorffler1689` (merged here on 10 Dec 2026) as document `1690-02-14-v103p17`, files in `v103p17/` (his notes as
`v103p17/README.md`, method in `v103p17/VERIFY.md`, the blind passes and counts in `v103p17/work/`). Volume 19/103 has
no catalogue entry; the key is the one this folder reads, so the page belongs here (one key, one folder).

- **What it says:** during the Diet, the Crown Hetman is in league with the Sapiehas, the Crown Marshal, the Voivode of
  Posen and the Voivode of Płock, and others besides; it will be a great wonder if the King can thwart them all and bring
  the Diet to its end.
- **Method:** two blind AI passes (alike at all 119 groups), the rule for the marginal groups fixed before any reading,
  text frozen and hashed before decoding; `key.tsv` with `key_corrections.tsv` (223 once, 225 twice). Mike German's
  one-pass transcription agrees on 117 of 119 groups. No person compared the transcription with the image.
- **Count:** 50 cipher words (*Cron Feldtherr*, *Cron Marschalck* as two each), all as the key gives them: **50/50 =
  1.0**, read, with the four marginal groups (211.119.127.28, *von Posen*) placed after the fifth group of R03.

### Checked here (round 34, 10 Dec 2026)

- `python3 v103p17/work/verify.py` and `v103p17/work/margin_as_written.py` print the stated counts; `v103p17/decode.py`
  reproduces `v103p17/decryption_1690-02-14.txt`.
- Image `R0003597_00017` viewed at full size (4036 px, Riksarkivet IIIF). The four groups stand in the left margin
  before R03, closed by a tall bar; a hash sign stands above R03 over the gap after 157 (the interlinear hand's line
  runs through it). The interlinear decipherment reads *dem Cron Marschall dem Woiwoden von Poßen und dem von Plotzk*,
  the placed order.
- **The marginal groups: placement accepted.** Omitted words written in the margin and keyed by a sign are part of the
  writer's text, and three things agree: the sign over the gap after 157, the syntax (without *von Posen* the text has
  *dem Woywoden* of no place beside *dem von Plotzk*, and read where written the groups split *de|m*), and the
  decipherer of the time. Whose the sign is cannot be told; the class does not rest on the sign alone. Read where
  written, the count would be 47 of 51 (0.922).
- Print: the contributor's Google Books and archive.org searches found no edition (`v103p17/README.md`); not repeated.

## The key: 223 and 225 (round 32, 9 Dec 2026)

Mike German's transcription of the original key (`key.tsv`) has 223 *wir* and 225 *wie*. Andrew Aymeloglu (PRs #1639,
#1640) found that the two are exchanged, and the round-32 review accepted it: `key_corrections.tsv` (223 *wie*,
225 *wir*) is applied by `decode.py` after `key.tsv` (and by the decoders of p386/, v101p209/, p540/ and v103p17/). Grounds:

- The word list is alphabetical there: 222 *wer*, 224 *will*, 226 *wür*, so *wie* belongs at 223 and *wir* at 225.
- Use: in Mike German's transcription of the coded pages of 19/100-103 with the clerk's glosses
  (`research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl`), checked here over all 70 places: 223 stands
  under *wie*, *wieder*, *wider* (223.156 = *wieder*, about 30 times), 225 under *wird* (225.17) and *damit Wir*; no
  counterexample.
- Independently, the tables rebuilt from the contemporary decryptions before the key was found (TABLE-C04, C05, C06
  in `research/dudout_dorffler1773/`) give 223 *wi* and 225 *wir*.
- In the clear-glossed cipher of image 386, *wie der König gesinnet sey* is 223.156.317.

No image of the key sheet is held, so whether the exchange is the sheet's or the transcription's is not known. Effect:
no 223 or 225 occurs on images 303 and 304; on 17 May 1689 (R02) 225.17 now gives *wird* as
written instead of a one-digit slip (count unchanged); on 18 June 1683 (p386) *wieder* three times and *wie* read.

## Transcription doubts

- [1682-12-06] 15 (line 1, 4th group of `150.27.33.16.22.105...`) - read: 16 (c) in *Schluß*; checked: image (the 1600 px view and the blind second pass both lean to 15, giving `sbhlus`), decode (16 gives *schlus*, the gloss reads *schluss*); probable, a one-digit slip by the encipherer against the period key
- [1682-12-06] 165 or 105 (line 10, `33.165.122.87...`) - read: 165 (er) in *erreget*; checked: image (blind second pass: a horizontal stroke crosses the middle digit), decode (105 lu gives *slureget*); probable
- [1682-12-06] 34 or 54 (line 19, `87.126.28.34.33...`) - read: 34 (t) in *Gesantschaft*; checked: image (blind second pass prefers 34), decode, interlinear gloss (*Gesantschafft*); sure
- [1682-12-06] 105 or 103 (lines 12-13, *schlussen*) - read: 105 (lu) as written; checked: image (blind second pass: period spelling, or 103 li), decode; sure as a spelling, the word is *schlüssen* either way
- [1682-12-06] 261 (line 5) - read: 261 (brandenburg), not 201 (ohn); checked: image (upper stroke, the interlinear gloss reads Brandenburg), decode, blind second pass; sure
- [p303] 34 (R01, 8th group) - read: 32 (r) in *Orth*; checked: image, decode, transcription; image (three blind passes and a person read 34), decode (34 gives *ortth*); a one-digit slip against the key, the transcription keeps 34
- [p303] 149 (R12, 5th group) - read: 119 (po) in *Plenipotentiarius*; checked: image, decode, transcription; image (all passes 149; a person read 49), decode (149 gives *pleni-auch-tentiarius*), interlinear gloss (*Plenipotenti...*); one-digit slip, transcription keeps 149
- [p303] 63 (R17, 11th group) - read: 64 (y) in *frey*; checked: image, decode, transcription; image (all passes and a person read 63), decode (63 gives *frex*), interlinear gloss (*frey*); one-digit slip, transcription keeps 63
- [p303] 62 (R18, 1st group) - read: 82 (fe) in *offentlich*; checked: image, decode, transcription; image (all passes 62; a person could not read it), decode (62 gives *of-w-ntlich*), interlinear gloss (*offentlich*); one-digit slip, transcription keeps 62
- [p303] 34 (R22, 8th group) - read: 32 (r) in *Minister*; checked: image, decode, transcription; image (all passes and a person read 34), decode (34 gives *ministet*), interlinear gloss (*Minister*); one-digit slip, transcription keeps 34
- [p303] 129 (R24, 1st group) - read: 139 (wo) in *worden*; checked: image, decode, transcription; image (all passes 129; a person read ?9), decode (129 gives *sorden*); one-digit slip, transcription keeps 129
- [p303] 192 or 197 (R03, 10th group) - read: 197 (noch); checked: image, decode, transcription; image (reader A gave 197 second, reader D first), decode (192 gives *mit*); probable
- [p303] 191 or 101 (R03, 12th group) - read: 101 (la) in *verlange*; checked: image, decode, transcription; image (readers B and D 101), decode; probable
- [p303] 107 or 127 (R11, 3rd group) - read: 127 (se) in *secrete*; checked: image, decode, transcription; image (reader A second choice, reader D first), decode (107 gives *mecrete*); probable
- [p303] 107 or 102 (R12, 3rd group) - read: 102 (le) in *Pleni-*; checked: image, decode, transcription; image (reader A second choice), decode; probable
- [p303] 94 or 96 (R16, 5th group) - read: 96 (ka) in *Krakau*; checked: image, decode, transcription; image (a person read 96), decode (94 gives *Krahou*); sure
- [p303] 340 or 346 (R16, 8th group) - read: 346 (wien); checked: image, decode, transcription; image (a person read 346), decode (340 gives *strasburg*), interlinear gloss (*zu wien gewesen*); sure
- [p303] 132 or 122 (R17, 10th group) - read: 122 (re) in *frey*; checked: image, decode, transcription; image (readers A and C), decode; probable
- [p303] 31 or 231 (R19, 1st group) - read: 231 (ein) in *eine*; checked: image, decode, transcription; image (reader D on the wider crop: a pale curl before the 3 at the fold; a person saw no digit before the 3), decode (31 gives *qe*); probable, rests on one AI reader
- [p303] 67 or 60 (R19, 3rd group) - read: 60 (t) in *triple*; checked: image, decode, transcription; image (readers B and D), decode, interlinear gloss (*triple alliance*); probable
- [p303] 15, 45 or 215 (R20, 1st group) - read: 15 (b), a hole; checked: image, decode, transcription; image (three passes 15; reader D 15, 215 or 45; a person read 45), decode (215 would give *und*, which the gloss has); left as written, not read
- [p303] 62 or 63, then 59 (R02, 3rd and 4th groups) - read: 62.59 (w s), a hole; checked: image, decode, transcription; image (reader D and a person read 63), decode (neither gives a word; the sense wants *seyn*); not read
- [p303] 198.18.34 (R03, 3rd to 5th groups) - read: as written (nur e t), a hole; checked: image, decode, transcription; image (a person read 93.18.34), decode; not read
- [p303] 19 or 29, then 51 (R05, 1st and 2nd groups) - read: 19.51 (f l), a hole; checked: image, decode, transcription; image (a person read ?.51), decode; not read
- [p303] 87.92.59.131.26 (R11) - read: as written (*gehestall*), a hole; checked: image, decode, transcription; image (a person read the same five groups), decode; the digits are sure, the word is not
- [p303] 88.34.60 (R20, last groups) - read: as written (*gitt*), a hole; checked: image, decode, transcription; image (a person read the same), decode (the sense wants *gut*, 90); the digits are sure, the word is not
- [p386] 170 (R02, 3rd group) - read: 130 (su); checked: image, decode, transcription; image (the frozen majority reading is 170), decode (c-la-u-gegen-l > clausul; the clerk's line reads clausul), transcription (Mike German's one-pass transcription has 130); one-digit slip inside a word, transcription keeps 170
- [p386] 193 (R11, 6th group) - read: 103 (li); checked: image, decode, transcription; image (the frozen majority reading is 193), decode (möcht-t-ta-we-r > Littawer; the clerk's line reads Littower), transcription (Mike German's one-pass transcription has 183); one-digit slip inside a word, transcription keeps 193
- [p386] 131 (R14, 11th group) - read: 231 (ein); checked: image, decode, transcription; image (the frozen majority reading is 131), decode (ta > ein), transcription (Mike German's one-pass transcription has 131); one digit from the value wanted, but the group is a whole word, so it is counted as a hole; transcription keeps 131
- [p386] 37 (R14, 17th group) - read: 38 (y); checked: image, decode, transcription; image (the frozen majority reading is 37), decode (ge-s-c-h-re-x > Geschrey), transcription (Mike German's one-pass transcription has 37); one-digit slip inside a word, transcription keeps 37
- [p386] 47 (R16, 11th group) - read: 77 (de); checked: image, decode, transcription; image (the frozen majority reading is 47), decode (und g-m > und dem; the clerk's line reads dem), transcription (Mike German's one-pass transcription has 77); one-digit slip inside a word, transcription keeps 47
- [p386] 66 or 67 (R02, 11th group) - read: 67 (be); checked: image, decode, transcription; image (readers B, C), decode (unter-s-c-h-ri-e-be-n), transcription (Mike German's one-pass transcription has 67); probable
- [p386] 64 or 61 (R02, 23rd group) - read: 61 (u); checked: image, decode, transcription; image (readers A, B, C), decode (t-ro-u-p-pe-n), transcription (Mike German's one-pass transcription has 61); probable
- [p386] 40 or 48 (R05, 5th group) - read: 48 (h); checked: image, decode, transcription; image (reader A's second reading), decode (da-ma-h-l-s), transcription (Mike German's one-pass transcription has 40); probable
- [p386] 295 or 95 (R09, 7th group) - read: 95 (hu); checked: image, decode, transcription; image (reader C), decode (zu hu-l-f), transcription (Mike German's one-pass transcription has 95); probable
- [p386] 78 or 38 (R19, 19th group) - read: 38 (y); checked: image, decode, transcription; image (reader A's second reading), decode (se-y), transcription (Mike German's one-pass transcription has 38); probable
- [p386] 34.131.35.33.16.92 (R01, 1st to 6th groups) - read: as written (*ttausche*), a hole; checked: image, decode; image (all passes; the facing page ends with 156, *der*, and nothing is visible after it before the binding, though a group hidden in the fold cannot be excluded), decode (the *Li* of *Littausche* is not seen); the digits are sure, the word lacks a syllable
- [p386] 161.18.32.28 (R04, 3rd to 6th groups) - read: as written (*dortern*), a hole; checked: image, decode; image (all passes and both reviewers read 161.18.32.28), decode (*dorten* with a letter too many); the digits are sure, the word is not
- [p386] 33.116.58.88.122 (R07, 1st to 5th groups) - read: as written (*spargire*), a hole; checked: image, decode; image (first group 33, 38 or 88 by reader; the rest agreed), decode (the clerk has *spargiren*; the final n is not written); the word lacks a letter
- [p386] 126 or 176, then 97, 67 or 07 (R12, 1st and 2nd groups) - read: 126.97 (*sake*), a hole; checked: image, decode; image (the readers' alternatives stand in work/transcription.txt), decode (no reading gives a word; the clerk has none here); not read
- [v101p209] 58 (R03, 18th group) - read: 58 (r), a hole with 172; checked: image, decode, transcription; image (both readers of 209 and both of 206 read 58; both reviewers read 58 on both pages), decode (co-r-re-r-po-n-den > the s of Correspondence wants 59), transcription (Mike German has 58 on both pages); the digits are sure, the word is not
- [v101p209] 172 or 112 (R03, 22nd group) - read: 172 (habe), a hole with 58; checked: image, decode, transcription; image (reader A of 209 allows 112; reader B and both readers of 206 read 172; both reviewers read 172 on both pages), decode (neither 172 habe nor 112 ne ends the word; ce is 72), transcription (Mike German has 172 on both pages); the digits are sure, the word is not
- [v101p209] 151 or 157 (R03, 1st group) - read: 151 (auss); checked: image, decode, transcription; image (both readers of 209 read 151 first; both readers of 206 read 151 with no alternative), decode (auss-wa-r-ti-ge-n), transcription (Mike German has 151); sure on the second page
- [v101p209] 33 or 133 (R03, 9th group) - read: 33 (s); checked: image, decode, transcription; image (reader A allows 133 for a pale stroke before it; reader B and both readers of 206 read 33), decode (mi-ni-s-t-re-s), transcription (Mike German has 33); sure on the second page
- [v101p209] 212 or 112 (R04, 17th group) - read: 212 (vor); checked: image, decode, transcription; image (both readers of 209 read 212 first; both readers of 206 read 212 with no alternative), decode (vor-zu-g), transcription (Mike German has 122 on 209 and 212 on 206); sure on the second page
- [v101p209] 109 or 119 (R05, 5th group) - read: 109 (mo); checked: image, decode, transcription; image (reader B allows 119; reader A and both readers of 206 read 109), decode (mo-ge), transcription (Mike German has 109); sure on the second page
- [v101p209] 22 or 27 (R05, 12th group) - read: 22 (h); checked: image, decode, transcription; image (reader B allows 27; reader A and both readers of 206 read 22), decode (me-h-r), transcription (Mike German has 22); sure on the second page
- [v101p209] 215 or 115 (R07, 13th group) - read: 215 (und); checked: image, decode, transcription; image (both readers of 209 read 215 first; both readers of 206 read 215 with no alternative), decode (gethan und gehandelt), transcription (Mike German has 215); sure on the second page
- [v101p209] 346 or 34 and 6 (R06, 3rd group) - read: 346 (wien); checked: image, decode, transcription; image (all four readers note the digits stand close with no dot they can see, and all four read 346; both reviewers read 346), decode (in Wien; 34 and 6 would give t and a null), transcription (Mike German has 346 on both pages); probable
- [1689-05-17] 18 or 16 (R09, `57.136.16.34`, the verb after *Schatz*) - read: 16, giving *qwact*, proposed [?bewacht]; checked: image (the Stockholm clerk left dashes over these four groups, the blind second pass reads 18, *qwaet*, [bewart?]), decode (neither value gives a word); unresolved, a hole
- [1689-05-17] 23? (R03, `107.54.23.28.21...`) - read: 23 (i) in *Misverstandnus*; checked: image (the blind second pass queries the digit), decode, interlinear gloss (*Misverständnuß*); sure
- [1689-05-17] 2[3/8]4 (R07, `211.234.106...`) - read: as transcribed; checked: image (blind second pass: 3 or 8), decode (234 and 284 both fit *Thalern*), interlinear gloss; sure, the word is *Thalern* either way
- [1689-05-17] 283 (L05) - read: 238 (*sieben*) in *siebenzig*, two digits transposed; checked: image (the digits are as transcribed), decode (283 gives *credit*), interlinear gloss (the gloss supplies the sum, as the blind second pass notes); hole, two digits changed
- [1689-05-17] 1162 (L04) - read: null 1 then 162 (*durch*); checked: image (written 1162), decode (162 durch, 1 is a null); sure
- [1689-05-17] 225 (R02) - read: 225 (*wir*, so *wird*); checked: image (the 502 view shows 225), decode (*wird* with key_corrections.tsv), key; sure (until round 32 it was read as a one-digit slip for 223 under the key as transcribed)
- [1689-05-17] seven groups at the 503 gutter (`132~ 122~ 35~ 87~ 122~ 211~ 131~`) - read: partial words *S[te]lle* and so on, see Checked here; checked: image (clipped at the binding at 1800 px), decode (the groups spell the end of the word, the lost letters are supplied from the sense and the gloss); holes
- [p540] 36 (R06, 1st group) - read: 33 (s); checked: image, decode, transcription; image (the frozen majority reading is 36), decode (ge-w-p-ro-c-he-n > gesprochen; the clerk's line reads gesprochen), transcription (Mike German's one-pass transcription has 36); one-digit slip inside a word, transcription keeps 36
- [p540] 57 (R08, 10th group) - read: 56 (p); checked: image, decode, transcription; image (the frozen majority reading is 57), decode (s-q-re-c-he-n > sprechen; the clerk's line reads sprechen), transcription (Mike German's one-pass transcription has 57); one-digit slip inside a word, transcription keeps 57
- [p540] 123 (R11, 1st group) - read: 223 (wie); checked: image, decode, transcription; image (the frozen majority reading is 123), decode (ri auch der König > wie auch der König (223 is wie, see key_corrections.tsv); the clerk's line reads wie), transcription (Mike German's one-pass transcription has 123); one digit from the value wanted, but the group is a whole word, so it is counted as a hole; transcription keeps 123
- [p540] 117 (R11, 4th group) - read: 317 (könig); checked: image, decode, transcription; image (the frozen majority reading is 117), decode (pe > König; the clerk's line reads König), transcription (Mike German's one-pass transcription has 117); one digit from the value wanted, but the group is a whole word, so it is counted as a hole; transcription keeps 117
- [p540] 84 (R11, 9th group) - read: 54 (n); checked: image, decode, transcription; image (the frozen majority reading is 84), decode (i-fo > in; the clerk's line reads in), transcription (Mike German's one-pass transcription has 84); one-digit slip inside a word, transcription keeps 84
- [p540] 16 (L01, 9th group) - read: 18 (e); checked: image, decode, transcription; image (the frozen majority reading is 16), decode (Zi-c-ro-w-s-ki > Zierowski; the clerk's line reads Zierowsky), transcription (Mike German's one-pass transcription has 18); one-digit slip inside a word, transcription keeps 16
- [p540] 112 (L03, 15th group) - read: 212 (vor); checked: image, decode, transcription; image (the frozen majority reading is 112), decode (ne-ge-ko-m-me-n > vorgekommen; the clerk's line reads vorgekommen), transcription (Mike German's one-pass transcription has 112); one-digit slip inside a word, transcription keeps 112
- [p540] 56 (L06, 14th group) - read: 58 (r); checked: image, decode, transcription; image (the frozen majority reading is 56), decode (we-i-t-p-ung > Weitrung), transcription (Mike German's one-pass transcription has 56); one-digit slip inside a word, transcription keeps 56
- [p540] 54 (L07, 5th group) - read: 51 (l); checked: image, decode, transcription; image (the frozen majority reading is 54), decode (ein-ma-h-n > einmahl; the clerk's line reads einmahl), transcription (Mike German's one-pass transcription has 54); one-digit slip inside a word, transcription keeps 54
- [p540] 165 (L07, 14th group) - read: 105 (lu); checked: image, decode, transcription; image (the frozen majority reading is 165), decode (g-er-c-k-lich > glücklich; the clerk's line reads glücklich), transcription (Mike German's one-pass transcription has 185); one-digit slip inside a word, transcription keeps 165
- [p540] 24 or 34 (L02, 3rd group) - read: 34 (t); checked: image, decode, transcription; image (readers A, C), decode (ge-da-c-h-t), transcription (Mike German's one-pass transcription has 24); probable
- [p540] 24 or 28 (R02, 10th group) - read: 28 (n); checked: image, decode, transcription; image (reader A), decode (i-n-t-er-es-se), transcription (Mike German's one-pass transcription has 28); probable
- [p540] 177 or 127 (R05, 11th group) - read: 127 (se); checked: image, decode, transcription; image (reader B's second reading), decode (dess-se-n), transcription (Mike German's one-pass transcription has 127); probable
- [p540] 97 or 92 (R06, 5th group) - read: 92 (he); checked: image, decode, transcription; image (reader C), decode (c-he), transcription (Mike German's one-pass transcription has 92); probable
- [p540] 948 or 145 (R08, 8th group) - read: 145 (zu); checked: image, decode, transcription; image (reader C; the first glyph is under a clerk's stroke), decode (zu), transcription (Mike German's one-pass transcription has 141); probable
- [p540] 159 or 59 (R12, 3rd group) - read: 59 (s); checked: image, decode, transcription; image (readers A, B, C second reading; a blot stands before the 5), decode (securitati-s), transcription (Mike German's one-pass transcription has 59); probable
- [p540] 83 or 33 (R13, 17th group) - read: 33 (s); checked: image, decode, transcription; image (reader A's second reading), decode (er-s-c-hi-e-ne-n-e), transcription (Mike German's one-pass transcription has 83); probable
- [p540] 74 or 24 (R14, 17th group) - read: 24 (k); checked: image, decode, transcription; image (readers A, B), decode (er-k-la-re-t), transcription (Mike German's one-pass transcription has 24); probable
- [p540] 230 (R11, 5th group) - read: as written (*zwischen*-st), a hole; checked: image, decode; image (first reading 230, one reader also 280), decode (203, *selb*, is wanted: two digits exchanged; the clerk has no word here); not read
- [p540] 37.32 (R13, in *letxrn*) - read: as written, a hole; checked: image, decode; image (all passes), decode (39, z, and 132, te, are wanted: two errors in one word; the clerk has *letzten*); the digits are sure, the word is not
- [p540] 53.48.54.48.58.132 (L01, *minirte*) - read: as written, a hole; checked: image, decode; image (all passes), decode (58, r, where s is wanted, and the final r is missing; the clerk has *Minister*); the digits are sure, the word is not
- [p540] 31 and a stroke in the fold (L02, 16th group) - read: 31 (*q*), a hole; checked: image, decode; image (all three readers saw 31 and part of a further upright at the binding fold and none named the digit; one AI reviewer read it as a probable 4), decode (314 is *Holstein*, which the clerk has); a digit in the fold, not read
- [p540] 21 (L08, in *tgctaten*) - read: as written, a hole; checked: image, decode; image (all passes), decode (121, ra, is wanted: a digit dropped, which the slip rule does not take; the clerk has *Tractaten*); not read
- [p540] 76 (L09, in *gehodan*) - read: as written, a hole; checked: image, decode; image (all passes), decode (67, be, is wanted: two digits exchanged; the clerk has *gehoben*); the digits are sure, the word is not
- [v103p17] 25 or 75 (R02, 15th group) - read: 25 (l); checked: image, decode, transcription; image (reader A reads 25 with no alternative; reader B reads 25 first and allows 75 for the hooked top of the first digit), decode (ma-r-s-c-ha-l-c-k; 75 cu gives no word), transcription (Mike German has 25); sure
- [v103p17] 47 or 41 (R04, 12th group) - read: 47 (g); checked: image, decode, transcription; image (reader A reads 47; reader B reads 47 first and allows 41, a tail from the writing above hiding the top of the last digit), decode (g-ro-s; 41 b gives no word), transcription (Mike German has 47); sure
- [v103p17] 156 (R01, 9th group) - read: 156 (der); checked: image, decode, transcription; image (both readers read 156 and note a descender from the writing above passing between the 5 and the 6), decode (nun der Cron Feldtherr), transcription (Mike German has 186, lass, which gives no word); sure
- [v103p17] 81 (R06, 2nd group) - read: 81 (fa); checked: image, decode, transcription; image (both readers read 81), decode (fa-h-re-n), transcription (Mike German has 31, q, which gives no word); sure
- [v103p17] the place of 211.119.127.28 (margin beside R03) - read: after the 5th group of R03 (157); checked: image, decode, transcription; image (both readers, each on their own, describe a hash sign above R03 over the gap between 157 and 215 and no other sign), decode (dem Woywoden von Posen und dem von Plotzk; where written, de von Posen m Woywoden), transcription (Mike German has the four groups at the start of the line, as written); probable; round 34: the full-size image shows the groups in the margin, closed by a bar, and the hash over the gap after 157; the interlinear decipherment has the placed order, and the syntax needs von Posen after Woywoden; placement accepted
- [v103p17] a thin stroke after the last group of R01, at the edge of the page - read: not a group; checked: image, decode; image (both readers leave it out: thinner and paler than the digits, no dot after it), decode (as a 1 it would be a null); probable

## Remaining gaps

- [1682-12-06] a person's check of the 268 groups of image 304 right against the image - blocker: needs-physical-access; the transcription is by AI sessions only (every cipher word of image 304 reads; nothing here bars the class)
- [p303] six words do not read as written: sews, nuret, fl, gehestall, b (R20), gitt - blocker: illegible for the four with doubtful digits; gehestall and gitt (and b) are as written, the writer's slips; the clerk's line has seyn, und, weit at three of them
- [p303] a person compared 15 places with image 303, not all 352 groups - blocker: needs-physical-access for a person's full check; the transcription is by AI sessions
- [p386] five words that do not read as written (ttausche, dortern, spargire, sake, ta) - blocker: no-key-material; ttausche, dortern and spargire have sure digits and lack or add a letter (Dörffler's own enciphering); sake and ta are doubtful digits that give no word either way (the clerk has none at sake and das at ta)
- [p386] the exchange of 223 and 225 against the key sheet - blocker: needs-physical-access; no image of the key sheet is held here (the exchange is accepted on order and use)
- [p386] a person's check of the 352 groups against image 386 - blocker: needs-physical-access; the transcription is by AI sessions
- [v101p209] one word that does not read as written (correrpondenhabe, for Correspondence) - blocker: no-key-material; the digits are sure on images 209 and 206 (58 and 172) and the word wants 59 and 72: Dörffler's own enciphering
- [v101p209] a person's check of the 138 groups against image 209 - blocker: needs-physical-access for a person's check; the transcription is by AI sessions
- [1689-05-17] Seven gutter-clipped groups on image 503 and the lost letters of *S[te]lle*, *Senato[re]s*, *Verka[u]f*, *[ge]than*, *[Re]uision*, *[von]*, *Land[ta]gen* - blocker: needs-physical-access (a flatter scan or the volume; the page curves into the binding and the interlinear gloss is clipped there too)
- [1689-05-17] *ga[r]*, *gemach[t]*, *ge[nomme]n*, *al[te]r*, *[sieben]zig*, where the enciphering dropped a letter or changed two digits - blocker: no-key-material (the key gives the surviving letters; the rest is supplied from the sense)
- [1689-05-17] The verb after *Schatz* on R09 (*[?bewacht]* or *[bewart?]*) - blocker: illegible (the Stockholm clerk left dashes too, and the two passes differ on one digit)
- [1689-05-17] A person's check of the 414 groups against the images - blocker: needs-physical-access (transcription by AI sessions only)
- [p540] five words garbled in the cipher itself (zwischenst, letxrn, minirte, tgctaten, gehodan) - blocker: no-key-material; the digits are agreed by all passes and no one-digit change gives the word: Dörffler's own enciphering errors
- [p540] two whole-word groups one digit from the word wanted (123 for 223 wie, 117 for 317 König) - blocker: no-key-material; the ink has 123 and 117 (Mike German agrees) and the one-digit rule does not take a whole-word group
- [p540] the last group of L02 (31 and a digit in the fold; 314 is Holstein) - blocker: needs-physical-access; the digit is hidden in the binding fold of the scan
- [p540] a person's check of the 340 groups against images 540 and 541 - blocker: needs-physical-access; the transcription is by AI sessions
- [v103p17] a person's check of the 119 groups and of the sign that places the marginal groups against image 17 - blocker: needs-physical-access for a person's check; the transcription is by AI sessions
- [p418] two groups clipped at the binding (`10~` in *[le]ydet*, `9~` in *Span[he]im*) - blocker: needs-physical-access; the digits run into the fold of images 418-419; the gloss has *leydet* and *Spanheim*
- [p418] the opening `35.8.18.2.3` before *hiesigen* - blocker: illegible; the division of the small digits at the line turn is doubtful (Mike German reads `18.23`) and no division gives the gloss's *allhiesigen*
- [p418] a person's check of the 134 groups against images 418 and 419 - blocker: needs-physical-access for a person's check; the transcription is by AI sessions
- [p301] 52 words at the binding of images 301 right, 302 left, 303 left and 304 left - blocker: needs-physical-access; five more words that the digits do not give (*ambassadus*, *sclussen*, *reli*, *woden*, *sarnowki*) - blocker: no-key-material
- [p327] 20 words at the binding of images 326 left and 327 left - blocker: needs-physical-access; seven more words listed in `p327/README.md` - blocker: no-key-material

Outside the documents counted here (no bar on the class): the left pages of images 303 and 304 with images 301 right and 302 (the rest of the despatch of 6 Dec 1682; since 22 Dec 2026 read in part in `p301/`, not in the count above); the earlier pages of the despatch of 18 June 1683 (before image 386 right; open under catalogue 1772); the clear closing paragraph of 6 Dec 1682 (image 304 bottom, 305), not transcribed here; the other coded pages of 19/101 (1684-1685) and of 19/103 (images 33 to 36 and later), neither volume with a catalogue entry; the other cipher runs of 19/100 and 19/102 (catalogue 1772 and 1773).

## Escalation

- [x] siblings: one key, one folder: the despatches of 6 Dec 1682 (images 303, 304), 18 June 1683 (image 386), 9 Dec 1684 (19/101 image 209, with its copy to the Chancellor, image 206, as a witness), 17 May 1689 (images 502-503), 22 July 1689 (images 540-541) and 14 Feb 1690 (19/103 image 17) are all here since the merge of 10 Dec 2026; Diplomatica Polonica 19/100-103 hold more Dörffler despatches (catalogue 1772, 1773), open, see `research/dudout_dorffler1773/`
- [x] clear-pages: the despatches have clear bridges and clear closes; the Stockholm interlinear decipherment is on the pages and agrees where legible; it was consulted for the digits and not transcribed as a text
- [x] known-keys: the original key (Chifferklaver vol. 3, III:20) is the key applied, with 223 and 225 exchanged in the transcription (round 32, `key_corrections.tsv`)
- [x] print: the contributors' web, Google Books and archive.org searches found no edition; not repeated here
- [x] key-rebuild: not needed, the original key reads the cipher
- [x] retry: the doubtful digits and the clipped and slipped words were retried against the key and the gloss (see Transcription doubts); the holes stay holes

## Credits

Key: Mike German (Steps Ventures), transcription of the original key, CC BY 4.0. Contemporary decipherment: the Stockholm chancery. Transcription, decipherment, reading and translation: minimumnz, with AI sessions, image 304 right of 19/100 (PR #1439) and the despatch of 17 May 1689 with its seven encipherer slips (an eighth, R02, withdrawn in round 32 when 223 and 225 were found exchanged) (PR #1438); Andrew Aymeloglu with Claude, image 303 right (PR #1561), image 386 right with the 223/225 exchange (PR #1639), the despatch of 22 July 1689 (p540/, PR #1640), the despatch of 9 December 1684 (v101p209/, reviewed by Codex and Gemini, PR #1734) and the despatch of 14 February 1690 (v103p17/, reviewed by Gemini and Codex, PR #1750). The merge of `dorffler1689` into this folder (10 Dec 2026) was the maintainer's decision.


## 25 June 1683, image 390 right (`p390/`, added 15 Dec 2026)

- **Archive:** Riksarkivet, *Diplomatica Polonica*, `SE/RA/2115/I/19/100` (`R0003594`, catalogue 1772), image `00390` right (9 cipher lines across two passages, 121 code groups, 70 distinct; clear closing and dated signature `Wars. d. 25. Junij 1683.` on `00391` left).
- **Files:** `p390/transcription_1683-06-25.txt`, `p390/decryption_1683-06-25.txt`, `p390/reading_1683-06-25.md`, `p390/translation_1683-06-25.md`, `p390/decode.py`, `p390/README.md`, `p390/WORKLOG.md`, with `key.tsv` and `key_corrections.tsv` identical to the parent folder.
- **Count:** **35 of 35 cipher words (1.000)** literal as the key gives them, with zero digit slips and zero unknown codes (34 of 35 = 0.971 if loanword *Negotiante* without German accusative `-n` is counted strictly). `223=wie` occurs in `R08` (`wiedrigen`), independently confirming `key_corrections.tsv`.
- **What it says:** Dörffler warns that the Courland envoy Chwalkowski *"acts more as a spy for the Brandenburg court than as a negotiator for his own principal"*, and relays Baron Zierowski's advice that if Charles XI wishes to accomplish anything fruitful at Warsaw, Sweden must avoid creating any stir (*Esclat*) that would give umbrage to the opposing party.
- **Credit & Image Conditions:** Transcribed, decoded, read, and translated by [minimumnz](https://github.com/minimumnz) with Gemini 4 Neon (Medium). No person checked the scans. Public Riksarkivet IIIF views only (`R0003594_00390`–`00391`, Public Domain Mark 1.0); no scans committed.


## 24 July 1683, image 403 right (`p403/`, added 15 Dec 2026)

- **Archive:** Riksarkivet, *Diplomatica Polonica*, `SE/RA/2115/I/19/100` (`R0003594`, catalogue 1772), image `00403` right (7 cipher lines, 112 code groups, 62 distinct; clear closing and dated signature `Wars. d. 24. Julii 1683.` on `00404` left).
- **Files:** `p403/transcription_1683-07-24.txt`, `p403/decryption_1683-07-24.txt`, `p403/reading_1683-07-24.md`, `p403/translation_1683-07-24.md`, `p403/decode.py`, `p403/README.md`, `p403/WORKLOG.md`, with `key.tsv` and `key_corrections.tsv` identical to the parent folder.
- **Count:** **35 of 35 cipher words (1.000)** literal as the key gives them, with zero enciphering slips and zero holes.
- **What it says:** Written from Warsaw ten days into the Ottoman Siege of Vienna: Dörffler reports that because King John III Sobieski cannot easily trust a native Pole with domestic family connections (*Parentellen*) amid the prevailing court factions and intrigues, he is likely to dispatch Colonel Bernig again to Charles XI.
- **Credit & Image Conditions:** Transcribed, decoded, read, and translated by [minimumnz](https://github.com/minimumnz) with Gemini 4 Neon (Medium). No person checked the scans. Public Riksarkivet IIIF views only (`R0003594_00403`–`00404`, Public Domain Mark 1.0); no scans committed.


## 16 December 1689, image 603 right (`p603/`, added 15 Dec 2026)

- **Archive:** Riksarkivet, *Diplomatica Polonica*, `SE/RA/2115/I/19/102` (`R0003596`, catalogue 1773), image `00603` right (28 physical lines incl. clear-bridge line `R18`, 396 code groups, 117 distinct; closing date `Warschau d 16. Decembr. 1689.` and signature `S. Dörffler` on `00604` left; 4 opening cipher lines on `00603` left remain outside this page).
- **Files:** `p603/transcription_1689-12-16.txt`, `p603/decryption_1689-12-16.txt`, `p603/reading_1689-12-16.md`, `p603/translation_1689-12-16.md`, `p603/decode.py`, `p603/README.md`, `p603/WORKLOG.md`, with `key.tsv` and `key_corrections.tsv` identical to the parent folder.
- **Count:** **115 of 120 full cipher words (0.958)** (clear bridges and initial `-n` continuation fragment excluded): 111 literal, 4 one-digit slips inside multi-group words counted as read (`[Chur]fürsten`, `sprech[e]n`, `No[t]h`, `[über]fällt`), and 5 holes (`187` for `287` *Dennemarck*, `61` in `kunte[n]`, omitted `ch` in `hö[ch]stnöthigen`, `152` for `225` in `[wir]d`, stray `33` in `selben[s]mittel`). `223=wie` occurs in `R11`, confirming `key_corrections.tsv`.
- **What it says:** Ahead of the 1690 Warsaw Sejm, Dörffler asks King Charles XI for fresh instructions on Sweden's current posture toward the Elector of Brandenburg now that the Danish conjunctures have passed, and urgently renews his petition (submitted via Abraham Wolters) for extraordinary Diet funds before utmost want and indigence overtake him.
- **Credit & Image Conditions:** Transcribed, decoded, read, and translated by [minimumnz](https://github.com/minimumnz) with Gemini 4 Neon (Medium). No person checked the scans. Public Riksarkivet IIIF views only (`R0003596_00603`–`00604`, Public Domain Mark 1.0); no scans committed.


## 21 January 1689, images 421 right & 422 left–right (`p421/`, added 15 Dec 2026)

- **Archive:** Riksarkivet, *Diplomatica Polonica*, `SE/RA/2115/I/19/102` (`R0003596`, catalogue 1773), images `00421` right (8 lines, 120 groups) and `00422` left–right (5 lines, 70 groups; 190 groups total, 86 distinct; closing date `Warschau d. 21 Jan: 1689` and signature `S. Dörffler` on `00423` left).
- **Files:** `p421/transcription_1689-01-21.txt`, `p421/decryption_1689-01-21.txt`, `p421/reading_1689-01-21.md`, `p421/translation_1689-01-21.md`, `p421/decode.py`, `p421/README.md`, `p421/WORKLOG.md`, with `key.tsv` and `key_corrections.tsv` identical to the parent folder.
- **Count:** **62 of 63 cipher words (0.984)** across both cipher blocks of the despatch (Block 1: 35/36, with 1 hole for `15.40` transposed for `40.15` in `[Abt] Hacki` and 2 one-digit slips `o[f]ficia` & `Sch[a]nde` counted as read; Block 2: 27/27 literal = 1.000).
- **What it says:** Direct two-week sequel to the 7 January 1689 Abbot Hacki despatch (`p416/`). Abbot Hacki has arrived in Warsaw ready to render good offices with Sarnowski, but because Stockholm's promised payments still have not materialized, Dörffler dares not approach them out of shame; in the second block he notes that since all is still quiet over Prince Jakub Sobieski's seat under the canopy (*Sitz unter dem Baldachin*), he hesitates to speak lest oil be poured onto the fire.
- **Credit & Image Conditions:** Transcribed, decoded, read, and translated by [minimumnz](https://github.com/minimumnz) with Gemini 4 Neon (Medium). No person checked the scans. Public Riksarkivet IIIF views only (`R0003596_00421`–`00423`, Public Domain Mark 1.0); no scans committed.


## 9 July 1688, image 328 right (`p328/`, added 15 Dec 2026)

- **Archive:** Riksarkivet, *Diplomatica Polonica*, `SE/RA/2115/I/19/102` (`R0003596`, catalogue 1773), image `00328` right (10 cipher lines, 156 code groups, 78 distinct; clear continuation and dated signature `Warschau d 9 Julij 1688` on `00329` left and right).
- **Files:** `p328/transcription_1688-07-09.txt`, `p328/decryption_1688-07-09.txt`, `p328/reading_1688-07-09.md`, `p328/translation_1688-07-09.md`, `p328/decode.py`, `p328/README.md`, `p328/WORKLOG.md`, with `key.tsv` and `key_corrections.tsv` identical to the parent folder.
- **Count:** **51 of 51 cipher words (1.000)** literal as the key gives them, with zero enciphering slips and zero holes (`223=wie` appears in `R09` *wie weit*, independently confirming `key_corrections.tsv`).
- **What it says:** Amid the 1688 Pilten bishopric dispute, Dörffler reports that the Pilten district deputies—without doubt with the prior knowledge of the Courland ducal envoys—secretly intimated that if assured of Swedish protection for the Duchy of Courland, they would separate from Poland and recognize King Charles XI as their feudal overlord (*Lehnsherrn recognosciren*).
- **Credit & Image Conditions:** Transcribed, decoded, read, and translated by [minimumnz](https://github.com/minimumnz) with Gemini 4 Neon (Medium). No person checked the scans. Public Riksarkivet IIIF views only (`R0003596_00328`–`00329`, Public Domain Mark 1.0); no scans committed.


## 7 January 1689, image 416 right (`p416/`, added 15 Dec 2026)

- **Archive:** Riksarkivet, *Diplomatica Polonica*, `SE/RA/2115/I/19/102` (`R0003596`, catalogue 1773), image `00416` right (14 cipher lines, 224 code groups, 93 distinct; clear closing and dated signature `Warschau d 7 Jan: 1689` on `00417` left).
- **Files:** `p416/transcription_1689-01-07.txt`, `p416/decryption_1689-01-07.txt`, `p416/reading_1689-01-07.md`, `p416/translation_1689-01-07.md`, `p416/decode.py`, `p416/README.md`, `p416/WORKLOG.md`, with `key.tsv` and `key_corrections.tsv` identical to the parent folder.
- **Count:** 75 cipher words (clear bridges excluded): 73 literal, 1 one-digit slip inside a multi-group word (`R02` `224` for `124` in `anhe[ro]`, counted as read under the README rule), and 1 hole (`R05` `ver[sprochen]e`, where Dörffler inadvertently wrote clear `sprochen`, crossed it out, and omitted its cipher groups). Read share: **74 of 75 (0.987)**.
- **What it says:** Dörffler reports that Abbot Michał Antoni Hacki of Oliwa (King John III Sobieski's chief cryptographer) is travelling from Danzig to Warsaw offering secret services to Sweden in expectation of a long-promised reward for himself and Sarnowski, while Commissioner Cuypercroon warns that French ambassador Béthune has summoned Hacki for his intrigues; Dörffler vows to watch Hacki closely to uncover *die Schliche und die arcana Gallicae machinationis* at court, adding that without gifts he will accomplish little.
- **Credit & Image Conditions:** Transcribed, decoded, read, and translated by [minimumnz](https://github.com/minimumnz) with Gemini 4 Neon (Medium). No person checked the scans. Public Riksarkivet IIIF views only (`R0003596_00416`–`00417`, Public Domain Mark 1.0); no scans committed.


## 14 January 1689, images 418 right & 419 left (`p418/`, added 18 Dec 2026)

- **Archive:** Riksarkivet, *Diplomatica Polonica*, `SE/RA/2115/I/19/102` (`R0003596`, catalogue 1773), images `00418` right (foot, 5 lines from the end of a clear line) and `00419` left (top, 3 lines); 134 code groups (73 distinct); clear continuation and the date `Warschau d. 14 Jan. 1689` with the signature on `00419` right. Between the despatches of 7 January (`p416/`) and 21 January (`p421/`).
- **Files:** `p418/transcription_1689-01-14.txt`, `p418/decryption_1689-01-14.txt`, `p418/reading_1689-01-14.md`, `p418/translation_1689-01-14.md`, `p418/decode.py`, `p418/README.md`, with `key.tsv` and `key_corrections.tsv` identical to the parent folder.
- **Count:** 38 cipher words (clear bridges excluded): 34 literal, 1 one-digit slip inside a multi-group word (`L01` `131` *ta* for `231` *ein* in *s[ein]em*, counted as read), 3 holes (the opening `35.8.18.2.3`, unread; *[le]ydet* and *Span[he]im*, groups `10~` and `9~` clipped at the binding, counted as holes as on image 503). Read share **35 of 38 (0.921)**, read in part.
- **What it says:** Someone (the antecedent of *Ihm* is in the clear text before the passage) finds the Brandenburg ministers' moves in the Palatine affair suspicious, and is displeased that the Elector still tolerates the French minister Gravel (*Grauelle*) at his court while not recalling his own envoy Spanheim from France.
- **Credit & image conditions:** Numeric transcription, decoding and reading by Jakub Frąckiewicz (KubaFracek), issue #2692, AI-assisted (OpenAI Codex), with the contemporary interlinear decipherment and the key known; no person checked the scans. Round 16 review (18 Dec 2026): the issue's groups decoded with `key.tsv` + `key_corrections.tsv` reproduce its raw output; on the full-size IIIF images `L02` g2 is `77` (*de*) and `L03` g4 `151` (*auss*), not the issue's `47` and `157`, so *leydet* and *auss* stand as written and are not repairs (Mike German's one-pass transcription, `research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl`, has 77 and 151 too); `10~` and `9~` run into the binding. Public Riksarkivet IIIF views only (Public Domain Mark); no scans committed.


## 20 May 1689, image 510 right (`p510/`, added 15 Dec 2026)

- **Archive:** Riksarkivet, *Diplomatica Polonica*, `SE/RA/2115/I/19/102` (`R0003596`, catalogue 1773), image `00510` right (10 cipher lines, 182 code groups, 86 distinct; clear continuation and dated signature `Warschau d 20. Maji 1689.` on `00511` left and right).
- **Files:** `p510/transcription_1689-05-20.txt`, `p510/decryption_1689-05-20.txt`, `p510/reading_1689-05-20.md`, `p510/translation_1689-05-20.md`, `p510/decode.py`, `p510/README.md`, `p510/WORKLOG.md`, with `key.tsv` and `key_corrections.tsv` identical to the parent folder.
- **Count:** 59 cipher words (clear bridges excluded): 56 literal, 3 one-digit slips inside multi-group words (`331.18` → `[ein]e`, `114.60.92.18` → `nöthe[n]`, `123.156.214` → `[wie]derumb`). Under the README one-digit-slip rule: **59 of 59 (1.000)**; if `331.18` (where the Stockholm clerk read `331` literally as *von Pohlen* and expanded `18` to *eine*) is counted strictly as a hole: **58 of 59 (0.983)**.
- **What it says:** Direct three-day sequel to the 17 May 1689 Marienburg treasury despatch (`00502`–`00503`). Dörffler reports that King John III Sobieski's trip to Prussia now looks cancelled, because he has learned that during the past Diet, after the King sent a large sum of collected cash down to Marienburg, Queen Marie Casimire dipped into those monies *inscio Rege* (coded `inscio` + `317` *König*) to finance her intrigues, has now procured the funds again, and had deliberately stalled the King's journey for so long on that account.
- **Credit & Image Conditions:** Transcribed, decoded, read, and translated by [minimumnz](https://github.com/minimumnz) with Gemini 4 Neon (Medium). No person checked the scans. Public Riksarkivet IIIF views only (`R0003596_00510`–`00511`, Public Domain Mark 1.0); no scans committed.


## 6 December 1682, images 301 right, 302 left and right, 303 left, 304 left (`p301/`, added 22 Dec 2026)

- **Archive:** Riksarkivet, *Diplomatica Polonica*, `SE/RA/2115/I/19/100` (`R0003594`, catalogue 1772): 99 cipher lines, 1119 code groups. With image 304 right and `p303/` this is all the cipher of the despatch.
- **Count:** 373 cipher words: 307 as the key gives them, 9 with one digit changed inside a word, 57 holes, 52 of them at the binding. **307 of 373 (0.823), slips counted as holes: read in part.** With the slips 316 of 373 (0.847). Image 302 right alone, clear of the binding: 110 of 114 (0.965).
- **What it says:** the Imperial resident Zierowski urges a secret alliance of the Emperor, Sweden and Poland and, in a letter of 24 November that Dörffler copies, wants no Swedish ambassador sent, so as not to alarm the French and Brandenburg. Dörffler thinks the reports of the alliance are spread on purpose from the court and from Danzig.
- **Credit & Image Conditions:** Brice Dudout with Claude agents; key transcribed by Mike German. The Stockholm clerk's decipherment is on the page and the readers saw it. No person compared the transcription with the images. Public Riksarkivet IIIF views only (Public Domain Mark); no scans committed. Details in `p301/README.md`.


## 5 March 1683, image 326 right (`p326/`, added 18 Dec 2026)

- **Archive:** Riksarkivet, *Diplomatica Polonica*, `SE/RA/2115/I/19/100` (`R0003594`, catalogue 1772), image `00326` right (27 cipher lines, 616 code groups). The despatch opens in clear on `00325` right and ends on `00327` right with the place, the date and the signature. Cipher stands on three of its pages; this is the second. `00326` left and `00327` are in `p327/` (22 Dec 2026).
- **Files:** `p326/transcription_1683-03-05.txt`, `p326/decryption_1683-03-05.txt`, `p326/reading_1683-03-05.md`, `p326/translation_1683-03-05.md`, `p326/decode.py`, `p326/README.md` (the contributor's notes, with the transcription doubts, remaining gaps and escalation for this page), `p326/VERIFY.md`, and the blind passes, edits and counts in `p326/work/`; `key.tsv` and `key_corrections.tsv` identical to the parent folder.
- **Count:** 202 cipher words (clear bridges excluded): 193 as the key gives them, 4 one-digit slips inside multi-group words (`102` for `112` in [daneben], `18` for `19` in [dürffen], `29` for `28` in [seyn], `181` for `101` in [ablauffe]), 5 holes (*use*, *gechrieben*, *rar*, *partisant*, *tausend*). Under the README one-digit-slip rule: **197 of 202 (0.975)**. Two words are left to the reviewer: the closing word *ablauffe[n]* takes its last letter from the first group of the next page, and *weil* is a whole-word group taken from a reader's second reading (229 *zwar* first). With either as a hole 196 of 202 (0.970), with both 195 of 202 (0.965). `p326/work/variants.py` prints the other variants; the page stays at or above 0.95 with any one of them refused; it goes under if all six second readings are refused (191 of 202, 0.946), if the five spellings and either flagged word are refused (191 or 190), or if the spellings and the slips are both refused (188, 0.931).
- **What it says:** the affair of the burned cipher. The man sent to fetch a cipher has given himself out as ill; the Crown Treasurer's wife told the Grand Chancellor she had burned it three weeks before, though the letter in question was only fourteen days old. The Treasurer is said to have written that the King would hardly live two years and that France should think in good time of a successor who would depend on it. Dörffler concludes that he must have a bad conscience, and reports the alarm of the Brandenburgers.
- **Credit & Image Conditions:** Transcribed, decoded, read and translated by Andrew Aymeloglu (<https://github.com/aaymeloglu>) with Claude; one independent read-only AI review against the image (Gemini 4 Neon through Antigravity). No person compared the transcription with the image. The Stockholm clerk's decipherment is on the page and two readings lean on it (*weil*, *vierzehen*). Public Riksarkivet IIIF views only (`R0003594_00325`-`00327`, Public Domain Mark); no scans committed.


## 5 March 1683, images 326 left, 327 left and 327 right (`p327/`, added 22 Dec 2026)

- **Archive:** Riksarkivet, *Diplomatica Polonica*, `SE/RA/2115/I/19/100` (`R0003594`, catalogue 1772): 35 cipher lines, 751 code groups. With `p326/` this is all the cipher of the despatch.
- **Count:** 224 cipher words: 193 as the key gives them, 4 with one digit changed inside a word, 27 holes, 20 of them at the binding. **193 of 224 (0.862), slips counted as holes: read in part.** With the slips 197 of 224 (0.879).
- **What it says:** the King had the Königsberg mail searched and found a letter to France by the Crown Treasurer Morstin, mostly in cipher; the Treasurer read it out as far as the cipher and said he would send home for the key. The last page has the Brandenburgers' complaint about the searching of their mail.
- **Credit & Image Conditions:** Brice Dudout with Claude agents; key transcribed by Mike German. The Stockholm clerk's decipherment is on the page and both readers saw it. No person compared the transcription with the images. Public Riksarkivet IIIF views only (Public Domain Mark); no scans committed. Details in `p327/README.md`.


## Images 276 right and 277 left, the despatch of 4 October 1682 (`p276/`, added 25 Dec 2026)

- **Archive:** Riksarkivet, *Diplomatica Polonica*, `SE/RA/2115/I/19/100` (`R0003594`, catalogue 1772), 12 cipher lines, dated on image 278 left.
- **Count:** 47 cipher words: 34 as the key gives them (72.3%), 13 holes, of which 8 are cut or lost at the binding of image 277 and 5 are number slips. Read in part. Not in the headline count.
- **What it says:** the Imperial Resident reports that the King of Poland means to keep good relations because of the state of Hungary and to come closer to Moscow, and that neither the King nor the Emperor thinks of a union against Moscow.
- **Credit:** agp1p7 with AI agents (PR #3796). Brice Dudout had transcribed and decoded image 277 left before (`research/dudout_dorffler1773/c05`, 14 Nov 2026) and corrected six places in the PR. The signs were not compared with the scan in the review. Team CIARA (Claude Opus 5.5, no person; issue #4200, 26 Dec 2026) then copied the 52 groups of image 276 right from the full-size scan before opening `p276/`: 51 agree, and the one difference (24 for 28) was a slip of that copy. 13 of the 52 were known to that reader from our NOTES. The clerk's line above the numbers has *König in Pohlen* and *pressiones sic stantibus rebus in Hungaria nicht al-*, in agreement with the key.

## 19/101 image 277 right, the despatch of 9 March 1685 (`v101p277/`, added 18 Dec 2026)

- **Archive:** Riksarkivet, *Diplomatica Polonica*, `SE/RA/2115/I/19/101` (`R0003595`, no catalogue entry for the volume), image `00277` right (31 cipher lines, 562 code groups). The despatch begins on `00276` right and ends on `00278` left with the place, the date and the signature. Cipher stands on four of its pages; this is the third. The other three are not read.
- **Files:** `v101p277/transcription_1685-03-09.txt`, `v101p277/decryption_1685-03-09.txt`, `v101p277/reading_1685-03-09.md`, `v101p277/translation_1685-03-09.md`, `v101p277/decode.py`, `v101p277/README.md` (the contributor's notes, with the transcription doubts, remaining gaps and escalation for this page), `v101p277/VERIFY.md`, and the blind passes, edits and counts in `v101p277/work/`; `key.tsv` and `key_corrections.tsv` identical to the parent folder.
- **Count:** 210 cipher words (clear bridges excluded): 192 as the key gives them, 10 one-digit slips inside multi-group words, 8 holes, of which 4 do not read as written and 4 rest on a reader's second reading of a doubtful digit (probable, counted as holes). **202 of 210 (0.962).** Without the slips 192 of 210 (0.914). Two reviewing models are divided on the digit in the ink at three of the ten (197, 299, 133); with those three as holes, 199 of 210 (0.948), under the bar. With second readings counted as read 206 of 210 (0.981). `v101p277/work/variants.py` prints the other variants.  **Round-18 review (PR #2730, 20 Dec 2026), the maintainers' conservative rule (second readings and one-digit clerk slips count as holes): 192 of 210 (0.914), 18 holes: read in part.**
- **What it says:** the Imperial minister at Warsaw on the Queen's plan for an embassy to France and a French marriage for Prince Jakub, and his proposal that the Emperor's allies and Sweden supply the troops instead.
- **Credit & Image Conditions:** Transcribed, decoded, read and translated by Andrew Aymeloglu (<https://github.com/aaymeloglu>) with Claude; two independent read-only AI reviews against the image (Gemini 4 Neon through Antigravity, a GPT model through Codex). No person compared the transcription with the image. The Stockholm clerk's decipherment is on the page and the readers saw it. Public Riksarkivet IIIF views only (`R0003595_00276`-`00278`, Public Domain Mark); no scans committed.


## Image 468 right, the despatch of 25 March 1689 (`p468/`, added 18 Dec 2026)

- **Archive:** Riksarkivet, *Diplomatica Polonica*, `SE/RA/2115/I/19/102` (`R0003596`, catalogue 1773), image `00468` right (28 cipher lines, 504 code groups). The despatch begins on `00467` right and is dated on `00469` left. Cipher stands on four of its pages; this is the third. The other three are not read. An ink blot lies over three lines.
- **Files:** `p468/transcription_1689-03-25.txt`, `p468/decryption_1689-03-25.txt`, `p468/reading_1689-03-25.md`, `p468/translation_1689-03-25.md`, `p468/decode.py`, `p468/README.md` (the contributor's notes, with the transcription doubts, remaining gaps and escalation for this page), `p468/VERIFY.md`, and the blind passes, edits and counts in `p468/work/`; `key.tsv` and `key_corrections.tsv` identical to the parent folder.
- **Count:** 143 cipher words (clear bridges excluded): 124 as the key gives them, 1 one-digit slip inside a multi-group word (`58` for `54` in *einzugehe[n]*), 18 holes, of which 11 do not read as written or rest on a digit no reader could see and 7 rest on a reader's second reading of a doubtful digit (probable, counted as holes). **125 of 143 (0.874): read in part.** With second readings counted as read 132 of 143 (0.923). No way of counting reaches the bar (`p468/work/variants.py`).  **Round-18 review (PR #2730, 20 Dec 2026), the maintainers' conservative rule (second readings and one-digit clerk slips count as holes): 124 of 143 (0.867), 19 holes: read in part.**
- **What it says:** Baron Zierowski's report that the Lithuanian Grand Hetman holds out for the Pfalzgräfin's cause but may be worn down by the King, and his proposal that the neighbouring powers help him with an advance of money.
- **Credit & Image Conditions:** Transcribed, decoded, read and translated by Andrew Aymeloglu (<https://github.com/aaymeloglu>) with Claude; one independent read-only AI review against the image (Gemini 4 Neon through Antigravity). No person compared the transcription with the image. The Stockholm clerk's decipherment is on the page and the readers saw it. Public Riksarkivet IIIF views only (`R0003596_00467`-`00469`, Public Domain Mark); no scans committed.


## Image 483 right, the despatch of 15 April 1689 (`p483/`, added 18 Dec 2026)

- **Archive:** Riksarkivet, *Diplomatica Polonica*, `SE/RA/2115/I/19/102` (`R0003596`, catalogue 1773), image `00483` right (30 cipher lines, 622 code groups). The despatch begins on `00483` left and is dated on `00484` right. Cipher stands on three of its pages; this is the second. The other two are not read.
- **Files:** `p483/transcription_1689-04-15.txt`, `p483/decryption_1689-04-15.txt`, `p483/reading_1689-04-15.md`, `p483/translation_1689-04-15.md`, `p483/decode.py`, `p483/README.md` (the contributor's notes, with the transcription doubts, remaining gaps and escalation for this page), `p483/VERIFY.md`, and the blind passes, edits and counts in `p483/work/`; `key.tsv` and `key_corrections.tsv` identical to the parent folder.
- **Count:** 212 cipher words (clear bridges excluded, *E. K. Mt.* as three): 176 as the key gives them, 13 one-digit slips inside multi-group words, 23 holes, of which 15 do not read as written and 8 rest on a reader's second reading of a doubtful digit (probable, counted as holes). **189 of 212 (0.892): read in part.** With second readings counted as read 197 of 212 (0.929). No way of counting reaches the bar (`p483/work/variants.py`).  **Round-18 review (PR #2730, 20 Dec 2026), the maintainers' conservative rule (second readings and one-digit clerk slips count as holes): 176 of 212 (0.830), 36 holes: read in part.**
- **What it says:** the King's moves against the Lithuanian Hetman at the dietines, the court's talk of a Diet in the field and the enthronement of the prince, and the Imperial and Electoral ministers' view that the Hetman should be supported with a subsidy in money.
- **Credit & Image Conditions:** Transcribed, decoded, read and translated by Andrew Aymeloglu (<https://github.com/aaymeloglu>) with Claude; one independent read-only AI review against the image (Gemini 4 Neon through Antigravity). No person compared the transcription with the image. The Stockholm clerk's decipherment is on the page and the readers saw it. Public Riksarkivet IIIF views only (`R0003596_00483`-`00484`, Public Domain Mark); no scans committed.

## Resident Johan Henrik von Storren, Warsaw, May–October 1697 (`storren1697/`, added 22 Dec 2026, updated 25 Dec 2026)

- **Archive:** Riksarkivet (Stockholm), *Diplomatica Polonica*, `SE/RA/2115/I/21/107` (`R0003658`, Public Domain Mark 1.0), previously marked *"no cipher seen"* in `research/sweep_2026-11_riksarkivet_turcica/findings.md` (line 44).
- **Six dispatches (double dates OS/NS at the end of each letter, verified on the scans):**
  1. **D1** — `25 May / 4 June 1697` (`00030R–00031L`, dated `31L`): 159 groups, 41 cipher words, 38 read (92.7%, 3 holes), `read in part`. Over `233`, the Stockholm clerk wrote *"gemelte drey"* (the said three). On `30R` clear text reads *"mit Ew. Königl. Maytt. ... hetten, hatt Er doch dabey zu verstehen gegeben, daß sich dabey so viel schwierigkeit [...] indem"*.
  2. **D2** — `8 / 18 June 1697` (`00037R`, dated `38L`): 93 groups, 21 cipher words, 16 read (76.2%, 5 holes), `read in part`.
  3. **D3** — `15 / 25 June 1697` (writer put `"1679"` on `51L`): 89 groups, 13 cipher words, 11 read (84.6%, 2 holes), `read` under the short-text floor rule (`floor_used: true`).
  4. **D4** — `3 / 13 August 1697` (`00083L`, dated `84L`, **completely bare**, zero glosses): 13 groups, 5 cipher words, 5 read (100.0%, 0 holes), `read`.
  5. **D5** — `24 August / 3 September 1697` (`00101R–00102L`): 178 groups, 37 cipher words, 32 read (86.5%, 5 holes), `read in part`. On `102L`, line 3 has null `351`, line 10 has clear *"deß"* + null `8` after `94.20`, and the clerk gloss over `165.112.35.44.28` reads *"zur neuen"*.
  6. **D6** — `8 / 18 October 1697` (`00132L`): 24 groups, 8 cipher words, 7 read (87.5%, 1 hole), `read` under the short-text floor rule (`floor_used: true`).
- **Files:** `storren1697/transcription_1697.txt`, `storren1697/decryption_1697.txt`, `storren1697/reading_1697.md`, `storren1697/translation_1697.md`, `storren1697/README.md`, `storren1697/verify_storren1697.py` (556 groups, 0 unmapped against `key.tsv` + `key_corrections.tsv`; 109 of 125 cipher words = 87.2% overall).
- **Credit & Image Conditions:** Located, transcribed, decoded, read, and translated by Viktor Kvant (`kvant`, AI-assisted via Gemini/Antigravity, with dates, clear bridges, glosses, and `102L` verified on the scans during review; no human palaeographer checked all individual digits). Public Riksarkivet IIIF views only (`R0003658`, Public Domain Mark 1.0); no scans committed.
