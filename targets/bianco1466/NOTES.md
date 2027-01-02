# bianco1466: Giovanni Bianco to the Duke of Milan, Lyon, 6 June 1466 (BnF italien 1591, f. 348r-v; catalogue 1321), decoded with the key "cum Johanne Blanco" in Cremona, ms. Albertoni 97

Status: read. 252 of 254 cipher words (99.2%), with the key Andrew Beling matched to the letter (method: read with known key). The text was already known at the time: it is written out on f. 322r of the same volume.
Key state: recovered.

## 26 December 2026: read in full (issue #4046, Davide Caniatti)

Davide Caniatti (AndreottiVIII), with Claude Opus 5.6, read the signs again from the scan before opening the files here, told apart signs that differ by a small dot, loop or cut, and applied the key of Albertoni 97, f. 150v, as described in this folder.
Then the text was found in clear on f. 322r, which corrected three doubtful words (*monsignor de Charloys* twice, for "re Ferdinando", and *siché*).

[Signs](caniatti_f348/transcription.txt) · [first, blind pass](caniatti_f348/transcription_blind.txt) · [19 changes](caniatti_f348/corrections.tsv) · [key](caniatti_f348/key.tsv) · [script](caniatti_f348/decode.py) · [key output](caniatti_f348/decryption.txt) · [Italian](caniatti_f348/reading.md) · [English](caniatti_f348/translation.md) · [f. 322r](caniatti_f348/f322r_transcription.txt)

**What it says.** When the Duke of Milan was freed from his detention at Novalesa, the Duke and Duchess of Savoy meant to seize and ruin Antonio da Romagnano, whose family had helped him; they put it off so as not to give themselves away.
The King of France would like three marriages at one stroke: his daughter to Charolais, Charolais's daughter to the Prince of Piedmont, and Bona of Savoy to the Duke of Milan. The one difficulty is that his daughter is not over six years old.

**What was checked.** The key gives the contributor's text from the 701 signs, line by line, and the letters of the reading are those of the key. The review looked at f. 322r on the scan: it is the text of the two passages. The contributor finds that 250 of 273 words agree
with it; the rest are spellings and three small touches by the writer of the leaf. The signs of f. 348 were not compared one by one. No person has checked the reading, or the age of the hand on f. 322r. That the reading came before the leaf is the contributor's own statement.

**Corrected here.** The earlier summary gave the first marriage to "King Ferdinand" and the last voice to "the Duke of Venice": the signs mean Charolais and the King of France.

The sections below are the record of the work before this reading; the frozen test of 12 December and key version 4 are unchanged.

**Result first.**
- **Registered test.** The frozen test passed, narrowly: Italian word coverage **0.214**, against a maximum of 0.117 for 1,000
  shuffled keys (z = 9.0). The pass mark, written and time-stamped by DigiCert at 01:39:01 GMT on 12 Dec 2026 before any
  decoding, was 0.20 and above every shuffled key.
- **Strict share.** **117 of 240 cipher words (48.8%) read** with the key as transcribed. With ten recurring key corrections
  made after the test from the letter's own context (listed below), 169 of 240 (70.4%); those words count as holes here.
