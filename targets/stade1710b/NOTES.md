# Stade 1710b — Governor-General Nils Gyllenstierna's German K1710 Dispatches to King Charles XII and Chancery Councillor Gustaf Henrik von Müllern (6 November 1710)

Status: read in part, open avenues

## Target and Archival Scope

- **Archive:** Niedersächsisches Landesarchiv, Abt. Stade, Rep. 5a Nr. 670 (old shelfmark Fach 76 Nr. 38), *Diverse chiffrierte Schreiben von und an Generalgouverneur Baron Nils Gyllenstierna, 1700–1711* (Archivportal-D, Public Domain Mark).
- **Relation to `targets/stade1710/` (catalogue 599):** Brice Dudout broke the `K1710` cipher system on 27 October 2026 and published the Swedish letters of 26 April 1710 (`fols. 83–85`) in `targets/stade1710/`, explicitly leaving the remaining letters of Rep. 5a Nr. 670 outside that narrowed target (`targets/stade1710/profile.json`: *"The other cipher letters of Rep. 5a Nr. 670 are outside this target"*). In his validation notes he applied his frozen `K1710` key to three unseen German pages (`fol. 100`, `fols. 78v–79r`) as a control check without transcribing or publishing their texts.
- **Documents published here:** The complete, unpublished two-letter diplomatic packet sent by Governor-General Baron Nils Gyllenstierna from Stade on **6 November 1710** via General-Lieutenant Johann August Meyerfeldt to the Swedish court in exile at Bender:
  1. **`stade-rep5a-670-f100-101`** (`fols. 100r–101r`, `aufn_0101–0102`): Covering cipher letter from Nils Gyllenstierna to Chancery Councillor Gustaf Henrik von Müllern (`Stade d. 6 Nov: 1710`), 136 cipher code groups, 44 cipher words, **41/44 (93.2%) read**, 3 scribal-slip holes.
  2. **`stade-rep5a-670-f76-80`** (`fols. 76r–80v`, `aufn_0077–0082`, fair copy; working draft with parallel cipher runs survives on `fols. 63r–72v`, `aufn_0064–0074`): State-of-the-realm and military cipher dispatch from Nils Gyllenstierna to King Charles XII (`Stade d. 6 Novemb 1710`), 2,608 cipher code groups, 744 cipher words, **707/744 (95.0%) read**, 37 holes.
- **Combined:** 2,744 cipher tokens (2,732/2,744 = 99.56% decoded by `key.tsv`), **748/788 (94.9%) cipher words read**.

## Key Extensions and Corrections to `targets/stade1710/key.tsv`

Applying Brice Dudout's unmodified frozen `targets/stade1710/key.tsv` directly to both letters already produces coherent 1710 German across 5,097 decoded characters (`de17` 5-gram score `-3.1104` vs shuffled-key null `-4.8870 ± 0.2117`, `max = -4.2696`, **`z = +8.39`**, 500 trials, `p < 0.002`). The 2,744 newly transcribed tokens also solve, correct, or confirm 21 `K1710` entries in strict alphabetical order:

- **Solved unknown letter pair `56 / 90 = sp`** (was `?56` in `stade1710/key.tsv`, fitting the exact alphabetical slot between `55/89 = sch` and `57/91 = st`): attested 3× in `90.77.59.98.73` = *Spitze* (`f.78v`), `111.90.48.170.304` = *Disposition* (`f.80r`), and `111.90.140.105.47.105` = *Displicence* (`f.78r`).
- **Corrected `750 = Neutral`** (was `⟨Nordisk⟩` in `stade1710/key.tsv`): attested 2× in `750.77.300.53.179.52.71` = *Neutralitätswerk* (`f.78r`) and `750.77.300.87.179.86.71.87` = *Neutralitätswerks* (`f.80r`), right after newly attested `745 = Negot`.
- **Confirmed 5 previously tentative (`?`) values in `stade1710/key.tsv`:** `597 = Hertzog` (`f.78v`), `636 = Interesse` (`f.78v`), `868 = Relat` (`f.100r`), `972 = summ` (`f.77r`, `f.80r`), `1076 = August` (`f.78v`).
- **Added 14 newly attested codes** (all verified by context and alphabetical order): `237 = es` (*Zustand-es*, `f.76v`), `249 = irung` (*Recrut-irung*, `f.77r` & draft `f.63r`), `278 = ment` (*la-ment-a-ble-n*, `f.76v` & draft `f.63r`), `332 = Allian` (*den Allianzen*, `f.78r`), `450 = Commando` (`f.80v`), `455 = conserv` (`f.79r`, `f.79v`, 3×), `472 = dal` (*Reichsdaler*, `f.79v`, `f.80r`, 2×), `545 = Flotta` (`f.79v`, 4×), `581 = Grund` (`f.80r`), `631 = inner` (`f.79r`), `635 = intent` (`f.79v`), `717 = minder` (`f.77r`), `745 = Negot` (`f.79v`, `f.80r`, 3×), `886 = samma` (`f.79r`), `906 = Senat` (`f.79r`), `915 = skaf` (*verschaffen*, `f.79v`), `1003 = tract` (`f.79v`).

