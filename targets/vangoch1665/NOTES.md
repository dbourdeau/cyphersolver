# Michiel van Goch (Chelsea) to Johan de Witt, 22 May 1665 N.S. (Nationaal Archief 3.01.17 inv. 1703:0054R; Scheurleer Vol. IV p. 464)

Status: read (1 of 1 bare cipher word exact from the known 1665 sliding alphabet, 100%; resolves a word left undeciphered by Johan de Witt in 1665 and left open in `research/hunt_2026-12-23/print_runs2/held.json`; 25 December 2026).

**AI-reviewed only.** Craig Vander Galien directed the project and has not yet checked this scan or reading by eye.

Three weeks before the Battle of Lowestoft, Ambassador Michiel van Goch wrote from Chelsea assessing a covert intelligence agent in England. After switching indicator from `V/` to `A/` for the word *van* (`20, 49, 13`), he wrote `31, 10, 72, 34, 46;` — which De Witt underlined on `1703:0054R` with the left-margin note: *Na. dat het gesublinieerde niet ontcijffert heeft connen werden, sijnde alle de letteren consonanten* (printed verbatim in Scheurleer Vol. IV p. 464).

## Why De Witt could not read it, and what it says

1. **Under written indicator `A/` (`idx = 0`):** `31, 10, 72, 34, 46` decrypts mechanically to **`g k z k x`** — five consecutive consonants, matching De Witt's marginal note literally.
2. **Under immediately preceding indicator `V/` (`idx = 19`):** `31, 10, 72, 34, 46` decrypts mechanically with zero errors to **`b e t e r`** (*better*).
3. **Exact self-copy two lines above on `1703:0054R`:** On line 6 of the same paragraph under `V/`, Van Goch wrote the identical five-number string `31, 10, 72, 34, 46;`, contemporarily glossed *beter* (*"wat beter intrigues"*). After changing to `A/` for *van*, he reused the `V/` cipher numbers for *beter* without re-shifting the strip (*"van **beter** verwaghtinge tot dat werck"*).
4. **Honest scope note:** This is a single five-letter word and an exact token repeat of glossed *beter* two lines higher on the same page, so no pre-key blind lock was possible (`1703:0054R` was itself the key-building scan; a post-freeze sealed holdout on `1706:0038R` confirmed the sliding key at `24/24` words, `100.0%`). Van Goch's earlier 3 April 1665 letter (Scheurleer Vol. IV p. 453) was already read in `research/hunt_2026-12-23/print_runs2/held.json` and is not claimed here.
5. **Clear-copy audit:** no clear copy found in 1.01.02 inv. 11893, 5907, 11133 (no Van Goch 1664-1665 Verbaal exists in 1.01.02); primary parallel 1.01.02 inv. 12589.124-125 not checkable online.

## Checks

- **Manuscript and print collation:** `31, 10, 72, 34, 46;` verified on both the 3600 px Nationaal Archief color scan (`1703:0054R`) and the actual Archive.org page image of Scheurleer Vol. IV p. 464 (zero Scheurleer misprints). Internal blind sign checks confirmed `31` (`VC19`, sure) and `34` (`VC10`, likely).
- **Post-freeze sealed holdout (`1706:0038R`):** `24/24` glossed words (`100.0%`) confirm the 24-letter sliding alphabet (`abcdefghiklmnopqrstuwxyz`, `1..72` mod 24).
- **Mechanical replay (`docs/_replay.py vangoch1665 --check`):** 1 of 1 word exact (`100%`), 0 unmarked differences.
- **Statistical validation (`docs/_validate.py vangoch1665 --write`):** records `too short` (5 tokens). On the DBNL Dutch LM (non-decisive sanity check for 1 word), `V/` ranks `1/24` shifts and `0/1,000` random alphabets exceed it (`z = +2.39`); the real proof is the exact five-consonant match `gkzkx` to De Witt's marginal note combined with the verbatim 5-token match to glossed *beter* two lines above.

## Transcription doubts

- `31` and `34` (`1665-05-22` g01 pos 1 and 4, `1703:0054R`) - read: `31` (`b`), `34` (`e`); checked: image, decode, transcription; confirmed blind on enlarged crops (`VC19` sure, `VC10` likely) and match Scheurleer Vol. IV p. 464 (`31., 10., 72., 34., 46.;`) exactly.
- Indicator `A/` vs `V/` (`1665-05-22` g01, `1703:0054R`) - read: `V/` (key-sticking slip after `A/`); checked: image, decode, transcription; `A/` stands clearly before *van* on both scan and print and yields `gkzkx` (matching De Witt's "alle de letteren consonanten"), while `V/` is active two lines above on the identical `31, 10, 72, 34, 46;` glossed *beter*.

## Files

- `key.tsv`: sliding 24-letter alphabet under indicators `V/` and `A/`.
- `transcription.txt`, `decryption.txt`, `reading.md`, `translation.md`: figures, mechanical decode under `V/` and `A/`, Dutch reading (`⟦...⟧`), and English translation.
- `replay.py`, `replay.tsv`, `replay.json`, `validation.tsv`, `PRIOR_ART.md`, `profile.json`.
