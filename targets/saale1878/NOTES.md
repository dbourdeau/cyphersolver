# Saale-Zeitung (Halle an der Saale), 19 April 1878 — reversed 25-letter numeric personal notice

**Status:** read (25 of 26 cipher words, 96.2%, and 149 of 149 printed cipher numbers match `key.tsv` straight from the native scan; 1 probable single-letter omission slip `s[t]eckt`).

## What this is

A standalone 14-line enciphered personal notice published in the supplement (*Beilage*) to *Saale-Zeitung : allgemeine Zeitung für Mitteldeutschland ; Hallesche neueste Nachrichten* (Halle an der Saale) on Friday 19 April 1878, page 3, immediately below the pigeon-reward advertisement signed *W. A. Kyritz.* and separated from it by a full-width horizontal rule. The notice carries no cleartext heading or signature — only the plain numeral `1000` inside the body — and consists of 149 dot-separated numbers from `1` to `25`, grouped into 22 comma-delimited runs.

## How the cipher works

A fixed reversed monoalphabetic numeric substitution over the 25-letter German alphabet with `i = j`:

| Plain | a | b | c | d | e | f | g | h | i/j | k | l | m | n | o | p | q | r | s | t | u | v | w | x | y | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | 25 | 24 | 23 | 22 | 21 | 20 | 19 | 18 | 17 | 16 | 15 | 14 | 13 | 12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 | 4 | 3 | 2 | 1 |

Of the 25 cipher numbers, 22 occur in the notice (`2 = y`, `3 = x`, and `10 = q` do not appear; `1 = z` occurs once in `Zettel`). German umlauts are written out as digraphs (`Windmuehlenstr`, `Kuesse`). Commas separate most words, while three short phrases are run together without internal commas (`briefvon`, `vergessedichnie`, `kuesseth`).

## How the key was recovered

Exhaustive ciphertext-only search (`derive_key.py --check`) over forward and reversed 25-letter (`i = j`) and 26-letter arithmetic number-to-letter alphabets across all valid offsets (`-5..29`), scored with the repository's `de-modern` order-4 character language model without any key sheet or crib, ranks `de25_noj_rev_a1` (`z = 1 .. a = 25`, `i = j`) uniquely first (see `control.py` and `docs/_validate.py`).

## What was happening

The writer acknowledges receiving a letter from *Thekla*, promises never to forget her and to remain faithful, and instructs her to address future letters via *Restaurateur Sander, Ecke Albert-Windmühlenstraße* (Albertstraße and Windmühlenstraße intersect in central Leipzig, roughly 35 km southeast of Halle). After sending "1000 kisses" (*Th.*), the writer adds a brief logistics note: send the portfolio (*Mappe*), as a note (*Zettel*) is tucked inside the empty envelope (*Couvert*).

## Transcription doubts

- none: two readers transcribed the 14-line notice from the native-resolution Martin-Luther-Universität Halle-Wittenberg IIIF crop (`1520 x 1300` px from full page `0003.jpg`, `7191 x 10792` px, `sources.tsv`), the second completely blind (no key, no plaintext, no first copy; `work/readers.tsv`), and agreed on **150 of 150** numeric tokens (149 cipher numbers plus `{1000}`) with zero ambiguous digits. Three minor punctuation irregularities in the metal type do not affect any digit: line 2 token 7 prints both period and comma (`18.,`), line 11 token 3 omits the period between `8` and `21` (`8 21.`), and line 13 token 7 (`12.`) has a slender period seated on the period baseline.

## Verification

- `derive_key.py --check`: recovers `key.tsv` (`de25_noj_rev_a1`) directly from `transcription.txt` alone.
- `decode.py --check`: reproduces `decryption.txt` and `validation.tsv` and confirms **25 of 26 cipher words (96.15%)** and **149 of 149 printed cipher numbers (100.0%)** match `key.tsv` straight from the scan, with 1 single-letter omission slip (`s[t]eckt`).
- `docs/_replay.py saale1878 --check`: reproduces `reading.md` with **0 unmarked differences** (`replay.json`, `replay.tsv`).
- `control.py` (5,000 random permutations of the 25-letter key, `de-modern` order-4 LM) and `docs/_validate.py saale1878 --no-write`: see `profile.json` (`verdict: pass`).
- Sibling and prior-reading check (30 December 2026): searched *Saale-Zeitung* (ZDB `3000029-4`) across 1877–1880 for `Z = 1 .. A = 25` cipher stems, *Thekla*, and *Sander* (unique notice; no contemporary reply or reader solution found), and checked this repository's targets, issues, pull requests, external cipher repositories, and the web. No earlier reading was found; we welcome corrections if an earlier reading is known.

## Remaining gaps

- `s[t]eckt` (line 14, run 21, word 25; printed `8. 21. 23. 16. 7` -> `seckt`): **blocker `needs-physical-access`** — printed cleanly without `7` (`t`) on the native MLU Halle scan. Context (*schickt Mappe im leeren Couvert, s[t]eckt Zettel* — "send the portfolio; a note is tucked inside the empty envelope") strongly favors a single-letter omission for *steckt* (less plausibly the 19th-century spelling *Seckt* for *Sekt*). Only the original handwritten advertisement slip submitted to *Saale-Zeitung* (not known to survive) could distinguish writer omission from compositor slip.
