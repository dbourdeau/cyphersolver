# ZEMLA / SATURN · Ukrainian Soviet Missions (Warsaw, Berlin, Prague, Vienna, Danzig), 1921–1922

Status: read in part
Method: key recovered from ciphertext-only
Strict word count: 181 of 254 cipher words read (73 holes, 71.26%) across 11 counted telegrams; 187 of 265 (78 holes, 70.57%) across all 12 telegrams (`9521` at 6/11 = 54.55% is marked `decoded, not read` and left out of the counted total).

## Corpus and archival witnesses

Twelve five-digit figure telegrams intercepted by Polish signals intelligence (Oddział II NDWP, Biuro Szyfrów) between 14 November 1921 and 9 June 1922 and preserved in the Central Military Archive in Warsaw (CAW-WBH):

- `CAW-WBH I.301.8.653, part 1`, PDF p. 103: `9528` (`ZEMLJA`, Warsaw to Prague, 10 March 1922).
- `CAW-WBH I.301.8.653, part 4`, PDF pp. 40–42 and 44–50: `9520` (`semlia`), `9521` (`Zemla`), `9522` (`Semlja`), `9529` (`zemlja`), `9523` (`Zemlay`), `9524` (`ZEMLA`), `9525` (`Zemlija`), `9526` (`Zemlia`), `9530` (`zemlja`), and `9527` (`Zemlia`).
- `CAW-WBH I.301.8.660, part 7`, PDF p. 78: `11224` (`SATURN`, Warsaw to Danzig, 9 June 1922), which obeys the identical cipher specification and strip (`N=179, W=19, K=16, pad=2`).

Ten sheets (`9520–9528` and `11224`) are typed Polish intercept strips (`o` frequently typed for `0` and `I` for `1`); two (`9529` and `9530`) are handwritten Polish fair copies (`Odpis`) in the same clerk's hand. None of the twelve sheets carries any Polish cryptanalyst's decipherment, frequency tally, or marginal plaintext gloss. Scan links to the archived WBH PDFs are recorded in `profile.json` and `texts/*/cipher.txt`; no archive images are copied into this folder.

Five neighbouring Ukrainian mission intercepts in the same files belong to different cipher systems and remain open: `9205`, `9206`, `9207` (`CAW-WBH I.301.8.660/7` pp. 73–77), `11225` (`SATURNUS`, `CAW-WBH I.301.8.660/7` p. 79), and `6348` (`svesda`, `CAW-WBH I.301.8.653/4` p. 43). They are not part of this key folder.

## Complete cipher specification

Every parameter required to encipher or decipher an intact message is carried inside the message itself:

1. **Telegraph group counters:** Strip standard 25-group postal check markers (`00025`, `00050`, `00075`, `00100`; never `00000` or data groups such as `00063`).
2. **Self-checking indicator groups (`g03`, `g07`, `g10`):** In the remaining 1-indexed five-digit groups `g01, g02, ...`, groups `g03` (index 2), `g07` (index 6), and `g10` (index 9) hold 15 indicator digits with three decimal complement checks:
   - Plaintext length `N = int(g07[0] + g07[2] + g07[4])`, checked by `N + int(g03[1] + g07[1] + g10[1]) == 1000`.
   - Column count `W = int(g03[2] + g10[2])`, checked by `W + int(g03[3] + g10[3]) == 100`, with `gcd(W, N) == 1`.
   - Additive key `K = int(g03[0] + g03[4])`, checked by `K + int(g10[0] + g10[4]) == 100`.
   - Trailing zero pad count `pad = int(g07[3])` (`0` to `4` zeros appended at the end of the message so the `2*N` body digits fill a whole multiple of 5; `(2*N + pad) % 5 == 0`).
   Removing `g03`, `g07`, `g10` and the final `pad` zeros leaves exact body length `2*N`.
3. **Strip layout (`strip46.tsv` and `strip33.tsv`):**
   - Primary 46-sign strip (`M = 46`, 11 of 12 telegrams): slots `0..2` = `. , -`; slots `3..35` = 33-cell Ukrainian-Russian Cyrillic strip `а б в г д е е ж з і и й к л м н о п р с т у ф х ц ч ш щ ы ь э ю я` (where slots `8` and `9` are two homophones for `е`, and slot `12` is dotted `і`, used both in pre-1918 Russian endings such as `пребыванія` / `сообщіте` and in Ukrainian `Нові шляхи` / `і`); slots `36..45` = `1 2 3 4 5 6 7 8 9 0`.
   - 33-letter variant strip (`M = 33`, telegram `9529`): omits punctuation and numerals while keeping `а..ь` at indices `3..32` and wrapping `э, ю, я` (`33..35 mod 33`) into indices `0..2`.
