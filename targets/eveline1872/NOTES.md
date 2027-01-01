# Eveline and Allan: three transposed and reversed personal notices in Berlin newspapers, 6–13 April 1872

Status: read in part (29 Dec 2026). Three consecutive notices in one Berlin correspondence, totaling 209 printed cipher words (208 grid words plus one dittographic false start `uieb` in the 9 April notice) and 1093 cipher letters (plus clear headings `Eveline` and signatures `Allan.`). Under the single mechanical rule — **5-column vertical word transposition** combined with **Fraktur consonant-ligature word reversal** (`ch`, `ck`, `ſt`, `ſſ` kept intact; vowels reversed letter by letter) — **177 of 208 grid words (85.1%; 177 of 209 printed tokens, 84.7%)** come out exact from the scans alone: 29/38 (76.3%) on 6 April, 68/80 grid words (85.0%; 68/81 printed, 84.0%) on 9 April, and 80/90 (88.9%) on 13 April. Every remaining word is read cleanly in context, with every departure a 1–2 letter writer reversal slip or hot-metal compositor Kurrent `n`/`u` or `ſ`/`f` misreading listed in `slips.tsv`. Key state: recovered from the ciphertext alone. No earlier reading was found.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## The notices

| Issue | Paper | Place | Grid / printed words | Exact from the scan alone | Slips / holes | Read before us |
|---|---|---|---|---|---|---|
| Saturday 6 April 1872 | *Berliner Gerichts-Zeitung* | p. 4, col. 1 (below *Verlag von R. L. Friderichs*) | 38 / 38 (`[8,8,7,8,7]`) | 29 (76.3%) | 9 | no |
| Tuesday 9 April 1872 | *National-Zeitung*, Morgen-Ausgabe Nr. 164 (Drittes Beiblatt) | p. 13, col. 2, bottom (notice `1418]`) | 80 / 81 (`[16,16,16,16,16]` + 1 dittography) | 68 (85.0% grid; 84.0% printed) | 13 | no |
| Saturday 13 April 1872 | *National-Zeitung*, Erstes Beiblatt zu Nr. 172 | p. 4, col. 3, bottom (notice `2107)`) | 90 / 90 (`[18,18,18,18,18]`) | 80 (88.9%) | 10 | no |
| **Total** | **2 Berlin papers** | | **208 / 209** | **177 (85.1% grid; 84.7% printed)** | **32** | **no** |

## How the cipher works

In all three notices, Allan wrote his German message vertically down **five columns** (columns 1 to 5), reversed each word individually while keeping Fraktur consonant ligatures (`ch`, `ck`, `ſt`, `ſſ`) intact as single units, and then copied the table out **row by row** left to right (`key.json`).

Worked example — first five rows of Saturday 13 April 1872 (exact 5×18 grid, 90 words):

| Row | Col 1 | Col 2 | Col 3 | Col 4 | Col 5 |
|---|---|---|---|---|---|
| 1 | `eniem` (Meine) | `negül` (lügen) | `ettäh` (hätte) | `negalchſeg.` (geschlagen.) | `tchirchan.` (Nachricht.) |
| 2 | `etbeileg` (geliebte) | `oſ` (so) | `gizbiſ` (sibzig) | `reba` (Aber) | `chi` (Ich) |
| 3 | `aurf.` (Fr[au].) | `chilmräbre` (erbärmlich) | `dneſuat.` (tausend.) | `dludeg` (Geduld) | `nib` (bin) |
| 4 | `ni` (In) | `niemeg` (gemein) | `eiw` (Wie) | `chon` (noch) | `rediew` (w[ie]der) |
| 5 | `renied` (deiner) | `eiw` (wie) | `nreg` (gern) | `fnüf` (fünf) | `eſauhuz` (zuh[au]se) |

Across all three notices, the writer kept Fraktur consonant ligatures `ch`, `ck`, `ſt`, `ſſ` intact systematically (`chi` = *ich*, `tchin` = *nicht*, `gaſtrennod` = *Donnerstag*, `eſſük` = *Küsse*, `chilckülg` = *glücklich*, `negalchſeg` = *geschlagen*, `nebierchſ` = *schreiben*), while reversing `ei`/`ie` letter by letter in 38 of 48 occurrences (5/12 on 6 April, 16/18 on 9 April, 17/18 on 13 April). In the 9 April notice, row 10 col. 1 carries an uncancelled dittographic false start `uieb` immediately before `nib` (*bin*), echoing his spelling `nieb` (*bin*) in row 1 col. 2.

## What was happening

