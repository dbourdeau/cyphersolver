# Prior-art search · Catalogue 6247 (`fatma1921`, cipher "Фатьма")

Date of search: 27 December 2026.

## 1. Cyphersolver repository, catalogue, and open pull requests
- Catalogue entry `#6247` (`https://cyphersolver.com/solve/6247.html`): status **open** ("Karakhan from Moscow to Tashkent, cipher dispatch ending no. 385", CAW-WBH `I.301.8.653`, part 2, PDF pp. 12–15).
- Searched `upstream/main` (commit `c7cf1dd8ce`, 141,666 files across 2,501 target folders, plus `docs/_manifest.py`, `docs/pages.json`, `docs/progress.json`, `docs/keys.json`, `docs/_open_prs.json`, `docs/_claims_remote.json`, `docs/_queue.json`, and `catalogue.json` / `results.json`) for `6247`, `Фатьма`, `Fatma`, and Karakhan dispatch `385`: **0 solutions, 0 target folders, and 0 open PRs or claims**.
- Checked all 53 unique 1919–1923 Cyrillic two-digit tables across `targets/` on `upstream/main` (including `moscow1920tchk`, `kaspij1920`/`1921`, `solnze1921c1..c4`, `raion1921`, `swet1921`, `anchar1921`, `djim1921`, `sirius1921`, `oreol1920`, `kwadrat1921`, `burja1921`, `zarnica1920`, `trud1920`, `krassin1921`, `kubaniec1920`, `palba1920`, `moskva1920`, `moroz1922`): maximum overlap with the 96-pair `fatma1921` table is `7/96` (`7.3%`, `solnze1921c4`), at random chance.
- Tested `targets/moscow1920tchk` (spring 1920, `#12166`, same 100-pair Moscow–Tashkent family) directly on `#6247`: `z = +0.14` (`448/1000` shuffles, null).
- `targets/karakhan1921` is an unrelated 29 April 1921 NARA M316 Moscow–Berlin four-figure wire (`Nr 1979/S`).
- Tested the recovered `fatma1921` table against 247 digitized CAW Soviet cipher intercepts: **0 other matches**, consistent with Karakhan retiring "Фатьма" as compromised in this telegram.

## 2. Polish Cipher Bureau archive volumes (CAW-WBH)
- Inspected full-resolution PDF scans of `CAW-WBH I.301.8.653`, part 2, pp. 12–15: **0** contemporary Polish Cipher Bureau interlinear glosses or translations.
- Searched all five volumes of the Polish Cipher Bureau's solved-cipher notebooks (`CAW-WBH I.301.8.631/1–5`, *Księgi rozwiązanych szyfrów*): **0 matches** for `Fatma`/`Фатьма`, `Taszkient`/`Tashkent`, `Gopner`, `Zlata`, `Rewekka`, or `Winogradow`.
- Searched digitized pages of `CAW-WBH I.301.8.653` (1,044 pages) for a second copy or Bureau translation using distinctive group runs (`61215`, `04252`, `72356`, `17203 01100`): **none found** (sole surviving copy).

## 3. Published diplomatic editions, Polish histories, and public repositories
- *Dokumenty vneshnei politiki SSSR* (`DVP SSSR`, Vols. II–VI, full text): **0 matches** for `"окончательно провален"`, `"установление шифров"`, `"ненадежн"`, or `"372"` with simultaneous clear/cipher transmission. Vol. IV (pp. 714–715, 799–800 note 106) independently attests Marcel Rosenberg's spring 1921 journey from Moscow via Tashkent to Kabul as legation secretary carrying the treaty ratification to Yakov Surits.
- Russian web queries:
  - `"составление шифров производится только центром" OR "считаем окончательно проваленным" Карахан Ташкент 1921` -> **0 matches**.
  - `"все присланные вами ключи" OR "подробные инструкции привезет Розенберг" Ташкент Суриц 1921` -> **0 matches**.
  - `"61215 04252" OR "I.301.8.653/2" "6247" OR "Карахан" "Виноградов" "Ташкент" 1921 шифр` -> **0 matches**.
- Polish literature, DECODE, Cryptiana/Tomokiyo, George Lasry, Zenodo, and GitHub queries:
  - `"653/2" OR "I.301.8.653" "Karachan" OR "Taszkient" OR "Fatma" OR "Suric" OR "Rozenberg" Nowik OR Peplonski OR CAW` -> **0 decipherment matches**.
  - `"Bitwa o Ukrainę" OR "Bitwa warszawska" OR "Pepłoński" "Karachan" "Taszkient" OR "Fatma" OR "385"` -> **0 matches**.
  - `"Fatma" OR "Фатьма" cipher OR szyfr OR шифр Tashkent OR Taszkient OR Ташкент 1921 Karachan OR Karakhan` -> **0 decipherment matches**.
  - `"I.301.8.653" OR "653/2" "Tashkent" OR "Karakhan" OR "Fatma" DECODE OR Zenodo OR Lasry OR Cryptiana` -> **0 decipherment matches**.
- Checked `ww1ciphers.com` sequentially (`/family/non-german-soviet-russia`, `/messages/non-german-unidentified/x-soviet-diplomatic-radiograms-i-301-8-653`, and `/message/caw-wbh-i301-8-653-2-p012`): `CAW 653/2` pp. 12–15 (`#6247`) is absent (`653/2` skips from p. 6 to p. 19), and the four sibling February 1921 Moscow–Tashkent `ZLATA` wires in `653/1` (`p. 14`, `p. 13`, `pp. 113–119`, `p. 7`) are listed as `Not deciphered`.

## 4. Unchecked sources
- Closed Russian archival holdings (AVPRF and RGASPI in Moscow) and unindexed physical folders at CAW Warsaw were not accessed. Accordingly `conditions.prior_solution.exists` is set to `"unknown"` in `profile.json`.
