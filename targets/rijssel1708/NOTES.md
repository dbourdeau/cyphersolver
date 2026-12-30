# Dutch Field Deputies at the Siege of Lille (Rijssel), October-November 1708: two dispatches in a reverse-alphabetical numerical nomenclator

Status: already solved (contemporary decipherment worksheet for 16 October 1708, a clear draft minute of 16 October 1708, and a contemporary 3rd-person secret-resolution summary of 17 November 1708 survive in the States General archives; the 1708 keybook itself is absent and is reconstructed here as a 207-entry key, validated blind across the two dispatches and by permutation controls).

**Result.** During the Allied siege of the Citadel of Lille (*Rijssel*) in October-November 1708, the States General at The Hague and its Field Deputies (*Gedeputeerden te velde*) at Lille corresponded in a numerical homophonic nomenclator whose word list runs in **reverse alphabetical order** (`992 aen` down to `231 wij`). Nationaal Archief, The Hague, 1.01.02 (Staten-Generaal), [inv. 9190](https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/9190) preserves two enciphered records in this key: a States General extract resolution of 16 October 1708 signed by Griffier François Fagel (scans 0843 right – 0844 left, accompanied by a contemporary decipherment worksheet on scans 0844 right – 0845 left) and a bare cipher dispatch from the six Field Deputies at Lille dated 10 November 1708 (scans 0924 right – 0925 left, with no worksheet or clear text in the volume). Supporting clear records in the same archive — the clear draft minute of 16 October 1708 ([inv. 683](https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/683), scan 0160) and the secret-resolution summary of 17 November 1708 ([inv. 4172](https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/4172), scan 0050) — confirm the reconstructed 207-entry key (`key.tsv`, covering 207 of 210 distinct legible codes), correct five errors on the 1708 decipherment worksheet, and leave every remaining gap honestly accounted for (`decode.py --check`, `count.py --check`, `control.py`, and `docs/_replay.py rijssel1708 --check`).

| document | scans (cipher) | code groups | words from key | what it says |
|---|---|---:|---:|---|
| The Hague, 16 Oct 1708 (No. 243) | 0843R-0844L | 206 | 81 of 85 (0.953) | Brigadier Vegelin warns from Sluis that French troops near Bruges and Ghent have stripped Flanders and raided Aardenburg; orders Lt.-Col. Bringes at Antwerp to send a battalion to Hulster Ambacht and directs Marlborough, Ouwerkerk, and the Field Deputies to secure Flanders |
| Lille (Rijssel), 10 Nov 1708 (No. 268) | 0924R-0925L | 170 | 67 of 75 (0.893) | Field Deputies report sap work against the Citadel of Lille and precautions to secure grain for troop subsistence: moving 12,000 sacks of grain from Antwerp to Vlissingen and requesting convoy and transport ships be held ready at Vlissingen |
| **both** | **4 pages** | **376** | **148 of 160 (0.925)** (a second count with the minute, 152 of 160, is not established: see below) | |

