# Berliner Tageblatt personal notice, 13 September 1885 (A. E.)

Status: read (29 Dec 2026). One two-line personal-column cipher notice, 13 cipher words and 42 cipher letters (plus clear bold Antiqua addressee `A. E.` and numeral `1000`). Under a **25-letter German Caesar cipher (`i = j`, shift +1, decode −1)**, **12 of 13 cipher words (92.3%) and 41 of 42 cipher letters (97.6%)** come out exact from the scan alone; the single remaining glyph at the end of `cskfq`/`cskfq` was shortlisted blind before decoding as `q`/`g`/`a`, and under the independently established key only `g -> f` yields a German word (`brief`), giving **13 of 13 cipher words (100.0%) and 42 of 42 cipher letters (100.0%)** with context. Key state: recovered from the ciphertext alone. No earlier reading was found.

## The notice

| Issue | Place | Type | Cipher words / letters | Exact from scan alone | With blind-shortlist context | Read before us |
|---|---|---|---|---|---|---|
| Sunday 13 September 1885 (Morgen-Ausgabe Nr. 463) | p. 12, col. 3 (below *Zum Umzuge*, G. Fuhrmann) | Bold Antiqua `A. E.`, 2 lines Fraktur | 13 / 42 | 12/13 (92.3%) / 41/42 (97.6%) | 13/13 (100.0%) / 42/42 (100.0%) | no |

## How the cipher works

Every letter is shifted forward by one place in the standard 25-letter German alphabet (`a b c d e f g h i k l m n o p q r s t u v w x y z`, with `i = j` merged and `z` wrapping to `a`). Umlauts are written out as digraphs (`ue` for `ü`), and standard German personal-column abbreviations are enciphered letter by letter (`key.json`):

| Cipher | `N.` | `m` | `Ifsa.` | `1000` | `Hsvfttf` | `v.` | `Lvfttf` | `bmft` | `nvfomkdi` | `c` | `cskfq` | `e` | `us.` | `B.` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plain (−1) | `M.` | `l` | `Herz.` | `1000` | `Gruesse` | `u.` | `Kuesse` | `ales` | `muenlich` | `b` | `brie[f]` | `d` | `tr.` | `A.` |

The 25-letter alphabet (`i = j`) is proved directly by `k -> i` in both `nvfomkdi` (`muenlich`) and `cskfq` (`brief`), while `I -> H` in `Ifsa.` (`Herz.`) uses the shared Fraktur capital `I`/`J`.

## What was happening

- **The paper.** *Berliner Tageblatt und Handels-Zeitung* was one of Berlin's highest-circulation daily newspapers. The notice sits in the third column of page 12 of the Sunday morning edition (13 September 1885, Nr. 463), immediately below another coded/abbreviated personal line (`X X X Br. l. i. Eld. — G. u. K.`).
- **The notice** (German: `reading_1885-09-13.md`; English: `translation_1885-09-13.md`): *"A. E. My dear heart. 1000 greetings and kisses, everything in person, please [send a] letter, your faithful A."*
- **Who.** Only the initials `A. E.` and `A.` appear.

## The key

25-letter German Caesar shift +1 (`i = j`, decode −1). `derive_key.py` sweeps all 51 shifts (25 shifts of `de25` plus 26 shifts of `az26`) using the repository's general `de-modern` order-4 (`spaces=True`) character language model (`lang/lm.py`): `de25 +1` ranks #1 (`-4.6532`) by `+0.95` nats/char over `az26 +1` (`-5.6030`) and `+2.24` nats/char over the best non-shift-1 candidate (`-6.8908`).

## Slips and doubtful glyphs

- `cskfq` / `cskfq` (line 2, word 4) — blind shortlist frozen before decoding: `cskfq (or cskfg, cskfa)`. At 1400 DPI, the final descender lacks a clearly inked lower-left loop (resembling Fraktur `q`, though the Fraktur `g` in `hocheleganter` directly below also has a very narrow, faint lower hook). Under the independently established `de25 +1` key, `q -> p` (`briep`) and `a -> z` (`briez`) are non-words while `g -> f` yields `brief` (*Brief*, "letter"). Listed in `slips.tsv` and marked `brie[f]` in `reading_1885-09-13.md`.
- `bmft` (`ales` = *alles*) and `nvfomkdi` (`muenlich` = *mündlich*) are left as literal plaintext spellings in the reading and glossed in the translation.

