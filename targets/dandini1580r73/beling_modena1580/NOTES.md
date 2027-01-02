# Cardinal Tolomeo Gallio to Mgr Anselmo Dandini, Rome, 4 April 1580 (Modena, Biblioteca Estense, Autografoteca Campori, Lettera G, Giovio, Paolo [misfiled], cc. 3–8)

Addition to `targets/dandini1580r73/` under the one-folder-per-key rule. This Modena archival witness — filed in the Raccolta Campori under Bishop Paolo Giovio (1483–1552) rather than Cardinal Tolomeo Gallio — preserves an earlier (4 April 1580) Papal cipher enclosure in the exact same homophonic nomenclator key as George Lasry's `dandini1580r73` key (`D3190`, Vatican ASV Segreteria di Stato, Francia 283C, ff. 89r–90r, 8 August 1580), together with its complete contemporary clerk's decipherment (`c. 5r`).

## What this addition establishes

1. **New archival cipher witness (4 months earlier than R73):** `c. 7r` holds 374 cipher tokens (plus a 4-token closing pad `12 36 32 42 = gpsb`), 113 cipher words in 16 cipher runs woven into a 22-line Italian dispatch. No earlier cryptologic study or database entry was found for this Modena copy (Ivan Cloulas, *Correspondance du nonce en France Anselmo Dandino (1578–1581)*, Acta Nuntiaturae Gallicae VIII, 1970, calendars Vatican copies of Dandini's correspondence; that volume was not consulted here).
2. **Closes an open nomenclator gap in `dandini1580r73`:** `466+ = perche` (`per che`). On Modena `c. 7r` L04, `... 32 36 18 22 16 18 40 52 18 44 466+ 124+ 200+ puo et non vuole` aligns word for word with `c. 5r` *"spendere et per che S.S.tà non può et non vuole"*. Applied back to Vatican R73 (`targets/dandini1580r73/texts/R73_reading.md`, f. 89r), `466^` reads directly in context: *"...o pur [...] ne teneva ordine da S.S. **perche** in questo caso solamente N.S. si moverebe ad abraciar la pratica"*.
3. **Confirms two title corrections to `D3190`:** `144+ = N.S.` (*Nostro Signore*, L03, L11, L15; Lasry's `D3190` listed `M.S.`) and `824+ = V.S.` (*Vostra Signoria*, L09, L12; `D3190` listed `822+ = V.S.` and `824+ = N.S.`). Both agree with the contemporary clear copy on Vatican f. 91 noted in `targets/dandini1580r73/NOTES.md`.
4. **Four newly attested nomenclator codes:** `400 = Scotia` (L02, plain three-digit code), `844+ = denaro` (L05), `888+ = havendo` (L11, `888+ 22 18 = havendone`), and `344. = ugonotti` (L19, three-digit `344` with an overdot above `3`, distinguishing it from `344+ = re` on L09).

## How the cipher works

The system is a contiguous numerical homophonic nomenclator without word divisions:
- **Two-digit even-ending codes** (`12` through `92`, second digit always even) encode single Italian letters, with two homophones for each vowel (`a = 50, 92`; `e = 18, 52`; `i = 26, 62`; `o = 34, 72`; `u/v = 46, 82`) and one code per consonant (`b=42, c=14, d=16, f=20, g=12, h=24, l=28, m=30, n=22, p=36, r=40, s=32, t=44, z=48`). Double consonants are written single (`fata`, `confesore`, `oficio`, `colegi`).
- **Three-digit codes** represent common words, titles, and proper names: most carry a trailing cross or slash (`124+ = S.S.`, `144+ = N.S.`, `224+ = S.M.ta`, `266+ = che`, `344+ = re`, `366+ = per`, `388+ = quello`, `466+ = perche`, `824+ = V.S.`, `844+ = denaro`, `888+ = havendo`, `988+ = essere`), while proper names/factions appear without the cross (`400 = Scotia`, `344.` with overdot = `ugonotti`).
- **Closing padding:** four nonsense letter codes (`12 36 32 42 = gpsb`) follow the final word on L22 before the closing slash `/`, matching the four-letter pad `dlps` at the end of Vatican R73.

**Worked example (L04):**
`22 16 34 28 72 | 16 26 | 32 36 18 22 16 18 40 52 | 18 44 | 466+ | 124+ | 200+`
`n d o l o | d i | s p e n d e r e | e t | perche | S.S. | non`
(continuing `ricerca` from L03: *"ricercandolo di spendere et perche S.S. non [può et non vuole haver...]"*).

## What was happening

On 4 April 1580, Cardinal Tolomeo Gallio (Cardinal of Como, Secretary of State to Pope Gregory XIII) wrote from Rome to Mgr Anselmo Dandini, Papal Nuncio at the French court of King Henri III (`c. 3r` receipt docket: *"1580. 4 Aprile dupl.to con cifra / ric.ta à 17 d.o / Dal S.r Card. di Como"*). Three secret matters were enciphered on `c. 7r`:

1. **Scotland:** A Jesuit father had approached Dandini with a proposal to finance an enterprise to free the young King of Scotland (James VI, then under Protestant regency; or the broader Catholic enterprise for Scotland and Mary Queen of Scots — the text writes *"nel negotio di Scotia intorno al liberare quel re"*). Gallio replies that similar schemes had already been brought to Pope Gregory XIII asking for money, and that the Pope refuses to run the enterprise or disburse funds upfront, though he will contribute once an actual result is achieved.
2. **Henri III and the nun:** Gallio reports that King Henri III's scandalous liaison with a nun (*"la pratica del re con quella monaca"*) continues and is becoming public knowledge — the exact same affair that resurfaces in the Vatican dispatches of 16 May (`dandini1580`) and 8 August 1580 (`dandini1580r73`). Gregory XIII instructs Dandini to press the King's confessor openly so that Henri III recognizes the offence against God and desists.
3. **Huguenots in Paris:** Dandini is also to raise with the confessor reports of Huguenot assemblies in Paris summoned at evening by the ringing of bells (*"con boti di campane"*) and Huguenots staying openly inside the university colleges (*"neli colegi"*).

## Counts and verification

- **Strict key-alone count (`decode.py --check`):** 109 of 113 cipher words exact (`96.5%`), 4 holes (`[?seguito]` from slip `22=n` for `12=g`, `[?quanto]` from `188+ 44 50 = quantota`, and `gener[a]`, `scand[a]lo` from two small ink-corrosion holes on L11). Key replay (`docs/_replay.py --check`) reproduces all 113 words with 0 unmarked differences (110 exact/polyphony, 3 marked; replay absorbs the trailing `ta` of `quantota` -> `[?quanto]` as a deletion, while `decode.py --check` and `profile.json` count all 4 holes).
- **Contemporary-confirmed count (with `c. 5r`):** 113 of 113 cipher words (`100.0%`), since all 4 departures are confirmed verbatim by the contemporary clerk's decipherment on `c. 5r` (`contemporary_c5r.txt`).
- **Statistical validation (`docs/_validate.py`, model `it-cinquecento`):** 371 read tokens (2 unread), 40 types, 453 letters; reading `-2.149` vs. random keys `-3.914` (`sd 0.307`, `z = 5.8`, `p = 0.005`) and shuffled refit `-2.693` (`sd 0.038`, `z = 14.1`); verdict: **pass**.
- **Control test (`control.py`):** 1,000 random permutations of the 23 two-digit letter codes over the 341 letter tokens; real score `-1.4357` vs. shuffled mean `-2.7147` (`z = 4.57`, `p = 0.0010`).

## Transcription doubts

- **L01 leading `9` before `988+`**: read: `(null)`; checked: image, decode — enlarged scan shows a stray initial `9` before `988+`, analogous to the stray leading `1` in `dandini1580` (R72); coded as `(null)` in `key.tsv`.
- **L06 `32 18 22 82 26 44 34` (`senuito`)**: read: `[?seguito]`; checked: image, decode — enlarged scan clearly reads `22` (`n`), an encipherer slip for `12` (`g`); confirmed as `seguito` by `c. 5r` and marked `[?seguito]` in `reading.md`.
- **L07 `188+ 44 50` (`quantota`)**: read: `[?quanto]`; checked: image, decode — enlarged scan clearly reads `188+ 44 50`; `c. 5r` gives `quanto` with interlinear `se è quanto hora`; marked `[?quanto]` in `reading.md`.
- **L11 two ink-corrosion holes (`gener[a]`, `scand[a]lo`)**: read: `gener[a]`, `scand[a]lo`; checked: image, decode — enlarged scan confirms physical paper loss eating one 2-digit group in each word; both letters confirmed by `c. 5r` and bracketed in `reading.md`.
- **L19 `344.` (`ugonotti`)**: read: `ugonotti`; checked: image, decode — enlarged scan shows an overdot above `3` distinguishing `344.` (`ugonotti`) from `344+` (`re`, L09).

## Sources

- Biblioteca Estense Universitaria, Modena, *Raccolta Campori, Autografoteca Campori, Lettera G*, misfiled under `Giovio, Paolo (vescovo) (1483-1552)`, cc. 3–8, viewed via the public Estense Digital Library IIIF manifest (`e9ed90dd-b470-4059-83c4-7985f677ef00`, CC BY-NC-SA). No images are committed. All transcription and checking were done by AI agents; no person has checked the scans or reading.
- Ivan Cloulas, *Correspondance du nonce en France Anselmo Dandino (1578–1581)* (Acta Nuntiaturae Gallicae VIII, 1970) was not consulted; Vatican register copies of this correspondence may be calendared there.

## Remaining gaps

- Two ink-corrosion holes on L11 (`gener[a]`, `scand[a]lo`) — blocker: `illegible`; physical loss in the manuscript paper (both letters confirmed by `c. 5r`).
- Two encipherer/clerk quirks (`L06 senuito` for `seguito`, `L07 quantota` for `quanto`) — blocker: `no-key-material`; unambiguous on the scan (both settled by `c. 5r`).

## Plain text checked again, 2 January 2027

An AI reader who had not seen our text copied the plain Italian of c. 7r again. Two spellings are changed in `reading.md`, `transcription.txt` and `decryption.txt`: *cura de lo* (was *di lo*) and *che se ne sente* (was *si ne*). Both are probable, not certain: in this hand a final *e* is often written like an *i* (*volte*, *simile* on the same page). The clerk's decipherment on c. 5r has *dello* and *se ne*. The sense is the same. Nothing else changed.
