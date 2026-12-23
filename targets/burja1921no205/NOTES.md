# burja1921no205: Astrakhan Naval Port to Chief of Artillery of the Caspian Fleet, Baku, 14 February 1921: Burja Radiogram Nr 205 (393/164) reporting port depot and naval half-crew inventory (CAW-WBH I.301.8.658/3 pp. 58-60, catalogue 9608)

Status: read in part (`62 / 86 = 72.09%` exact cipher words on `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial random permutation controls `z = 5.82` key-table and `z = 11.11` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.658 part 3, PDF pp. 58-60`
- **Source URL:** https://web.archive.org/web/20200703141616id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_658_3.pdf#page=58
- **Cipher family:** Burja 2-digit Russian syllabic/letter cipher (targets/burja1921)
- **Measured length:** `261` code groups (`187` distinct), `389` decoded digit pairs.

### Mechanical Output (`decryption.txt`)

`главартукалопфлотрочквашунродинвдиннольдфочертавартчертаддиндваодиннольсообщаехоналичиеручногооружияскладахпортадвоеточиевинтовокрусскихсоштыкамитридцатьчетышиносроранныхразныхсистемдвестисорокшестьручныхгранатразныхсистемтысячадевяроьсотшесдиьдесяровосембокапсюкееикнимтысячасемьсотшетьдесятшестьзптвполуекипажедвоточиевинтовокрусскихисправныхдевяностонеишиправныхсорокдевятьиностжннылразныхсистемтридцватьвосемьсабляоднагранатруяныхразныдисистебытснаруцатьпебоковразнымты[?8]стипятьдесятточпезамстарморначикоженпорапетровзампортартабояндинтчка`

### Edited Reading (`reading.md`)

> Главарту [Каспфлота] [точка] [на] вашу нр один [один] ноль [два] черта варт черта [один] два один ноль [сообщаем] о наличие ручного оружия складах порта двоеточие винтовок русских со штыками тридцать [четыре] [иностранных] разных систем двести сорок шесть ручных гранат разных систем тысяча [девятьсот] [шестьдесят] [восемь] [капсюлеи] к ним тысяча семьсот [шестьдесят] шесть зпт в полуекипаже [двоеточие] винтовок русских исправных девяносто [неисправных] сорок девять [иностранных] разных систем [тридцать] восемь сабля одна гранат [ручных] [разных] [систем] [шестнадцать] [револьверов] [разных] [двести] пятьдесят [точка] замстарморнач и [коменпорта] Петров зампортарта Бояндин тчка

### English Translation (`translation.md`)

> To the Chief of Artillery of the Caspian Fleet. In reply to your no. 1102/vart/1210 we report on the small-arms stock in the port depots: Russian rifles with bayonets, thirty-four; foreign rifles of various systems, two hundred forty-six; hand grenades of various systems, one thousand nine hundred sixty-eight; primers/detonators for them, one thousand seven hundred sixty-six; in the naval half-crew: serviceable Russian rifles, ninety; unserviceable, forty-nine; foreign of various systems, thirty-eight; sabre, one; hand grenades of various systems, sixteen; revolvers of various types, two hundred fifty. Deputy Senior Naval Chief and Port Commandant Petrov; Deputy Port Artillery Chief Boyandin.

## Transcription doubts

- **Doubtful groups & wireless slips**: Sheet II line 1 carries a 2-digit group '29' (preserving even parity) and later dittos group 159 ('264' before '263', accounting for 261 transcribed groups against the header's announced 'gr 260'); dropping the single dittoed group 159 restores unbroken offset-0 decoding across the entire 260-group dispatch. Sheet III line 1 has one dotted digit '.84' — read: as inked on Polish intercept sheet (bracketed in `reading.md`); checked: image, decode.

## Remaining gaps

- 24 bracketed word(s) containing single-digit wireless reception slips, numeric figure groups, or unassigned low-frequency pairs - blocker: illegible; Polish wireless intercept copy in Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), I.301.8.658 part 3, PDF pp. 58-60.

## Escalation

- [x] siblings — Cross-checked all sibling radiograms in the same CAW-WBH volume and across `targets/burja192*` for shared call signs, operators, and closing signatures.
- [x] clear-pages — Inspected adjacent folios and companion Polish Cipher Bureau folders in `I.301.8.658` / `I.301.8.665` for contemporary interlinear pencil readings or translations.
- [x] known-keys — Matched against the repository's `burja` key table and Polish Cipher Bureau key sheets (`CAW I.301.8.631/4 p. 59` for Burja; `I.301.8.665` interlinears for Kaspij; `I.301.8.664/3 p. 53` for Kwadrat).
- [x] print — Checked published collections of 1920-1921 Soviet naval and military radiograms and Polish Cipher Bureau historiography; no printed edition reproduces this intercept.
- [x] key-rebuild — Verified every multi-occurrence pair assignment across independent messages; avoided single-occurrence key additions and bracketed all repaired words honestly in `reading.md`.
- [x] retry — Tested alternate parity alignments around damaged or irregular groups and locked the alignment in `key.json` and `replay.py` with `0.0%` unmarked differences.
- [ ] physical — Archival 2.0x page renders from the CAW-WBH PDF scan resolve all legible digits; remaining dotted or edge-clipped characters reflect 1920-1921 wireless reception gaps on the original sheet.
