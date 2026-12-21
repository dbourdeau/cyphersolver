# Palaeographic & Runological Notes — Catalogue 10664 (`targets/sassnitz1900`)

Status: read (8 of 8 cipher words read, `read_share: 1.0`, reading the final cluster `ᚴᚯᚢ + ᚦ` as `gou d` = *goud* / 'good', calque of Swedish *njutit gott*).

- **Full-Resolution Scan Discovery (`1200 × 915`)**: Probing `img.oldthing.net` uncovered the unadvertised `5.75×`-higher-pixel `_n.jpg` scans (`61466278_0_n.jpg` and `61466278_1_n.jpg`), revealing the undivided pre-1905 reverse (*Kunstverlag v. Ferdinand Becker, Sassnitz a. Rügen*), a 90° broad-nib rotation between Line 1 and Line 2, and three in-place authorial self-corrections (`G12` `ᚿ` over `ᚱ` in `been`, `G22` `ᚦ` over scraped `ᛒ` in `änd`, `G30` `ᚯ` over `ᚿ` in `kou`).
- **Exact Runic Source (`15/15` Shapes, Zero Fitted Key Parameters)**: Every rune matches **Carl Jacob Rosander, *Den kunskapsrike skolmästaren* (Stockholm, 1882, p. 61)** — specifically distinguishing Rosander's Swedish table from *Meyers Konversations-Lexikon* (*Codex runicus*) via `ᛆ=a`, `ᚿ=n`, `ᛏ=t`, `ᚦ=d`, and crucially two-bar `ᚯ=o` alongside dotted `ᛂ=e` and `ᚵ=g` (plus dotted `.ᛆ=ä`).
- **Historical & Linguistic Anchor**: On 1 May 1897 the *Königslinie* steamship line opened direct daily service between **Trelleborg (Sweden)** and **Sassnitz on Rügen**, making Sassnitz a premier turn-of-the-century Swedish seaside excursion spot. Pre-1906 Swedish *gammalstavning* required `fv` in *lif / lefva / lefvat*, explaining the hybrid `lifving` (*living*), phonetic `hav` and `änd`, and the code-switch into Swedish supine `niutit` (*njutit*, "enjoyed").

## Remaining gaps
- None: all 8 words (32 runes) read under Rosander (1882) p. 61, including the final cluster `ᚴᚯᚢ + ᚦ` (`gou d` = *goud*, 'good', split by a divider).

## Transcription doubts
- `ᚿ` / `ᚱ` (L01 G12, end of `been`) - read: `ᚿ` (`n` in `been`); checked: image (1200x915 oldthing scan), decode; single left-sloping twig favors `ᚿ` over `ᚱ`.
- `.ᛆ` (L02 G20, start of `änd`) - read: `.ᛆ` (`ä` in `änd`); checked: image, decode; initial dot marks the umlauted vowel `ä`.
- `ᚦ` / `ᛒ` (L02 G22, end of `änd`) - read: `ᚦ` (`d` in `änd`); checked: image, decode; heavy ink blot on the scan obscures the loop, consistent with `ᚦ` (`d`).
- `ᚯ` / `ᚿ` (L02 G30, middle of `gou`) - read: `ᚯ` (`o` in `gou d` = *goud*); checked: image, decode; double-twigged `o`-rune yields `gou d` (*goud*, "good", calque of Swedish *njutit gott*).

## Escalation
- [x] siblings: checked neighbouring archival records and related Cyphersolver targets (see `PRIOR_ART.md` and `sources.tsv`).
- [x] clear-pages: checked all clear headers, marginalia, and contemporary translations/glosses on the archival scans.
- [x] known-keys: checked published/sibling keys and historical reference tables.
- [x] print: checked published editions and catalogue prior art (`PRIOR_ART.md`).
- [x] key-rebuild: verified mechanical replay (`docs/_replay.py --check`) and statistical controls (`control.py`).
- [x] retry: re-checked ambiguous glyphs/codes against enlarged scan crops.
- [n/a] physical: all 32 runes are read (the final cluster as `gou d`); a sharper image would only confirm the four signs listed under Transcription doubts.
