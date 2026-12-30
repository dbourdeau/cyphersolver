# Beauregard's 10 December 1862 Charleston cipher telegram (NARA RG 109, Ch. II Vol. 48)

Status: read (strict exact count: 13 of 14 cipher words = 92.9%, 1 hole at G10 `ut` -> `[up]`, staying `read` by the `<40`-word short-text floor with `floor_used: true`; 74 of 75 ink letters exact mechanically and on blind first-choice transcription = 98.7%, 0 unmarked diffs in `docs/_replay.py`. Secondary note: all 14 of 14 words are understood). Solved from ciphertext alone with no prior decipherment or printed text found.

## Source

National Archives and Records Administration (NARA), Record Group 109 (*War Department Collection of Confederate Records*), Chapter II, Volume 48 (*Telegrams Sent, Department of South Carolina, Georgia and Florida, 1862–1863*, [NAID 18255161](https://catalog.archives.gov/id/18255161)), frame 0034 (`objectId 18255070`, `rg-109-chapter-2-volume-48-0034.jpg`, 8568 × 6667 px), manuscript page 41, top entry. Exact archive URLs, pixel dimensions, and SHA-256 hashes are recorded in `sources.tsv`.

The entry is dated **Charleston, S.C., 10 December 1862**, from **Gen. P. G. T. Beauregard** (`A. N. T. B.` copyist initials below signature) to **Gen. Samuel Cooper**, Adjutant and Inspector General, Richmond, Virginia. The first three lines are in clear text, followed by two enciphered lines (14 word groups, 75 letters):

> *French Steamer Milan is in Harbor to remain two or three weeks — English Steamers Petrel & Cadmus are outside — return North to-day or to-morrow —*
>
> `jpzgsvzp gqldjfsagdq osmo tsoosgh go qda`
> `opsrdjaim iso udqp ut ad rsoigquadq ldj jptsgjo`

## Cipher system and key recovery

Unlike the Confederate Signal Corps Vigenere ciphers of 1863–1865 (`MANCHESTERBLUFF`, `COMPLETEVICTORY`, `OURDESTINYISONE`, etc.) and unlike Beauregard's April 1862 Shiloh half-alphabet shift (ROT13) cipher, this December 1862 telegram uses a **simple monoalphabetic substitution cipher** with word divisions preserved (index of coincidence `0.0663` across 75 letters, 18 distinct cipher letters). Elsewhere in the same volume (18 December 1862 and 23 January 1863), Beauregard refers specifically to *"my cypher"* and *"copy of Cypher sent him by General Beauregard"*, confirming a personal/departmental cipher distinct from Richmond's later Vigenere series.

An unconstrained monoalphabetic hill-climber driven solely by the repository's external `en-modern` character 4-gram model (`lang/lm.py`, zero target-specific cribs) recovers the complete plaintext directly from the 75-letter ciphertext:

> **Reliable information says Passaic is not seaworthy, has gone [up] to Washington for repairs.**

The 18 observed cipher signs (`a, d, f, g, h, i, j, l, m, o, p, q, r, s, t, u, v, z`) map injectively to 18 plaintext letters (`t, o, m, i, c, h, r, f, y, s, e, n, w, a, p, g, b, l`; full table in `key.tsv`).

## Historical corroboration and prior-art check

The Union ironclad monitor **USS *Passaic*** — lead vessel of the new *Passaic*-class monitors, commissioned 25 November 1862 — suffered severe boiler leaks and seaworthiness defects on her maiden voyage south in early December 1862 and was forced into the **Washington Navy Yard for repairs** in the second week of December 1862 before heading to Charleston. The French warship *Milan* and British cruisers *Petrel* and *Cadmus* were visiting/observing off Charleston Harbor in early December 1862.

**Prior-art verification:** On manuscript page 41, the dispatch bears the 1890s War Records stamp **`WAR RECORDS COPIED`** (in contrast to the 11 December telegram lower on the same page, which is stamped `WAR RECORDS PRINTED`). Full-text searches of both *Official Records of the Union and Confederate Armies*, Series I, Volume XIV (Operations in SC, GA & FL, Apr 1862 – Jun 1863; Archive.org `dli.ernet.171305`) and *Official Records of the Union and Confederate Navies*, Series I, Volume 13 (South Atlantic Blockading Squadron, May 1862 – Apr 1863; Archive.org `officialrecordso0013john`), as well as web searches, returned **0 hits** for this 10 December 1862 telegram. Satoshi Tomokiyo's two *Cryptiana* pages on Confederate ciphers — *"Confederate Ciphers during the Civil War: Various Vigenere Keywords"* (`https://cryptiana.web.fc2.com/code/civilwar4.htm`) and *"Confederate Ciphers (Other Than Vigenere) during the Civil War"* (`https://cryptiana.web.fc2.com/code/civilwar5.htm`) — survey Confederate systems without printing this dispatch; notably, `civilwar5.htm` quotes Beauregard writing from Charleston to W. H. C. Whiting on **14 December 1862** sending *"a telegraphic cipher for use between us in cases of importance"* (*OR*, Ser. I, Vol. XIV, p. 714), four days after this 10 December telegram, which may be this same cipher. No earlier publication or decipherment was found; we welcome corrections if an earlier reading is known.

## Statistical control

Because the 75-letter ciphertext sits 5 letters below `docs/_validate.py`'s 80-letter minimum (`too short`), `control.py` evaluates `key.tsv` directly with `lang/lm.py` (`en-modern`, order 4, `spaces=True`):

- **Real key (mechanical, verbatim ink):** `-2.1454` nats/char (`reliable information says passaic is not seaworthy has gone gp to washington for repairs`).
- **2,000 random bijective 18-sign monoalphabetic keys:** mean `-8.8065 ± 0.7466`, max `-6.1196`, `0/2000` beat the real key (**`z = 8.92`**).
- **All 52 Caesar shifts and Atbash reflections:** best `-7.2743` nats/char.
- **8 Confederate Vigenere keywords across all offsets:** best `-7.7537` nats/char.

Exact figures are printed on running `python3 targets/beauregard1862/control.py`.

## Independent blind transcription and counts

A separate reader with no key and no knowledge of the plaintext transcribed the two cipher lines directly from native-resolution grayscale crops of frame 0034 (`work/readers.tsv`).

| Metric | Count | Share |
|---|---|---|
| Strict exact cipher words (`docs/_replay.py`) | 13 / 14 | **92.9%** (1 hole, `floor_used: true`; 14 / 14 words understood) |
| Blind first-choice ink agreement with settled transcription | 75 / 75 | **100.0%** |
| Blind first-choice mechanical exact (image alone, before bracketing `ut`) | 74 / 75 | **98.7%** |
| Mechanical exact via `key.tsv` (`docs/_replay.py`) | 74 / 75 letters, 13 / 14 words | **98.7% letters / 92.9% words exact, 1 marked, 0 unmarked** |

## Transcription doubts

Every letter flagged during independent blind paleographic inspection (`work/readers.tsv`) is checked below:

- u (G10 pos 1, `ut`) - read: [up]; checked: image, decode, transcription; the ink shows a two-point U-trough matching `u` in G09 (`udqp` = `gone`) and G12 (`rsoigquadq` = `washington`), with `{u|n}` noted as a cursive twin by the blind reader. Because `u` independently decodes to `g` twice, `ut` is kept verbatim in `transcription/charleston-1862-12-10.txt` and bracketed as `[up]` in `reading/charleston-1862-12-10.md` (either a copybook `u`/`n` slip for a hapax sign `n -> u` or an under-arched `n`).
- v (G01 pos 6, `jpzgsvzp`) - read: v (`b` in `reliable`); checked: image, decode, transcription; blind reader gave `v` first choice (`{v|u}`), noting the top-right horizontal exit tick absent on all baseline-dropping `u`s.
- o (G04 pos 3, `tsoosgh`) - read: o (`s` in `passaic`); checked: image, decode, transcription; blind reader gave `o` first choice (`{o|e}`), noting the closed top oval with no dot and no open bottom-right exit.
- o (G08 pos 3, `iso`) - read: o (`s` in `has`); checked: image, decode, transcription; blind reader gave `o` first choice (`{o|v}`), noting the inward-curving top characteristic of the clerk's `o` rather than `v`'s outward flag.
- u (G09 pos 1, `udqp`) - read: u (`g` in `gone`); checked: image, decode, transcription; blind reader gave `u` first choice (`{u|n}`), confirmed by the clear bottom U-trough and `g` value in G12.
- q (G12 pos 6, `rsoigquadq`) - read: q (`n` in `washington`); checked: image, decode, transcription; blind reader gave `q` first choice (`{q|g}`), directly contrasting its right-returning tail with the left-looped `g` immediately preceding it at pos 5.
- u (G12 pos 7, `rsoigquadq`) - read: u (`g` in `washington`); checked: image, decode, transcription; blind reader gave `u` first choice (`{u|n}`), clearest U-cup of the three `u`s.
- j (G14 pos 6, `jptsgjo`) - read: j (`r` in `repairs`); checked: image, decode, transcription; blind reader gave `j` first choice (`{j|g}`), matching the clerk's undotted single-minim left-looped `j` across all six occurrences.

## Remaining gaps

- **Eight unattested plaintext letters (`d, j, k, q, u, v, x, z`)** — blocker: `too-short` (the 75-letter telegram does not contain these letters, and the single occurrence of plaintext `u` in `up` is written with a `u`-shaped stroke in the copybook, so the cipher sign for `u` — likely `n` — cannot be independently confirmed without a second dispatch in the same key). Finding another telegram encrypted in Beauregard's December 1862 personal cipher would complete the remaining eight alphabet slots.

## Credits

- **Andrew Beling (`ajbeling`), with AI agents:** Located the unprinted 10 December 1862 cipher telegram in NARA RG 109 Ch. II Vol. 48, performed blind paleographic double-transcription from native-resolution scans, recovered the monoalphabetic substitution key from ciphertext alone, ran statistical controls, and checked *Official Records* (Army Vol. XIV and Navy Vol. 13). No person has independently verified the transcription against the scan yet.
