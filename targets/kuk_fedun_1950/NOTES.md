# Vasyl Kuk to Petro Fedun (Letter 2/50) and Lviv Meeting Message (1950–1951)

- **Catalogue ID:** #13066
- **Archive / Shelfmark:** Sectoral State Archive of the Security Service of Ukraine (ГДА СБУ), Kyiv, f. 13, spr. 376, vol. 87 (ff. 44–45 for the 1,432-digit message; letter 2219 / 2/50 in records 3304, 3305, 3313)
- **Scans:** `https://avr.org.ua/viewDoc/3284` (2 pp.), `https://avr.org.ua/viewDoc/3304` (5 pp.), `https://avr.org.ua/viewDoc/3305` (3 pp.), `https://avr.org.ua/viewDoc/3313` (6 pp.)
- **Language:** Ukrainian (MGB translations of letter 2/50 are in Russian, with the enciphered Ukrainian passage appended verbatim in two-digit groups)
- **Status:** read (both documents 100% read; 670/673 valid cipher letters exact = 99.55%, 3 verified original-document single-digit slips in record 3284, 0 unread holes)
- **Not a first break:** Daniel Bourdeau (22 December 2026) recovered this key and noted a draft reading in `research/hunt_2026-12-22/avr2/held.json`, with a transcription of record 3284 in `research/hunt_2026-12-22/avr2/readings/n3284.txt` (the same 716 groups). The middle of letter 2/50 was unread there; the reading of its five inserts is new here. The work in this folder was done without it.

> **The names.** Vasyl Kuk, Petro Fedun and Roman Shukhevych are public historical figures and are named. The three private
> people in this file are given by initials in every file of the folder (maintainers, 31 December 2026). Cover names are
> kept. The home villages of M. D. and D. Ch. are masked too, and only the district is given. The cipher groups are kept as they stand on the sheets; the enciphered names and villages were exact before
> they were masked and are counted so. The key and the cipher signs are published as before, so a determined reader could still work the masked words out.

## Cipher System

Both documents use the same numeric polyalphabetic substitution over the pre-1990 32-letter Ukrainian alphabet (without `ґ`, with soft sign `ь` at index 31):

`а(19) б(20) в(21) г(22) д(23) е(24) є(25) ж(26) з(27) и(28) і(29) ї(30) й(31) к(32) л(33) м(34) н(35) о(36) п(37) р(38) с(39) т(40) у(41) ф(42) х(43) ц(44) ч(45) ш(46) щ(47) ю(48) я(49) ь(50)`

A repeating period-7 additive key **`7, 3, 8, 4, 2, 5, 0`** is added to each valid plaintext letter value, advancing only on valid (non-null) groups:

1. **Lviv meeting message (`avr.org.ua/viewDoc/3284`, ff. 44–45):** Non-wrapping addition (`19 + idx + step`), so valid groups lie in **`19..58`** (600 valid groups) and all groups outside `19..58` (`<= 18` or `>= 59`, 116 groups) are nulls.
2. **Letter 2219 / 2/50 (`avr.org.ua/viewDoc/3304`, `3305`, `3313`):** Modulo-32 wrapping addition (`19 + (idx + step) % 32`), so valid groups lie in **`19..50`** (73 valid groups) and all groups outside `19..50` (`<= 18` or `>= 51`, 40 groups) are nulls. Recognizing that `51..58` are nulls (and that `я` and `х` wrap modulo 32 into `25` and `19`) resolves the apparent phase slips noted during earlier vetting and yields 73/73 exact letters across all five numbered inserts (`1.`–`5.`).

### Plaintext Structural Conventions

- Single `в` acts as a sentence/clause stop (`.`); triple `ввв` acts as a section/item divider (`///`).
- `нн ... нн` brackets numerals encoded using the final ten letters of the 32-letter alphabet: `у=1, ф=2, х=3, ц=4, ч=5, ш=6, щ=7, ю=8, я=9, ь=0` (e.g., `нн ю і фф нн` = "8 and 22", `нн ушуь нн до нн ушуч нн` = "16.10 to 16.15", `нн уф нн` = "12", `нн х нн` = "3", `нн хх нн` = "33", `н[н] чф нн` = "[19]52").

## Historical Context

- **Letter 2219 / 2/50** (seized by MGB forces on 3 October 1950 from the killed Dolyna/Bolekhiv nadraion OUN leader V. H., alias "Doroshenko", hidden inside a toothpaste tube wrapped in celluloid) was written by OUN/UPA commander Vasyl Kuk ("Lemish") to chief OUN publicist Petro Fedun ("Sever") months after Roman Shukhevych's death. The five enciphered inserts supply the sensitive terms omitted as blanks `1.`–`5.` in the MGB translation: reassurance about paratrooper emissary "Hromenko", reaching the Foreign Center ("Lake"), checking whether the MGB learned the agreed cipher with the Americans ("Stal"), dispatching cadres "to the East", and arranging an additional "meeting" orally.
- **Lviv meeting message (ff. 44–45)** sets a conspiratorial rendezvous on Yadviha Street in Lviv (first two houses on the right walking uphill from Horodetska Street) on 8 and 22 October (and November, plus the 8th in April–May 1952) from 16:10 to 16:15, with detailed visual recognition signs (briefcase with protruding newspaper, right hand in lapel, wristwatch set to 12:00), a verbal password exchange ("12" / "yesterday's time" / "3" / "33"), and three brief personnel identifiers (M. D., D. Ch., and Drohobych district leader Bairaka).

## Transcription Doubts

- `29` (f. 44, line 8, group 3) - read: `29` (decrypts to `ж` in `до г[о]ри`); checked: image (3x zoomed crop), decode; clearly typed `29` on the scan, a single-digit original typist slip for `39` (`о`).
- `33` (f. 44, line 12, group 4) - read: `33` (decrypts to `и` in `мойо[г]о`); checked: image (3x zoomed crop), decode; clearly typed `33` on the scan, an original encipherer/typist slip for `27` (`г`).
- `43` (f. 45, line 10, group 4) - read: `43` (decrypts to `о` in `н[н]чфнн`, i.e., `52 р.`); checked: image (3x zoomed crop), decode; clearly typed `43` on the scan, an original slip for `42` (`н`).

Letter 2/50 in the three copies `3304` (f. 235), `3305` (ff. 77–78) and `3313` (p. 4): all 113 two-digit groups agree, so there is no doubt to list.

## Verification

- `python control.py`: 5,000 random period-7 keys in `0..9` (`z > 15`, `p = 0.0002`, 0/5,000 nulls reach the true score) and 5,000 random period-7 keys in `0..31` (`z > 15`, `p = 0.0002`, 0/5,000 nulls reach the true score).
- `python docs/_replay.py kuk_fedun_1950 --check`: exits 0; 670/673 valid units exact (99.55%), 3 marked emendations (the 3 verified original slips above), 0 silent, 0 dropped, 0 unread.