4. **Substitution with key `K` and running mod-10 position counter:**
   For plaintext sign at 0-indexed position `pos = 0 .. N-1` with strip slot `s` (`0 .. M-1`), encipherment subtracts `K` and adds `pos % 10` modulo `M`:
   `C0 = (s - K + (pos % 10)) % M` (giving a two-digit number `00 .. 45`, or `C0 + M < 100`), split into tens digit `R = C0 // 10` and units digit `C = C0 % 10`.
   Decipherment recovers the strip slot via `s = (10*R + C + K - (pos % 10)) % M`.
5. **Step-`W` decimation into `W` columns and vertical `R|C` fractionation:**
   Write `q, rem = divmod(N, W)`. Under the Primary grid rule, the `N` cells form `W` columns `c = 0 .. W-1` whose heights are `h_c = q + 1` for `c = 0 .. rem - 1` and `h_c = q` for `c = rem .. W - 1` (row-major cells `0 .. N-1`). Plaintext index `pos = 0 .. N-1` is placed at cell `((pos + 1) * W - 1) % N`, which fills whole columns top-to-bottom in column order `c_k = (W - 1 - k * rem) % W` (`k = 0 .. W-1`).
   For transmission, columns are read out left-to-right `c = 0 .. W-1`; in each column `c`, all `h_c` tens digits `R` (top-to-bottom) precede all `h_c` units digits `C` (top-to-bottom).
6. **Documented clerk variants and physical reception defects:**
   - `9528` (Variant 1, right-to-left column readout): columns read out from right to left (`heights = [q]*(W-rem) + [q+1]*rem`, plaintext column sequence `c_k = (k * rem) % W`).
   - `9529` (Variant 2, `M = 33` strip with stride `-2 mod 19`, plus one skipped 5-digit group in `c01` at body offset 40 and two missing digits in visibly 3-digit group `R4g9 = 033` at offset 170 on the handwritten `Odpis`).
   - `9523`: indicator group `g07` itself was dropped in transmission (shifting `g10` to `g09`, where `W=7` and `K=17` complements hold and `N_comp = 9?1` with 16 body groups uniquely fixes `N=39, pad=2`); column stride `+2 mod 7` (sender wrapped modulo 40 instead of 39).
   - `9520`: two 5-digit `C`-halves dropped in reception (`c05` at body offset 59 and `c12` at body offset 119; 10 character places masked as `?`).
   - `9524`: visibly 4-digit group `R3g3 = 3?15` lacks 1 digit at body offset 108 and has `d2` overstruck (`3/5`).
   - `9527`: 1 spurious extra 5-digit group `68986` (`R7g9`, body offset `380..385`, making raw body 445 digits against `2*N = 440`) deleted.
   - `9530`: sender made 1 wraparound slip after `c11` (jumping to `c01` instead of `c00` and appending skipped `c00, c12` at the end), and the Polish handwritten `Odpis` omits 50 digits (10 five-digit groups) near the end before `81813 20000`, truncating 14-letter blocks `P00` and `P19`.

## Training/holdout split and statistical validation

Before cryptanalysis, `9520`, `9523`, `9525`, and the final 25 cipher groups of `11224` (after counter `00050`) were sealed as holdouts. The key tables and Primary/Variant decoder rules were derived solely on the training set (`9521, 9522, 9524, 9526, 9527, 9528, 9529, 9530`, and `11224` groups 1–50) and then frozen:

- **Pure zero-parameter blind holdout tests:**
  - `9525` (`N=137, W=13, K=1, M=46`): **0 free parameters**, decodes immediately to `19/21` strict words (`90.48%`), Russian 4-gram score `-0.910` vs `-1.892 ± 0.075` on 200 `R|C`-preserving shuffled controls (`z = +13.18`, `0/200` control beats).
  - `11224` sealed tail after `00050` (`63` signs across blocks `c12..c18`): **0 free parameters**, Russian 4-gram score `-1.019` vs `-1.879 ± 0.131` (`z = +6.56`, `0/200` control beats).
- **Whole-corpus `docs/_validate.py` (`ru_validate.py` on `validation.tsv`):**
  Across all `1595` de-additived letter tokens (`65` strip-slot types), real score is **`-2.953`** against Null 1 random keys `-6.141 ± 0.276` (`max -5.322`, `z = 11.6`) and Null 2 shuffled-token annealed keys `-3.96 ± 0.053` (`max -3.908`, `z = 19.1`), verdict **`pass`**; the negative `--control` check fails as required.
