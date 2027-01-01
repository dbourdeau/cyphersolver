# Munich, BSB, Cgm 399 (nine folios: ff. 13r, 13v, 54v, 125r, 128r, 129v, 132r, 133r, and inserted slip after f. 134)

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Summary

One hundred and fifteen Bavarian Early New High German and Latin words (586 glyphs) written in 21-sign Ashkenazi semi-cursive Hebrew secret writing across nine folios of Hans Sänftl's Munich recipe miscellany (Bayerische Staatsbibliothek, Cgm 399; open IIIF scans `bsb00122140_00027`, `_00028`, `_00224`, `_00433`, `_00448`, `_00451`, `_00462`, `_00464`, and `_00470`, plus clear parallel `_00132`). The hidden passages conceal pyrotechnic mixtures for a fire-pot (*Feuerhafen*), fire-ball (*Feuerkugel*), and inextinguishable fire-lance (`ff. 13r–13v`), an attributed frogspawn fly repellent for horses (`f. 54v`: heading `ETENHOFER` and three coded lines), six metallurgical, gilding, steel-etching, ink, and heat-developed invisible-ink recipes (`f. 128r`), six named recipe attributions (`ff. 125r, 129v, 132r`, and the inserted slip after `f. 134`), and a protective Good Friday silver-ring wound-charm on John 19:36 (*Os non comminuetis ex eo*) accompanied by two variant spellings of the medieval ring inscription *Ananizapta* (`f. 133r`).

**Prior reading and scope (honest credit):** In GitHub issue `#3457` (23–24 December 2026, CC BY 4.0), **Luca Di Santo (`Zelozzzz`)** first identified the system in this repository (German written in Hebrew letters) and published readings of three passages: the three coded lines of the horse fly repellent on `f. 54v`, the Good Friday ring charm on `f. 133r`, and (in a 24 December comment) the seven invisible inks on `f. 128r`. Karin Schneider's BSB catalogue (*Die deutschen Handschriften der Bayerischen Staatsbibliothek München: Cgm 351–500*, Wiesbaden 1973, pp. 157–160) had earlier noted that the second hand (Hans Sänftl) frequently uses secret writing with "Hebrew and Greek letters" without naming the folios or printing any transcription or reading. This folder credits `#3457` for the system and those three passages (`first_break: false`) and extends coverage to all nine folios by adding the previously unrecorded recipe heading `ETENHOFER` on `f. 54v` (whose explicit rafe bar on `פֿ` confirms the surname on the slip after `f. 134`), `ff. 13r, 13v, 125r`, `f. 128r` paragraphs 1–5, `ff. 129v, 132r`, the two `Ananizapta` variants at the foot of `f. 133r`, and the inserted slip after `f. 134`. As the maintainers noted in `#3457`, German written in Hebrew letters is more a change of script than a cipher (recorded here as `outcome.method: "read with known key"`), and whether it stays as a target folder is for the maintainers to decide.

**Strict count (`decode.py --check`):** **103 of 115 cipher words exact (89.6%)**, **586 of 586 glyphs read from ink (100.0%, 0 unreadable glyphs)**, with **12 strict holes** (9 minor scribal/diacritic slips transparent in context and 3 lexically open or blotted forms in the unique witness). All 23 words on `f. 54v` (84 glyphs) decode 100% exact from the ink.

## How the cipher works

This is not a custom letter permutation: Hans Sänftl writes Bavarian Early New High German (and occasional Latin technical or charm words) in a 21-sign late-medieval Ashkenazi semi-cursive (*Mashait*) Hebrew alphabet where each letter keeps its standard Western Yiddish phonetic value. Direct comparison across all nine folios shows that there is no separate Greek alphabet. What makes it obscure to Latin-script readers — and led the 1973 catalogue to describe it as "Hebrew and Greek letters" — is the combination of stylized semi-cursive letterforms (`ז` written like a `T` for `s`, `ל` like an `S` for `l`, `ע` like a `y` for `e`, `פ` like a `D` for `p`, `ר` like a curved `)` for `r`, `מ` like `Λ` for `m`, and `י` reduced to a mid-height dot `·`) with **left-to-right direction** across eight of the nine folios (reverting to traditional right-to-left only in the four-line fire-pot note on `f. 13r`).

