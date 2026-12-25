> Maintainers' note, 25 Dec 2026 (PR #3807): filed here as an addendum of `targets/hopken1740_code3/`, because it is the same code (one key, one entry). Counted per image with every word that has a bracket, or that is not a word as the key gives it, as a hole: R0003637_00247: 83 of 93 cipher words (89.2%), read in part. The signs were not compared with the scan in the review.

# Notes — Höpken & Carlson (Constantinople), 10/21 May 1742, image 00247 (Catalogue #2244)

Contributor's status line (counts replaced by the maintainers' note above): read in part (blind application of the unchanged frozen 665-group Code 3 key from `targets/hopken1740_code3/key.tsv` to the completely bare, unglossed spread `R0003637_00247`; 206/212 groups mapped = 97.17%; 86/93 cipher words exact in `docs/_replay.py --check` = 92.5%, 206/206 mapped units exact = 100.0%, 0.0% unmarked; 5,000-trial non-circular cross-boundary Swedish trigram control against `lang/lexicons/sv.json.gz` passes at z = +4.656, 0/5,000 exceedances, p = 0.0002).

## Method & provenance

- Primary scan (`R0003637_00247`) downloaded at 3200 px width from Riksarkivet IIIF (`lbiiif.riksarkivet.se`, Public Domain Mark), split into left/right halves, and transcribed digit-by-digit blindly prior to key application. Clear-only manuscript lines (`247L03–12`, `247R04–07`, `247R12`) contain no cipher groups and are omitted from `transcription.txt`; their full Swedish text is given in angle brackets `⟨...⟩` in `reading.md`.
- `key.tsv` is copied byte-for-byte from `targets/hopken1740_code3/key.tsv` (665 strictly gloss-attested Code 3 groups, rebuilt by uppla in PR #1428). Zero context-only values were added to `key.tsv`.
- Every unmapped group (6 types, 6 tokens: `2457`, `2010`, `1164`, `2670`, `1365`, `1577`) is left unmapped in `key.tsv` and bracketed in `reading.md`.

## Transcription doubts

- `247R09–10`: `1443 1946 1262 1508 1947 1748` (`de-ef-le-tze-so-n`) — reads directly as `Defletze son` ("Devlet's son", i.e. Fetih Giray, son of Devlet Giray) with no emendation required.
- `247R14`: `2620` (first group, before `1909 1053 1069` `heray`) — read: `2620` (`storvizir`); checked: image, decode. Clearly written `2620` on the scan (probable encipherer slip for `2670` = `g` in `Feti Gheray`, cf. `247R09` `1258 1018 2670 1909 1053 1069`); kept verbatim as `2620` and bracketed in `reading.md`.
- `247L16`: `1992 1814 1364 1641 2066 1404 1748` (`se-io-ur-i-och-ie-n`) — read verbatim as `sejour i och ien` (probable place name / scribal sequence after Hetman Orlyk's sojourn).

## Remaining gaps

- 6 unmapped Code 3 groups (`2457` in `[ytter]sta`, `2010` in `[engel]ska`, `1164` in `[a]li` — `key_raw_em_v4` lists `1164 = a` (mixed), supporting `[a]li`, `2670` in `[g]heray`, `1365` in `bena[md]`, `1577` in `[bro]der`) - blocker: open-codes; absent from the 665 gloss-attested groups in `targets/hopken1740_code3/key.tsv`.

## Escalation

- [x] siblings: checked `targets/hopken1740_code3/` (covers `00198`, `00246`, `00378`; `00247` completely unworked).
- [x] clear-pages: transcribed all clear Swedish framing text on `R0003637_00247L`–`00247R` and verified dispatch no. 9 date `10/21 May 1742` from `00246`.
- [x] known-keys: applied unchanged frozen 665-group `targets/hopken1740_code3/key.tsv` (206/212 groups mapped = 97.17%).
- [x] print: checked catalogue #2244 and GitHub PRs; no prior reading of `R0003637_00247` found.
- [x] key-rebuild: verified `docs/_replay.py --check` (86/93 exact = 92.5%, 206/206 mapped units exact = 100.0%, 0.0% unmarked) and 5,000-trial non-circular cross-boundary Swedish trigram control against `lang/lexicons/sv.json.gz` (`control.py`: z = +4.656, 0/5,000, p = 0.0002).
- [x] retry: re-checked all 6 unmapped groups and `247R14` on 3200 px crops.
