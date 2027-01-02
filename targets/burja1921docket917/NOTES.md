# burja1921docket917: Soviet Naval Command Order Nr 120 of December 1920 (Polish Station 11 Fragment for Sixth Army, Docket 917, 15 January 1921): Burja radiogram suspending discharge of fleet specialists and boatswains (CAW-WBH I.301.8.658/2 p. 3, catalogue 9605)

Status: decoded, not read (`35 / 79 = 44.30%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 5.11` key-table and `z = 7.04` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.658, part 2, PDF 3, Station 11 fragment for Sixth Army, docket 917`
- **Source URL:** https://web.archive.org/web/20200703143237id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_658_2.pdf#page=3
- **Cipher family:** Burja 1921 2-digit Russian syllabic/letter cipher (targets/burja1921, grouped in 3-digit wireless blocks)
- **Measured length:** `252` code groups (`214` distinct), `378` decoded cipher units.

### Edited Reading (`reading.md`)

> [боре] один два нуль [декабря] [запятая] не [подлежащие] [увольнению] числе [родившихся] один [восемь] [восемь] [пять] [при] [старши] [точка] кроме того не могут быть уволены лица [запятая] занимающие во флоте должности [боцманов] [запятая] [старших] матросов старших марсовых [носовых] [верховых] и всех [специалистов] [точка] [приказываю] [первое] [увольнение] не [производить] до [особого] моего [распоряжения] [второе] [представить] штаморсил не [позднее] [восемнадцатаго] [января] [наборов] наведения до [года] [запятая] [занимаемы] [должности] [...] [военморов] [подлежащих] [увольнению] [точка] [третие] [заготовить] на [увольняемых] [документы] [снабдить] [их] [обмундированием] [следуя] [...]

### English Translation (`translation.md`)

> [Beginning missing: ... order no.] 120 of December: not subject to discharge among those born in 1885 [and older]. Moreover, persons holding positions in the fleet cannot be discharged: boatswains, senior sailors, senior topmen, [forecastlemen, aloftmen], and all specialists. I order: First, do not carry out discharges until my special order. Second, submit to the Naval Forces Staff no later than 18 January [records] of positions held by naval personnel subject to discharge. Third, prepare documents for those being discharged and supply them with uniforms in accordance with [...].

## Transcription doubts

- **Doubtful groups & wireless slips**: L01 opens with 4-digit fragment 8391 (brak poczatku). Group index 184 on L15 is printed '55.' (a 2-digit fragment restoring pair parity for L15-L20), while '2.6', '0.6', and '31.' on L18-L20 represent 3-digit groups with one illegible digit — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 43 bracketed words containing wireless Morse reception slips, garbled 3-digit groups, and unvalued Burja codes - blocker: no-key-material; single-witness Station 11 intercept (`I.301.8.658/2` p. 3) without a second reception copy or complete Burja codebook.
- Fragmentary unread ending of the dispatch - blocker: illegible; operator noted radio interference and incomplete reception on the sheet.

## Escalation

- [x] siblings: Checked `targets/burja1921/` and the Batch 64 Burja wires (`#9608`, `#9609`) for a duplicate reception of docket 917; none located.
- [x] clear-pages: Checked `CAW-WBH I.301.8.658/2` p. 3 and adjacent folios for a contemporary Polish translation or second reception copy; none accompanies this sheet.
- [x] known-keys: Applied the published `targets/burja1921/key.tsv` syllable/letter table unchanged to all 252 groups (378 units).
- [n/a] print: No printed edition of this fragmentary naval demobilization order is known; printed Soviet naval order collections were not searched offline.
- [x] key-rebuild: Kept the published `burja1921` table unchanged without promoting speculative single-context values.
- [x] retry: Re-checked the 2.0x scan of `I.301.8.658/2` p. 3 for the 4-digit opening fragment `8391` and 2-digit fragment `55.` at group 184, achieving `0.0%` unmarked differences on `docs/_replay.py --check`.
- [ ] physical: Locating a second wireless reception copy in other CAW-WBH station logs or an outgoing Soviet Naval Staff copy remains unattempted offline.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Station AB to Baku, 9 February 1921](https://www.ww1ciphers.com/m/15901) (his count: partially deciphered). Not held here before. His reading, copied; it is not replayed here, not a document of profile.json and not in our counts.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Station ala to Station bak, 15 January 1921](https://www.ww1ciphers.com/m/2583). 37% of the words of his text stand without brackets. Our own key on our own transcription gives 37% letter for letter. State kept: no higher state by our count.