## Statistical Validation (5-gram `de17` Shuffled-Key Null Test)

Measured over decoded cipher characters only (excluding clear German prose), 500 random permutations of the active key values (`seed = 17101106`) scored with our 17th/18th-century German 5-gram model (`de17`, log-probability per character):

- **Unmodified frozen `targets/stade1710/key.tsv` (zero-refit held-out control):**
  - Letter to von Müllern (`fols. 100r–101r`, 291 chars): real `-3.2683`, null `-4.8856 ± 0.2028` (max `-4.3042`), **`z = +7.98`** (`p < 0.002`).
  - Letter to Charles XII (`fols. 76r–80v`, 4,806 chars): real `-3.1025`, null `-4.8792 ± 0.2132` (max `-4.3270`), **`z = +8.33`** (`p < 0.002`).
  - Combined (`5,097` chars): real `-3.1104`, null `-4.8870 ± 0.2117` (max `-4.2696`), **`z = +8.39`** (`p < 0.002`).
- **Extended `targets/stade1710b/key.tsv`:**
  - Letter to Charles XII (`4,956` chars): real `-3.1211`, null `-4.7678 ± 0.1974` (max `-4.0485`), **`z = +8.34`** (`p < 0.002`).
  - Combined (`5,247` chars): real `-3.1277`, null `-4.7505 ± 0.2005` (max `-4.1250`), **`z = +8.09`** (`p < 0.002`).

Note: This is a **non-blind** validation against `targets/stade1710/key.tsv` (the AI session had already inspected `targets/stade1710/key.tsv` before transcribing); however, the `z = +8.39` result on the unmodified frozen key confirms that the 2,744 newly transcribed tokens belong deterministically to `K1710` without any parameter refit.

## Transcription doubts

All visual inspections and high-resolution crop checks (3,276 × 2,975 px Archivportal-D scans; 26 targeted zoom panels) were performed by AI sessions; no independent human eye-check was conducted on these pages.

- 296 (fol. 100r, M03) - read: 296; checked: image, decode; clearly written `868. 296.` on the scan, a scribal digit transposition for `269 = ion` (*Relation*), also noted by Brice Dudout in `targets/stade1710/profile.json` sign_check C03; kept as hole `‹Relat-296›` in `reading_mullern.md`.
- 110 (fol. 100r, M24) - read: 110; checked: image, decode; 4× zoom confirms `39. 110. 52. 38.` (`e-de-r-d`), a 1-digit scribal slip for `119 = ga` (*egard*, "allen erforderden Egard"); kept as hole `‹ederd›`.
- 143 (fol. 100r, M25) - read: 143; checked: image, decode; 4× zoom confirms `143. 172. 164. 87.` (`ma-su-re-s`), identical `143` to `143u` (`mä`) one line below, scribal slip for `144 = me` (*Mesures*); kept as hole `‹masures›`.
- 995 (fol. 77r, K77r_06) - read: 995; checked: image, decode; clearly written `178. 52. 586. 995. 81. 77. 36. 59.` in both the fair copy (`f.77r`) and working draft (`f.63r`), sense *warhaftig nicht*; kept as hole `‹warhaf-995›` pending independent witness of `995`.
- 823 (fol. 77v K77v_01 and fol. 78r K78r_01) - read: 823; checked: image, decode; clear in both lines (`auf eine 823 269` = *Partition/Prätension* and `ein plausibler 823` = *Prätext*); kept as holes `‹823-ion›` and `‹823›`.
- 735 (fol. 79v, K79v_13, K79v_30, K79v_31) - read: 735; checked: image, decode; three occurrences in contexts pointing to *Möglichkeit* / *Mittel* (`un-735-het`, `im 735 ist`, `Kriegsflotta ein/im 735`), alphabetically between `720 = Minist` and `745 = Negot`; kept as holes `‹735›` pending unambiguous witness.
- 857 (fol. 79v, K79v_13) - read: 857; checked: image, decode; single occurrence (`Mangel an Gelde und 857`), alphabetically between `851 = Rath` and `860 = recrut`; kept as hole `‹857›`.
- 214, 266, 275, 287 (fol. 79r–79v) - read: 214, 266, 275, 287; checked: image, decode; single-occurrence ending codes in `‹sehn-214-en›`, `‹entz-266-en›`, `‹inner-r-275›`, `‹Schwi-287-keit›`; kept as holes pending independent witnesses.
- 69 145 (fol. 78v, K78v_02) - read: 69 145; checked: image, decode; `113 52 70 69 145 93` (*durch-c-mit*, expected *Durchmarsch mit* or *Durchzug*); kept as hole `‹durch-c-mit›`.

