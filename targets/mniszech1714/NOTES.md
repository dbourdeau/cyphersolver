# Józef Mniszech to Jakub Dunin, Dukla, 16 March 1714 (DECODE R7524)

Status: **read**. The key maps all 232 cipher figures and 77 distinct signs. The reading covers **52 of 53 cipher words (98.1%)** without supplying letters. One word, `wysł{+a}no`, contains a supplied letter. The key was recovered from ciphertext alone and forms a non-homophonic, strictly alphabetical two-part numerical table (`12–39` single letters, `42–157` syllables with separate plain `L` and slashed `Ł`).

Split on 14 Oct 2026 from `potocka1714` under the one-key rule (George Lasry, 14 Oct 2026). Until then this letter was
filed with Barbara Potocka's nine letters to the same recipient; it uses another cipher. Potocka's letters, read with the
alphabet recovered from her Polish postscript, are [`targets/potocka1714/`](../potocka1714/NOTES.md) (a different
cipher, with its own page). The earlier work below (items 1–7) was done in the `potocka1714` sessions of 23 Sept and 5 Oct 2026 and carried over on 14 Oct 2026; the ciphertext-only solution (items 8–11) was contributed on 29 Nov 2026 by Marcin Ś. (`@nylonW`) using Gemini 4 Neon (Antigravity) and OpenAI Codex (`gpt-6.2-astra`).

Work dates: 2026-09-23, 2026-10-05, 2026-10-14, 2026-11-29, 2026-12-12 (date corrected). Catalogue item 280, class `read`.

## The document