Every clerk slip, unvalued code (`59`, `794`, `831`), and binding-gutter truncation (`?1`-`?4` on scan 0925 left) is bracketed in `*_reading.md` and counted strictly as a hole in `count.py`. Three additional counts clarify the boundaries:
- **Externally-attested values only (excluding 3 unattested opening-clause values):** Three single-occurrence entries in `key.tsv` (`330 = tot het`, `8 = u`, `21 = b`) appear only inside the unrecorded opening clause of 10 November 1708 (`0924R.01-02`) without an external plaintext witness. Excluding them removes 3 words (`tot`, `het`, `subsistentie`), giving **64 of 75 (0.853)** on `1708nov10` and **145 of 160 (0.906)** combined.
- **Contemporary clear-draft count on 16 October 1708:** `inv. 683` scan `0160` preserves a contemporary clear draft confirming all four slip words (`Vlaenderen`, `aengescreven`, `ambagt`, `werden`), which yields **85 of 85 (1.000)** with the clear draft beside the stricter **81 of 85 (0.953)** key-alone count reported above. For 10 November 1708, `inv. 4172` scan `0050` is only a 3rd-person summary (not a clear copy of the letter), so strict hole counting (**67 of 75 = 0.893**, `read in part`) is required and applied.
- **Second count with the minute, not established (30 Dec 2026):** the published share read stays the count by the key alone, **148 of 160 (0.925)**. A second count, **152 of 160 (0.950)**, takes the four slips of 16 October as given by the clear draft minute of the same resolution (inv. 683), under a clerk's-slip-counts-as-read reading of PR #4889. It has no word to spare: one more hole brings it under 0.95. The minute is a draft, not a word-for-word copy; apart from spelling and abbreviation it differs from the letter at three places in the cipher passages (*al te seer* for *altemael*, *soude mogen vereysschen* for *soude vereyschen*, *soo veel* for *soowel*), where the key's words are kept. Whether a draft counts as a clear copy is for the maintainers. See the blind reading just below, and `minute_count.py` / `minute_count.txt`.
- **Blind reading of the minute (30 Dec 2026):** cropped words of inv. 683 scan 0160 were read by a new model reader, rule hashed before, with 10 witnesses (9 of 10 within one letter). At the four places of the slips: *ambagt* (Ambaght) and *aengescreven* are confirmed to one letter; *Vlaenderen* and *werden* are undecided (two letters off), because the final *-en* is an abbreviation loop and the reader read letters there. So the margin-free 152 of 160 is not established by this reading, and the line above that says the draft *confirms all four slip words* rests on the transcription in this folder, not on this reading. The minute is a draft, not a word-for-word copy; whether it counts as a clear copy is for the maintainers. The published share read, fraction_read and the read shares are unchanged.
- **Reconciliation with `docs/_replay.py`:** Both documents reproduce under `docs/_replay.py` with zero unmarked departures, zero dropped words, and zero added words (`150/156 = 96.2%` exact words plus `5` open-code units; `363/368 = 98.6%` exact units). `count.py` reports a stricter `148/160 (0.925)` because it counts `amba[g]t` (extra `112 = t`, absorbed as a marked deletion by `_replay.py`) and `g[...]` (split by `_replay.py` into exact `g` plus open code `{?3}`) as full word holes.

## How the cipher works

The 1708 Field Deputies cipher is a numerical homophonic nomenclator in four structural ranges, without word division:

| series | notation | entries in `key.tsv` | structure |
|---|---|---:|---|
| 1. Letter alphabet | plain `1`-`200` | 128 | Static randomized homophonic substitution covering `a`-`z` plus `ij` (`18`, `137`). High-frequency Dutch letters carry many homophones (e.g. `e` has 16, `n` has 14, `o` has 11). No table switches occur across the two documents. |
| 2. Descending numerals | plain `203`-`223` | 3 | Descending numeral block below the word list: `223 een`, `221 twee`, `203 twaelf`. |
| 3. Reverse-alphabetical word/syllable list | plain `231`-`992` | 68 | One-part **reverse-alphabetical** 18th-century Dutch word and syllable list (`992 aen` down to `231 wij`; past participle `597 gekomen` filed under stem `K` beside `603 konnen`). Common function words carry adjacent homophones (`345/344/343 te`, `317/316/315 van`, `516/515 naer`, `760/759 en`, `828/827 dat`, `826/824 de`, `822/821 den`, `820/819 der`), with compounds placed immediately below their base word (`631 in` / `630 inde`, `525 mogen` / `523 mogen werden`, `315-317 van` / `313 vande`, `333 tot` / `330 tot het`). Pairwise reverse-alphabetical concordance is 0.9960 (2,257 of 2,266 pairs; null mean 0.4996, z = +11.98, p < 0.002). Many entries also act as syllables inside spelled words (`340 ten`, `477 om`, `631 in`, `757 ende`, `819/820 der`, `821 den`). |
| 4. Geographical, actor, and supplementary codes | overbar `_358`-`_554` (16 Oct); unmarked `371`, `447`, `543`, `985` (10 Nov) | 8 | Places, institutional titles, and large quantities outside the reverse-alphabetical word sequence: `_358 Hulst`, `_427` and `_554 Vlaenderen`, `_543 Antwerpen` on 16 October. The Lille clerk on 10 November omitted all overbars, writing plain `543 Antwerpen`, `371 Vlissingen`, `447 U Ho:Mo:`, and `985 duijsent`. |

Worked line, 16 October 1708, scan 0844 left, line 3 (`1708oct16_transcription.txt`):

    377.     196. 290.  382.  631. 164. 81. 344. 791.  827. 369.    788.       614.
    sodanig  e    voor  sien  in   g    e   te   doen  dat  soowel  doenlijck  is

    ... sodanige voorsieninge te doen dat soowel doenlijck is ...

