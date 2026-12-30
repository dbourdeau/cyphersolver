# `berzin1921` — Berzin to Berlin, 7 October 1921 (Catalogue 12056)

Ciphertext-only recovery and partial reading of one Soviet four-figure radiogram from Moscow to the Soviet mission in Berlin (`M316-046-0258b`, 7 October 1921, `Nr 8399/S`, catalogue `#12056`).

- **Archive witness:** U.S. National Archives (NARA), Record Group 59, Central Decimal File 861.00, Microfilm Publication M316, Roll 46, Frame 0258 (lower telegram, `Nr 8399/S`; NAID `530216169`, unrestricted U.S. government scan in the public domain under 17 U.S.C. § 105; linked rather than copied, matching merged M316 folders): [M316-046-0258.jpg](https://catalog.archives.gov/medialz/dc-metro/rg-064/530216169/M316/M316-046/M316-046-0258.jpg)
- **Cipher system:** 29-letter Russian keyword table (`00`–`28`) built from the word `ПЕРВЫМ` over the 29-letter telegraph alphabet omitting `ё`, `й`, `ъ`, and `э`, superenciphered two letters per four-figure group by non-carrying digitwise addition modulo 10 with the two alternating keys `3759` and `1391`.
- **Word count:** **22 of 30 words strict** (`73.33%`, 8 holes; denominator 30, upper bound 31 across one lost four-figure group); **25 of 30** (`83.33%`) if the sender's three undamaged abbreviations (`ник.`, `нач.`, `втор.`) count unexpanded. `Раковс[...]` stays incomplete.
- **Unread siblings in catalogue 12056:** The other two radiograms in catalogue 12056 (`M316-046-1164b` of 2 November 1921 and `M316-047-0161c` of 11 November 1921) do not use this table, remain unread, and are not counted here.
- **Status:** Read in part; all model checks are internal and no person has checked the reading yet.

## Plaintext and translation

**Russian (strict reading; every supplied letter in brackets):**
> Москва, пять октября два один года. Сообщите, [к]акому курсу, какие валюты обменены два с половинои миллиона ник[олаевских] рублеи, выданные Раковс[...] т[ч]к Нач[альник] втор[ого] о[т]д[ел]а Берзин, [н]р два шесть три тчк

**English:**
> Moscow, 5 October [19]21. Report [at] what exchange rate [and into] what currencies the two and a half million Nik[olai] roubles issued to [or by] Rakovs[...] were exchanged. [Stop.] Chief of the Second Dep[artment] Berzin, [No.] 263. [Stop.]

## Files in this folder

| File | Purpose |
|---|---|
| `transcription.txt` | Blind two-pass transcription of `M316-046-0258b` from the NARA scan |
| `key.json`, `key.tsv` | Recovered `ПЕРВЫМ` 29-letter table (`00`–`28`) and alternating non-carrying keys `3759` / `1391` |
| `decryption.txt`, `decode.tsv` | Unedited mechanical output of `key.json` applied to `transcription.txt` (75 slots, 144 decoded letters, 5 damaged/lost cells) |
| `reading.md` | Strict Russian reading with brackets |
| `translation.md` | Plain English translation and historical notes with sources |
| `words.tsv` | Word-by-word count ledger (30 words: 22 strict, 3 sender abbreviations, 5 damaged/slip tokens) |
| `gaps.tsv` | Every open word, unattested table cell, and unread catalogue-12056 wire with its blocker |
| `replay.py`, `replay.tsv`, `replay.json` | Standalone verification (`--check`) and `docs/_replay.py` adapter |
| `controls.py`, `controls.json`, `dvp_ru4.u32.gz` | Standalone 200-shuffle and 200-random-table controls plus held-out post-gap test |
| `ru_validate.py`, `validation.tsv` | Whole-text Russian 4-gram validation via `docs/_validate.py` |
| `profile.json`, `NOTES.md`, `PRIOR_ART.md` | Target profile, technical/historical notes, and prior-art log |
| `SHA256SUMS.txt` | SHA-256 digests of the frozen data and script files (excluding `profile.json`, `NOTES.md`, `PRIOR_ART.md`) |

## Verification

Standalone from inside this folder:

```sh
python3 replay.py --check
python3 controls.py --check
```

From the Cyphersolver repository root:

```sh
python3 docs/_replay.py berzin1921 --check
python3 targets/berzin1921/ru_validate.py
python3 targets/berzin1921/ru_validate.py --control
python3 docs/_check_profile.py berzin1921
python3 docs/_check_reading.py berzin1921
```