- **The papers.** *Berliner Gerichts-Zeitung* (6 April) and *National-Zeitung* (9 and 13 April) were major Berlin daily/tri-weekly newspapers. All three notices carry the display Fraktur heading `Eveline` and right-aligned signature `Allan.`.
- **The seven-day narrative** (German: `reading_*.md`; English: `translation_*.md`):
  - **Saturday 6 April 1872:** Allan addresses Eveline as "my dear sweet wife" (*Meine liebe süse Frau*), relieved she received his letter, staying four more days (until Thursday 11 April), driving past at 4 a.m., and promising **"next letter Tuesday"** (9 April).
  - **Tuesday 9 April 1872:** Published on the exact Tuesday promised, addressing her as *Mein geliebter Buschelkopf* ("bushy-head"). Allan confirms he travels home Thursday, says his friend walks past almost daily at 2:30 with a pencil letter to toss over, asks if she can throw a note over the railing/gate (*übers Gitter*), instructs her to hold a handkerchief in her hand when he drives past to signal she reads his words, and promises **"Saturday news again"** (13 April).
  - **Saturday 13 April 1872:** Published on the exact Saturday promised. Back home, Allan writes that being near her without being allowed to show himself is dreadful, denounces her relatives' lies — insisting he owes not a single *Groschen* in debt while her mother told "the Schlikes" (*Schlikes*) he owed 70,000 — wishes he had carried her off in the cab (*Droschke*) and slapped her chaperone/guard (*Wächterin*) in the face, urges **"patience — five more months!"**, asks her to write soon, and signs off as her husband (*von deinem Mane, mein Buschelkopf*).
- **Who.** Only the first/pen names `Allan` and `Eveline` (pet name *Buschelkopf*) and a Berlin family name `Schlikes` appear.

## The key

A 5-column vertical word transposition with Fraktur consonant-ligature word reversal (`ch`, `ck`, `ſt`, `ſſ` intact; vowels reversed letter by letter). `derive_key.py` recovers the rule non-circularly using the repository's general `de-modern` language models (`lang/lm.py`):
1. Word reversal beats forward text by `+2.12` to `+2.24` nats/char on all three notices (order-4 LM).
2. A single unified cross-word-boundary order-5 (`spaces=True`) LM recovers width **`W = 5` at #1** on both `1872-04-06` (`-8.8591` vs #2 `W = 8` `-9.1021`) and `1872-04-13` (`-8.2808` vs #2 `W = 2` `-8.4656`), and on `1872-04-09` (81 tokens) recovers the exact dittographic skip **`idx = 45 (uieb)` at #1 out of all 81 positions** (`-8.7982` vs #2 `-8.8474`), producing the exact 5×16 grid. On `1872-04-06` (N = 38), German clause grammar uniquely selects heights `[8, 8, 7, 8, 7]` among the ten `W = 5` bottom-row placements.

## Slips of the print and writer

All 32 departures across the three notices are listed in `slips.tsv` and marked with `[ ]` in `reading_*.md`:
- **6 April (9 slips):** 7 words where Allan kept `ei`/`ie` unreversed (`eneim`, `fierb` twice, `riev`, `eibrov`, `gaſtnied`, `rediew`), plus `arhaf` (`fahr[e]`) and `ruh` (`[uh]r`).
- **9 April (13 slips):** 9 hot-metal compositor Kurrent `u`-for-`n` misreadings (`uiem`, `duuerf`, `ued`, `ſtunak`, `unew`, `ui`, `duebannos`, `dueſuat`, `unam`), 1 dittographic false start `uieb` before `nib` (also with `u` for `n`), 1 writer slip `nieb` (`b[i]n`), and 2 unreversed `ie` digraphs (`ſteſiel`, `ßiel`).
- **13 April (10 slips):** 5 unreversed vowel digraphs (`aurf.`, `rediew`, `eſauhuz`, `dneſaut` twice), 1 transposed `rä` (`chilßräg.`), 1 intact `ſch` (`neſchorg`), and 3 compositor slips (`uiretchäw` `u` for `n`, `enreſ` `ſ` for `f`, `pſoklechſub.` `pſ` for `fp`).

## How it was found