Archiwum Narodowe w Krakowie, Archiwum Sanguszków, ASang_teka_290/6; DECODE R7524
(https://de-crypt.org/decrypt-web/RecordsView/7524), metadata in `R7524.json`. The record lists three images
(`IMG_R7524_I33989_P1/P2/P3.jpg`) available through a signed-in DECODE session. Sender on DECODE:
"Mniszech J[ózef] - m[arszałek] w[ielki] k[oronny]", Grand Marshal of the Crown; receiver
"Dunin Jakub - regent koronny". The heading on P1 reads *16 marty 1714, w Dukli* (first read as 18; corrected 12 Dec 2026 after issue #1949, and DECODE has 16 March 1714 too) and
cleartext language Polish. The letter opens with eight lines of clear Polish, then
alternates cipher words with clear Polish and Latin ones (*spraktykowawszy*, *praetextu consilii*, *congressow*,
*generaliter*, *unanimi voto*, *Rempublicam*, *czyni*, *niemogl*, *Consilii*, *iest plus quam certum*, *correspondencye*, *tractantur*).

## Transcription

- `r7524-cipher.txt` (23 Sept 2026): the 232 figures with the clear anchors, word division lost.
- `R7524-tokens.txt`: the bare 232 figures (written by the old potocka1714 `prepare_reading.py`; now a static file).
- `r7524-words.txt` (5 Oct 2026, re-read at full resolution from P1 and the P3 spread): the writer's word division
  kept, dots inside a word, a gap between words, "=" at a line break joined. 53 cipher words, 232 figures, 77 distinct
  (measured 14 Oct 2026). One-figure words 12, 38, 56, 133; doubled figures 12.19.19.118 and 27.28.28.119.31.125;
  repeated words 22.118.82.36.31.81(.17.68) x3, 36.31.157.31.33.81.15.20 x2 (once with a prefixed 110), 144.76.144 x2.
  The clear word first filed as *[Starosty horodly]* is *spraktykowawszy*.
- **Discrepancy resolved (29 Nov 2026):** The flat files read `30` at figures 46 and 201 where `r7524-words.txt` reads `36`.
  On P1, figure 46 (`110.109.127.36` = `po.pi.so.w`, *popisow*) was confirmed as `36` on 14 Oct 2026. The P3 scan also confirms `36` at figure 201 (`81.77.36.31.81.25` = `ki.io.w.s.ki.m`, *kiiowskim*).

## Transcription doubts

The contributor worked from `r7524-words.txt`. On 29 Nov 2026 OpenAI Codex independently compared all three passages with enlarged DECODE images P1 and P3. [PR #1081 scan review](https://github.com/dbourdeau/cyphersolver/pull/1081#issuecomment-7258933699)

- `36` (figure 201, L13, `81.77.36.31.81.25`) - read: `w` (*kiiowskim*, Voivode of Kyiv). Checked: image (P3), decode, transcription (`r7524-words.txt` and the older flat file, which gives `30`).
- `24` (L06–L07, `146.31.24.104`) - read: `ł` in `wysłno`. Checked: image (P1), decode, transcription. P1 ends the line after `146.31.24` and resumes with `=104`. The reading supplies the missing vowel as `wysł{+a}no` and counts one hole.
- `46` (L04, `12.133.153.46`) - read: `by` (*a to żeby*). Checked: image (P1), decode, transcription. The scan confirms `46`. The spacing in the B row between `42 = bi` and `46 = by` remains unexplained.
- Word division in L04, L12 and L14 - read: *aggrawacyi*, *woiewodą*, and *connubialia*. Checked: image (P1 and P3), decode, transcription. P1 has a double point after `118` in *aggrawacyi*. P3 has wider spacing before `56` in *woiewodą* and before the last `12` in *connubialia*. The reading joins these groups and separates fused prepositions and particles where appropriate.

## Cipher structure and recovered key

Complete key in [`key_r7524.tsv`](key_r7524.tsv) and [`key_r7524.json`](key_r7524.json); deterministic decoder and monotonicity checker in [`decrypt_r7524.py`](decrypt_r7524.py); unedited mechanical decryption in [`decryption_r7524.txt`](decryption_r7524.txt).

The cipher is a **non-homophonic, strictly alphabetical two-part numerical table (`12–157`)** with **0 homophones, 0 nulls, and 0 alphabetical inversions**:

- **`12–39` (22 observed signs):** single letters in strict alphabetical order (`12=a, 14=b, 15=c, 16=d, 17=e, 19=g, 20=h, 21=i, 22=k, 24=ł, 25=m, 26=n, 27=o, 28=p, 29=q, 30=r, 31=s, 33=t, 35=v, 36=w, 38=y, 39=z`; `v = 35` is used for initial `u` in *vchwały*, *vt succurrat*, matching `139 = vo` in *qvo*). Unobserved gaps correspond to `13=ą?`, `18=f`, `23=l`, `32=ś?`, `34=u`, `37=x`, `40=ż?`.
- **`42–157` (55 observed signs):** 2-letter CV syllables in strict alphabetical order:
  - 6-vowel rows (`a, e, i, o, u, y`) for `C` (`47–52`), `D` (`53–58`), `F` (`59–64`), `G` (`65–70`), `K` (`79–84`), `M` (`95–100`), `N` (`101–106`), `P` (`107–112`), `R` (`118–123`), `S` (`124–129`), `T` (`130–135`, all 6 observed!), `W` (`141–146`), and `Z` (`152–157`).
  - Separate 5-vowel rows for plain **`L`** (`85–89`: `la, le, li, lo, lu`) and Polish slashed **`Ł`** (`90–94`: `ła, łe, ło, łu, ły` — directly attested by `85=la, 86=le, 87=li` vs `92=ło, 94=ły`).
  - 5-vowel rows (`a, e, i, o, u`) for `Q` (`113–117`), `V` (`136–140`), and `X` (`147–151`).
  - 4-vowel rows for `H` (`71–74`, unobserved) and `I` (`75–78`: `ia, ie, io, iu` — `76=ie` 7×, `77=io` 1×).

## Reading and historical summary

Full Polish–Latin reading in [`reading_r7524.md`](reading_r7524.md) and English translation with historical notes in [`translation_r7524.md`](translation_r7524.md).

Mniszech (Grand Marshal of the Crown, loyal to King Augustus II) reports to Crown Regent Jakub Dunin that agents (*subiecta*) of **Pan Krakowski** (**Adam Mikołaj Sieniawski**, Castellan of Kraków and Grand Hetman of the Crown) have been covertly arranging dietine adjournments (*limity*) and resolutions for gentry musters (*popisy szlachty*) under the pretext of a council against Saxon exactions (*od saskich aggrawacyi*), so that unanimous envoys from all voivodeships will appeal to Sieniawski to take up arms (*ut succurrat oppressae patriae et defendat arma tenens Rempublicam*). Mniszech notes that while Sieniawski's ultimate aim is unclear, it is beyond doubt that the scheme came from his Privy Council (*Consilii privati*). Finally, he warns that correspondence with the **Voivode of Kyiv** (**Józef Potocki**, whose wife Barbara wrote the companion `potocka1714` letters) has intensified, and that secret marriage negotiations (*connubialia*) are reportedly underway between their sole heirs: Sieniawski's only daughter **Maria Zofia Sieniawska** (born 15 April 1699) and Potocki's only son **Stanisław Potocki** (born 14 March 1698, who turned 16 two days before this letter).

## Method and work log

1. (23 Sept 2026) Polish quintgram homophonic annealing (`solve_mniszech.py`), a tentative *hetmanow* crib
   (`solve_mniszech_crib.py`), a hypothetical null 33 with ch=130 (`solve_mniszech_null.py`) and a unigram-regularized
   search (`solve_mniszech_regularized.py`): no coherent reading (`r7524-*-result.txt`).
2. (23 Sept 2026) Matched control (`solve_control.py`, `control-*.txt`): synthetic 232-token Polish homophonic text (75 signs) recovered to only 49/232 positions (21.1%); failures inconclusive.
3. (23 Sept 2026) Key records in the Sanguszko catalogue: R7515 (a=5/10/15, two series), R7460 and R7461 (graphic signs). None fits.
4. (5 Oct 2026) `solve_r7524_words.py`: homophonic annealing scored with word boundaries on pl-modern and a Pasek+Gutenberg period model, with/without cribs *hetmanow* and `15.20 = ie`. No convergence.
5. (5 Oct 2026) `solve_r7524_dict.py`: dictionary-word annealing (49k words) puts 34–36 of 53 words in dictionary, but restarts disagree completely.
6. (5 Oct 2026) Potocka's own design (`targets/potocka1714/key-potocka.json`) shifted or scaled: fits nothing.
7. (14 Oct 2026) Split from `potocka1714`; transcription files compared (figures 46 and 201).
8. (29 Nov 2026, Marcin Ś. with Gemini 4 Neon & OpenAI Codex `gpt-6.2-astra`) Built a 17th–18th c. Polish–Latin period model (Pasek, Kitowicz, Staszic, Skarga, UD Polish MPDT train, UD Latin PROIEL train; test splits held out; external solver/control files not included in this PR). Systematically ruled out single-letter homophonic Polish/Latin (even with 15 OOV names/Latin: matched control recovered to 84.1–91.2%), FR/DE/IT, 1–4 fixed nulls (matched 2-null exact-77 control recovered to 88.3%), and 1–2 bivalent signs (matched 1-bivalent exact-77 control recovered to 76.0%).
9. (29 Nov 2026) Built a normalized Bayesian MDL mixed-unit (1–3 char) solver in Rust with a 2,048-wide Word-Beam Seeder and exact reversible word-block / shared-family MCMC moves (by our record, files not included: 88.53% median character recovery across 10 disjoint blind exact-77 mixed Polish controls from held-out MPDT text; 93.26% on dev control CTRL-2). On R7524, the beam-seeded mixed solver independently (even unpinned) recovered 14+ core signs (`15=c, 20=h, 31=s, 36=w, 33=t, 39=z, 81=ki, 157=zy`, etc.), surfacing *wszystkich*, *woiewodztw*, *krakowski/krakowskiego*, and *kiewskie*.
10. (29 Nov 2026) Sorting the solver's partial key numerically immediately revealed the strictly alphabetical `12–39` letter + `42–157` CV-syllabary grid, which deterministically resolved all 77/77 signs and 232/232 figures (`decrypt_r7524.py`).
11. (29 Nov 2026) Verified all 232 figures mechanically (`decrypt_r7524.py`: 0 order inversions, 0 homophones), ran repository checks (`docs/_check_profile.py`, `docs/_check_reading.py`, `docs/_validate.py`), and verified historical dates and identities (Sieniawski, Potocki, Maria Zofia Sieniawska b. 1699, Stanisław Potocki b. 1698).

## Prior work

No decipherment found in print or online (checked 23 Sept 2026 and 29 Nov 2026 against DECODE R7524 [`Status: N/A`, `Inline Plaintext: No`], `dbourdeau/cyphersolver`, and online Polish/Latin historical literature for the decoded phrases and the March 1714 Sieniawski–Potocki marriage talks). The archive unit `29/637/0/1.3/9477` lists further Dunin correspondence of 1713–1718 without online scans; the reconstructed `12–157` table can be tested directly on any additional Mniszech cipher letters found there.

## Remaining gaps

- One supplied letter in `wysł{+a}no` (P1, L06–L07). The reading covers 52 of 53 cipher words (98.1%). The key maps all 232 figures.

## Escalation

- [x] siblings: the nine Potocka letters to Dunin (`potocka1714`) use another cipher; Sanguszko key records checked.
- [x] clear-pages: clear Polish and Latin anchors preserved in `r7524-words.txt` and `reading_r7524.md`.
- [x] known-keys: R7515, R7460, R7461 and Potocka's alphabet ruled out.
- [x] print: Polish, Latin, and French literature searches found no prior decipherment.
- [x] key-rebuild: single-letter, multi-null, and bivalent hypotheses ruled out on passing controls; mixed-unit Word-Beam MDL solver surfaced core signs leading to full recovery of the alphabetical `12–157` letter+syllabary table.
- [x] retry: verified mechanically across all 232 figures (`decrypt_r7524.py`) and repository validators.