## Where the cipher differs from the contemporary records

Comparing the enciphered manuscripts (`inv. 9190`) against the contemporary decipherment worksheet (`0844R-0845L`), the clear draft minute (`inv. 683 scan 0160`), and the 17 November secret-resolution summary (`inv. 4172 scan 0050`) recovers one unrecorded cipher clause and resolves five errors made by the 1708 deciphering clerk:

- **Opening clause of 10 November 1708 (`0924R.01-02`) recovered from the cipher alone:** The 17 November secret-resolution summary in `inv. 4172` begins *"en onder anderen dat goedgevonden hadden om twaelf duijsent sacken granen..."*, completely omitting the opening enciphered clause. The reconstructed key decodes `330 686 317 707 333 6 8 21 25 13 65 16 7 14 52 20 10 313 324 760 686 231` directly as *"tot het hebben van graenen tot subsistentie vande troupes en hebben wij [...]"* ("to secure grain for the subsistence of the troops, and we have [...]").
- **Five 1708 worksheet errors corrected on 16 October 1708:**
  1. `200 = n` (worksheet `0844R` wrote `d` in *Lieutenadt*; `1708nov10` `166 195 200 186 191 131 = convoy` and *Lieutenant* both establish `200 = n`).
  2. `88 = v` (worksheet `0844R` wrote `t` in *reverteren*; `inv. 683` and Dutch *reverteren* establish `88 = v`).
  3. `_358 = Hulst` (worksheet `0844R` missed the overbar on `0843R.10` and looked up plain `358 = Staeten`; `inv. 683` reads *naer Hulster ambagt*).
  4. `836 = daer` (worksheet `0845L` wrote only `d`; `inv. 683` reads *daer het de nood soude mogen vereysschen*, matching the reverse-alphabetical slot between `859 collonel` and `830 daervan`).
  5. `363 = soude` (worksheet `0845L` misread `363` on `0844L.01` as `360 = Stad`; `0844L.01` plainly shows `363`, matching `inv. 683` *soude* and the reverse-alphabetical slot between `369 soowel` and plain `358 staeten`).
- **Gutter-hidden codes restored from `0843R-0844L`:** On the worksheet (`0844R-0845L`), the binding fold hides the leading `1` of `120 = b` (which frees `20 = i`, confirmed twice in `subsistentie` and `voorsieninge`) and obscures `127 = p` (*plaetsen*) and `424 = regimenten`, all three of which are plainly legible on `0843R-0844L`.
- **Encipherer slips preserved in `1708oct16` and `1708nov10`:** Four words carry slips in 16 October (`0843R.04-05` `750 esquadrons` written for `150 = l` and `a` omitted in `[Vlaenderen]`; `0843R.08` `170 = b` for `166 = c` in `aenges[c]reven`; `0843R.10` extra `112 = t` in `amba[g]t`; `0844L.01` `245 = werd` lacking `-en` in `werd[en]`) and one word carries two letter slips in 10 November (`v[e]rsoeck[e]n`: `0924R.09` `101 = c` for `102 = e` and `0924R.10` `166 = c` for `196 = e`). All five affected words (six individual clerk slips) are catalogued in `slips.tsv` and counted strictly as one hole per word.

## Blind held-out validation and controls

