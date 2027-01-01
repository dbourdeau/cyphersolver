# farnese1547: the French ambassador's letter from Rome, 10 August 1547 (c. 76r/79r), and Cardinal Alessandro Farnese's letter, late July 1547 (c. 78r, catalogue 2339), in ASF Mediceo del Principato 384

Status: read in part, open avenues (`c. 76r`: read by frozen `key_76r.tsv` `79.0%`, 131 certain, 61 probable, 51 restored from contemporary decipherment `c. 79r`, 0 unresolved, of 243 words; held-out `L14-L18` `0.695` vs `0.218`, Brice Dudout, 9 Nov 2026; `c. 78r`, catalogue **2339**: read in part `70.1%`, `read_share = 0.701`, 251 sure cipher words and 107 holes of 358 cipher words with `clear_markup=⟨⟩`, `1,288/1,337 = 96.3%` cipher tokens mapped mechanically by strictly witness-attested `key_mdp384_witness.tsv` built from `c. 76r/79r`, `c. 77r`, and `c. 147r/148r`, `tttzqw (with Gemini 4 Carbon)`, 19–28 Nov 2026). **30 Dec 2026: c. 78r with the table of DECODE R6047: 347 of 364 cipher words (95.3%), Yassin En Naimi, issue #5507 (`c78r_r6047/`). It stays read in part until about 100 doubtful figures are settled on the image. Read in part, open avenues: 539 of 607 words in both letters.**

