# Eveline and Allan: transposed and reversed personal notice in Berliner Gerichts-Zeitung, 6 April 1872

Status: read in part (29 Dec 2026). One notice, 38 cipher words, 195 cipher letters (plus clear heading `Eveline.` and signature `Allan.`). Under the mechanical 5-column vertical word transposition (`[8, 8, 7, 8, 7]`) combined with digraph-preserving word reversal (`ch`, `ck`, `ſt`, `ſſ`, `ei`, `ie` kept intact), 31 of 38 cipher words (81.6%) come out exact from the scan alone; five of the remaining seven words are simply words where the writer reversed `ei`/`ie` letter by letter rather than keeping the vowel digraph intact (bringing exact + `ei`/`ie`-variant words to 36 of 38, or 94.7%), and two are single-letter slips (`arhaf` -> `fahr[e]`, `ruh` -> `[uh]r`). Key state: recovered from the ciphertext alone. No earlier reading was found.

## The notice

| Issue | Place | Type | Words | Exact from the scan alone | Holes | Read before us |
|---|---|---|---|---|---|---|
| Saturday 6 April 1872 | p. 4, column 1 (below *Verlag von R. L. Friderichs*) | Fraktur body (5 lines), bold Fraktur heading, bold Antiqua signature | 38 | 31 (81.6%) | 7 | no |

## How the cipher works

The sender wrote the 38-word German message vertically down **five columns** of heights `8, 8, 7, 8, 7` (leaving the bottom slot of columns 3 and 5 blank), reversed each word individually, and then copied the resulting table out **row by row** across five printed lines (`key.json`):

| Row | Col 1 | Col 2 | Col 3 | Col 4 | Col 5 |
|---|---|---|---|---|---|
| 1 | `eneim` (Meine) | `fierb` (Brief) | `mella` (allem) | `etueh` (Heute) | `gaſtnied` (Dienstag) |
| 2 | `ebeil` (liebe) | `netlahre` (erhalten) | `chi` (ich) | `negrom` (morgen) | `dneſuat` (Tausend) |
| 3 | `eſüs` (süse) | `riw` (Wir) | `ebielb` (bleibe) | `arhaf` (fahre) | `eſſük` (Küsse) |
| 4 | `uarf` (Frau) | `netlah` (halten) | `chon` (noch) | `reiv` (vier) | `— nov` (— von) |
| 5 | `childnenu` (unendlich) | `uert` (treu) | `riev` (vier) | `ruh` (Uhr) | `nenied` (deinen) |
| 6 | `chilckülg` (glücklich) | `dnu` (und) | `egat` (Tage) | `eibrov` (vorbei) | `rediew` (wieder) |
| 7 | `ſad` (das) | `ſtef` (fest) | `reih` (hier) | `reſtchen` (nechster) | `neregihur` (ruhigeren) |
| 8 | `ud` (du) | `ztort` (trotz) | — | `fierb` (Brief) | — |

In reversing individual words, the writer systematically kept the Fraktur consonant ligatures `ch` (5/5), `ſt` (3/3), `ck` (1/1), and `ſſ` (1/1) intact as single units (`chi` = *ich*, `chon` = *noch*, `childnenu` = *unendlich*, `chilckülg` = *glücklich*, `gaſtnied` = *Dienstag*, `ſtef` = *fest*, `reſtchen` = *nechster*, `eſſük` = *Küsse*). On the vowel digraphs `ei`/`ie`, the writer kept them intact in seven words (`eneim`, `fierb` twice, `gaſtnied`, `riev`, `eibrov`, `rediew`) and reversed them in five (`ebeil`, `ebielb`, `reih`, `reiv`, `nenied` — even reversing *vier* once as `reiv` and once as `riev` in the same notice).

## What was happening

- **The paper.** *Berliner Gerichts-Zeitung* was a widely read Berlin newspaper appearing three times weekly. The notice sits prominently in column 1 of page 4 of Saturday 6 April 1872, set off by a large Fraktur display heading `Eveline.` and a right-aligned bold roman signature `Allan.`.
- **The notice** (German: `reading_1872-04-06.md`; English: `translation_1872-04-06.md`). Allan addresses Eveline as "my dear sweet wife" (*Meine liebe süße Frau*), expresses infinite relief that she received his letter, affirms that "we hold true and firm despite everything", announces he will stay four more days and drive past at four o'clock that morning, promises the next letter on Tuesday, and signs off with a thousand kisses from "your calmer-again Allan".
- **Who.** Only the first names (or pen names) `Allan` and `Eveline` appear.

## The key

A 5-column vertical word transposition with column heights `[8, 8, 7, 8, 7]` plus digraph-preserving word reversal (`ch`, `ck`, `ſt`, `ſſ`, `ei`, `ie`). `derive_key.py` uses the repository's general `de-modern` order-4 character language model (`lang/lm.py`) to recover word reversal (gain +2.16 nats/letter over forward text) and width `W = 5` automatically (all ten height partitions of `W = 5` rank #1-#10 above every other width `W = 2..8`); among the ten `W = 5` placements of the three bottom-row words (`du`, `trotz`, `Brief`), German clause grammar uniquely selects `[8, 8, 7, 8, 7]` (*das du Brief erhalten*, *fest trotz allem*, *nechster Brief Dienstag*).

## Slips of the print and writer

Seven words depart from the fixed mechanical digraph rule (`slips.tsv`) and are marked with `[ ]` in `reading_1872-04-06.md`:

- Five `ei`/`ie` reversal variants: `ebeil` (`l[ie]be`), `ebielb` (`bl[ei]be`), `reih` (`h[ie]r`), `reiv` (`v[ie]r`), `nenied` (`d[ei]nen`).
- Two single-word slips: `arhaf` (`fahr[e]`, initial `a` printed for `e`) and `ruh` (`[uh]r`, vowel-`h` pair `uh` kept unreversed).

## How it was found

1. An automated search of the Deutsches Zeitungsportal full-text index (Deutsche Digitale Bibliothek public Solr API) for reversed German personal-column words across 1840-1918 newspapers located this 6 April 1872 notice in *Berliner Gerichts-Zeitung* on 29 December 2026.
2. A full-text scan of 250 advertisement pages (pages 3-6) of *Berliner Gerichts-Zeitung* from January through July 1872, plus an 1871-1873 full-paper search, found no other notice in this cipher in the paper.
3. The native-resolution IIIF scan crop (Bayerische Staatsbibliothek Munich `bsb10941735_00242`) was transcribed independently by AI agents working blind (no key, no plaintext, no prior copy). The first two copies agreed on 37 of 38 words, and a third blind audit at 6x zoom caught the Fraktur `ck` ligature in `chilckülg` (line 4, word 4; initially read as `chilkülg`), bringing all copies into full agreement across all 38 words.

## Checks

- `derive_key.py --check`: uses the general `de-modern` order-4 character language model to recover word reversal and width `W = 5` automatically (all 10 `W = 5` partitions rank above every other width `W = 2..8`), prints all 10 `W = 5` bottom-row placements, and verifies `key.json`.
- `decode.py --check`: reproduces `decryption_1872-04-06.txt` and confirms 31 of 38 words (81.6%) exact under the fixed rule, with all 7 departures matched in `slips.tsv`.
- `docs/_replay.py eveline1872 --check`: reproduces with 0 silent differences.
- `control.py`: 5,000-trial non-circular statistical control using the repository's `de-modern` order-4 character language model (`obs = -2.02062` vs random permutation+orientation null `-3.77213 +/- 0.23385`, `z = +7.49, p = 0.0`; word-order-only null `z = +2.35, p = 0.0102`; see `profile.json` `outcome.validation`).
- `docs/_check_reading.py eveline1872`: checked locally.

## Transcription doubts

- `chilckülg` (line 4, word 4) - read: `chilckülg`; checked: image (6x zoom), decode, transcription (blind audit); the first two transcriptions missed the narrow Fraktur `c` fused into `k` (`ck` ligature) and wrote `chilkülg`; 6x comparison against `ch` at the start of the same word and bare `k` in `eſſük` confirms the `ck` ligature (`chilckülg` -> `glücklich`). All other glyphs across the 38 words are crisp and unambiguous.

## Remaining gaps

- `l[ie]be`, `bl[ei]be`, `h[ie]r`, `v[ie]r`, `d[ei]nen`, `fahr[e]`, `[uh]r`: 7 words, blocker: needs-physical-access. Five reflect the writer's inconsistent handling of `ei`/`ie` during manual word reversal and two (`arhaf`, `ruh`) are writer or compositor slips; only the original manuscript notice submitted to the *Berliner Gerichts-Zeitung* office (not known to survive) could distinguish writer from compositor error in `arhaf`.

## Escalation

- [x] siblings: scanned 250 advertisement pages (pp. 3-6) of *Berliner Gerichts-Zeitung* (January-July 1872) plus an 1871-1873 full-paper query; no other notice found in this paper.
- [x] clear-pages: no clear decipherment printed in *Berliner Gerichts-Zeitung*.
- [x] known-keys: no prior key needed; recovered from ciphertext alone.
- [x] print: web searches and repository checks found no prior mention or reading of this notice.
- [x] key-rebuild: complete (`derive_key.py`).
- [x] retry: two transcriptions (the second blind) agreed on 37 of 38 words; a third check at 6x zoom corrected the last word (`chilckülg`).

## Prior art

Searches of 29 December 2026 across this repository's targets, open and closed issues, and pull requests, and web searches for *Berliner Gerichts-Zeitung*, `eneim fierb mella`, `gaſtnied`, and `Eveline` + `Allan` returned no prior mention or reading.

## Sources and licence

`sources.tsv` lists the Deutsches Zeitungsportal item link, the Bayerische Staatsbibliothek Munich (MDZ) IIIF crop URL (`bsb10941735_00242`), and the SHA-256 hashes of the raw scan crop and ALTO XML. The newspaper issue is from April 1872 (out of copyright; provided openly without an account through Deutsches Zeitungsportal and Bayerische Staatsbibliothek under Public Domain Mark 1.0). No image is committed to this folder.

## Files

`transcription_1872-04-06.txt`, `decryption_1872-04-06.txt`, `reading_1872-04-06.md`, `translation_1872-04-06.md`, `key.json`, `slips.tsv`, `sources.tsv`, `derive_key.py`, `decode.py`, `replay.py`, `replay.tsv`, `replay.json`, `control.py`, `NOTES.md`, `profile.json`, `SHA256SUMS.txt`.

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery, native-scan transcription, blind second transcription, ciphertext-only transposition and reversal recovery, statistical control, reading, translation and verification. No person has compared the letters with the scan yet.
