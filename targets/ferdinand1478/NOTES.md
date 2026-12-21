# ferdinand1478: King Ferdinand II of Aragon's royal cipher dispatch to King John II of Aragon, Seville, 9 June 1478 (Zaragoza, Archivo Histórico Provincial de Zaragoza, Colección Zurita, C_CRAR/000001/0024; catalogue 2854)

Status: written up 9 Dec 2026 (`outcome.method = "read from existing decipherment"`, `outcome.class = "read"` since 9 Dec 2026, `read_share = 0.950`: 726 sure cipher words and 38 holes of 764 cipher words under `word_audit.py` and `research/reading_audit/v10_relabel.py` with `clear_markup=⟨⟩`; the bar is met by one word; `outcome.key = "partial"`, all 1,915 cipher tokens mapped). Mikel García Larragan published a full decipherment of this letter on 16 July 2026 in a key family already published by Larragan and Satoshi Tomokiyo (2018, §2.4), so this target is recorded as `read from existing decipherment`; it got its write-up page on 9 Dec 2026, when the image re-check took the reading to the read bar. Our transcription, key (rebuilt from the contemporary interlinear decipherment of sibling letter `AHPZ C_CRAR/000001/0022` and, since 9 Dec 2026, checked sign by sign against the published keys) and reading stay on record here. Before 9 Dec 2026: read in part, 656 of 770, 0.852.

Lead: catalogue **2854**, vetted during the DARA Aragón wave-8 sweep (`15 Nov 2026`). Archival & PDF findings:
- **Extent correction for `#2854`:** `catalogue.json` estimated about 25 cipher lines on page 1 from thumbnail triage; the complete PDF (`AHPZ_C_CRAR_000024.pdf`, native `160-dpi` embedded JPEGs inspected up to `300-dpi` zoom) contains **63 solid cipher lines across 2.1 pages** (`f. 1r: L01-L31`, `f. 1v: L32-L60`, `f. 2r: L61-L63`, `1,915` tokens across `126` distinct types before the 9 Dec 2026 re-check, `133` after it).
- **Related report on `#2856` (`AHPZ C_CRAR/000001/0020`, Medina del Campo, 13 July 1477):** Reported separately in issue `#1016` (not closed by this folder): full-page PDF inspection (`AHPZ_C_CRAR_000020.pdf`) shows **no cipher passage is visible** on `f. 1r` or `f. 1v`; the upper half of `f. 1r` is a secretarial Castilian letter and the ~9–10 lines on the lower half are King Ferdinand II's autograph cursive postscript ending in `El Rey`, corroborated by Ansorena (2017, subasta 379, lot 503, item 20: *"nueve líneas autógrafas"*; `BOE-A-2017-14087`).
- **Non-sibling note on `#2855` (`AHPZ C_CRAR/000001/0026`, Count of Cardona from Trapani, Sicily, 16 July 1478):** Written in Catalan in a separate non-numeric symbol cipher with partial contemporary Catalan glosses; not a sibling key for `#2854`, though its Trapani dateline attests Cardona's presence in Sicily 37 days after `#2854`.

No manuscript images are committed; public PDFs are online via DARA Aragón (`https://dara.aragon.es/opac/app/item?i=1055720`, `https://opacaraimagenes.aragon.es/7a/9e/AHPZ_C_CRAR_000024.pdf`, and sibling witness `https://opacaraimagenes.aragon.es/99/b7/AHPZ_C_CRAR_000022.pdf`).

## Documents