1. Automated searches of the Deutsches Zeitungsportal full-text index (Deutsche Digitale Bibliothek public Solr API) for reversed German personal-column words across 1840–1918 newspapers located the 6 April notice (*Berliner Gerichts-Zeitung*, Bayerische Staatsbibliothek Munich) and the 9 and 13 April sister notices (*National-Zeitung*, Staatsbibliothek zu Berlin).
2. Full-text searches of *Berliner Gerichts-Zeitung* (1871–1873; 250 advertisement pages Jan–Jul 1872 scanned offline) and *National-Zeitung* (1872 full-text search for `Eveline`, `Allan`, and reversed words across March–June and all 1872) located no further notices in this series.
3. All three notices were transcribed independently from high-resolution scans (BSB Munich native IIIF crop for 6 April; 650–1200 DPI renders of Andrew Beling's hand-saved SBB ZEFYS PDFs for 9 and 13 April) by two AI transcribers working blind, with every disputed glyph adjudicated at 1000–1200 DPI directly on the image.

## Checks

- `derive_key.py --check`: non-circular `de-modern` LM recovery of reversal, `W = 5` on 6 April and 13 April, and exact dittographic skip `idx = 45 (uieb)` on 9 April; verifies `key.json`.
- `decode.py --check`: reproduces all three `decryption_*.txt` files and confirms 177 of 208 grid words (85.1%; 177/209 printed = 84.7%) exact under the fixed rule, matching all 32 entries in `slips.tsv`.
- `docs/_replay.py eveline1872 --check`: reproduces all three notices with 0 silent differences.
- `control.py`: 5,000-trial non-circular statistical control using `de-modern` order-5 (`spaces=True`) across all 208 grid words / 1089 letters: `obs = -1.86566` vs random permutation+orientation null `-4.54245 +/- 0.13017` (`z = +20.56, p = 0.0`); pure word-order null `-1.92161 +/- 0.01154` (`z = +4.85, p = 0.0`).

## Transcription doubts

- `1872-04-06`, `chilckülg` (line 4, word 4) - read: `chilckülg`; checked: image (6x zoom), decode, transcription (blind audit); confirmed Fraktur `ck` ligature (`chilckülg` -> `glücklich`).
- `1872-04-09`, ten `u`-for-`n` words (`uiem`, `unew`, `duebannos`, `dueſuat`, `ued`, `ui`, `duuerf`, `uieb`, `ſtunak`, `unam`) - read: verbatim from ink (see `slips.tsv`); checked: enlarged image (1000–1200 DPI), decode, blind transcription; read as Fraktur `u`; the public scan does not separate `n` from `u` with certainty, so all ten count as slips.
- `1872-04-13`, `enreſ` (line 7, word 4), `uiretchäw` (line 8, word 8), `pſoklechſub.` (line 10, word 2), and `ehän` (line 3, word 7) - read: verbatim from ink (see `slips.tsv`); checked: enlarged image (1200 DPI), decode, blind transcription; confirmed `ſ` (no right crossbar), `u`, `pſ`, and `e` + `h` (not `ch` ligature).

## Remaining gaps

- 32 slips across the three notices (9 on 6 April, 13 on 9 April including dittographic `uieb`, 10 on 13 April) - blocker: needs-physical-access; manual writer reversal inconsistencies (`ei`/`ie`/`au`/`rä`/`ſch`) and hot-metal compositor Kurrent `n`/`u` and `ſ`/`f` misreadings; only the original handwritten notices submitted to the newspaper offices (not known to survive) could distinguish writer from compositor error on each slip.

## Escalation

- [x] siblings: scanned *Berliner Gerichts-Zeitung* (1871–1873) and *National-Zeitung* (1872) in Deutsches Zeitungsportal; all three located notices are included here.
- [x] clear-pages: no clear decipherment printed in either paper.
- [x] known-keys: recovered from ciphertext alone.
- [x] print: web searches and repository checks found no prior mention or reading of these notices.
- [x] key-rebuild: complete (`derive_key.py`).
- [x] retry: blind double transcription on all three notices (37/38 agreement on 6 April before 6x zoom settled `chilckülg`) with 1000–1200 DPI adjudication on 9 and 13 April.

## Prior art

Searches of 29 December 2026 across this repository's targets, open and closed issues, and pull requests, and web searches for *Berliner Gerichts-Zeitung*, *National-Zeitung*, `Buschelkopf`, `fpoklechſub`, `eneim fierb mella`, and `Eveline` + `Allan` returned no prior mention or reading.

## Sources and licence

`sources.tsv` lists the Deutsches Zeitungsportal item links, the BSB Munich MDZ IIIF crop URL (`bsb10941735_00242`, Public Domain Mark 1.0), the Staatsbibliothek zu Berlin ZEFYS METS/DFG-Viewer URLs (`SNP24340492-18720409-0-0-0-0`, `SNP24340492-18720413-0-0-0-0`, Public Domain Mark 1.0; PDFs downloaded manually by Andrew Beling from the public ZEFYS viewer), and SHA-256 hashes of all raw files. No image or PDF is committed to this folder.

## Files

`transcription_1872-04-06.txt`, `transcription_1872-04-09.txt`, `transcription_1872-04-13.txt`, `decryption_1872-04-06.txt`, `decryption_1872-04-09.txt`, `decryption_1872-04-13.txt`, `reading_1872-04-06.md`, `reading_1872-04-09.md`, `reading_1872-04-13.md`, `translation_1872-04-06.md`, `translation_1872-04-09.md`, `translation_1872-04-13.md`, `key.json`, `slips.tsv`, `sources.tsv`, `derive_key.py`, `decode.py`, `replay.py`, `replay.tsv`, `replay.json`, `control.py`, `NOTES.md`, `profile.json`, `SHA256SUMS.txt`.

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery, manual SBB ZEFYS downloads, native-scan transcription, blind second transcription, ciphertext-only transposition and reversal recovery, statistical control, reading, translation and verification. No person has compared the letters with the scans yet.
