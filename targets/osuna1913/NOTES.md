# Colonel Osuna to Lt. Col. Ernesto Robert, Lampazos Cipher Telegram of 22 November 1913 (`DLXXIII.1.32.21-41`, Catalogue 1468)

Status: read (`first_break: true`, 35 of 38 standalone cipher words exact; 8 mid-word clear/cipher boundary splits marked).

[Spanish reading](reading.md) · [English translation](translation.md) · [Key table](key.tsv) · [Prior art](PRIOR_ART.md)

## Cryptanalysis

Exhaustive partition search over the 9 active units digits `{0,1,2,3,4,5,6,7,9}` (`0` occurrences of `8`) uncovered a zero-free-parameter `3 × 9` Polybius grid (`tens 1..9` = columns `1..9`; `units {3..6}` = `A..I`, `units {0..2}` = `J..R`, `units {7..9}` = `S..Z, Ñ`). Notably, Colonel Osuna split words mid-syllable across clear/cipher transitions (`ARREGL-es`, `inmediata-MENTE V-en-GAN`, `DRAGON-es`, `C-aba-LLOS`, `pre-JUZGUE`, `AP-en-AS`) to defeat word-length cribbing.

## Remaining gaps
- None (text read in full; minor marked transmission/orthographic differences are documented in `reading.md` / `replay.tsv`).

## Transcription doubts
- `DLXXIII.1.32.21-41`: Transcribed from CEHM scans DLXXIII.1.32.21-41.0001.jpg and 0002.jpg (165 two-digit cipher tokens).

## Escalation
- [x] siblings: checked CEHM Fondo DLXXIII (Catalogue 1468) and existing Cyphersolver targets (`rubio1913`, `rubionavarrete1913`, `tellez1913`, `veracruz1914`, `atoyac1918`); `DLXXIII.1.32.21-41` is not covered in any existing target.
- [x] clear-pages: checked all clear headers, clear-text transitions, and syllable-split boundaries on the scan.
- [x] known-keys: verified zero-free-parameter 3x9 homophonic Polybius square (tens 1..9 = columns, units {3..6}/{0..2}/{7..9} = 3 letter rows) recovered from ciphertext-only.
- [x] print: checked catalogue prior art (`PRIOR_ART.md`).
- [x] key-rebuild: verified mechanical replay (`docs/_replay.py osuna1913 --check`) and 5,000-shuffle control (`control.py`).
- [x] retry: re-checked ambiguous handwritten digits on enlarged scan crops.
- [x] physical: all 165 cipher symbols read; remaining 3 minor word-level differences are minor marked differences documented in `reading.md` (`{ocho}` marked probable).