- **Matched-effort controls across variant and gap search spaces (`controls.tsv`):**
  Every edited or variant wire was tested against 200 `R|C`-shuffled controls given the full search budget (`9520` all 253 post-`g10` 5-digit boundary pairs: `z = +5.25, 0/200`; `9527` all 89 single-group deletions: `z = +12.88, 0/200`; `9529` all 1,368 `M x rev_h x start x stride` choices: `z = +11.01, 0/200`; `9530` all 232 single-slip wraparound orders: `z = +16.73, 0/200`). On the two short 37–39-character variant wires `9528` and `9523`, 200 controls beat the real text `0/200` times under the 24 canonical-start grid choices (`z = +5.19` and `+4.49`); when controls are also allowed all `W` arbitrary starting columns (`216` choices on `9528`, `168` on `9523`), short-string 4-gram maxima beat `9528` `2/200` times (`p = 0.015, z = +3.77`) and `9523` `7/200` times (`p = 0.040, z = +1.93`). Both readings use the canonical starting column (`start = 0` for RTL `9528`; `start = W - 1 = 6` for `9523`) and name the historically attested sender or subject (`Филипович`, `Шумский`).

## Historical context and verified persons

The twelve telegrams record diplomatic, trade, cooperative-transit, press, and personnel traffic of the missions of the Ukrainian Socialist Soviet Republic (UkrSSR) in Central Europe between November 1921 and June 1922:

- **Oleksandr Yakovych Shumsky** (`Шумский` / `Szumski`, 1890–1946): UkrSSR Plenipotentiary Representative (`Polpred`) in Poland (Warsaw) from 1 October 1921 (*Dokumenty vneshnei politiki SSSR* [DVP SSSR], vol. IV, docs. 244 and 304, pp. 381, 474). Appears in `9523, 9525, 9527, 9528, 9529, 11224`.
- **Isai Yakovlevich Khurgin** (`Хургин` / `Churgin`, 1887–1925): First Counsellor of the UkrSSR Mission and UkrSSR Trade Representative in Warsaw from September 1921, later in London and first chairman of Amtorg in New York (*Entsyklopediia istorii Ukrainy*; TsDAVO Ukrainy f. 4, op. 1, spr. 549, fol. 28v). Appears in `9520–9524, 9526, 9530, 11224`.
- **Volodymyr Khrystyianovych Aussem** (`Ауссем`, 1879–1937): UkrSSR Plenipotentiary Representative in Germany (Berlin, Maaßenstr. 13), 1921–1923 (*Sovetsko-germanskie otnosheniia / Moskva–Berlin*; TsDAVO f. 4, op. 1, spr. 549). Appears in `9520–9522, 9529`.
- **Mykhailo Vasylovych Levytsky** (`Левицкий` / `Lewicki`, 1891–1933): UkrSSR Plenipotentiary Representative in Czechoslovakia (Prague, Náplavní 7), 1921–1923 (*Entsyklopediia Suchasnoi Ukrainy*). Appears in `9523, 9525, 9529`.
- **Yurii Mykhailovych Kotsiubynsky** (`Коцюбинский` / `Kociubinski`, 1896–1937): UkrSSR Plenipotentiary Representative in Austria (Vienna, Hotel Palace, Mariahilferstrasse), 1921–1922 (DVP SSSR, vol. III, p. 512; vol. V). Addressee of `9527`.
- **Yuda Semyonovich Nowakowski** (`Новаковский` / `Nowakowskij`, 1879–1933): Authorized Representative of Narkomvneshtorg (NKVT) of the UkrSSR in Berlin, London, and Prague, 1921–1926 (*Moskva–Berlin*, p. 91 n. 5; TsDAVO f. 4, op. 1, spr. 549, fol. 8v). Sender of `9530`.
- **Matvei Mikhailovich Lomowski** (`Ломовский` / `Lomowski`, 1887–1981): Soviet/Ukrainian trade representative in Prague (Náplavní 7), accredited March 1922 (TsDAVO f. 4, op. 1, spr. 549, fol. 8v). Addressee of `9526, 9528`.
- **Ivan Mykhailovych Sijak** (`Сияк` / `Sijak`, 1887–1937): Secretary of the UkrSSR Plenipotentiary Mission in Warsaw; co-signed the 24 January 1922 Warsaw border protocol (DVP SSSR, vol. V, p. 61). Transmitted `11224`.
- **Saul Grigoryevich Bron** (`Брон`, 1887–1938): Authorized Representative of RSFSR Narkomvneshtorg attached to Sovnarkom UkrSSR in 1921–1923 and member of Sovnarkom UkrSSR; later chairman of Eksportkhleb and Amtorg (*Moskva–Berlin*, footnote on S. G. Bron). Directs Vukospilka raw-material exports and grain purchases in `9526` and `9530`, and proposes Khurgin's London candidacy to Krasin in `11224`.
- **Leonid Borisovich Krasin** (`Красин`, 1870–1926): RSFSR People's Commissar of Foreign Trade and Soviet Representative in London (DVP SSSR, vols. III–V). Named in `11224`.
- **Naum Mykhailovych Kaliuzhny** (`Калюжный`, née *Sheitelman*, 1886–1937) and **Hryhorii Fedorovych Poddubny / Piddubnyi** (`Поддубный`, née *Tovmachov*, 1886–1937): Soviet Ukrainian diplomat-publicist posted to Vienna in 1922 to organize pro-Soviet Ukrainian periodicals and Sovietophile Ukrainian publicist active in Vienna in 1922; discussed in `9527` as editors/contributors for a proposed Soviet Ukrainian newspaper in Vienna titled `Нові шляхи` (precursor to Vienna's *Nova Hromada*).
- **V. Filipovich** (`Филипович` in `9528`): Member of the Russian-Ukrainian / Unified Ukrainian Cooperative foreign-trade delegation (DVP SSSR, vol. IV, doc. 146, pp. 230–231), inquiring in `9528` about the price of santonin (`сантонин`, a principal Soviet pharmaceutical export commodity, DVP SSSR, vol. IV).

Secondary personnel named only by surname or given name (`Поляков` in `9520`, `Kunri` in `9524`, `Тур` in `9525`, and `Холодный`, `Андрей`, `Иванов` in `9529`) are left without guessed given names or patronymics where archival rosters do not uniquely fix one individual.

## Transcription doubts

- `d3` of `L2g1` (`9521`, group 12, `23?11`) - read: `?`; checked: image, decode; native scan `653/4` p. 41 shows a physical typewriter overstrike of `1` and `5`; masked as `?` so `[?1906]` is counted as a hole (`alternatives.tsv` records `23111 -> 1`).
- `d2` of `02520` (`9522`, group 18, `02520`) - read: `2`; checked: image, decode; native scan `653/4` p. 42 at 4x magnification shows a lightly inked `2` ribbon impression matching `2` in `26558` and satisfying the `W` and `C`-digit geometry.
- `d2` of `R3g3` (`9524`, group 25, `3?15`) - read: `?`; checked: image, decode; native scan `653/4` p. 46 shows `3` overstruck on `5` inside a four-digit group; masked as `?` so `[?Получение]` and `[?этого]` are both counted as holes.
- `d1` of `R1g1` (`9527`, group 1, `?1013`) - read: `?`; checked: image, decode; native scan `653/4` p. 50 has a heavy dark margin stroke obscuring `d1`; masked as `?` so `[?советскую]` is counted as a hole.
- `d5` of `R4g13` (`9527`, group 52, `1110?`) - read: `?`; checked: image, decode; fifth figure added in red pencil on `653/4` p. 50; masked as `?` so `[?или]` is counted as a hole.
- `d1` of `R12g5` (`9529`, group 113, `00954`) - read: `0`; checked: image, decode; native scan `653/4` p. 44 shows a low closed oval `0` contrasting with the tall ascending loop of `6` in adjacent `13016` (`alternatives.tsv` records `60954`).
- `d1` of `R8g7` (`9530`, group 77, `61042`) - read: `6`; checked: image, decode; native scan `653/4` p. 49 shows the clerk's upper hook of `6` (and `0` at `R=4` would produce out-of-range pair `40+` / `?`; `alternatives.tsv` records `01042`).
- `d1` of `R5g5` (`11224`, group 44, `?1004`) - read: `?`; checked: image, decode; native scan `660/7` p. 78 at 5x zoom shows a typewriter overstrike of `o` (`0`) and `1` rather than `6`; masked as `?` (`[.]` before `[?Осуществление]`, removing phantom `г`).

## Remaining gaps

- `9520, two lost five-digit C-blocks (c05 and c12)` - blocker: needs-physical-access; the Warsaw intercept strip lacks 10 of 154 body digits, leaving `[?Прагой]`, `[?переведено]`, and `[…]` bracketed with no duplicate copy in CAW.
- `9521, overstrike in L2g1 (23?11) and four single-digit transmission or spelling slips` - blocker: illegible; typewriter overstrike `23?11` and four single-digit slips leave 6 of 11 strict words (54.55%, marked `decoded, not read`).
- `9522, 9523, 9525, 9526 and 9528, isolated single-digit reception slips with no second copy` - blocker: illegible; single clear digits on unique surviving intercept sheets yield isolated one-letter garbles (`[?подписью]`, `[?нр]`, `[?131]`, `[?соответственного]`, `[?вагонов]`, `[?Сообщите]`, `[?заключить]`, `[?публикации]`, `[?цену]`).
- `9524, four-digit overstruck group R3g3 (3?15), sender spelling [?подтвердите] and unresolved stretch засокиряю` - blocker: illegible; physical 4-digit overstruck group `3?15`, phonetic `[?подтвердите]`, and unresolved 9-letter `засокиряю` leave 6 of 10 strict words.
- `9527, two damaged scan figures (?1013, 1110?) and localized reception garbles in blocks c12 and c17` - blocker: illegible; two damaged figures and localized tens-digit corruption on the sole Warsaw sheet leave 13 of 35 words bracketed.
- `9529, seven missing digits and cursive copyist slips on the Polish handwritten Odpis` - blocker: needs-physical-access; CAW preserves only a clerk's handwritten `Odpis` missing 7 digits and carrying cursive `8`-for-`2` copy errors, without the original telegraph tape.
- `9530, fifty omitted tail digits and copyist slips on the Polish handwritten Odpis` - blocker: needs-physical-access; the surviving handwritten `Odpis` omits ten five-digit groups near the end (truncating blocks `P00` and `P19`) without the original telegraph tape.
- `11224, typewriter overstrike R5g5 (?1004) and seven single-digit reception slips` - blocker: illegible; overstrike `?1004` and seven isolated single-digit slips on the sole Warsaw-to-Danzig sheet leave 19 of 27 strict words.

## Escalation

- [x] siblings — Checked all local CAW-WBH `I.301.8.653` (parts 1–6) and `I.301.8.660` (parts 1–7) PDFs for duplicate receptions or continuation sheets; none exist for `9520–9530` or `11224`, and neighbouring `9205–9207`, `11225` (`SATURNUS`), and `6348` (`svesda`) were tested and shown to use different cipher systems.
- [x] clear-pages — Inspected adjacent folios in `CAW-WBH I.301.8.653/1`, `653/4`, and `660/7`, plus all 49 images of TsDAVO Ukrainy f. 4, op. 1, spr. 549 (viewer id `41046`, Aussem's Berlin reports and two deciphered November–December 1921 telegrams); none contains a clear copy or key of `9520–9530` or `11224`.
- [x] known-keys — Tested all 249 CAW `I.301.8.631` tables and all merged Soviet cipher targets on Cyphersolver `upstream/main`; none matches the `Zemla` / `SATURN` complement-indicator step-`W` `R|C` system.
- [x] print — Searched `PRINT_INDEX.tsv`, *DVP SSSR* vols. II–VI, *Moskva–Berlin*, *Ukrainska RSR na mizhnarodnii areni*, Nowik, and Pepłoński for correspondents, dates, and decoded Russian and Ukrainian phrases; none of the twelve telegrams is printed.
- [x] key-rebuild — Recovered all 46 slots of `strip46.tsv` and all 33 slots of `strip33.tsv` completely (`key: recovered`); remaining holes come solely from physical overstrikes, dropped groups, or reception digit errors rather than unknown strip slots.
- [x] retry — Audited every group of all 12 sheets against native scan images at 2x–5x zoom, localized every dropped/extra group boundary exhaustively, and recorded doubtful scan alternatives in `alternatives.tsv` without counting repairs as strict words.

## Reproduction and disclosure

Run from the repository root:

```sh
python3 targets/zemla1921/replay.py
python3 docs/_replay.py zemla1921 --check
python3 targets/zemla1921/ru_validate.py
python3 docs/_check_profile.py zemla1921
python3 docs/_check_reading.py zemla1921
```

AI disclosure: AI assistants (Gemini) were used for two-pass scan transcription, ciphertext-only cryptanalysis, statistical validation, historical source checking, and an internal blind second-model review against the native archival images.
Human review: none (Craig Vander Galien's review pending). Credit: Craig Vander Galien (`vandergalien`).
