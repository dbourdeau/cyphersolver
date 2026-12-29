# Kölnische Zeitung personal notice, 6 November 1854 (G.)

Status: read (29 Dec 2026). One five-line personal-column cipher notice in crisp Antiqua type, 39 cipher words and 167 cipher letters (plus clear addressee initial `G.`). Under a **25-letter German Caesar cipher (`i = j`, shift +1, decode −1)**, **39 of 39 cipher words (100.0%) and 167 of 167 cipher letters (100.0%)** decode exact from the native scan alone, with zero slips and zero holes. Key state: recovered from the ciphertext alone. No earlier reading was found.

## The notice

| Issue | Place | Type | Cipher words / letters | Exact from scan alone | Holes | Read before us |
|---|---|---|---|---|---|---|
| Monday 6 November 1854 | p. 4, bottom of right column (above *Theater=Anzeige.*) | 5 lines Antiqua (Roman serif) | 39 / 167 | 39/39 (100.0%) / 167/167 (100.0%) | 0 | no |

## How the cipher works

Every letter is shifted forward by one place in the standard 25-letter German alphabet (`a b c d e f g h i k l m n o p q r s t u v w x y z`, with `i = j` merged and `z` wrapping to `a`). Umlauts are written out as digraphs (`fuer`, `fuenf`, `moeglich`), and ordinary word spacing and commas are retained (`key.json`).

Worked example — first line:

| Cipher | `hfmkfcuft` | `xfkc` | `xkf` | `lbootu` | `ev` | `tp` | `hsbvtbn` |
|---|---|---|---|---|---|---|---|
| Plain (−1) | `geliebtes` | `weib` | `wie` | `kannst` | `du` | `so` | `grausam` |

The 25-letter alphabet (`i = j`) is confirmed unambiguously across 21 occurrences of cipher `k -> i` (*geliebtes*, *weib*, *wie*, *sein*, *ich*, *dich*, *dein*, *ist*, *meine*, *bin*, *dir*, *nichts*, *nicht*, *minuten*, *mir*, *moeglich*, *willst*, *bitte*).

## What was happening

- **The paper.** *Kölnische Zeitung* was the leading liberal daily newspaper of the Rhineland. The notice appears at the foot of page 4 of Monday 6 November 1854, set in Roman/Antiqua type immediately above the Cologne theatre bill (*Theater=Anzeige.*, announcing the farewell performance of the French tenor Gustave Roger).
- **The notice** (German: `reading_1854-11-06.md`; English: `translation_1854-11-06.md`): an urgent, poetic love plea addressed to `G.` (*Geliebtes Weib* — "beloved wife"), declaring *"I live only for you, your eye is my sun, yet I am nothing to you — not five minutes do you grant me, and yet it is possible if you want, please, please."*
- **Who.** Only the addressee initial `G.` appears.

## The key

25-letter German Caesar shift +1 (`i = j`, decode −1). `derive_key.py` sweeps all 51 shifts (25 shifts of `de25` plus 26 shifts of `az26`) under the repository's general `de-modern` order-4 (`spaces=True`) character language model (`lang/lm.py`), recovering `de25 +1` at #1 by a wide margin over `az26 +1` and every other shift.

## How it was found

1. An AND-pair search of Deutsches Zeitungsportal (DDB public Solr API) for 25-letter German Caesar +1 function words across 1840–1918 newspapers located this 6 November 1854 notice in *Kölnische Zeitung*.
2. A five-year full-text search of *Kölnische Zeitung* (1853–1857) in Deutsches Zeitungsportal for Caesar +1 personal-column word pairs returned only this notice.
3. The native-resolution IIIF crop (`zeitpunkt.nrw`, ULB Bonn `ALTO9066769`) was transcribed independently by two AI readers (the second completely blind), agreeing 100% letter for letter across all 39 words / 167 letters.

## Checks

- `derive_key.py --check`: exhaustively recovers `de25 +1` at #1 out of 51 shifts and verifies `key.json`.
- `decode.py --check`: reproduces `decryption_1854-11-06.txt` and confirms 39 of 39 cipher words (100.0%) and 167 of 167 cipher letters (100.0%) exact with 0 slips.
- `docs/_replay.py koelnische1854 --check`: reproduces with 0 silent differences.
- `docs/_validate.py koelnische1854`: passes statistical validation against `de-modern` (see `profile.json` `outcome.validation`).
- `docs/_check_reading.py koelnische1854`: checked locally.

## Transcription doubts

- none: — all 167 Antiqua glyphs are crisp and agreed 100% across both blind transcriptions (the second blind reader noted that the initial stem of `lbootu` visually allows lowercase `l` or capital `I`, with `l` preferred; `l -> k` gives *kannst*).

## Remaining gaps

None — all 39 cipher words (167 cipher letters) are read exact from the native scan alone.

## Escalation

- [x] siblings: searched *Kölnische Zeitung* 1853–1857 in Deutsches Zeitungsportal for Caesar +1 word pairs; no sibling notice found.
- [x] clear-pages: no clear decipherment printed in *Kölnische Zeitung*.
- [x] known-keys: recovered from ciphertext alone.
- [x] print: web searches and repository checks found no prior mention or reading.
- [x] key-rebuild: complete (`derive_key.py`).
- [x] retry: blind double transcription with 100% letter-for-letter agreement.

## Prior art

Searches of 29 December 2026 across this repository's targets, open and closed issues, and pull requests, and web searches for *Kölnische Zeitung* 6 November 1854, `hfmkfcuft`, and `nkovufo tdifoltu` returned no prior mention or reading.

## Sources and licence

`sources.tsv` lists the Deutsches Zeitungsportal item link, the ULB Bonn `zeitpunkt.nrw` IIIF crop URL (`ALTO9066769`), and SHA-256 hashes of the raw IIIF crop and ALTO XML. The newspaper issue is from November 1854 (out of copyright; provided openly without an account through Deutsches Zeitungsportal and `zeitpunkt.nrw` under Public Domain Mark 1.0). No image is committed to this folder.

## Files

`transcription_1854-11-06.txt`, `decryption_1854-11-06.txt`, `reading_1854-11-06.md`, `translation_1854-11-06.md`, `key.json`, `sources.tsv`, `validation.tsv`, `derive_key.py`, `decode.py`, `replay.py`, `replay.tsv`, `replay.json`, `NOTES.md`, `profile.json`, `SHA256SUMS.txt`.

## Credit

Andrew Beling, with AI agents, 29 December 2026: discovery in Deutsches Zeitungsportal / `zeitpunkt.nrw`, blind-checked transcription, ciphertext-only recovery, statistical validation, reading, translation and verification. No person has compared the letters with the scan yet.