## Remaining gaps

- 8 unattested K1710 code values (214, 266, 275, 287, 735 [3×], 823 [2×], 857, 995) — blocker: no-key-material (no K1710 key table survives in Rep. 5a Nr. 670; the two original keys bound at fols. 106–133 belong to earlier/different systems).
- 3 scribal-slip words in `reading_mullern.md` (`‹Relat-296›`, `‹ederd›`, `‹masures›`) — blocker: no-key-material (confirmed as written on the manuscript; sense is certain from German/French syntax, marked as holes to keep mechanical fidelity).
- 26 minor garbled or single-letter-glitched cipher chains in `reading_king.md` (e.g. `‹s-boden›`, `‹wewchen›`, `‹festgedoen›`, `‹durch-c-mit›`, `‹imposwebilitit›`, `‹sacrificiqong›`, `‹fafedu›`, `‹inblles›`, `‹alrh›`, `‹auslirichtet›`, `‹Grentzirun›`, `‹wersper›`, `‹eluctirei›`, `‹ulierlassman›`, `‹bedamigung›`, `‹ppaepotensch›`) — blocker: workable (parallel cipher runs in the working draft `fols. 63r–72v` can settle whether each is a clerk's copy error or a tight-hand digit misread).

## Open avenues

1. **Cross-check the 26 garbled chains in `fols. 76v–80v` against the working draft `fols. 63r–72v` (`aufn_0064–0074`)** in the same volume (NLA Stade Rep. 5a Nr. 670), which shares parallel cipher runs and often enciphers slightly different words or writes digits larger in its single-column draft layout.
2. **Independent human eye-check** on the 26 targeted zoom crops and on any remaining single-digit discrepancies.
3. **Additional K1710 letters** in Riksarkivet (Stockholm) or Bender 1710–1712 files (`bender1712`, `stenbock1714`) may supply independent witnesses for the 8 open codes (`214, 266, 275, 287, 735, 823, 857, 995`).

## Escalation

- [x] siblings: checked the full 135-image volume NLA Stade Rep. 5a Nr. 670; paired the fair copy (`fols. 76r–80v`) with its working draft (`fols. 63r–72v`) and its same-day companion covering letter to von Müllern (`fols. 100r–101r`).
- [x] clear-pages: checked `fol. 76r` and `fols. 100v–101r` (full clear German context, dates, signatures, and courier Meyerfeldt).
- [x] known-keys: checked `targets/stade1710/key.tsv` (K1710 base key), `targets/bender1712/` and `targets/stenbock1714/` (K1710 family), plus the two original key books bound in Rep. 5a Nr. 670 (`fol. 106` Swedish 1701–1702 military key and `fols. 109–133` *Clavis vocum integrarum*, neither of which is `K1710`).
- [x] print: checked Carlson's *Konung Karl XII:s egenhändiga bref* (1893) and web searches for Gyllenstierna's 6 November 1710 Stade cipher dispatches; no published edition of these Stade cipher texts was found.
- [ ] archives: Riksarkivet (Stockholm) chancery files and the Bender recipient originals were not consulted in person.