Before opening the 17 November secret-resolution summary (`inv. 4172 scan 0050`), a 145-entry training key (`key_train.tsv`) was frozen strictly from the 16 October 1708 document (retaining the worksheet's `200 = d`). `control.py` evaluates `key_train.tsv` blind on the unseen 10 November 1708 dispatch against 500 seeded random permutations (seed `17081110`, `control_results.txt`):

| control test | real score | shuffled null (500 trials: mean / sd / max) | z-score | p-value |
|---|---:|---|---:|---:|
| Blind word-code ordered LCS (`key_train.tsv` -> 10 Nov vs 17 Nov summary) | 22 / 28 | 6.05 / 1.64 / 12 | +9.73 | < 0.0020 |
| Blind letter accuracy (`key_train.tsv` -> 12 summary-attested words in 10 Nov) | 45 / 48 (93.8%) | 5.29 / 2.93 / 16 | +13.58 | < 0.0020 |
| Reverse-alphabetical concordance (`key_train.tsv`, 53 word codes) | 0.9971 (1,365 / 1,369) | 0.5012 / 0.0461 / 0.6633 | +10.75 | < 0.0020 |
| Reverse-alphabetical concordance (`key.tsv`, 68 word codes) | 0.9960 (2,257 / 2,266) | 0.4996 / 0.0414 / 0.6174 | +11.98 | < 0.0020 |

All four controls achieve `0 / 500` random trials reaching the real score (`p < 0.0020`). The only three blind letter mismatches out of 48 held-out positions are the two clerk slips `101 = c` and `166 = c` in `v[e]rsoeck[e]n` and the worksheet clerk's typo `200 = d` in `Lieutenadt` (which `convoy` proves is `200 = n`).

## What was happening

In October-November 1708, during the War of the Spanish Succession, the Allied army under the Duke of Marlborough, Prince Eugene of Savoy, and Dutch Field Marshal Hendrik van Nassau-Ouwerkerk (who died in camp on 18 October 1708, two days after the States General resolution of 16 October) had forced the town of Lille (*Rijssel*) to capitulate on 22 October and was pressing the siege of its formidable Vauban citadel held by Marshal Boufflers (which fell on 9 December 1708). Because the Duke of Vendôme's French army held Ghent and Bruges and cut the Allied overland supply corridor along the Scheldt and Lys, French cavalry raided Dutch Flanders around Sluis and Aardenburg to seize grain and forage (the subject of Brigadier Vegelin's alarm of 13 October and the States General's orders of 16 October). By 10 November, the six Dutch Field Deputies at Lille — Ferdinand van Collen, G. van Rossem tot Hardenbroek, Sicco van Goslinga, Count van Rechteren, B. J. van Welvelde, and Adriaan van Borssele tot Geldermalsen — reported sap work advancing against the citadel's counterscarp while secretly arranging to shift 12,000 sacks of grain by water from Antwerp to Vlissingen and begging the States General to keep convoy and transport ships standing ready at Vlissingen.

## Source

Nationaal Archief, The Hague, 1.01.02 (Archief van de Staten-Generaal, 1550-1796), open public-domain scans (no images are included here; SHA-256 hashes of all 7 referenced scans are recorded in `sources.tsv` and `SHA256SUMS.txt`):

| document | archive reference | scans | role |
|---|---|---|---|
| 16 Oct 1708 (No. 243) | [1.01.02 inv. 9190](https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/9190) | 0843R-0844L | enciphered extract resolution (signed F. Fagel) |
| 16 Oct 1708 worksheet | [1.01.02 inv. 9190](https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/9190) | 0844R-0845L | contemporary interlinear decipherment worksheet |
| 16 Oct 1708 clear draft | [1.01.02 inv. 683](https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/683) | 0160R | contemporary clear draft minute of the resolution |
| 10 Nov 1708 (No. 268) | [1.01.02 inv. 9190](https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/9190) | 0924R-0925L | bare enciphered dispatch from the Field Deputies at Lille |
| 17 Nov 1708 summary | [1.01.02 inv. 4172](https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/4172) | 0050R | contemporary 3rd-person secret-resolution summary |

## Who deciphered it before

- **The Field Deputies' / States General chancery (1708):** contemporary decipherment worksheet for 16 October 1708 (`inv. 9190 scans 0844R-0845L`), clear draft minute (`inv. 683 scan 0160`), and 3rd-person secret-resolution summary of 10 November 1708 (`inv. 4172 scan 0050`).
- No surviving 1708 keybook, printed edition of these two enciphered dispatches, or modern reconstruction of the key was found in a short web search.

## Transcription doubts

- **16 October 1708, scan 0843 right, line 3:** Between `257` (*was*) and `827` (*dat*), two written numbers (the first resembling `499`) were heavily crossed out and blotted by the 1708 clerk; these cancelled figures are excluded from the token count.
- **10 November 1708, scan 0924 right, line 1 (`330`):** `330` opens the unrecorded first cipher clause (`330 686 317 707 333 subsistentie`). It sits directly below `333 = tot` in the reverse-alphabetical list, mirroring the compound pairs `631 in / 630 inde`, `525 mogen / 523 mogen werden`, and `315-317 van / 313 vande`, and is therefore valued `tot het` (*tot het hebben van graenen*); a second plain homophone `tot` cannot be ruled out without the keybook.
- **10 November 1708, scan 0924 right, final `1` vs `2` and doubtful digits (`4`, `61`, `81`, `794`, `101`, `187`):** Native-resolution manuscript crops show that the Lille clerk writes final `1` as a slanted downstroke ending in a flat horizontal right foot (`L`-shape, zero top arch), contrasting with his distinct rounded upper arch on final `2` (e.g., `42`, `72`, `102` on `0924R.11`, `392`, `162`, and `82` on `0925L.02`). Enlarged native crops confirm: line 3 token 4 is `4` (`o` in `goedgevonden`), not `7`; line 6 token 5 is `61` (`o` in `overvoeren`, matching `61 = o` in `key_train.tsv`), not `62`; line 8 token 9 is `81` (`e` in `bedienen`, matching `81 = e` in `key_train.tsv`), not `82` (whereas `0925L.02` token 4 shows a curved `2`, retaining `82 = e` once in `vee[r]dige`); line 9 token 4 is `794` (with the sweeping top bar and descender of `7`, matching `791` and `798`), not `194`; line 9 token 6 is `101` (`c`, matching the `L`-shaped `1` in `71` two tokens away and unlike the curved `2` in `102` on `0924R.11` and `0925L.02`), yielding `vcrsoeckcn` (`v[e]rsoeck[e]n`, two clerk slips in one word); and line 14 token 7 is `187` (`a` in `transport`), not `185`.
- **10 November 1708, scan 0924 right, lines 9-10 (`v[e]rsoeck[e]n`):** Six single-occurrence letter codes (`55 r`, `71 s`, `95 o`, `108 c`, `70 k`, `106 n`) are attested only inside this word, anchored by training codes `26 v` and `74 e` and the 17 November summary (*versoeckende*); both `101` (`c` for `102 = e` on `0924R.09`) and `166` (`c` for `196 = e` on `0924R.10`) are clerk slips, and the word is counted strictly as a hole.
- **10 November 1708, scan 0925 left, lines 1-4 right margin (`?1`-`?4`):** Tight volume binding crops the final token on four consecutive lines, leaving only leading digits visible (`?1 = 1..` in `vee[r]dige`, `?2 = 6..` in `geho[u]den`, `?3 = 6..` after `630 64 59`, and `?4 = 6..` before `bedienen`, contextually `603 konnen`). None of `?1`-`?4` or `59` is assigned in `key.tsv`; all four affected words are counted as holes.

## What was checked

- Both enciphered texts, the 16 October worksheet, the 16 October clear draft (`inv. 683`), and the 17 November secret-resolution summary (`inv. 4172`) were transcribed from high-resolution Nationaal Archief scans.
- `key_train.tsv` was frozen strictly from 16 October 1708 before consulting `inv. 4172 scan 0050`, and tested blind on 10 November 1708 with 500 seeded permutations (`control.py`).
- Every doubtful digit, overbar, clerk slip, and gutter edge was re-checked on enlarged manuscript crops.
- `decode.py --check`, `count.py --check`, `control.py`, and `docs/_replay.py rijssel1708 --check` all pass with zero silent departures and zero dropped words.
- No person has checked the transcriptions or readings against the scans.

## Remaining gaps

- 4 right-margin code groups on 10 November 1708 (scan 0925 left, lines 1-4: `?1` in `vee[r]dige`, `?2` in `geho[u]den`, `?3` in `g[...]`, and `?4` before `bedienen`) cropped by the tight volume binding - blocker: illegible; an unbound or flatter archival photograph of `NL-HaNA 1.01.02 inv. 9190` scan 0925 left would expose the cut digits.
- 3 legible unvalued codes in 10 November 1708: `831` (twice, on 0924R.03 and 0924R.10, strictly between `836 daer` and `830 daervan`), `794` (0924R.09, strictly between `798 die` and `791 doen`), and `59` (0925L.03, immediately before gutter-cut `?3`) - blocker: open-codes; omitted or paraphrased in the 17 November summary (`inv. 4172`) and unconfirmable without the 1708 Field Deputies keybook or another enciphered dispatch using the same key.
- 5 bracketed words affected by 1708 encipherer slips (4 in 16 October 1708 and 1 in 10 November 1708 — `v[e]rsoeck[e]n`, containing two letter slips `101 = c` and `166 = c` — catalogued in `slips.tsv`) - blocker: open-codes; the written figures are plain on the scans, so the intended wording comes from context and the contemporary archival records.
