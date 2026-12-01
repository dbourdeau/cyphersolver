# BnF Espagnol 318 no. 93: Lorenzo Suárez de Figueroa (Venice, 24 Feb 1504) — partial key, scan revision, and validation

Status: in progress (54 sign/ligature labels and 23 multi-occurrence code groups firm; 55 rare code groups and 2 singleton signs open; decoded, not read; recorded under Paolo Rosson's Oct 2026 public reading)

Split on 14 Oct 2026 from `esp318` (the whole volume, catalogue no. 9) under the one-key rule (George Lasry,
14 Oct 2026). *(Sept–Oct 2026 state below preserved for the record; see `## 28–30 Nov 2026` further down for the
partial key, scan revision, and provenance relative to Paolo Rosson's Oct 2026 public reading.)* Until 21 Oct 2026
this entry also held no. 94, the viceroy of Sicily's letter (Messina, 1503), with no shared key claimed. Michael Brackx
then recovered no. 94's alphabet and part of its code ([issue #62](https://github.com/dbourdeau/cyphersolver/issues/62))
and found it in a different key from no. 93; the check here agrees (no. 93's commonest groups `gto` ×21, `pie` ×19,
`heg` ×13, `zoe`, `zoc`, `hug` never occur in no. 94, and no. 94's `qa`, `rah`, `mny`, `qag` are absent from no. 93
except `pif` twice), so **no. 94 now has its own entry, [`targets/esp318no94/`](../esp318no94/NOTES.md)**, and this one
covers no. 93 only. The other ciphered letters of Espagnol 318 are different ciphers, each with its own entry and page:
[`targets/esp318/`](../esp318/NOTES.md) (no. 92, the *Cifra general*), [`targets/federico1497/`](../federico1497/NOTES.md)
(no. 5, Escrivà's cipher), [`targets/esp318no94/`](../esp318no94/NOTES.md) (no. 94, alphabet recovered by Brackx,
[issue #62](https://github.com/dbourdeau/cyphersolver/issues/62)), and [`targets/esp318no95/`](../esp318no95/NOTES.md)
(no. 95, Lasry's alphabet, extended and corrected by Brackx in [issue #63](https://github.com/dbourdeau/cyphersolver/issues/63)).

`ct93_eye.txt` and `solve93.py` moved here (the script now reads the Spanish model `lm.py` / `lm_tabs.pkl` from
`targets/esp318/`). The scans (`full/f118r.jpg` … `full/f121v.jpg`), the segmentation of f. 118r
(`f118r_glyphs.pkl`, `ov/m93a.png`) and the literature (`lit/`, with Quirantes's photographs of the Gran Capitán key
sheets in `lit/crypt/img/`) stay in `targets/esp318/`. Session of 17 Sept 2026.

## 23 Oct 2026: Brackx's full transcription (v3) and the joint solver

Michael Brackx ([issue #93](https://github.com/dbourdeau/cyphersolver/issues/93)) re-read both pages (33 + 17 lines)
at full resolution from the BnF IIIF images and posted **transcription v3**, now `transcription_v3.txt` (credit:
Michael Brackx, @brackxm, with Claude Code / Claude Opus 5.5): **1,322 tokens** (`python docs/_check_profile.py --measure`),
968 signs (53 types) and 354 code groups (73 types). It **supersedes `ct93_eye.txt`** (f. 118r ll. 1-21 only, groups
split into letters), which is kept for the record of the 17 Sept run. Label splits from his v2: the ρ-like sign is four
shapes (`p` 96, `E` 25, `R` 15, `P`/`Px` 5); underbarred `Z2`/`Y2`/`U2`; `luq` ×6 and `muy` ×3 stand.

His solver anneals a value for each sign (a letter or one of 40 letter pairs) and a word for each group (574 Spanish
words + 70 syllables, or unknown) together, scored by a character 5-gram (Celestina, Quijote) plus an encipherment
term (n log(n/N) per sign and per group). Controls from *Lazarillo de Tormes*, held out and enciphered like no. 93,
all solve with every letter right, including one matched to no. 93 (1,322 tokens, 54 sign types with 8 pairs, 338
group tokens): −3.21 per token. **No. 93 did not converge in that run:** best −3.64 per token (300k iterations × 3 restarts × 16)
and −3.50 (1.5M), against −4.18 for shuffled no. 93; the best keys disagreed on most signs and none read as Spanish.
**The simple nomenclator model (signs = letters/pairs, groups = words, Castilian literary spelling, with `gto` treated
as a code group) was ruled out.** Still untested at 23 Oct 2026: syllable signs beyond the 40 pairs, underbars as modifiers,
chancery or Aragonese/Catalan spelling, and Bergenroth's list.

## The letter, and its former companion

| no. | ff. | canvases | letter | code initials |
|---|---|---|---|---|
| 93 | 118–118v | 446–447 | Lorenzo Suárez (de Figueroa), ambassador at Venice, to the Catholic Monarchs, Venice, 24 Feb 1504. Wholly in cipher (save closing dateline) | c/g/h/l/m/n/p/q/r/t/z |
| 94 | 120–121v | 452–455 | The viceroy of Sicily to Ferdinand, Messina, 27 Apr 1503. Now its own entry (`esp318no94`, [issue #62](https://github.com/dbourdeau/cyphersolver/issues/62)) | m/q/n/r/p/l (Brackx's full count; the earlier g- reading of the sample was q-) |

f. 121v carries the superscription "Alto y muy poderoso prinçipe Rey y Señor", the wax seal, and a later Spanish
endorsement written sideways in the left margin: **"Del virrey de Siçilia en çifra"**. There is no decipherment
anywhere in the volume for either letter.

## What they are (17 Sept – 21 Oct 2026 notes)

Both are written the way the secretariat's ciphers are written: single invented symbols for letters, with homophones,
interleaved with groups of two to four Latin letters that are nomenclator entries. In no. 93 the groups read
`gto pie roe hug heg mat gnd gab zoe mae cpm lnq hoe hac zup qup gre zen gne` … *(see 28–30 Nov 2026 below: `gto` and
`gt` turn out to be single-letter signs, not nomenclator words)*; in no. 94 `gag rah mnb mms nob gik luy mei nen mok
pol pat par paq vaz mal nyb nyl gob gib lob moe nak rag lue` …. The standalone symbols are `+ ÷ ʒ ff ıı :/ ⧻ 7`.

The initial range of the code groups is the discriminator. Three keys of this office are in print or reconstructed:

* **Escrivà no. 1** (the key of no. 5, `federico1497`): initials p-, q-, r-, s-, t-, v-, x-.
* **Cifra general de los RRCC** (the key of no. 92, `esp318`): initials v-, x-, y-, z-, b-, c-.
* **Gran cifra of the Gran Capitán, 1501–1504** — Bergenroth's reconstruction, BNE MSS 20.211/52, re-found by the
  CNI in 2018: initials h-, l-, m-, p-, q-, r-, s-, u-/v-.

Nos. 93 and 94 fall outside the first two and inside the third. One concrete hook noted in Sept 2026: Bergenroth reads
**LUQ = capitán**, and no. 93 has the group `lnq` / `luq` — *u* and *n* being the same two minims in this hand *(ruled
out in Nov 2026 below: `luq` reads `ha` across all six contexts in no. 93)*. Bergenroth also has `muy` = de, and `muy`
occurs in no. 93. Both Bergenroth's list and the CNI's are partial (Bergenroth's own sheet counts 89 unidentified
symbols), and most groups in nos. 93–94 are in neither. A second candidate, not yet compared: Galende Díaz's
file BRAH 9/15 opens with **"Cifra del visorrey" (ff. 1–6)**, which he describes but does not reproduce; since 26 Oct
2026 the file is known to be on DECODE as R9815–R9832 (ff. 1–6 = R9815–R9820, images restricted; see
`targets/esp318/NOTES.md`). No. 94 is a
viceroy's letter.

**Since 21 Oct 2026** (the paragraphs above are the state of 17 Sept): Brackx's reading of no. 94 ([issue #62](https://github.com/dbourdeau/cyphersolver/issues/62))
makes `mny` = de there, which is Bergenroth's `muy` = de, so no. 94 sits in the *Gran cifra* family; Brackx also
extended and corrected Lasry's reading of no. 95 in [issue #63](https://github.com/dbourdeau/cyphersolver/issues/63).
No. 93 uses `muy` only three times and its commonest groups begin outside Bergenroth's band, so it uses a distinct key.

The 17 Sept segmentation run over f. 118r (910 glyphs on 33 lines) split the clusters into two kinds: single signs with
letter-like frequencies (the p-with-loop sign in three drawings, 81 tokens; the `oo` ligature, 24; the heavy double bar,
22; the `ʒ`/h-like sign, 21; the `re` ligature, 15; `ꝺ`, 14; the triple stroke, 13; and `+ ÷ :/`) and letter groups that
recur as units (`zoc`, `zen`, `hac`, `mae`, `maq`, `muy`, `zup`, `gne`, `mat`, `zel`).

## The attempt that failed (17 Sept 2026)

If the letter groups were not code units but runs of letter-shaped signs (as the *Cifra general*'s alphabet is), a
plain homophonic solver on the character stream would break the leaf. Lines 1–21 of f. 118r were transcribed sign by
sign (`ct93_eye.txt`, 1,016 tokens, 40 distinct signs; `python docs/_check_profile.py --measure
targets/esp318no93/ct93_eye.txt`) and annealed against the Spanish 5-gram model from eight starts (`solve93.py`): the
best key scored −3.5 nats a token where real Spanish scores −1.8, and the output was vowel soup. The token statistics
showed why: 66 % of all `p` signs inside groups occurred inside `pie`, and the top trigrams (`pie` ×19, `gnꝺ` ×15,
`heg` ×13) were far too concentrated for letter runs. The Latin groups are atomic nomenclator units.

## Why it stopped on 23 Oct 2026

At the close of the Oct 2026 sessions, the *Gran cifra* survived only as Bergenroth's nineteenth-century reconstruction
in BNE MSS 20.211/52 (subsequently transcribed in `targets/esp318no94/texts/bergenroth_gran_cifra_codes.tsv`), BRAH 9/15
remained undigitised, and Brackx's v3 joint annealer ([issue #93](https://github.com/dbourdeau/cyphersolver/issues/93))
had not converged. The dates noted for whoever continued: no. 94 is Messina, 27 April 1503 — the day before Cerignola —
and no. 93 is Venice, 24 February 1504, in the weeks after the Garigliano.

---

## 28–30 Nov 2026: Partial key, scan revision over Brackx's v3, and provenance relative to Rosson (Oct 2026)

### 1. Prior public reading and provenance (`not independently blind`; `outcome.method = "read from existing decipherment"`)

1. **Paolo Rosson's Oct 2026 public reading (`first_break = false`):** On 9–11 October 2026, Paolo Rosson (working with `claude-opus-5-5`) published an online transcription, key table, 50-line Spanish reading, English translation, and Marin Sanuto source audit in [`pangoleen/cipher-readings` (`espagnol-318-no93`)](https://github.com/pangoleen/cipher-readings/tree/main/espagnol-318-no93) (commit `39c1c8df` of 11 Oct 2026; illustrated page at `https://pangoleen.github.io/cipher-readings/espagnol-318-no93.html`). On 14 October 2026—the same day `esp318no93` was split out of `esp318`—the repository's Cryptoole triage (`research/cryptoole/triage_A.json`, item `IT1504-12`) had already recorded Rosson's reading as awaiting integration.
2. **Why the 28 Nov 2026 recovery is not independently blind:** On 28 November 2026, `Gemini 4 Carbon` ran a joint sign-and-group simulated annealer (`probe_wsa.c`, reproduced in `reproduce_discovery.py`) over Michael Brackx's `transcription_v3.txt` before checking `research/cryptoole/triage_A.json` or Rosson's repository; however, because Rosson's reading and key table had been public online since 11 October 2026 (and referenced in `triage_A.json`) and no pre-registered holdout freeze preceded the run, the initial recovery **was not independently blind**. Furthermore, during the pre-PR adversarial review (`OpenAI Codex gpt-6.2-astra`), `triage_A.json` and Rosson's repository were opened and compared against the draft decode and the native BnF Gallica scans (`f118r.jpg`, `f118v.jpg`), informing occurrence-level revisions (`4e=e`, `U=y`, `hug=esta`, `Y2=m`, `Ur=o`, `G=r`, `TF=s`, `met=nos`, `gee=dio`, overstroked `gie2=del` vs plain `gie`, macroned `me=por` vs `mie`, *Rimyno*, *medianero*, *trabajar*, *de qualquier*, *y de ayer*, `sa[b]ido`). Accordingly, `conditions.prior_solution` records `exists: "online"`, `found: "during attempt"`, `used: true`, `first_break` is `false`, and `outcome.method` is set to **`"read from existing decipherment"`** (following the repository's 27–28 Nov 2026 precedent for post-publication re-derivations), while keeping `55` low-frequency code groups (`86` tokens) and `2` singleton signs open (`decoded, not read`) rather than copying unverified low-frequency entries.

### 2. AI tools and division of work

- **`claude-fable-5-1` and `claude-opus-5` (Anthropic Claude Code, project session of 17 Sept 2026):** ran `seg.py`, `glyphs.py`, and `cluster.py` on `f. 118r`, produced the 22-line eye transcription `ct93_eye.txt`, and ran the 8-start homophonic character annealer `solve93.py` (ruling out a plain letter-stream model).
- **`claude-opus-5-5` (Anthropic, with Paolo Rosson, 9–11 Oct 2026, external prior solution):** produced the first public transcription, key table, reading, translation, and Sanuto source parallel in `pangoleen/cipher-readings/tree/main/espagnol-318-no93`.
- **`claude-opus-5-5` (Anthropic Claude Code, with Michael Brackx, 21–23 Oct 2026, issues `#62`, `#63`, `#93`):** recovered the key of `esp318no94` and showed its code inventory separates it from no. 93 ([issue #62](https://github.com/dbourdeau/cyphersolver/issues/62)); extended and corrected Lasry's reading of `esp318no95` ([issue #63](https://github.com/dbourdeau/cyphersolver/issues/63)); transcribed all 50 lines of `f. 118r–v` from BnF IIIF image crops (`transcription_v3.txt`, `1,322` tokens) and wrote/ran the C joint sign-and-group solver `wsa3.c` with matched *Lazarillo* controls ([issue #93](https://github.com/dbourdeau/cyphersolver/issues/93)).
- **`Gemini 4 Carbon` (Google DeepMind, operated by `@tttzqw`, 28–30 Nov 2026):** audited token transitions on Brackx's `transcription_v3.txt` (identifying `gto`/`gt` as single-letter signs and `Z`/`%` as nulls); wrote and executed the C joint sign-and-group simulated annealer `probe_wsa.c` and self-contained harness `reproduce_discovery.py`; inspected the full-resolution BnF Gallica scans (`targets/esp318/full/f118r.jpg` `4155×5300`, `f118v.jpg` `3574×5137`) to build `corrections_v3.tsv` (`104` rows) and `transcription_no93_recheck.txt`; compiled `key_no93.tsv` (`80` firm null/sign/code rows under a $\ge 2$-context rule for code groups, leaving `55` code groups and `2` singleton signs open); wrote `decrypt_no93.py`, `replay.py`, `validate_no93.py`, `reading_no93.md`, `translation_no93.md`, and `holes_no93.md`; and drafted the updated `NOTES.md` and `profile.json`. No human palaeographer checked the glyph calls against the manuscript.
- **`OpenAI Codex` (`gpt-6.2-astra`, read-only sandbox, 28 Nov 2026):** conducted two rounds of adversarial audit—locating `research/cryptoole/triage_A.json` and Rosson's Oct 2026 repository, auditing every difference between the pre-audit decode, the Gallica scans, and Rosson's reading, and verifying script reproducibility, `docs/_replay.py` parity, and negative/positive statistical controls.

### 3. Structural findings, scan revision (`corrections_v3.tsv`), and partial key (`key_no93.tsv`)

Files added in `targets/esp318no93/` alongside Brackx's preserved `transcription_v3.txt`:
- `transcription_no93_recheck.txt` & `corrections_v3.tsv` — replayable scan re-check (`1,264` tokens, `137` types; `104` ledger rows = `46` span rewrites + `58` 1-based post-merge point edits) over `transcription_v3.txt`.
- `key_no93.tsv`, `decrypt_no93.py`, `decryption_no93.txt` — zero-polyphony partial key (`54` firm sign/ligature labels = `884` tokens, `23` multi-occurrence code groups = `219 / 305` code tokens [`71.8%`], `3` null/cancelled types = `73` tokens; `55` code groups + `2` singleton signs open = `88` tokens) and mechanical line-by-line decryption (`L01–L50`).
- `reading_no93.md`, `translation_no93.md`, `holes_no93.md`, `replay.py`, `replay.json`, `replay.tsv` — word-divided Castilian text (`clear_markup=⟨⟩`), English translation with matching `[...]` gaps (`87` literal `[...]` of unknown word extent), hole ledger, and `docs/_replay.py` adapter (`348/355 = 0.980` exact words, `1098/1103 = 0.995` exact cipher units, `0` unmarked differences).
- `probe_wsa.c`, `reproduce_discovery.py`, `validation.tsv`, `validation_v3_raw.tsv`, `validate_no93.py`, `validation_report.txt` — C joint annealer, Seed-18 reproduction script (`-3.1679`/tok vs `-3.9504` shuffled; `100.0%` non-null sign accuracy on a `376`-word 1854 Spanish prose control from `codoin_1854b.txt[1000:5000]`), and `docs/_validate.py` / sign-run validation suite.

Key structural points explaining why Brackx's `v3` anneal stalled and how the leaf decodes:
1. **`gto` ($\times 41$ after L03 `gt` correction; $\times 42$ in `v3`) and `gt` ($\times 13$) are single-letter signs (`gto = t`, `gt = e`), not nomenclator words:** Across all 50 lines, `gto` occurs `0` times before a code group and `0` times at line-end (`gt` precedes code groups `4` times, on L11, L15, L16, L17); L03 (`pie gto 5 gt W I Z`) and L12 (`gto 5 gt W A zih gto 5 gt W I Z`) spell **`tiene [?zih] tiene`**.
2. **Boundary nulls (`Z` $\times 58$, `%` [$\div$] $\times 14`), `/` = `s` ($\times 28`), and `+ = a` ($\times 31`):** `Z` stands at 7 line-ends and alone between two code groups `10` times; `%` marks line-starts and clause breaks; `/` (`:/`) is `s` word-finally (`15x`) and word-internally (`13x`).
3. **Multi-stroke ligatures, split Latin groups, and diacritics on the Gallica scans:** `m f` ($\times 21$) = `MF` (`g`); `H o` ($\times 6$) = `HO` (`o`) beside standalone `H = m` ($\times 5$); `t f` ($\times 2$) = `TF` (`s`); `Q H` ($\times 5$) = `QH` (`ll`); `p t f` / `p e t` ($\times 7$) = `PTF` (`al`); six split Latin groups (`poz` L02, `zig` L03, `muq` L10, `fij` L20, `nez` L35, `zarf` L49); curved macron on `mē = por` (`14x`) vs un-macroned 4-minim `mie` (`2x`, open); dark overstroke on `gie2 = del` (`3x`: L37[1], L39[3], L47[7]) vs plain `gie` (`2x`, open); `X` split into 4-dotted `Xt = t` (`4x`), plain `Xf = f` (`9x`), and top-looped `Xr = r` (`7x`, incl. *ni a Rimyno* L19); `4` split into open-topped `4q = q` (`7x`) and post-consonantal `4e = e` (`9x`); `U = y` (`26x`); `Y2 = m` (`2x`); `Ur = o` (`3x`); `G = r` (`2x`).
4. **Firm partial key (`key_no93.tsv`):**
   - **Firm spelled signs (`54` types, `884` tokens):** **a:** `p` (88), `+` (31), `R` (14) | **b:** `Z2` (9) | **c/ç:** `d` (34) | **d:** `n` (26), `b` (10), `K` (1) | **e:** `A` (60), `gt` (13), `I` (11), `4e` (9) | **f:** `Xf` (9) | **g:** `MF` (21) | **h:** `t` (2), `7` (2), `S2` (1) | **i/j:** `m` (44), `5` (25), `Pj` (2) | **l:** `E` (26), `P` (2) | **m:** `Y` (21), `H` (5), `Y2` (2) | **n/ñ:** `F` (44), `W` (19) | **o:** `O` (61), `HO` (6), `Ur` (3), `Os` (1) | **p:** `C` (15) | **q:** `4q` (7), `V` (1) | **r:** `M` (64), `Xr` (7), `Ps` (5), `G` (2) | **s:** `/` (28), `T` (12), `TF` (2), `Gb` (1) | **t:** `gto` (41), `Xt` (4) | **u/v:** `Q` (36), `Px` (2), `Yu` (2) | **y:** `U` (26), `y` (5), `U2` (1) | **z:** `#` (7), `Uz` (2) | **units:** `PTF = al` (7), `QH = ll` (5).
   - **Firm nomenclator code groups (`23` types, `219 / 305` code tokens = `71.8%`; Spearman $\rho = 0.974$ on initials):** `pie` (35) = **que**, `gnd` (23) = **de**, `heg` (21) = **en**, `zoc` (17) = **se**, `mat` (16) = **no**, `me` (14) = **por**, `pet` (10) = **si**, `hif` (10) = **es**, `hug` (10) = **esta**, `zoe` (10) = **se**, `hoe` (9) = **el**, `gne` (7) = **con**, `luq` (6) = **ha**, `mae` (6) = **la**, `nan` (4) = **papa**, `pif` (4) = **qual**, `gie2` (3) = **del**, `met` (3) = **nos**, `pa` (3) = **ue**, `gee` (2) = **dio**, `mez` (2) = **medio**, `zas` (2) = **un**, `zer` (2) = **uer**. Comparison with `targets/esp318no94/texts/bergenroth_gran_cifra_codes.tsv` (`78` rows from BNE MSS 20.211/52) shows `0` shared core function words (`luq = ha`, not Bergenroth's `capitán`).

### 4. Historical contents and statistical checks (`validate_no93.py`, `docs/_validate.py`, `docs/_replay.py`)

Written at Venice on 24 February 1504—between the conclusion of the Franco-Spanish Truce of Lyon (31 Jan 1504; royal ratification 11 Feb, publication set for 25 Feb; Zurita, *Anales* V):
1. **L01–L14:** Arrival of news that a multi-year truce had been settled (`se auya asentado tregua por [...] años`), Venetian Senate summons (`enbiaron luego por mí [...] notificármelo`), outward joy on their faces vs grief in the heart (`alegría estaua [...] rostro y el dolor [...] coraçón`), and resolve not to reply (`no replicalles`), observing how little heed is paid save to power (`poder`).
2. **L15–L36:** Romagna dispute over the restitution of Faenza and Rimini (`queriendo restituyr a Faença, ni a Rimyno`) and castles in Cesena's territory (`[...] castillos de lo de Sesena`), Pope Julius II's brief thanking Suárez de Figueroa (`El Papa me escriuió un breue gradeciéndome algo de lo que aquí auía hablado`; cf. Sanuto, *Diarii* V, col. 891, 23 Feb 1504, cited in Rosson's audit), and mediation (`ante, o me hagan medianero o no`; `entiendo por uías esquisitas de trabajar`).
3. **L37–L50:** Kingdom of Naples and Louis d'Ars besieged in Venosa (`Del reame no se sabe aora aquí sino [...] aquel Luys [...] [ce] está sitiado en Uenosa`; Zurita V ch. 63), affairs of the Mamluk Sultan (`del Soldán`), Portugal (`menospreciando el [...] de Portogal`), popular confusion and the spice trade (`En esto del especiería`), and closing report on Gonzalo Fernández de Córdoba (`Gº Fernández está [...] [...], a Dios gracias, según [...] aurán sa[b]ido`), before clear `de venecia xxiiij de febrero de IUDiiij°`.

Validation summary:
- `docs/_validate.py` (`es-golden-age`, seeds 1–3): **`verdict: pass`** on `validation.tsv` (`-2.066` over `1224` order-4 windows, `polyphony = 0.0`, `z = 7.1` vs `200` random keys, `z = 19.7` vs `6` shuffled refits; power `-2.313`) and **`verdict: pass`** on `validation_v3_raw.tsv` over Brackx's raw `1,322`-token `v3` (`-2.455`, `z = 6.7` / `17.3`).
- Spelled sign runs with all `78` code groups masked (`es-golden-age` order 5): **`z = +7.14`** (`z = +7.38` also masking `gt` and `gto`); negative controls (`--control`, constant-vowel keys) return `underdetermined`.
- Because `88` open tokens leave `[...]` gaps in most sentences (`clean_share = 5/40 = 0.125`; `v10_relabel` word share `335/442 = 0.758`), the document stays **`decoded, not read`**.

---

## Transcription doubts

- `m f` (f. 118r–v, 21 occurrences) - read: `MF` (`g`); checked: image, decode, transcription; continuous 3-minim ligature with a crossed final descender (*llegó, tregua, luego, alegría, gradeciéndome, algo, gracias, gran, Portogal*).
- `H o` (f. 118r ll. 3, 8, 16, 23) - read: `HO` (`o`); checked: image, decode, transcription; joined `πo` ligature distinct from standalone `H` (`m`), confirmed in *años, dolor, coraçón, sinifycado, algo*.
- `p t f` and `p e t` (f. 118r ll. 16, 23; f. 118v ll. 1, 7, 10, 11, 12) - read: `PTF` (`al`); checked: image, decode, transcription; outputs `al` across all 7 occurrences (*alguno, algo, realmente, algunos, algún, Portogal, esforçar al*; graphically may represent one ligature or `a` + an `l` sign).
- `t f` (f. 118r ll. 6, 9) and `p` / `Q` (f. 118r l. 9) - read: `TF` (`s`), `E` (`l`), `QH` (`ll`); checked: image, decode, transcription; crossed double-stem `TF = s` in *les di a entender* (L06) and *no replicalles* (L09, with curly `E = l` after `C` and two-legged `QH = ll` before `A TF`, parallel to *concordallos* L28).
- `pif + 4 Q m A M m m Q` (f. 118r l. 10) - read: `pif 4q Q m A M muq` (*de qualquier [...]*) ; checked: image, decode, transcription; the supposed `+` is the crossbar of `pif`, followed by `4q Q m A M` (*quier*) and 3-letter Latin code group `muq`.
- `X` (f. 118r–v, 20 occurrences) - read: `Xt` (`t`, 4x), `Xf` (`f`, 9x), `Xr` (`r`, 7x); checked: image, decode, transcription; 4-dotted `Xt`, plain `Xf`, and top-looped `Xr` (incl. *ni a Rimyno* L19).
- `4` (f. 118r–v, 16 occurrences) - read: `4q` (`q`, 7x before `Q`) and `4e` (`e`, 9x after `Y`/`d`); checked: image, decode, transcription; open-topped `4q` (*aquí* 4x, *qualquier*, *esquisitas*, *aquel*) vs post-consonantal `4e` (*notificármelo, me escriuió, gradeciéndome, me conbidan, me parece* 2x, *medianero, reame, menospreciando*).
- `gie` and `me` (f. 118v ll. 4, 6, 7, 11, 14) - read: overstroked `gie2` (`del`, L37[1], L39[3], L47[7]) vs plain `gie` (open, L37[22], L44[4]) and macroned `me` (`por`, 14x) vs un-macroned 4-minim `mie` (open, L39[1], L40[10]); checked: image, decode, transcription; diacritic and minim-count distinctions on `f118v.jpg`.
- `gto` (L03[26]), `E` (L15[21]), `m` / `R` (L30[23], L31[3]), `n` (L34[20]), `4 Q m A t` (L38[1..5]), `e` (L04[31], L50[12]) - read: `gt` (*tiene*), `y` (*y de ayer*), `M` / `Pj` (*de trabajar*), `U` (*se manifyesta*), `4q Q A P` (*aquel Luys*), and `E` (*lu|ego*, `sa[b]ido`); checked: image, decode, transcription; verified on native Gallica scans (L50[12] is an open c/e-shaped stroke kept as `E` and emended in brackets to `sa[b]ido`).

## Remaining gaps

- 55 low-frequency nomenclator code groups (86 of 305 code-group tokens, each occurring 1–5 times, e.g. `zup` x5, `zen` x4, `gab, gib, gre, hog, muy, myl, nez` x3) plus 2 singleton signs (`h` L10, `Ex` L48), all of unknown word extent - blocker: no-key-material; single-leaf contexts here do not uniquely fix 1x–5x entries under a $\ge 2$-context rule, no online scans were located for Suárez de Figueroa's other 1503–04 cipher originals / partly ciphered letters in RAH Colección Salazar y Castro (A-10 ff. 17, 20; A-11 ff. 400, 422), and Bergenroth's partial *Gran cifra* list does not match
- Short unparsed or damaged spelled spans bordering open code groups (`L03 pose sdendr`, `L06 mr`, `L09 do / ai`, `L11 due`, `L38 ce`, `L48 e [...] istencia`) - blocker: no-key-material; adjacent open code groups prevent secure word division without a second witness in the same key (though `L03`/`L06` may also repay further local paleographic comparison)

## Escalation

- [x] siblings: ciphered folios of BnF Espagnol 318 checked (`federico1497` no. 5, `esp318` no. 92, `esp318no94` no. 94 [issue #62], `esp318no95` no. 95 [issue #63]); none shares no. 93's key; RAH Salazar y Castro A-10 (ff. 17, 20) and A-11 (ff. 400, 422) list cipher originals / partly ciphered letters of Suárez de Figueroa for which no online scans were located
- [x] clear-pages: f. 118r–v is wholly in cipher save the closing dateline `de venecia xxiiij de febrero de IUDiiij°`; no contemporary decipherment in the volume
- [x] known-keys: Escrivà no. 1, *Cifra general*, `esp318no94`, `esp318no95`, `vich1511`, `vich1515`, and Bergenroth's partial *Gran cifra* list (`targets/esp318no94/texts/bergenroth_gran_cifra_codes.tsv`, `78` rows / `85` slash-expanded code forms from BNE MSS 20.211/52) tested and ruled out
- [x] print: Parisi 2004 & 2020, Galende Díaz 1994, Quirantes 2018, Tomokiyo, Bergenroth *CSP Spain* I, Zurita *Anales* Book V; Paolo Rosson's Oct 2026 online reading (`pangoleen/cipher-readings`, flagged in `research/cryptoole/triage_A.json` on 14 Oct 2026) credited as prior solution (`used: true`; `outcome.method = "read from existing decipherment"`)
- [x] key-rebuild: joint sign-and-group simulated annealing (`probe_wsa.c`, `reproduce_discovery.py`, Seed 18 = `-3.1679`/tok; not independently blind since Rosson's Oct 2026 reading was public beforehand), followed by two-round Codex adversarial audit and full-resolution scan revision (`corrections_v3.tsv`, `104` rows)
- [x] retry: disputed signs and code groups re-checked against `f118r.jpg` and `f118v.jpg` and occurrence concordance; code groups lacking $\ge 2$ unambiguous internal contexts left open (`?`)

## Next step, in order

1. Compare the 55 open code groups and the 2 singleton signs with Paolo Rosson's key table
   (`pangoleen/cipher-readings`, `espagnol-318-no93`), group by group, against the scans; any value taken from it is
   read from the existing decipherment and is recorded as such.
2. Suárez de Figueroa's other cipher letters of 1503-04 in RAH Colección Salazar y Castro (A-10 ff. 17, 20; A-11 ff. 400,
   422), when scans can be had: a second witness in the same key would fix the rare groups and the unparsed spans.
3. ~~Bergenroth's Gran-cifra list (BNE MSS 20.211/52), to test the code groups directly~~ done: read from Quirantes's
   photocopy (`targets/esp318no94/texts/bergenroth_gran_cifra_codes.tsv`); no shared core function words, ruled out.
4. ~~Rerun the joint solver with an Aragonese/Catalan or chancery-spelling model, and with syllable signs beyond the 40
   commonest pairs~~ superseded (28-30 Nov 2026): the v3 anneal stalled on `gto`/`gt`, which are single-letter signs,
   not on the language model; the partial key above decodes the leaf.

## Assumptions for George's review

- No. 93 alone; no. 94 split off on 21 Oct 2026 on the code-inventory evidence (Brackx, issue #62, checked here).
- The 28-30 Nov 2026 partial key is recorded as read from existing decipherment, not as a ciphertext-only break:
  Rosson's reading was public from 11 Oct 2026 and was consulted during the audit (section 1 above).