Lead: catalogue **2339**, found and vetted by Daniel Bourdeau (second ASF Florence pass, 6 Nov 2026), whose `"verify"` asked to *"read cc. 70-71 and 76-79 to see which systems the chancery had broken"*. Initial `c. 76r/79r` key and held-out protocol contributed by Brice Dudout (*L'Europe chiffrée*, with Claude Opus 5.5 agents, 9 Nov 2026); `c. 77r` and `c. 147r/148r` witness extension and `c. 78r` decipherment contributed by `tttzqw (with Gemini 4 Carbon)` (Gemini 4 Carbon orchestrating Gemini 4 Neon and Hydrogen worker agents, with pre-PR adversarial checks via OpenAI Codex `gpt-6.2-astra` and GPT Pro 6).

Image conditions of use: accessed on the public Archivio di Stato di Firenze *Progetto Archivi Digitali* (PAD) portal (`https://archiviodistatofirenze.cultura.gov.it/archividigitali/`, unit `969`, image ids `513462`, `513464`, `513466`, `513468`, `513604`, `513606`). Inspection of the ASF PAD viewer shows public watermarked display (*"Archivio di Stato di Firenze"*) with **no explicit reuse licence text found** on the viewer page; accordingly, images are linked only and zero manuscript images or crops are committed in this folder.

## Documents

Archivio di Stato di Firenze, *Mediceo del Principato* 384 (*Carteggio universale di Cosimo I*):
- **c. 76r / c. 79r** (PAD ids `513462` / `513468`): *"Copia d'un Cap.lo d'una l(ette)ra di Roma de x d'Agosto 1547"*, 18 lines of continuous figures (`1,671` symbols in `transcription_76r.txt`) paired with ~16 lines of contemporary clear Italian decipherment on `c. 79r` (`cleartext_79r.txt`, French ambassador at Rome reporting what he wrote to Henri II). Brice Dudout's frozen `key_76r.tsv`, `transcription_76r.txt`, `cleartext_79r.txt`, `reading_76r.md`, `translation_76r.md`, and `validation.txt` are preserved byte-for-byte untouched.
- **c. 77r** (PAD id `513464`, sibling witness): Top 10 lines of continuous cipher figures (`transcription_77r.txt`) paired on the same folio with the 9-line cleartext directly below (`cleartext_77r.txt`: *"Copia d'un inserto di l.ra del Vesc.o di Cortona de 23. di Settembre"*, Giovan Battista Ricasoli, Cosimo I's ambassador in France). Bridges the homophone shift between `c. 76r` and `c. 78r` (`45=t`, `31=f`, `02=u/v`) and supplies `11=Sua Santità/Papa`, `33=Sua Maestà`, `6^7=Signor`, `8^9=Vescovo`, `68̄=Ferrara`, `70̄=Parma`, `71̄=Piacenza`, and `1^4=quanto`.
- **c. 147r / c. 148r** (PAD ids `513604` / `513606`, sibling witness): 21 lines of continuous cipher figures (`transcription_147r.txt`) paired with its contemporary Italian decipherment (`cleartext_148r.txt`: *"Aduiso di Roma da persona degna di fede"*). Shares the exact homophone preferences of `c. 78r` (`01=r`, `02=u/v`, `03=l`, `04=s`, `05=n`, `17=m`, `31/47=f`, `45=t`, `50=c`, `53=p`, `70=i`) and supplies `4^2=Principe`, `5^9=Fiorenza`, `77=Duca`, `85̄=Napoli`, and unbarred `71-75` clause delimiters.
- **c. 78r-v** (PAD id `513466`, **catalogue 2339**): *"Copia / D'una littera del Card.le Farnese"*, undated chancery copy (underlying letter late July 1547; cites a letter of 22 July 1547), 27 cipher lines (`2,244` cipher symbols in `transcription_78r.txt`, diplomatic record in `c78_diplomatic.txt`, three inline clear Italian phrases on `L09`, `L23`, `L24`; `c. 78v` blank), with no contemporary decipherment in the volume.
- *(Sibling ruled out: **c. 70r / c. 71r**, Valerio Amanio from Venice, 3 Aug 1547, uses a separate fixed 2-digit system `14-40`.)*

## The system and the key (`key_76r.tsv`, `key_mdp384_witness.tsv`, `witness_alignment.tsv`)

A homophonic substitution with a **prefix code**: unmarked `6`, `8`, and `9` stand alone (`e`, `o`, `a`); digits `0, 1, 2, 3, 4, 5, 7` initiate two-digit codes. Overhead dots (`^`) select systematic function words (`1^0=che`, `1^2=non`, `1^3=con`, `1^4=quanto`, `1^6=questo`, `1^7=quello`, `1^8=qui`, `2^4=detto`, `2^7=più`) and titles (`4^2=Principe`, `5^9=Fiorenza`, `6^7=Signor`, `8^9=Vescovo`, `9^3=Ambasciatore`); horizontal overbars (`̄`) mark geographic nomenclators (`53̄=Italia`, `55̄=Francia`, `58̄=Inghilterra`, `68̄=Ferrara`, `70̄=Parma`, `71̄=Piacenza`, `85̄=Napoli`) and literal calendar numerals (`22̄`); unbarred `71-75` serve as clause/message delimiters.

- **c. 76r frozen partial key (`key_76r.tsv`):** Learned by Brice Dudout on `c. 76r L01-L13` only (`0.695` vs `0.218` on held-out `L14-L18`, `validation.txt`). Under Dudout's pre-registered protocol (`0.60-0.85` = partial), `key_76r.tsv` was not applied to `c. 78r`, and Klee (`targets/vatican5`, `0.098`) and Meister 1906 pp. 176-177 tables no. 1 and no. 2 (`targets/farnese1541`, `0.174` and `0.183`) tested negative on `c. 78r`.
- **Extended 3-witness key (`key_mdp384_witness.tsv`, `witness_alignment.tsv`):** Built strictly from the three bilingual/deciphered witnesses in MdP 384 (`c. 76r/79r`, `c. 77r`, `c. 147r/148r` — `69` entries, **zero** values derived from `c. 78r`, with every entry's witness locus aligned in `witness_alignment.tsv`). Because `c. 77r` is a dispatch from Cosimo I's ambassador in France and all four leaves sit together in MdP 384, the shared system points to a Florentine intelligence context rather than a Papal/Farnese key, explaining why `vatican5`, `farnese1541`, and an exploratory local check of 23 digitized Meister Chigi M II 49 tables tested negative.
- **Target-only extensions kept separate (`key_78r_extensions.tsv`):** Recurring `c. 78r`-only homophones (`20=i`, `55=p`, `36=pe`, `08=l`, `00=o`, `57=d`, `30=s`) and single-sheet contextual hypotheses (`41̄=[?Svizzeri]`, `4^3=[?principe]`, `1^9=[?ancora]`, `9^2=[?Ambasciatore]`, `8^7` before `de Riens`, etc.) are excluded from `key_mdp384_witness.tsv` and bracketed as holes in `reading_78r.md`.

## c. 78r with DECODE R6047 (`c78r_r6047/`, Yassin En Naimi, issue #5507, 30 Dec 2026)

[DECODE R6047](https://de-crypt.org/decrypt-web/RecordsView/6047) (ASFi_SIVol3_52, headed "Vescovo di Forlì", 1547-1549) is a table in the volume that Pietro Domenico Gabbrielli put together in 1865 from the keys of Cosimo I.
It is not the original key sheet. Yassin En Naimi, with Claude, matched it to c. 78r and read the leaf. DECODE allows single key values and short extracts to be published, by the contributor's statement; key.tsv has only the values used on c. 78r.

- Strict count on the contributor's copy: 347 of 364 cipher words (95.3%). He counts 344 of 355.
- The cipher opens with its own heading: a letter of Cardinal Farnese to the Duke of Piacenza, Rome, July 1547. The day stands as a barred 22.
- By his count the same table gives 85% of the letters of c. 79r (from c. 76r), 91% of the clear text on c. 77r and 91% of c. 148r (from c. 147r). So it is the table of this group of leaves.
- **The copy.** The contributor compared his copy with `transcription_78r.txt` and looked again where the two differed. He says that where the shape did not decide, he took the figure that the text asks for.
  In the review the two copies agree on 1,213 of 1,341 groups (90.5%). About 100 places differ, mostly look-alikes: 70 and 20 (eleven times), 8 and 6, 51 and 52, 45 and 47, 01 and 02.
  On the independent copy the same table gives 260 of 366 of the same words exactly; with the letters of the table shuffled 20 times, 67 at most. So the key is right. The figures are not settled.
- **State.** Read in part, although the count is above 95%, until a reader without the key settles the differing groups on the image.
- Not checked: the image (we do not fetch from the Archivio di Stato by script); the contributor's test with 1,000 shuffled tables; DECODE itself, which needs a login. No person has checked the reading.

The older files (`reading_78r.md`, `decryption_78r.txt`, `holes_78r.md`) stay as they were: 251 of 358 words with the witness key.

## MdP 394 A, cc. 1145r and 1146r, in the same key (`mdp394A_1145/`, Yassin En Naimi, issue #5838, 1 January 2027)

Two short passages in a letter of Cristiano Pagni of 22 October 1549 and in the "Copia d'uno Avviso" that goes with it, Mediceo del Principato 394 A: [c. 1145r](https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=528470&ua=982), 8 cipher words, and [c. 1146r](https://archiviodistatofirenze.cultura.gov.it/archividigitali/riproduzione/?id=528472&ua=982), 32. A decipherment of the time stands over the figures (contributor), so this part is read from an existing decipherment. He checked it with DECODE record R6056, a table that P. D. Gabbrielli drew up in 1865: every word comes out, **8 of 8 and 32 of 32**. Contributed with Claude, [issue #5838](https://github.com/dbourdeau/cyphersolver/issues/5838), CC BY 4.0.

The review found that this is the cipher of this folder. Of the 37 signs that his table shares with `key_mdp384_witness.tsv` all 37 agree, and nothing conflicts with the values of R6047 in `c78r_r6047/key.tsv`. So R6047 (1547-49) and R6056 (1549-51) look like two copies of one table. New values for the folder: 74~ *Genova*, 67~ *Venezia*, 43 *b*, 7^6 *d*, 86~ *n*, 88~ *r*; 7^4 *t* was already seen on c. 77r.

c. 1146r: Ottobuono has told the French ambassador that he would pay a thousand scudi not to have left Venice, so as not to harm "that Giobatista Fornari who is a prisoner in Genoa".

Not checked: the leaves, the DECODE record, and the spelling of the old decipherment, which the contributor does not copy out. The key gives *pagherebe*; he prints *pagherebbe*.

## c. 76r counted again (`dudout/count-3112/`, 31 Dec 2026)

With `key_mdp384_witness.tsv` (tttzqw) and the dots read again on the image, the key alone gives 239 of the 247 cipher words of c. 76r (96.8%); with the clear copy of the time, c. 79r, 241 (97.6%).
Six of these words rest on the place of a dot. A blind look at the dots did not settle them, so the count we claim leaves them open: 235 of 247 (95.1%), exactly the bar.
With the dots as filed on 9 November the key alone gives 232 (93.9%). The 192 of 243 above counts the words of c. 79r with the frozen `key_76r.tsv`.
A new copy of c. 79r corrects `cleartext_79r.txt`: several divergences between cipher and clear were our misreadings. Proposal by Brice Dudout (with Claude); no person has checked it. State and profile unchanged.

## Validation (`validation.txt`, `validate_c78r.py`, `validation_78r.txt`, `segment_suite.py`, `mcmc_solver.py`, `independent_check/`)

1. **c. 76r pre-registered held-out validation (`validation.txt`, Brice Dudout, 9 Nov 2026):** Protocol hashed before transcription; character agreement on held-out `c. 76r L14-L18` = **`0.695`** vs best of 200 shuffled keys `0.218` (partial under pre-set `>= 0.85` threshold).
2. **c. 78r witness-key validation (`validate_c78r.py` -> `validation_78r.txt`, `lm_harness.py`):** Evaluates frozen `key_mdp384_witness.tsv` (zero `c. 78r` entries) against 200 class-preserving shuffled keys and 200 shuffled token streams on an order-5 early-Italian `DenseLM` (`farnese1547` excluded from training, zero target lexicon boosts; dynamic PASS/FAIL exit gate verified to exit `1` on all-`'e'` and all-`'a'` constant keys). Full `c. 78r` (`1,337` tokens, `1,288` mapped = `96.3%`): `LM/char = -2.4114` (`z = +6.38` vs shuffled keys, `z = +37.19` vs shuffled streams; `Cov>=5 = 0.5357`, `z = +8.87 / +31.46`, `p = 0.0050`). Subset `L12-L18` (`368` tokens, originally reserved by Brice Dudout as held-out lines and subsequently examined on the scan in this pass, so reported as a subset check rather than an untouched held-out split): `LM/char = -2.4484` (`z = +5.81` / `+21.15`).
3. **Segmentation & blind SA checks (`segment_suite.py`, `mcmc_solver.py`, `independent_check/replay.py`):** Exhaustive search over `3^10 - 1 = 59,048` non-trivial prefix-free digit partitions (`segment_suite.py`) ranks `{6, 8, 9}` = 1-digit and `{0, 1, 2, 3, 4, 5, 7}` = 2-digit highest on token IC (`0.06515` vs shuffled `0.03105`, `z = +37.4`; `22/22` commas on token boundaries; note `00` occurs `49×` and `01-05` occur `477×` on `c. 78r`). Blind simulated annealing (`mcmc_solver.py`) without the witness key independently recovered the opening and `legadifensiua` (matched 3-restart rerun `-2.254` vs best of 10 shuffled streams `-3.186`), and `independent_check/replay.py` shows that adding just `45=t`, `31=f`, and `02=u` from `c. 77r` and `c. 147r` to `key_76r.tsv` yields `sintendecheilprotonotariocarlo`, `legadifensiua`, `delparentado`, `delcataro`, and `epartirafraotodi`.

## Decryption, reading, and historical corroboration (`decryption_78r.txt`, `reading_78r.md`, `translation_78r.md`)

- **c. 76r (`reading_76r.md`, `translation_76r.md`):** By `key_76r.tsv` alone: `243` words, `131` certain, `61` probable, `51` restored from `c. 79r`, `0` unresolved (`79.0%` read, `read in part`).
- **c. 78r (`decryption_78r.txt`, `reading_78r.md`, `translation_78r.md`, `holes_78r.md`, `word_audit_78r.py`):** `decrypt_78r.py` applies `key_mdp384_witness.tsv` mechanically (`1,288/1,337 = 96.3%`). Excluding clear Italian (`clear_markup=⟨⟩`) and bracketing every non-verbatim word — including `L10 [ferrara]` (`68̄`, settled by AI model on the scan from initial blind `6̄`) — `word_audit_78r.py` and `research/reading_audit/v10_relabel.py` measure **`251/358 = 0.701`** sure cipher words (`107` holes -> `read in part`).
- **Historical corroboration:** M. Comelli (ed.), *Corrispondenza Giovanni Della Casa – Alessandro Farnese (1546–1547)*, vol. II (2022), pp. 475–496 (Letters 333, 335, 337–341) independently confirms Lancelot de Carle's (*il Protonotario Carlo*) July 1547 Venice *lega difensiva* mission (9 July), his route via Ferrara to Rome (16 July), Pope Paul III's catarrh recovery (23 July), and the 27 July 1547 cardinalate of Charles de Guise (*de Riens*) alongside Michele della Torre (Bishop of Ceneda) replacing Girolamo Dandino (30 July), supporting **late July 1547** for the underlying letter (archival copy undated). No prior edition of `c. 78r` was found in Comelli (2022), ASFi inventory III p. 103, Affò (1821), Odorici (1870), Ronchini (1853), DECODE, Cryptiana, or Lasry.

## Transcription doubts

- `6 5` (c. 78r L01, right edge) - read: `6 5` (bracketed `[65]`); checked: image, decode; final digit looks like `5` or `7` near the right margin and remains open in `reading_78r.md`.
- `61̄` (c. 78r L02) - read: `61̄` (bracketed `[61]`); checked: image, decode; barred literal calendar day, possibly a scribal transposition for `16`, kept open as `[61]`.
- `⟨et perch[é] s'intend[e/a] [che]⟩` (c. 78r L09, inline clear) - read: `et perché s'intende che`; checked: image, decode; looped `ch[e]` ligature matches L23, while an earlier competing expansion reads the final abbreviation as `S[ua] S[antità]` (`[SS]`) and `s'intend[a]` vs. `s'intend[e]` stays open.
- `68̄` (c. 78r L10) - read: `68̄` (bracketed `[ferrara]` in `reading_78r.md`); checked: image, decode; compressed two-digit barred group before `40`, amended by AI model on enlarged scan from initial blind `6̄` and counted as probable (`[ferrara]`) until checked by a human reader.
- `1^3 1^7 6` (c. 78r L13) - read: `1^3 1^7 6` (`con [quelle]`); checked: image, decode; choosing attested variant `quelle` for `1^7` still leaves the following `6=e` unexplained, so `[quelle]` is bracketed as a hole.
- `07 9 05 51 8 17 70 05 8` and `24 59 17 6 03 45 6` (c. 78r L16) - read: `[?dal] [?Dominio] et [?darmene]`; checked: image, decode; literal witness decode `dandomino et [59]melte` departs sharply from the contextual proposal; full figure-by-figure alignment in `holes_78r.md`, all disputed words bracketed.
- `11 70 6 04 8` (c. 78r L17) - read: `11 70 6 04 8` (`[?di] [esso]`); checked: image, decode; enlarged scan shows `11 70 6 04 8` (`Sua Santita ieso`), not `51 70 6 04 04 8`; both `[?di]` and `[esso]` stay bracketed as holes.
- `8^7` (c. 78r L19) - read: `8^7` (bracketed `[87]`); checked: image, decode; second digit clearly looks like `7` rather than `9`, kept distinct from witness `8^9 = Vescovo` (L25) and left open.
- `n[ost]ra` (c. 78r L24, inline clear) - read: `consolation' nostra`; checked: image, decode; abbreviated possessive matches `n[ost]ra` rather than earlier proposed `mia`.

- 100 or so groups of c. 78r where the two copies differ (70 or 20, 8 or 6, 51 or 52, 45 or 47, 01 or 02) - read: as in c78r_r6047/transcription.txt; checked: image (contributor, with the key), decode, transcription; open, see above.

## Remaining gaps

- **c. 76r: 51 of 243 words restored from `c. 79r` under frozen `key_76r.tsv`** - blocker: open-codes; `key_76r.tsv` is kept frozen at its pre-registered measurement, while `key_mdp384_witness.tsv` accounts for the previously missing `L14-L18` nomenclators (`55̄=Francia`, `53̄=Italia`, `58̄=Inghilterra`, `9^3=Ambasciatore`, `2^7=più`, `2^4=detto`).
- **c. 78r: the figures of about 100 groups** - blocker: workable; the contributor's copy and transcription_78r.txt differ there. Next step: a reader without the key settles them on the image.
- **c. 78r: 17 words** - blocker: illegible; slips, a smeared place on L14, two day numbers whose signs the table gives as titles, and *ne*, *hone*, *ofitiu*. Listed in `c78r_r6047/words.tsv`.

## Escalation

- [x] siblings: `c. 76r/79r`, `c. 77r` (`transcription_77r.txt`, `cleartext_77r.txt`), and `c. 147r/148r` (`transcription_147r.txt`, `cleartext_148r.txt`) transcribed and aligned in `witness_alignment.tsv` to build `key_mdp384_witness.tsv`; `c. 70r/71r` (Amanio) ruled out as a separate system.
- [x] clear-pages: `c. 79r`, `c. 77r` clear, `c. 148r` clear, and all three inline clear Italian phrases on `c. 78r` (`L09`, `L23`, `L24`) transcribed and checked; `c. 78v` verified blank.
- [x] known-keys: Klee (`targets/vatican5`), Meister 1906 tables II.1–II.2 (`targets/farnese1541`), Amanio (`c. 70r`), and an exploratory check of 23 digitized Meister Chigi M II 49 key tables tested negative on `c. 78r`.
- [x] print: Comelli (2022) vol. II checked in full text (corroborates four historical threads, no edition of `c. 78r`); ASFi inventory III p. 103, Affò, Odorici, Ronchini, DECODE, Cryptiana, and Lasry negative.
- [x] key-rebuild: 69-entry strictly witness-attested `key_mdp384_witness.tsv` applied mechanically to `c. 78r` without modifying frozen `key_76r.tsv`; blind simulated annealing (`mcmc_solver.py`) also recovered real Italian independently.
- [x] retry: pre-PR adversarial model checks (`independent_check/VALIDATION.md`, `replay.py`) and maintainer review fixes applied (`L10 [ferrara]` bracketed -> `251/358 = 0.701`, witness leaves and scripts packaged).
- [x] known-keys (30 Dec 2026): DECODE R6047 fits (issue #5507).
- [ ] retry (30 Dec 2026): settle the differing groups of the two copies of c. 78r on the image, without the key.