- **Status.** Under the README's 80% bar with workable gaps, so the letter is *decoded, not read*. It builds sentences in places
  (Galeazzo's detention by the Savoyards, Antonio da Romagnano, Madama of Savoy, Madonna Bona, the "three marriages"), but too
  many holes remain. The main obstacle is the key image: DECODE holds only small images of the Cremona manuscript (about 880 px a
  page), at which the small marks that separate homophones are at the limit.

## The documents
- **Letter:** Bibliothèque nationale de France, italien 1591, f. 348r-v (Gallica btv1b100373919, views 358-359; full resolution
  through openapi.bnf.fr). Signed "Johannes Blanchus", dated "Ex Lugduno die vi junii 1466"; address leaf to Galeazzo Maria Sforza,
  Duke of Milan. Clear Italian with two cipher passages: about 12 lines on f. 348r (from "et ad questa parte") and 6 lines on f. 348v
  (from "et doy altri parentadi"), no decipherment between the lines or on the leaf.
- **Key:** Biblioteca Statale di Cremona, ms. Albertoni 97 (spine title "Cifrario diplomatico"), a register of the Milanese ducal
  chancery's cipher keys, 1444-1466, with a contemporary index of correspondents. f. 150v (new foliation): "Mediolani ultimo augusti
  1465. Zifra cum Johanne Blanco ducali cancellario". Images: DECODE record 2853 (the whole volume, PDF page 159, left half) and record
  10067 (the page alone); DECODE lists the volume as keys, "Latin, Italian", 1440-1480, no names.
  - Homophonic alphabet: a-f by an i-stroke with marks, g-o by n with marks, p-z by m with marks; nulls ("Nihil importantes");
    double letters by e-t forms; short words by p-forms; 75 syllables ab-ux written as a, e, c, x and t with marks; a nomenclator of
    about 70 names (Duke of Bourbon, Duke of Nemours, Duke of Brittany, the Bastard of Burgundy, the Bailli of Lyon, the Duchess of
    Savoy, Genoa, Savona, Florentines and so on).
- **Who read them before.** Published first by fofr, *Deciphering Giovanni Bianco's 1466 Lyon cipher*, Zenodo, 17 November 2026
  (https://doi.org/10.5281/zenodo.24317359): all 18 cipher lines, with the key of the same date, 31 August 1465, in Tranchedino's register at
  Vienna (ÖNB Cod. 2398, f. 47r). Our pairing with the Cremona key is of 12 December 2026, as far as our notes show
  without sight of that paper.
  We found it only on 2 January 2027: our search had not covered Zenodo.
  The letter: Mazzatinti's inventory (1887) calls it "in cifre"; catalogue 1321 (vetted 4 Nov 2026) found no
  decipherment. Not checked: Mandrot, *Dépêches des ambassadeurs milanais en France sous Louis XI et François Sforza* IV
  (1465-1466; 1923), and Vincent Ilardi (ed.), *Dispatches with Related Documents of Milanese Ambassadors in France* III
  (11 March - 29 June 1466; tr. Frank J. Fata, DeKalb 1981). Ilardi III covers the date of this letter, so a printed text or
  decipherment of it (from a Milanese copy) is likely enough to need checking; neither volume is online (HathiTrust and the
  Internet Archive hold neither). Lydia Cerioni, *La diplomazia sforzesca ... e i suoi cifrari segreti* II (tavole, 1970),
  which prints Sforza chancery keys of these years, was not compared with f. 150v. The key: DECODE published the images; no transcription of this page and no
  earlier pairing with a letter was found (repository, pull requests, issues, DECODE).

## How it was done, in order (12 Dec 2026, UTC; local log times, the RFC 3161 stamp the only external proof)
1. **Pairing.** The Cremona volume's own index (pp. 8-13 of the PDF) lists "Cu Johe Blanco ducali cancell[ari]o fo 150 a t[ergo]";
   the heading on f. 150v names him and dates the key 31 Aug 1465. Catalogue 1321 is the only open cipher letter of his found.
2. **Letter read blind twice.** The cipher lines were cut into 57 strips at full resolution. Two blind AI helpers (Claude Opus
   5.5), one after the other, each saw only the strips and `NOTATION.md` (`verification/blind_letter/`). After notation equivalences
   882 of 970 aligned tokens agreed (90.9%); 69 difference blocks were settled by shape on enlarged crops by the building agent,
   before any decoding (`verification/settlement/`). Settled: 958 tokens (`transcription_f348.txt`).
3. **Key read twice.** Reader A, the building agent (`verification/key_readings/key_A.tsv`); reader B, a blind AI helper that proved
   it loaded the page by copying the heading ("ultimo augusti 1465 / Zifra cum Johanne Blanco ducali canc.") (`key_B.tsv`). 61 of
   126 alphabet and syllable cells agreed exactly; most differences were small tail marks the image cannot settle. Settled on the
   image into `key_albertoni97_f150v.tsv` (our transcription of the DECODE key).
4. **01:39:01 GMT: plan frozen and stamped** (`verification/freeze/`: `PROTOCOL.md`, `MANIFEST.txt`, DigiCert `.tsr`). Exposure before
   the freeze is stated there: the builder read the key and settled both transcriptions; only shuffled-key calibration and a count of
   unparsed signs were run.
5. **Run once:** 0.214 against shuffled maximum 0.117 (`verification/freeze/RESULT.txt`). Pass.
6. **After the test** (not part of the test): decoded text read by the builder; ten values that recur and are wrong in context were
   corrected (`verification/v3/key_v3.tsv`, coverage 0.277): es = `e 4` and eg = `e t` (as reader B read them); or also `x~ 4`;
   os = `x=` and of = `x {div}` (swapped); us = `t=`; v also `m {dot-dash}`; `p 4` = que (the key's header word was read "perche");
   `p__` = per (not in the key readings); and, read but not yet entered, `r 4` = in, `a'` = al, `x',` = ot.
7. **Reading** (`reading_f348.txt`, one reader, the builder): 240 cipher words; 117 read with the frozen key, 52 more with the
   corrections, 71 holes or one-off emendations. English in `f348_en.md`.

## What the readable parts say (read vs inferred)
- Read: "che la signoria vostra fo liberata dela detentione"; "ser antonio da romagnano" (twice); "madama de [Savoia]"; "[havessero]
  [ordinata] la vostra detentione"; "dicta deliberation"; "piu e da dubitare che ad [questo] [parlamento] non [gli] trovino
  [qualche] [altra] rogna"; "dela iniuria"; "cioe dare la [figlia] de la excellentia sua ad re ferdinando"; "dicta madona bona ad la
  signoria vostra"; "faria ... tutti [questi] tre parentadi"; "[queste] tre [potentie] insieme"; "del [suo] [matrimonio]".
- Inferred: the "detention" is Galeazzo Maria's hold-up by Savoyard partisans in March 1466 on his way home from France (the place
  decodes "danovaresa", probably Novalesa); Antonio da Romagnano is the Savoyard chancellor; "la excellentia sua" in the marriage
  passage is probably the Duke of Savoy. The three marriages tie to the clear text before the cipher on f. 348v ("doy altri
  parentadi"), which supports the decode.

## Rules of the key, as used
- Greedy longest match of key signs (up to three tokens) over the settled token stream; a look-alike tail token (`{dot-dash}`,
  `{div}`, `:`; `4`, `t`) may stand for another, flagged doubtful; leftover dots, colons and dashes are separators; plain `p`
  decodes as qua although que and non may share it (first entry wins). Details: `verification/freeze/PROTOCOL.md`.

## A decipherment in the same volume, f. 322r (issue #4046, 25 Dec 2026)

Davide Caniatti (AndreottiVIII) found that the two cipher passages are written out in clear on f. 322r of italien 1591 ([Gallica view 332](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b100373919/f332/full/max/0/default.jpg)). The review looked at the leaf. It begins *Io dubito che non intervenga qualche cosa sinistra*, tells of Antonio da Romagnano and the three marriages, and ends with the *matrimonio* and a closing phrase. The hand looks of the time; no expert has judged it. The leaf has no date and no signature.

So the text was known when the letter arrived, and the leaf can be used to correct the key. The decode in this folder was made without it and is unchanged.

## Transcription doubts

By the contributor (issue #4046); the review did not compare the signs one by one. All 19 changes after the blind pass are in `caniatti_f348/corrections.tsv`.

- *miser* (f. 348r, cipher line A03) - read: r", first r~; checked: image, decode, f. 322r (which has only ".d."); open
- *voluneri* (f. 348v, B02) - read: as the signs stand; checked: image, decode, f. 322r (*volenteri*); a slip in the cipher
- *siché* (f. 348r, A09) - read: p_', first p_; checked: image, decode, f. 322r (*Siche*); settled by the clear text

## Remaining gaps

- *miser* (f. 348r, line 4): the sign can be om or og - blocker: illegible
- *voluneri*, for *volunteri*: a slip in the cipher; f. 322r has *volenteri* - blocker: illegible
- a printed text is not excluded: Ilardi, *Dispatches* III (11 March - 29 June 1466) and Mandrot IV not seen - blocker: needs-physical-access

## Remaining gaps before 26 December 2026 (record)
- 26 signs the settled key does not contain (`c~` 5, `c',` 5, `r 4`/`r` 3, `p__` 3, `e_` 2, `e,` 2, and single others) - blocker: workable (a better image of the key page)
- about 45 hole words whose signs decode to letters that do not make the word (homophone cells misread at the key's resolution) - blocker: workable
- ten recurring key values corrected from context after the test (step 6); not counted - blocker: workable (check on a better image of f. 150v)
- the key's word row (qua, que, qui, non, per ...) and part of the nomenclator are faint at this resolution - blocker: workable
- printed decipherment not excluded: Ilardi, *Dispatches* III (11 March - 29 June 1466) and Mandrot IV not seen - blocker: needs-physical-access

## Escalation

- [x] siblings: no other cipher letter of his found on ff. 316-365 (small images)
- [x] clear-pages: f. 322r has the text in clear
- [x] known-keys: Albertoni 97, f. 150v
- [x] print: Mandrot I-III and Gingins searched by the contributor; Ilardi III and Mandrot IV not seen
- [x] key-rebuild: 103 signs, all with a value or an end mark
- [x] retry: signs read again with finer distinctions (issue #4046)

## Escalation before 26 December 2026 (record)
- [x] siblings: Bianco's other keys in the same register (f. 91 "Zifra ... Jo. Blanchi cum Rege Ferdinando", earlier) not tried; no other cipher letter of his found
- [x] clear-pages: the clear text of f. 348r-v read and used only as context
- [x] known-keys: the 1465 key for Bianco in Albertoni 97 applied (this target)
- [ ] print: Ilardi, *Dispatches* III (covers 6 June 1466) and Mandrot IV not checked; Cerioni 1970 II (keys) not compared
- [ ] key-rebuild: a better image of f. 150v (Biblioteca Statale di Cremona) or a corrected key from the letter's context
- [ ] retry

## Credits
- The Milanese ducal chancery, which wrote the key register (Albertoni 97) and kept the letter.
- DECODE (de-crypt.org; Beáta Megyesi and the DECODE team), which photographed Albertoni 97 and published it as records 2853 and 9678-10169.
- Mazzatinti (1887) and the repository's catalogue 1321 (vetting of 4 Nov 2026), which located and described the letter.
- Andrew Beling (ajbeling), with AI agents (Claude Opus 5.5): pairing, transcriptions, frozen test, decode and partial reading.

## 21 Dec 2026 update (v4 refinements, full-resolution visual checks, and ff. 131-133 check)
Work by Jakub Frąckiewicz (`kubafracek`) with Gemini Helium High (orchestrated by Gemini Neon). All prior files and `ajbeling`'s
DigiCert-stamped frozen verification protocol (`verification/freeze/`) remain untouched; new material lives under `verification/v4/`,
`decryption_f348_v4.txt`, `reading_f348_v4.txt`, `f348_en_v4.md`, and `WORKLOG.md`.

### Negative check: BnF italien 1591 ff. 131-135
- Gallica `btv1b100373919` views 136-143 (`ff. 131-135`, including the 1465 key sheets on ff. 131-133) were inspected visually.
  All five are **different keys** and do not apply to Bianco's f. 348r-v letter:
  - f. 131 (`view 138`) & f. 132 (`view 139`): `adi xx augti 1465. Zifra cum quodam amico` (clean copy on f. 132).
  - f. 133 (`view 140`): distinct key with grid nomenclator.
  - f. 134 (`view 141`): `Cum Cristoforo Sagramoro`.
  - f. 135 (`view 142`): `cu Nicolao de Secco Regio secretario`.

### Full-resolution Gallica visual checks and `key_v4.tsv`
Re-inspected 2x-3x zoomed crops from full-resolution Gallica IIIF scans of `btv1b100373919`:
- `f. 348r` (view 358, 3869x2724): https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b100373919/f358/full/max/0/default.jpg
- `f. 348v` (view 359, 3877x2716): https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b100373919/f359/full/max/0/default.jpg
- Reuse terms: Bibliothèque nationale de France / Gallica public-domain heritage scans (non-commercial research and educational reuse;
  no large scans committed to this repository).

Nine key updates (three of them resting on one place, provisional) added in `verification/v4/key_v4.tsv` (building on `verification/v3/key_v3.tsv`, replayed
deterministically by `verification/v4/decode_v4.py` -> `decryption_f348_v4.txt`):
1. `n {dot-dash}` = `l` (all 16 fuzzy tail matches resolved).
2. `r 4` = `in` (3/3: `intervenga`, `sinistra`, `principe`).
3. `a' 4` = `as` (replaces `ap`: `cosa sinistra`, `casa sua` x2, `passa`, `astar`; +0.0078 on frozen `lex_italian.txt`).
4. `t' 4` = `un` (replaces `uq`: `una difficulta`, `uno trato` x2).
5. `c' t` = `im` (replaces `il`: `imediate`, `matrimonio`; consistent with `key_B.tsv` noting `c" t?|c' t` for `im`; +0.0098).
6. `e_` = `et` (`R04_3` `getare`, `V06_1` `aptar etanto`; +0.0038; note `V06_1` visually shows `e^_` with both bars, which leaves
   `e_` itself in one place, `R04_3`: **provisional**).
7. `c~` = `od` (`tutode`, `inlo`, `essoduca`, `daegsoda`; +0.0090).
8. `x' t` = `od` (`R01_2` `iodubito`; +0.0039). **One place, provisional.**
9. `e t {div}` = `ll` (`V01_2` `quella`). **One place, provisional.**

### Measured on the same letter the values were fitted to (not an independent test)
The v4 values were chosen from this letter's own words and measured on this letter: the rise shows a better fit, not an independent
confirmation (review of PR #2992, 21 Dec 2026). Strict share, with corrected words as holes: 116 of 247 words, 47.0%.

| Version | Fixed frozen `lex_italian.txt` cov. | Unparsed holes | Fuzzy matches | `_check_reading.py` clean_share (hole_rate) |
|---|---|---|---|---|
| `key_settled` (frozen, 12 Dec) | 0.2141 | 26 | 36 | 0.429 (0.162) |
| `key_v3` (ajbeling, 12 Dec) | 0.2772 | 23 | 21 | 0.607 (0.116) |
| `key_v4` (this update, 21 Dec) | **0.3198** | **13** | **0** | **0.724** (0.068; `coverage=0.801`) |

`reading_f348_v4.txt` word count: 116 plain (frozen key, 47.0%) + 87 `~` (`v3`/`v4` recurring corrections or visual re-read) + 44 `?`
(unresolved holes / single-occurrence signs / one-off emendations) = 247 cipher words (**203/247 = 82.2%** with `v3+v4` corrections).

## Earlier doubts (record, before 26 December 2026)
- `V06_1`: transcribed `e_` in `transcription_f348.txt`; full-res crop `btv1b100373919` view 359 clearly shows both overbar and underbar (`e^_` = `et`).
- `R05_1`: `x^,` in `adf<x^,>o` shows `x^` (`oc`) with a dot/smudge, consistent with `ad foco et fiama`.
- `R12_2`: `x~?` in `arogagnano` matches `x"` (`om`) in `R02_2`'s `romagnano`.
- `V05_1`: `c 4` in `figlia` (`afinl*ia`) resembles a straight upright `t` (`c t` = `ig`), consistent with `figlia`, `ligare` (`V03_2`), and `consilio` (`R05_3`).
- `V05_2`: `. o', .` shows a clear dot below and flanking dots; any dot above is faint/uncertain. Kept `re ferdinando` from `key_B.tsv` and context.
- `R06_2` and `V05_1`: `o/` (diagonal-slashed `o`) is visually unmistakable on both leaves (`dux Venetorum` in `key_B.tsv`). Historical caution: in June 1466 Doge Cristoforo Moro had no known unmarried daughter under six years old (`non passa sex anni`), so the nomenclator assignment of `o/` should be re-checked on a high-resolution image of Cremona ms. Albertoni 97 f. 150v (not altered in the decode).
- `x',` reads as both `ol` (`foliberata`, `volentieri`, `sola`, `picola`) and `ot` (`potinano`, `tempo`, `uno trato`, `potentie`, `tanto`); dot position vs tail dot cannot be reliably separated in `transcription_f348.txt` and remains noted rather than split post hoc.
- `a'` similarly reads as `ag` (`romagnano` x2) and `al` (`deliberarono`, `altro`, `la hora`, `la vostra`, `altra`, `liberatione`, `al principe`).
- **Remaining opaque passage:** `R05_1-2` (`ogiisvaboga iaagtrodiso`) and the single-occurrence signs `e,` (2), `m~/` (1), `n,` (1), `x^,` (1), `{div}` (2), `a^'` (1), `c',` (5).

## Prior art status
- Checked: `targets/bianco1466` (this repository), `catalogue 1321`, Gallica `btv1b100373919` ff. 131-135 & f. 348r-v, local `HistoricalCiphers` archive (no Albertoni 97 f. 150v or Cerioni 1970 II copy).
- Still unchecked (physical/login blockers): Ilardi, *Dispatches* III (1981), Mandrot IV (1923), Cerioni 1970 II, and higher-resolution image of Cremona ms. Albertoni 97 f. 150v (DECODE R2853/R10067).

Status remains honestly **`decoded, not read`** (`class: "not read"`) pending a higher-resolution key image and prior-art verification.
