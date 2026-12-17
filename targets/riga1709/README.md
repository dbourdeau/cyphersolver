# Adam Ludwig Lewenhaupt (Riga) to King Charles XII, 30 January 1706 (Riksarkivet *Livonica II*, `R0000913`)

**Target slug:** `riga1709` (named for the archival volume *Skrivelser från guvernörer i Riga 1706–1709* prior to opening the unglossed closing page `00380R`, whose decryption revealed the exact author **Adam Ludwig Lewenhaupt** and date **30 January 1706**).
**Archive:** Riksarkivet (Stockholm), *Livonica II*, *Skrivelser från guvernörer i Riga 1706–1709*, `SE/RA/2402/2402.1/C/III/122`, digital volume `R0000913`, images `00375`–`00380` (uncatalogued; not in DECODE).

## Summary

Images `R0000913_00377R`–`00380R` preserve a six-page, completely **unglossed** German numerical cipher dispatch sent directly to King Charles XII (*Allergnädigster König*) from Riga. It is bound immediately after a revised, contemporarily glossed duplicate (`00375`–`00377L`) of an earlier supply report dated 21 October [1705].

We broke the opening unglossed page (`00377R`, 984 numeric groups, dual blind transcription agreement `1,000 / 1,001 = 99.90%`) **ciphertext-only with zero glosses** via 5-gram German language modeling (`bpt = 3.1127`), recovering all 23 letters present on the page (`12–35`, excluding `34=q`). Independent inspection of the companion glossed leaves (`00375`–`00377L`) confirmed all 23 blind-recovered letters 100%, supplied `34=q` (*equipage*, *consequences*), and yielded 23 alphabetical 3-digit nomenclators (`139–418`), giving the exact 47-entry `key.tsv`.

Before opening the virgin spreads `00379` and `00380`, we pre-registered `verification/key_v1.tsv` and an independent German lexicon (`verification/lexicon_de_v1.txt`, derived from `lang/lexicons/de.json.gz`) under an RFC 3161 DigiCert timestamp (`KEY_FREEZE_v1.sha256.tsr`, `2026-12-15T15:02:48Z`). Two independent blind readers then transcribed the virgin holdout page `00379L` with **`970 / 970 = 100.00%` exact agreement** (`0` diffs). One-shot measurement with `tools/holdout/measure.py` (RFC 3161 stamped `MANIFEST_v1.sha256.tsr`, `2026-12-15T15:10:46Z`) yielded:

- **Coverage:** `969 / 970 = 99.90%`
- **Lexicon score:** `0.8144` (threshold `0.45`, bar `0.5775`)
- **Shuffled-key controls (`n = 200`, seed `20261215`):** best `0.3775`, mean `0.1179`, SD `0.0692`
- **Significance:** **`z = +10.07`**, `0 / 200` controls at or above (`p_empirical = 0.005`) -> **`VALIDATED`**

## Cipher Structure

Strict **1-to-1 monoalphabetic 8 × 3 alphabetical grid** (`12–35`, stepping `+3` down each column, `i/j` and `u/v` merged, optional handwritten umlaut marks above `12`, `23`, `28`, zero homophones, zero nulls):

| Col 1 (`a–h`) | Col 2 (`i–q`) | Col 3 (`r–z`) |
|---|---|---|
| `12 = a` | `13 = i` | `14 = r` |
| `15 = b` | `16 = k` | `17 = s` |
| `18 = c` | `19 = l` | `20 = t` |
| `21 = d` | `22 = m` | `23 = u/v` |
| `24 = e` | `25 = n` | `26 = w` |
| `27 = f` | `28 = o` | `29 = x` |
| `30 = g` | `31 = p` | `32 = y` |
| `33 = h` | `34 = q` | `35 = z` |

Supplemented by an alphabetical **3-digit nomenclator** (`139–418`, usually marked with an overbar in the manuscript), of which 23 codes are directly attested by the glossed leaves (`139=admiral` through `418=zu`).

## Historical Content

Decrypting the unglossed dispatch—including its fully enciphered closing signature on `00380R` (*"Der Königl. Maytt. allerunterthänigster und getreuer Diener Adam L. Lewenhaupt, Riga den 30[ten] Januar[y] [1706]"*)—exposes an explosive conflict at the top of Sweden's Baltic command on the eve of the 1706 Grodno campaign:

1. **Crisis over Frölich's illegal coinage and tolls (`00377R`, `00379L`):** General Adam Ludwig Lewenhaupt denounces Governor-General **Carl Gustaf Frölich** for imposing heavy beer and salt tolls and unilaterally counter-stamping *caroliner* and 5-öre coins to double their face value. When Lewenhaupt, the deputy governor (*Statthalter*), and the Riga magistrate protest out of oath and duty, Frölich verbally abuses Lewenhaupt in the open War Council (*im öffentlichen Kriegesconseil*) and demands blind obedience (*aveuglement gehorsamen*) without producing any royal order.
2. **Threat of bloodshed in Riga (`00379L`):** Frölich summons the City Council and burghers almost daily, threatening heavy fines, imprisonment, and swift military execution (*prompter Execution*) to force acceptance of the debased coins. Lewenhaupt warns that the burghers appear ready to repel force with force and begs King Charles XII for urgent orders on how to prevent **"extremities bringing murder and manslaughter (*Mord und Todschlag*) in their wake."** (Historically, Charles XII sharply rebuked Frölich over this currency manipulation and appointed Lewenhaupt Governor of Riga later in 1706.)
3. **Bauer's winter raid on Livonia (`00380L`–`00380R`):** Lewenhaupt reports that subsistence for the troops will run out by mid-February, aggravated by Russian Major-General **Rudolf Felix Bauer** invading at Kockenhusen (*Koknese*) with several thousand cavalry and ravaging the countryside *"with burning and scorching in true Muscovite fashion"* (*mit Brennen und Sengen auf gut moscowitisch*), before withdrawing toward Polish Livonia as Swedish cavalry assembles at Sunzel (*Suntaži*). Lewenhaupt prays for reliable confirmation of Charles XII's reported winter victories so he can march out with all field troops to cleanse the provinces of the enemy.

## Files

- `key.tsv` — Exact 47-entry key (`24` letters `12–35` + `23` glossed nomenclators), byte-identical to `verification/key_v1.tsv`.
- `transcription_00377R.txt`, `decryption_00377R.txt`, `reading_00377R.md`, `translation_00377R.md` — Opening unglossed page (984 groups).
- `transcription_00379L.txt`, `decryption_00379L.txt`, `reading_00379L.md`, `translation_00379L.md` — Virgin blind holdout page (970 groups).
- `transcription_00380.txt`, `decryption_00380.txt`, `reading_00380.md`, `translation_00380.md` — Closing pages `00380L`–`00380R` with enciphered signature and date (1,010 groups).
- `verify_replay.py` — Replays `key.tsv` against all three transcriptions (`0` mismatches).
- `verification/` — Two-stage RFC 3161 pre-registration (`KEY_FREEZE_v1.sha256` + `.tsr`, `MANIFEST_v1.sha256` + `.tsr`, `PROTOCOL_v1.json`, `holdout_00379L.txt`, `lexicon_de_v1.txt`, `RESULT_v1.json`).
- `NOTES.md` — Paleographic notes, dating evidence (`705` -> `30 January 1706`), and unattested nomenclator discussion.