Archivo Histórico Provincial de Zaragoza (AHPZ, *Archivo del Reino de Aragón*, *Colección Zurita* / *Alacena de Zurita*):
- **Target (`catalogue 2854`, `C_CRAR/000001/0024`, Seville, 9 June 1478):** Also listed in Ansorena (2017, lot 503, item 24). Autograph-signed letter of King Ferdinand II of Aragon (styled *Rey de Castilla* on the verso docket) to his father King John II of Aragon, countersigned **`J. Arinyo secr.`** (clear initial `J.`, traditionally associated with Juan/Gaspar de Ariño). Clear salutation (*"Señor muy excellente"*), **63 solid cipher lines** (`1,915` space-separated tokens, `126` distinct types before the 9 Dec 2026 re-check, `133` after it, `IC = 0.01867`), clear Castilian-Aragonese closing and signatures (*"De Seuilla a viiij de junio del anyo mil cccc lxxviij / D. V. R.al M.at / humil e obediente fijo que las r[eale]s manos de aq[ue]lla besa / El Rey / J. Arinyo secr."*), and verso docket/address (*"cifra del S. R. de Castilla 1478"*; damaged address *"[A la] maiestat del Rey mi / [senyor e pad]re muy reduptable"*). Bears a partial contemporary interlinear gloss **`y su bi vn gia`** above `L21` tokens 9-15; otherwise unglossed in the manuscript.
- **Contemporary Sibling Witness (`C_CRAR/000001/0022`, Medina del Campo, 15 August 1477):** Previously described in Ansorena 2017, lot 503, item 22, noting its contemporary interlinear decipherment; located two folders away in the same file during a 16-document sweep of `AHPZ C_CRAR/000001/`. Written ten months earlier by the same correspondents and countersigned by `J. Arinyo secr.`, its **24 physical cipher lines** on the recto (labeled `L01-L21, L22a-L22c`) carry a **syllable-by-syllable contemporary interlinear decipherment** in John II's chancery (`transcript_crar22.txt`, `contemporary_crar22.txt`, `crar22_witness_alignment.txt`). Witness checks made on enlarged crops on 26 Nov 2026 **by AI models only (not checked by a human person)**: `L02/L06/L19` `Sicilia` reads **`95`** (distinct from a genuine `94` later on `L02`); `L22a Termes` starts with **`59`** (`te`, not `61`); `L21` gloss above `gam6` favors **`rey[no]`** rather than truncated `rey`; and `L01` explicitly glosses `48 3` as `sabe` while `L03` uses `48 4` (vs Bertomeu's published grid `3=ba, 4=be`).

## The system and the key (`key_ferdinand1478.tsv`)