Two diacritic marks distinguish four sounds:
- plain `ו` = `u`/`v` vs. dotted `וֹ` (floating holam dot directly above) = `o`;
- plain `פ` = `p` vs. barred `פֿ` (floating horizontal rafe bar above) = `f`.

Bavarian *Betazismus* (`b` for NHG `w`, matching Sänftl's own clear handwriting *bol*, *etzbasser*, *schbartz*, and *zbeifel* on `f. 54v`) maps both `b` and `w` to `ב`. Every one of the 21 signs repeats between 5 and 76 times; there are no hapax signs.

**Worked example (`f. 128r`, paragraph 3, gilding on tin or lead — left-to-right):**

| Cipher word (LTR) | Sign-by-sign decode | Reading |
|---|---|---|
| `ג וֹ ל ט פֿ א ר ב` | `g + o + l + t + f + a + r + b` | **goltfarb** (*Goldfarbe*, gold-size) |
| `פ ל א נ י ר ז` | `p + l + a + n + i + r + s` | **planirs** (*planier's*, burnish it) |
| `מ י ט` | `m + i + t` | **mit** (*with*) |
| `א י נ ע מ` | `a + i + n + e + m` | **ainem** (*a*) |
| `צ א נ` | `z + a + n` | **zan** (*Zahn*, burnishing tooth) |

## What was happening

Cgm 399 is a practical artillery, medical, mathematical, and household handbook compiled in Munich in the second half of the 15th century (watermarks c. 1475–1482) and owned and expanded by the Munich citizen **Hans Sänftl**, whose family chronicle on `ff. 120v–123v` spans 1454 to after 1518 (Schneider 1973, pp. 157–159). Its wooden front cover retains an eight-bolt mechanical puzzle lock (*Vexierschloss*) designed to keep its trade secrets private.

The enciphered passages reveal both what Sänftl considered proprietary and who supplied his recipes in late-medieval Munich:
- **Pyrotechnics (`ff. 13r–13v`, inserted leaf inside the *Feuerwerksbuch von 1420*):** mixtures for a fire-pot (*feur haffen*), fire-ball (*feur kugel*), and an inextinguishable fire-lance (*ain feur wo es hin kumpt an harnasch oder sunst gewant da beleibt es und kanss nimat geleschen*) combining sulfur (*schbebel*), saltpeter (*saliter* / *salpeter*), gunpowder (*pulfer*), antimony (*spisglas*), and camphor (*gafer*).
- **Fly repellent for horses (`f. 54v`, headed `ETENHOFER`):** a cloth soaked in liquefied frogspawn (*das gelaich von den froschen*), dried, and kept under the saddle; the three coded lines (first read by Luca Di Santo in `#3457` and re-verified here sign by sign on `bsb00122140_00224`) state that wiping a horse with it in the morning keeps both midges (*mugken*) and horseflies (*pren*) away from that horse, *an allen zbeifel* ("without any doubt").
- **Craft and sympathetic-ink secrets (`f. 128r`):** mosaic gold (*Kuel musen*: sulfur, sal ammoniac, mercury, tin); low-melting lead-tin-bismuth (*plei*, *zin*, *bismat*) cast into long solder rods (*lang zainen*); gilding on tin or lead using *goltfarb* and a burnishing tooth (*planirs mit ainem zan*); steel etching mordant (*markurium sublimatum* with linden charcoal); two-sachet iron-gall ink (*uittriol* and *gumi*); and a numbered list of seven heat-developed invisible inks (first read in `#3457`: *harem wasser* [urine], salted water, *zbifel saft* [onion juice], *noblach saft* [garlic juice], *frauen milich* [women's milk], *kue milich* [cow's milk], and clear *daz 7 ist salarmoniack*).
- **Named Munich and Bavarian informants (`ff. 54v, 125r, 129v, 132r, 133r`, slip after `f. 134`):** *Etenhofer* (`f. 54v` heading, with explicit rafe bar on `פֿ`) and *Ludb[ig] [Ettenhofer]* (slip after `f. 134`); *Hans Hartlieb von Stainhaim* (sharing his name with the Munich ducal physician Dr. Johannes Hartlieb or a namesake from Steinheim); *Hanns Preu Kamerschreiber* (documented in Munich municipal records from c. 1511 as *Stadtschreiber-Substitut* and *Kammerschreiber*) and *Lans Preu* on the same folio; *Ludbig [Apodeger]* ("Ludwig the Apothecary"); *Maister Hanns Kindler* (Bavarian master organ builder active c. 1502); and *Her Michel von Sant Petersperg* (confirmed in clear German at the top of `f. 52v`).
- **Protective silver-ring charm (`f. 133r`, first read in `#3457`):** the Good Friday Passion verse John 19:36 (*Os non comminuetis ex eo*) to be engraved in a silver ring against wounds (*bunt*) and bone-breaking blows (*painschrot*), followed by ring-crosses, clear *so oder* ("like this or [that]"), and two variant spellings of the famous medieval protective ring formula *Ananizapta*.

## Verification

Two blind AI-agent transcriptions were made from full-resolution BSB IIIF scans without sharing keys or readings across passes (an earlier blind audit covered `ff. 125r, 129v bottom, 132r, 133r top`, and a second blind audit covered `ff. 13r, 13v, 128r, 129v top/mid, 133r bottom`, and the slip after `f. 134`). Following PR `#5224` review pointing to issue `#3457`, the full-resolution MDZ scan of `f. 54v` (`bsb00122140_00224`, 1836 × 2609 px) was fetched and transcribed directly from native-resolution crops, confirming all 22 words of `#3457`'s three-line fly-repellent reading verbatim from ink and adding the recipe heading `ETENHOFER` above the passage. No person has compared the scans or readings.

Checks run:
- `decode.py --check`: 103/115 exact words (89.6%), 586/586 glyphs, 12 strict holes.
- `control.py` (2,000 random permutations of the 21 signs): `real=0.7889`, `null_mean=0.3901`, `null_sd=0.0757`, `z=5.27`, `0/2000` exceedances.
- `docs/_validate.py` (`de-1500s`, 586 read tokens, 21 types, 600 letters): `reading -2.943`, `random keys -6.223` (`sd 0.508`, `z 6.5`, `p 0.005`), `shuffled refit -4.185` (`sd 0.080`, `z 15.5`), `annealer power -2.943`, verdict `pass`.
- `docs/_replay.py --check`: 0 unmarked differences (105/115 words exact, 10 marked; 577/586 units exact, 9 marked).

## Transcription doubts

- `א ל ב ע פ ר וֹ ז ט` (`f. 13r` top L2, W06 `[albeprost?]`) - read: `albeprost`; checked: image, decode; all 9 glyphs are crisp in ink (RTL) with a clear floating holam dot on `וֹ`, possibly *Alberproß* (resinous poplar buds) or an unattested pyrotechnic term; counted as a strict hole.
- `פֿ` (`f. 13r` top L4, W10 `[spisglas]`) - read: `פֿ` (`f`, mechanical `sfisglas`); checked: image, decode; clear floating horizontal rafe bar above `פ`, contrasting with unbarred `spisglas` on `f. 13r` mid-right; counted as a strict hole.
- `פ ע י ל ע ר` (`f. 13r` mid-left L1, W14 `[feiler?]`) - read: `peiler`; checked: image, decode; clean parchment above `פ` (no rafe bar) yields `peiler` after `holz`, possibly *Holzfeiler* (wood-filings/sawdust) with omitted rafe bar; counted as a strict hole.
- `ע ט ע נ ה וֹ פֿ ע ר` (`f. 54v` heading, W21 `etenhofer`) - read: `etenhofer`; checked: image, decode; native crop of `bsb00122140_00224` shows all 9 LTR glyphs cleanly centered above the frogspawn recipe, with a clear floating horizontal rafe bar above `פֿ` (`f`), decoding exact and confirming the unbarred `etenhoper` spelling on the inserted slip after `f. 134` (W115).
- Cancelled strokes on `f. 54v` L2 left and L3 after W41 `selb` - read: omitted as scribe-cancelled false starts; checked: image, decode; a short struck-out word sits at the left margin of `f. 54v` L2 before `bischest`, and a heavily blotted/crossed-out single glyph sits between `ז ע ל ב` (`selb`) and `ר וֹ ז` (`ros`) on `f. 54v` L3.
- `נ` (`f. 128r` para 2, W53 `zainen`) - read: `נ` (`n`); checked: image, decode; side-by-side comparison with `נ` in `lang`, `planirs`, and `frauen` vs. curved-top `ר` on the same folio confirms pointed-top `נ` (`zainen`).
- `ק` (`f. 128r` para 4, W59 `markurium`) - read: `ק` (`k`/`c`); checked: image, decode; cursive descending `ק` at G4, distinct from flanking `ר` and long-descender `ך`; parallels clear `marcury` in paragraph 1 on the same folio.
- `מ ע` (`f. 128r` para 6, W64 `[me?]`) - read: `me`; checked: image, decode; G1 has the `Λ` body of `מ` intersected by a descender from the line above and an extra top stroke (possibly MHG *mê* "more" or a false start for *mer* "sea"; `#3457` left two short groups unread here); counted as a strict hole.
- `ג ע ז ל צ ע נ נ ע` (`f. 128r` para 6, W65 `[gesalzenne]`) - read: `geslzenne`; checked: image, decode; split across line break with `=` hyphen (`ge slz= / =enne`) and omitted `א` (`a`); counted as a strict hole.
- `ל א נ ז` (`f. 129v` top, W72 `lans`) - read: `lans`; checked: image, decode; G1 is an unambiguous `ל` (`l`), giving Bavarian *Lans*/*Lanz* Preu (conceivably a slip `ל` for `ה`, *Hans Preu*, who appears at the bottom of the same folio).
- `ו` (`f. 129v` mid, W75 `[apodeger]`) - read: `ו` (`u`, mechanical `apudeger`); checked: image, decode; no holam dot directly over `ו` (tiny speck sits left over `א`), either Bavarian *u* for *o* or omitted holam dot; counted as a strict hole.
- `ר` (`f. 129v` bot, W78 `kamerschreiber`) - read: `ר` (`r`); checked: image, decode; final curved `ר` is crossed by a descender flourish from the line above.
- `מ` (`f. 133r` L2, between W86 `dem` and W87 `pasion`) - read: scribe-cancelled false start (omitted from count); checked: image, decode; single `מ` crossed out cleanly with two pen strokes.
- `וֹ` (`f. 133r` L3, W97 `[und]`) - read: `וֹ` (`o`, mechanical `ond`); checked: image, decode; clear floating holam dot above `ו`; counted as a strict hole.
- `מ` (`f. 133r` L4, W99 `[in den]`) - read: `מ` (`m`, mechanical `mden`); checked: image, decode; crisp `מ` before `den` (minim confusion of cursive *in* as *m*; `#3457` read `den` omitting the initial `מ`); counted as a strict hole.
- `פ` (`f. 133r` L4, W102 `[finger]`) - read: `פ` (`p`, mechanical `pinger`); checked: image, decode; blank paper above `פ` omits the rafe bar; counted as a strict hole.
- `פֿ` (`f. 133r` L5, W109 `[painschrot]`) - read: `פֿ` (`f`, mechanical `fainschrot`); checked: image, decode; clear floating rafe bar above `פ`; counted as a strict hole.
- `צ ז` (`f. 133r` bot L1, W112 `[ananizapta]`) - read: `ananizsapta`; checked: image, decode; square `צ` (`z`) followed immediately by `ז` (`s`) conflates *Ananizapta* and *Ananisapta*; counted as a strict hole.
- `ע ט ע נ ה וֹ פ ע ר` (slip after `f. 134`, W115 `[etenhofer]`) - read: `etenhoper`; checked: image, decode; G1 has the upward-opening fork and down-left tail of cursive `ע` (`e`) matching G3 and G8 in the same word, and G7 lacks a rafe bar on `פ` (`-hoper` for *-hofer*, now directly confirmed by barred `ETENHOFER` on `f. 54v` W21); counted as a strict hole.

## Escalation

- [x] siblings: inspected digitized recipe, fireworks, charm, and inserted-slip folios of Munich, BSB, Cgm 399 (`bsb00122140`) written by Hans Sänftl (Hand 2), including `ff. 13r–14r`, `48v–52v`, `53v` (`_00222`), `54v` (`_00224`, after the 42 unnumbered blank leaves between ff. 52 and 53 noted by Schneider), the inserted fireworks booklet after `f. 99`, and all written leaves of `ff. 124r–135r` plus slips after `ff. 133` and `134`. (Our first pass had checked earlier scan numbers expecting `f. 54v` before the 42 blank leaves; checking `#3457` and fetching `_00224` resolved this and added all 23 words of `f. 54v`.)
- [x] clear-pages: read the surrounding clear Bavarian recipes on all nine folios and located the clear parallel attribution *Her Michel von Sant Petersperg* on `f. 52v` (confirming `f. 133r` L5), clear `marcury` and `pley` on `f. 128r` (confirming `markurium` and `plei`), clear `daz 7 ist salarmoniack` on `f. 128r` (confirming the numbered seven-item invisible-ink list), and clear `an allen zbeifel` on `f. 54v` (confirming Bavarian `b` for `w`).
- [x] known-keys: identified all 21 signs as late-medieval Ashkenazi semi-cursive (*Mashait*) Hebrew with standard Western Yiddish phonetic values (first identified in this repository by Luca Di Santo in `#3457`), correcting the 1973 catalogue note of "Hebrew and Greek letters".
- [x] print: checked Karin Schneider's BSB catalogue (*Cgm 351–500*, 1973, pp. 157–160), Handschriftenportal (`HSP-7b09b659-4900-3245-be79-70fb5a5dd453`), GitHub issue `#3457` (Luca Di Santo / `Zelozzzz`, 23–24 Dec 2026), and historical Bavarian records for Hanns Prew, Hans Kindler, Hans Hartlieb, and Ettenhofer; `#3457` is credited above for the system and `ff. 54v, 128r` (invisible inks), and `133r`, while no earlier reading was found for the `f. 54v` heading or the remaining six folios/passages.
- [x] key-rebuild: verified all 21 signs across all 115 words (minimum attestation 5x, zero hapax) and confirmed the reading via both `control.py` (2,000 random sign permutations, `z = 5.27`, `0/2000` exceedances) and `docs/_validate.py` (`de-1500s`, `z = 6.5` random keys, `z = 15.5` shuffled refit, verdict `pass`).
- [x] retry: re-checked all 12 strict holes on 2x–3x enlarged full-resolution crops across two blind AI passes; every hole is either an ink-clear scribal/diacritic slip or a lexically unconfirmed rare term in the unique witness.

## Remaining gaps

All 586 cipher glyphs are legible in the ink. Twelve words across the nine folios are counted as strict holes (nine minor scribal/diacritic slips transparent in context and three lexically open or blotted forms); each occurs only in this unique witness and cannot be resolved mechanically without a parallel manuscript or printed recipe source:

- f. 13r top L2, W06 (`א ל ב ע פ ר וֹ ז ט`, `[albeprost?]`) - blocker: too-short; 9 crisp RTL glyphs decode `albeprost` (possibly *Alberproß*, poplar buds, or an unattested pyrotechnic term) in the unique witness.
- f. 13r top L4, W10 (`ז פֿ י ז ג ל א ז`, `[spisglas]`) - blocker: too-short; superfluous rafe bar above `פֿ` yields `sfisglas` for *spisglas* (cf. unbarred `spisglas` on f. 13r mid-right) in the unique witness.
- f. 13r mid-left L1, W14 (`פ ע י ל ע ר`, `[feiler?]`) - blocker: too-short; 6 crisp glyphs decode `peiler` after `holz` (possibly *Holzfeiler*, wood-filings/sawdust, with omitted rafe bar on `פ`) in the unique witness.
- f. 128r para 6, W64 (`מ ע`, `[me?]`) - blocker: illegible; G1 `מ` is overwritten and crossed by a descender from the line above before `geslzenne` (possibly MHG *mê* "more" or a false start for *mer* "sea") in the unique witness.
- f. 128r para 6, W65 (`ג ע ז ל צ ע נ נ ע`, `[gesalzenne]`) - blocker: too-short; scribal omission of `א` (`a`) across the line break (`ge slz= / =enne`) yields `geslzenne` in the unique witness.
- f. 129v mid, W75 (`א פ ו ד ע ג ע ר`, `[apodeger]`) - blocker: too-short; plain `ו` without holam dot yields `apudeger` (omitted dot or Bavarian *u* for *o* in *Apotheker*) in the unique witness.
- f. 133r L3, W97 (`וֹ נ ד`, `[und]`) - blocker: too-short; floating holam dot above `ו` yields `ond` (scribal slip or Upper German dialectal *ond*) in the unique witness.
- f. 133r L4, W99 (`מ ד ע נ`, `[in den]`) - blocker: too-short; crisp `מ` (`m`) before `den` yields `mden` (minim confusion of cursive *in* as *m*) in the unique witness.
- f. 133r L4, W102 (`פ י נ ג ע ר`, `[finger]`) - blocker: too-short; omitted rafe bar above `פ` yields `pinger` in the unique witness.
- f. 133r L5, W109 (`פֿ א י נ ש ר וֹ ט`, `[painschrot]`) - blocker: too-short; superfluous rafe bar above `פֿ` yields `fainschrot` for Bavarian *painschrot* in the unique witness.
- f. 133r bot L1, W112 (`א נ א נ י צ ז א פ ט א`, `[ananizapta]`) - blocker: too-short; scribe wrote both `צ` (`z`) and `ז` (`s`), yielding `ananizsapta` in the unique witness.
- slip after f. 134, W115 (`ע ט ע נ ה וֹ פ ע ר`, `[etenhofer]`) - blocker: too-short; G7 omits the rafe bar on `פ`, yielding `etenhoper` for the Munich surname *Ettenhofer* (confirmed by barred `ETENHOFER` on `f. 54v` W21) in the unique witness.

## Sources

- Manuscript: Munich, Bayerische Staatsbibliothek, Cgm 399, ff. 13r, 13v, 54v, 125r, 128r, 129v, 132r, 133r, and inserted slip after f. 134 (with clear parallel on f. 52v), digitized open access via MDZ IIIF (`https://api.digitale-sammlungen.de/iiif/presentation/v2/bsb00122140/manifest`, canvases `bsb00122140_00027`, `_00028`, `_00224`, `_00433`, `_00448`, `_00451`, `_00462`, `_00464`, `_00470`, and `_00132`; no images committed).
- Prior reading in this repository: Luca Di Santo (`Zelozzzz`), GitHub issue `#3457` (`https://github.com/dbourdeau/cyphersolver/issues/3457`, 23–24 Dec 2026, CC BY 4.0) — system identification and readings of `f. 54v` (three lines), `f. 133r`, and `f. 128r` (seven invisible inks).
- Catalogue: Karin Schneider, *Die deutschen Handschriften der Bayerischen Staatsbibliothek München: Cgm 351–500*, Wiesbaden: Harrassowitz, 1973, pp. 157–160 (via Handschriftenportal `HSP-7b09b659-4900-3245-be79-70fb5a5dd453`).
- Historical comparanda: *Deutsches Rechtswörterbuch* (DRW), s.v. *Beinschrot* / *painschrot*; Bavarian municipal records for Munich *Kammerschreiber* Hanns Prew (c. 1511–1520s), Bavarian organ builder Hans Kindler (c. 1502), and the Munich family Ettenhofer; Wilhelm Hassenstein, *Das Feuerwerksbuch von 1420*, Munich 1941.

Andrew Beling (ajbeling), with AI agents (building on and crediting Luca Di Santo / `Zelozzzz`, issue `#3457`, for the system and `ff. 54v`, `128r` invisible inks, and `133r`).