## How it was found

1. Automated search of Deutsches Zeitungsportal (DDB public Solr API) for 25-letter German Caesar +1 personal-column words located this 13 September 1885 notice in *Berliner Tageblatt*.
2. A full-year 1885 search of *Berliner Tageblatt* in Deutsches Zeitungsportal for Caesar +1 personal-column terms returned no further notices in this key.
3. The notice was transcribed independently by two AI readers (the second blind) from 700-DPI renders of Andrew Beling's hand-saved SBB ZEFYS PDF, with 1400-DPI glyph comparison on `cskfq`/`cskfq`.

## Checks

- `derive_key.py --check`: recovers `de25 +1` at #1 out of 51 shifts (`-4.6532` vs #2 `-5.6030`) and verifies `key.json`.
- `decode.py --check`: reproduces `decryption_1885-09-13.txt` and confirms 12/13 words (92.3%, 41/42 letters = 97.6%) exact from the scan alone and 13/13 (100.0%) with the blind-shortlist context call.
- `docs/_replay.py berlinertageblatt1885 --check`: reproduces with 0 silent differences.
- `docs/_validate.py berlinertageblatt1885`: at 42 cipher letters, the notice falls below `_validate.py`'s 80-letter minimum (`verdict: too short`).

## Transcription doubts

- `cskfq` / `cskfq` (line 2, word 4) — read: `cskfq` (image alone), `brie[f]` (settled by blind shortlist `q`/`g`/`a` + key); checked: enlarged image (1400-DPI comparison against Fraktur `g` in `hocheleganter` directly below, blind transcription, key. All other 41 cipher letters are crisp and unambiguous, decode (key).

## Remaining gaps

- `brie[f]` (1 glyph in `cskfq`/`cskfq`), blocker `needs-physical-access`: the microfilm/scan of the tiny Petit Fraktur sort is borderline between a clipped `g` and a compositor's `q` sort; only inspection of an original paper copy of *Berliner Tageblatt* Nr. 463 (13 Sep 1885) could decide whether the metal sort was `g` or `q`.

## Escalation

- [x] siblings: searched *Berliner Tageblatt* across all of 1885 in Deutsches Zeitungsportal for Caesar +1 personal-column terms; no sibling notice found.
- [x] clear-pages: no clear decipherment printed in *Berliner Tageblatt*.
- [x] known-keys: recovered from ciphertext alone.
- [x] print: web searches and repository checks found no prior mention or reading.
- [x] key-rebuild: complete (`derive_key.py`).
- [x] retry: blind double transcription at 700 DPI + 1400 DPI zoom adjudication.

## Prior art

Searches of 29 December 2026 across this repository's targets, open and closed issues, and pull requests, and web searches for *Berliner Tageblatt*, `Hsvfttf`, `Lvfttf`, and `nvfomkdi` returned no prior mention or reading.

## Sources and licence

`sources.tsv` lists the Deutsches Zeitungsportal item link, the Staatsbibliothek zu Berlin ZEFYS METS/DFG-Viewer URL (`SNP27646518-18850913-0-0-0-0`, Public Domain Mark 1.0; PDF downloaded manually by Andrew Beling from the public ZEFYS viewer), and its SHA-256 hash. No image or PDF is committed to this folder.

## Files

`transcription_1885-09-13.txt`, `decryption_1885-09-13.txt`, `reading_1885-09-13.md`, `translation_1885-09-13.md`, `key.json`, `slips.tsv`, `sources.tsv`, `derive_key.py`, `decode.py`, `replay.py`, `replay.tsv`, `replay.json`, `NOTES.md`, `profile.json`, `SHA256SUMS.txt`.

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery, manual SBB ZEFYS download, blind-checked transcription, ciphertext-only recovery, reading, translation and verification. No person has compared the letters with the scan yet.