The 1477-1478 Ferdinand-John II royal cipher family was already published in Satoshi Tomokiyo (2018, §2.4, on nine BNE letters chiefly of 9 April 1478), María Josep Bertomeu Masiá (pp. 212-213, grid slots `3..12`), and Mikel García Larragan's 16 July 2026 blog decipherment of `#2854`. Our table `key_ferdinand1478.tsv` was independently rebuilt from the contemporary interlinear decipherment of sibling letter `C_CRAR/000001/0022` in the same file:
- **Regular 75-slot CV-syllabary (`3-77`):** 15 consonants (`b, c, d, g, f, l, n, m, p, s, r, t, x, z, y`) x 5 vowels (`-a, -e, -i, -o, -u`) numbered consecutively `3..77` (`57/75` directly witnessed in `CRAR_22`, `10` additional grid slots in `#2854` incl. `L03 45=pi`, plus `20=gi` confirmed by both the grid and `#2854 L21`'s gloss `gia`).
- **Homophonic single letters and digraphs:** Vowels (`q_bar/q_dbl/93 = a`, `tt/tt_dot/t_a = e`, `ct/ct_dot/c_tail/c_dots = i`, `e_dot/f = o`, `4/L_dot = u/v`, `0/n/n_br = y`) and consonants (`b_bar = s` shifted from `h/g` in 1477 while retaining `1x g` in `L57 peligro`; `b_dbl/b_bar_dot = h`; `e_tail = n`; `gt/gt_dot/gtt = r`; `b/1 = s`; `b_tail/k_bar = t`; `d_bar = l/m`; `B_bar/f_dbl = c`; `ff/ftt = p`; `g = q`; `long_s = b`; `t_dot = d`; `m = x`; `B = ya`).
- **Systematic two-letter function-word codes (`9` entries):** Witness-attested `de = como`, `di = porque`, `do = por`, `du = que`, `fu = del`, `q_d = al`, `p_bar = es`; plus `f+vowel` codes inferred from `#2854` alone (`fa = quanto` `3x`, where Larragan reads *carta*; `fi = qual` `2x`; `fo = quel` `2x` — all 7 resulting words are bracketed as inferred in `reading_2854.md`).
- **Royal and territorial nomenclators (`8` entries, total `17` word-code/nomenclator entries):** Witness-attested `gi = Vuestra Alteza` (`16x` in `#2854`), `gam2 (82) = Rey` (`CRAR_22 L05` glosses *Reyna*; transferred to masculine *Rey* `8x` on `#2854` + `L11 [reyna]` + `L57` slip), `gam4 (84) = Conde` (`3x`), `gam6 (86) = Reyno` (`CRAR_22 L21` `rey[no]`, `#2854 L54` + `L06` slip), `95 = Sicilia` (`3x`: `L38, L39, L41`, matched by AI model crop check to `CRAR_22 L02/L06/L19`), plus codes inferred from `#2854` alone (`96 = Cerdenya` `4x` on `L39, L40, L45, L46`, distinct from syllabic `L38 Cerdenya`; `99 = Francia` `4x` on `L13, L16, L25, L29` — all 8 resulting words are bracketed as inferred in `reading_2854.md`) and `1` unresolved token `{oo?}` (`L40`; Larragan reads *aquí*).

## Transcription doubts

- `10` (`L01` tok 20, `do [10] b 53`) - read: `10` (amended 26 Nov 2026 by AI model from initial `20`); checked: image, decode; vertical `1` + oval `0` matches `L04` start `10` (vs curved `2` in `L21 20`), yielding `porcisra` (`[cifra]`, already bracketed).
- `45` (`L03` tok 17, `76 52 [45] tt_dot 53`) - read: `45` (amended 26 Nov 2026 by AI model from initial `44`, bracketed `[supiera]`); checked: image, decode; second digit shows tall stemless Aragonese `5`, counted as probable (`[supiera]`) because settled by a model rather than a person.
- `gi` (`L45` tok 13, `e_dot q_bar [gi] 51 long_s 54`) - read: `gi` (amended 20 Nov 2026 by AI model from initial `91`, bracketed `[uuestra] [alteza]`); checked: image, decode; counted as probable (`[uuestra] [alteza]`) because settled by a model rather than a person.
- `gi du` (`L61` toks 25-26, `40 34 [?gi ?du] 38 b_bar t_a e_tail`) - read (9 Dec 2026): one smudged sign then a clear `du` (que): `[?lo] que`; earlier read: uncertain `[?uuestra] [?alteza]`; checked: image, decode, prior online reading (`larragan`); heavy ink smudge leaves the first token doubtful and Larragan reads *lo que* here, so both words stay bracketed `[?...]`.
- `10` (`L62` tok 17, `L_dot c_tail [10] e_dot`) - read: `10` (amended 26 Nov 2026 by AI model from initial `20`, bracketed `[seruicio]`); checked: image, decode; counted as probable (`[seruicio]`) because settled by a model rather than a person.
- `n_br ... 20` (`L21` toks 9-15 & interlinear gloss) - read: `y su bi vn gia` gloss above `n_br 52 long_s ct L_dot e_tail 20 q_bar`; checked: image, decode; supports both `n_br=y` and `20=gi` (*Y subiungia*).
- `^b_bar` (`L60` interlinear above `29 52 e_dot`) - read: `29 b_bar 52 e_dot` (`lessuo` -> `les [sea]`); checked: image, decode; interlinear scribal insertion retained in `transcript_2854.txt`.
- `r[eale]s` and verso address (`f. 2r` Sub.3 & `f. 2v` Address, clear framing) - read: `las r[eale]s manos` and `[A la] maiestat del Rey mi [senyor e pad]re muy reduptable`; checked: image, decode (`CRAR_22` clear closing formula); `rls` contraction on `f. 2r` gives *reales*, and physical damage on `f. 2v` requires brackets.
- `CRAR_22` witness readings (`L02/L06/L19` `95`, `L21` `gam6`, `L22a` `59`) - read: `95` (*Sicilia*, distinct from later `L02` `94`), `gam6` glossed `rey[no]`, `59` (*Termes*, not `61`); checked: image, decode (contemporary interlinear gloss on `CRAR_22`); inspected on enlarged crops by AI models only, not checked by a human person.

## Validation (`validate.py`, `validation.txt`)

Re-run 9 Dec 2026 on the corrected transcription and key: LM/ch -2.0316, WordHit 0.9622, z +8.16 (shuffled keys) and +53.94 (shuffled streams), p 0.005, PASS (`validation.txt`). The figures below are those of 26 Nov 2026.

The packaged validator (`validate.py`) uses `cyphersolver_repo`'s built-in order-5 `DenseLM` (`es-golden-age-nospace`, zero overlap with `#2854` or held-out `ferdinand1473`) and unboosted `lang/lexicons/es.json.gz` (+ `ca.json.gz` at `0.1` weight, with zero custom boosts). `validate.py` computes PASS/FAIL dynamically (`z_lm >= 5.0` and `p <= 0.01` on both 200-shuffle LM controls) and exits `1` on failure (verified on all-`'e'` and all-`'a'` keys):
1. **Strict zero-choice fixed-key 200-shuffle controls (`validate.py` -> `validation.txt`):** On `transcript_2854.txt` (`1,915` tokens, `1,914` mapped = `99.95%`, `3,323` decoded chars, `894` Viterbi words):
   - Real text: `LM/ch = -2.1317`, `WordHit = 0.9452`, `Len3Hit = 0.9270`, `Cov>=4 = 0.5429`, `Cov>=5 = 0.4550`.
   - 200 shuffled keys: `LM/ch = -4.0639 ± 0.2469` (`max = -3.3823`, **z = +7.82**), `Cov>=4` **z = +5.36**, `Cov>=5` **z = +5.44** (`0/200`, `p = 0.0050`).
   - 200 shuffled streams: `LM/ch = -3.6751 ± 0.0340` (`max = -3.5759`, **z = +45.38**), `Cov>=4` **z = +26.47**, `Cov>=5` **z = +40.11** (`0/200`, `p = 0.0050`).
2. **Held-out 1473 synthetic control:** On held-out `targets/ferdinand1473` (`743` chars, 38 unspaced homophonic tokens), 0-crib blind SA recovered `734 / 743 = 98.79%` character accuracy (`LM/ch = -2.0177`, `z = +46.05` vs 6 blind SA nulls, `z = +21.52 / +34.30` vs 200 shuffles, `p = 0.0050`).

## Decryption, reading, and extent (`decryption_2854.txt`, `reading_2854.md`, `translation_2854.md`)

Superseded on 9 Dec 2026 by the image re-check below (726 of 764, 0.950, all 1,915 tokens mapped); the bullets record the 28 Nov state.

- **Unedited mechanical decryption (`decrypt.py` -> `decryption_2854.txt`):** Applies `key_ferdinand1478.tsv` to `transcript_2854.txt` with zero LM, zero dictionary lookup, and zero slip corrections (`1,914 / 1,915 = 99.95%` tokens mapped).
- **Reading and hole audit (`reading_2854.md`, `holes.md`, `word_audit.py`):** Every departure from `decryption_2854.txt`, all `4` words from model-settled scan amendments (`L03 [supiera]`, `L45 [uuestra] [alteza]`, `L62 [seruicio]`), all `15` words from codes inferred on `#2854` alone (`fa`, `fi`, `fo`, `96`, `99`), `3` target-only singleton words, and `5` corrupt/smudged words are explicitly bracketed as holes (`114` total holes). Excluding clear framing (`clear_markup=⟨⟩`), `word_audit.py` and `research/reading_audit/v10_relabel.py` measure **656 sure cipher words and 114 explicit holes of 770 cipher words (`read_share = 0.852`)**, placing the document in **`read in part`**.

## Image re-check of 9 Dec 2026 (Claude Opus 5.5): from 0.852 to 0.950

Goal of the session: take the reading over the read bar. Method: every hole the 28 Nov ledger called a writer's slip
was looked at on the DARA page images (`AHPZ_C_CRAR_000024.pdf`, the JPEGs of about 1,700 px a page, cropped line by
line at 2.6x to 6x; crops not committed), and compared with the two published sign tables of this cipher: S. Tomokiyo
2018, Fig. 4 (rebuilt from nine BNE letters with contemporary decipherments), and the alphabet, syllabary and
dictionary in M. García Larragan's posts of June and July 2026 (the July post is the decipherment of this letter).
Most "slips" turned out to be two signs merged in our transcription, which the published tables keep apart. All
checks were made by an AI model on the images; no person has checked them.

- **Two e-signs.** The e with a short stroke and a dot above and a dot below (÷) is o; the e with a tail and one dot
  below, nothing above, is n (Tomokiyo's n row, Larragan's n column). The transcription had both as `e_dot` = o. All
  40 `e_dot` tokens looked at: the 20 in words that want n (ferrando, rossellon x3, non x2, pretiende, inconueniente,
  sin, enpachar, mandado, negociacion, castellan, bien, casamiento, excellente, presuncion x2, quieran) all have no dot
  above; the 20 that want o all have it. New token `e_ndot` = n.
- **Three u-signs inside the numerals.** The plain numeral 4 is be/ue (sabe, saber x6); a 4 with a long crossbar
  (5 tokens: screuir, quiera, uiniesse, uoluntat, deuer) and a tall 4 with a double-barred H (12 tokens, transcribed 4,
  44 or 14: screuir, screui, uoluntat, saluo, aueriguada, concordaua, ueamos, quiere, uia, uisrey, uendra, quien) are u in
  both tables. The plain 44 is pe (pero, repetire, personas, peligro). New tokens `u_4bar`, `u_4h`.
- **An a-sign read as 9.** A q with a loop through the stem (Larragan's last a form) was read `9` = ce in 8 places
  (a x2, concordia, aueriguada, trabaiaria, sabia, aprouechar, cumplir a); the plain 9 stays ce. New token `q_loop` = a.
- **f and m.** The closed-bowl b is f in both tables (cifra L01, cifra L04, sufrir L55); the open-bowl b stays s (9
  places). The looped 8 with a crossing stroke and no dotted tail is m (cumplir L09, cumple L43; Tomokiyo's m column);
  with the dotted rightward tail it stays l. New tokens `b_f`, `d_m`.
- **3 = ba**, as in Tomokiyo, García Larragan and Bertomeu's grid: trabaiaria (L23), embaxador (L11). CRAR_22 L01 glosses
  `48 3` as *sabe*, a conflict recorded in the key; no word of this letter wants 3 = be.
- **Misreadings corrected in the transcription:** L37 t23 4 -> 14 (Conde de Cardona); L62 t5 44 -> 54 (entendiere);
  L06 t2 gam6 -> 56 (pero; the 56 is written heavily over another sign); L47 t12 61 -> di (porque; d with i on the
  image, as García Larragan reads it); L52 t24 g -> 9 (entonces); L26 t29 48 -> 43 (parece: the flat-topped 3 of the
  43s in L03 and L13, not the 8 with a small round upper loop); L11 t27 b_a -> t_a (hermana); L56 t27 a gt struck
  through by the writer, now `x_cancel`, not read (quien).
- **Model-settled amendments re-checked:** L03 45 (supiera), L45 gi (Uuestra Alteza), L62 10 (seruicio) are clear on
  the image and are no longer holes.
- **Codes.** `96` Cerdenya and `99` Francia (four times each, the only sense, and in García Larragan's independent
  table) and `fa` quanto (3, *quanto a lo que* each time), `fi` qual (2), `fo` quel (2: *las cartas quel Conde*,
  *senyores de aquel reyno*) are counted as codes recovered on this letter (`RECOVERED_2854`). García Larragan reads
  `fa` as *carta* and `fo` as *de*; neither fits these places as well. `oo` is *qui* in Larragan's syllabary:
  *mandarle uenir aquí*. `82` stays a hole where it is Reyna (a second value).
- **Words not supplied.** The reading no longer supplies *di*, *con dos* or *de* (in *hauia dexar*), which the cipher
  does not have; the translation supplies them. *Fue scrito* is kept as written (the letter spells *scriuió*,
  *screui*) instead of *fue [escrito]*.

Counts: 726 sure of 764 cipher words, 38 holes, 0.950 (`v10_relabel.measure_detail`; `holes.md` lists them).
`research/decrypt_audit/detail.py`: 0 of 726 words depart from the decryption. `validate.py` re-run: LM/ch -2.0316
(was -2.1317), z +8.16 against 200 shuffled keys and +53.94 against 200 shuffled streams, PASS. Two calls were left
open rather than forced: L36 `7` may carry a small 1 (17 du, *duda*), and L57's blotted sign may be 22 (gu,
*consiguiente*); either would add a word.

**Counting choices approved by Daniel Bourdeau, 9 Dec 2026:** words the writer left out are not supplied in the reading; `fa` (quanto) and `fo` (quel) count as read although García Larragan reads *carta* and *de*; `82` as Reyna stays a hole. The 0.950 measure rests on these choices.

## Historical verification (Seville, 9 June 1478)

- **Roussillon and Cerdagne escrow plan (`L01-L33`):** Reveals secret three-way diplomacy in June 1478 whereby King Ferrante I of Naples (*el Rey don Ferrando*) and Ferdinand's sister Queen Juana (*la Reyna mi hermana*, married Sept 1477) proposed placing French-occupied Roussillon and Cerdagne under Ferrante's third-party custody (*intervenidor*) while auditing Louis XI's debt claims, even as Ferdinand pursued parallel direct talks with France that culminated in the Treaty of Saint-Jean-de-Luz (9 October 1478).
- **Lieutenancy of the Infante (`L33-L36`):** Ferdinand endorses the *lugartinencia del Infante* (Enrique de Aragón y Pimentel, *el Infante Fortuna*).
- **Sardinia, Sicily, and Don Leonardo de Alagón (`L36-L63`):** Three weeks after the Battle of Macomer (19 May 1478), Ferdinand questions his 79-year-old father John II on recalling the Count of Cardona (*Joan Ramon Folch III de Cardona*) from Sardinia to Sicily, names `mossen Pachs` and `Micer Uilanoua` (`L46`), and warns that Viceroy Nicolás Carroz de Arborea is secretly negotiating to marry his daughter to rebel Marquis Leonardo de Alagón's eldest son (*"que los dos queden senyores de [aquel] reyno"*).

## Prior work (updated 28 Nov 2026)

- **Prior published decipherment of `#2854` (`16 July 2026`):** **Mikel García Larragan**, *"Criptografía CCCLXXXIV. Carta cifrada de Fernando II a Juan II (9 de junio de 1478)"*, *El blog de García Larragan y Cía*, 16 July 2026 (`https://mikelgarcialarragan.blogspot.com/2026/07/criptografia-ccclxxxiv-carta-cifrada-de.html`; syndicated at `https://larragan1.rssing.com/chan-20265021/latest.php`), published a full decipherment of **`AHPZ C_CRAR/000001/0024`** in the key he had already used on BNE letters of 9 April 1478 (found on 26 Nov 2026 after our 20 Nov witness-based reconstruction; not used for it, but his sign tables were used in the image re-check of 9 Dec 2026). Accordingly, `#2854` is recorded as `outcome.method = "read from existing decipherment"` and `first_break: false`; the write-up page followed the image re-check of 9 Dec 2026.
  - **Comparison with García Larragan (16 Jul 2026):** Rebuilding independently from sibling `AHPZ C_CRAR/000001/0022` supplies `95 = Sicilia` (`3x` on `L38, L39, L41`, checked on `CRAR_22` crops by AI model), `L46 mossen Pachs y Micer Uilanoua`, `L21 y subiungia` from the visible gloss, `[quanto]` (`fa`, `3x` vs Larragan's *carta*), `L54 reyno` (`CRAR_22 L21`), and machine-checkable transcriptions and alignments; conversely, Larragan proposes *aquí* at `L40 {oo?}` and *lo que* at `L61`.
- **Published key-family scholarship & auction catalogues:**
  - **Satoshi Tomokiyo (2018):** *Spanish Ciphers before Accession of King Ferdinand: 1470-1479* (Academia.edu `37751652`, §2.4), publishing the key family from nine BNE witnesses (chiefly 9 April 1478).
  - **María Josep Bertomeu Masiá:** Described the consecutive CV-syllable grid structure including slots `3..12` (Congreso *Cultura de Inteligencia*, pp. 212-213).
  - **Ansorena (2017):** Auction catalogue 379, lot 503, items 20 (`0020`, reported in issue `#1016`), 22 (`0022`, contemporary interlinear decipherment), and 24 (`0024`), acquired by the Spanish State (`BOE-A-2017-14087`).

## Remaining gaps

- **38 holes (`holes.md`):** 28 writer's slips seen on the image, 4 smudged or corrupt spans (L11-12, L41, L60, L61),
  3 second values chosen for a sign (`82` Reyna, `b_bar` g in peligro, the blotted `gam2` in consiguiente), 2 signs
  under ink blots (L21, L31), 1 target-only singleton (`d_bar_dot` m in embaxador) - blocker: illegible; the slips are
  the writer's, and the blots and smudges cannot be read on the DARA scan.
- Thomas J. Sablyar's four proposals (issue #2411, closed under the four-day rule on 20 Dec 2026): line 6, lines 11-12, lines 46-47 and line 61, all already among the holes in `holes.md`. His percentages are model estimates and change no count; a hole becomes read only when its sign is read on the AHPZ scan - blocker: illegible on the DARA scan as above; still owed by him, if he resumes: a crop of the disputed signs at each place with his reading of the sign itself. Nothing from his CC BY-NC 4.0 package was downloaded or used, and nothing from the issue goes to DECODE.
- **Recovered codes without a gloss** (`fa`, `fi`, `fo`, `96`, `99`) - blocker: open-codes; counted as read, but a gloss
  or key sheet would confirm them, and García Larragan reads `fa` and `fo` differently.

## Escalation

- [x] siblings: swept 16 surrounding PDFs in `AHPZ C_CRAR/000001/` (`0010, 0015-0032`); rebuilt key from `C_CRAR/000001/0022`, reported `#2856` as not a cipher in issue `#1016`, and noted `#2855` (Catalan, Trapani 16 Jul 1478).
- [x] clear-pages: transcribed all clear framing on `f. 1r`, `f. 2r`, and `f. 2v`, plus `#2854 L21` partial gloss `y su bi vn gia`.
- [x] known-keys: checked `targets/ferdinand1473`, Bertomeu's 3-12 grid, and Tomokiyo (2018 §2.4).
- [x] print: located Mikel García Larragan (16 Jul 2026), Tomokiyo (2018 §2.4), Ansorena (2017 lot 503), and `BOE-A-2017-14087` (`outcome.method = "read from existing decipherment"`, `first_break: false`).
- [x] key-rebuild: rebuilt `key_ferdinand1478.tsv` from sibling `C_CRAR/000001/0022` in the same file and validated via `validate.py` (`z = +7.82` keys / `+45.38` streams, `p = 0.0050`).
- [x] retry (9 Dec 2026): image re-check of every slip against Tomokiyo 2018 Fig. 4 and García Larragan 2026; merged sign families split, eight misreadings corrected, three model-settled amendments confirmed; 0.852 -> 0.950 (see "Image re-check of 9 Dec 2026").
- [x] retry (28 Nov 2026): bracketed all model-settled scan amendments (`L03`, `L45`, `L62`) and all 15 words from target-inferred codes (`fa`, `fi`, `fo`, `96`, `99`), bringing `word_audit.py` and `v10_relabel.py` to `656/770 = 0.852` (`114` holes).
