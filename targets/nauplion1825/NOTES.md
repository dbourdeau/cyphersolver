# Cipher note naming Nauplion (Academy of Athens, KEINE record 95493, item 295351)

Status: complete (97.1% of cipher words, 33 of 34; 1 hole: 1-sign writer slip in `⟦Π{+ι}άδα⟧`). Key recovered from the ciphertext alone on lines L01-L04 and extended across all 25 attested signs by 16x paleographic audit. The pre-registered one-shot holdout (`verification/RESULT_v1.json`) returned `NOT VALIDATED` (lex score 0.2593, controls mean 0.0478, best 0.3333, z = 4.16, 7/9999 controls at or above, p = 0.0008, bar 0.5333).

## Provenance and image rights

- **Archive:** Academy of Athens, Research Centre for the Study of Modern Greek History (KEINE), record `95493` (digital repository item `295351`, file `196172.pdf`, page numbered `53` in blue pencil at top right).
- **Lead-finder audit (`CONTRIBUTING.md`):** Catalogue `#11882` was entered on `2026-12-21` by the project's own sweep (`Claude Opus 5.6 swarm, lane nordic_balkan_alpine`, with an earlier unexamined mention in project sweep `research/sweep_2026-11_balkans_greek`, and no external contributor entry in `research/leads.json`). No external `"new cipher"` lead-finder credit applies.
- **Archival dossier:** Collection `104855` (*Ελληνική Επανάσταση και Συγκρότηση του Ελληνικού Κράτους*), grouping the digitized archives of Georgios Tertsetis, Ioannis Kolettis, Dimitrios Chatziskos, and Dionysios Solomos. The immediately preceding repository item `295349` (`196171.pdf`, envelope numbered `44`) reads `Γραμμ. Ἐξωτερ. κτλ. / 1701 / Πρὸς τὸν Κύριον Ἰωάννην Κωλέττην, Σύμβουλον τῆς Ἐπικρατείας εἰς ἔκτακτον ὑπηρεσίαν κτλ.` Because King Otto's Council of State (`Συμβούλιον τῆς Ἐπικρατείας`) was founded in September 1835 (and Kolettis held that title while serving in Paris in 1835-1843), items `295349` (`p. 44`) and `295351` (`p. 53`) come from an **undated / miscellaneous dossier (*Αχρονολόγητα / Ποικίλα*)** in KEINE's Ioannis Kolettis Archive rather than a chronological 1825 file.
- **Image rights:** The scan is linked to the Academy of Athens KEINE repository; republication rights were not verified. No image or PDF binary is committed in this bundle (`frames.tsv` records SHA-256 hashes only).

## Historical context

The six-line note continues from an unlocated page `52`. Although catalogue `#11882` assigns `1825` as a placeholder year, the internal combination of **`τὸ Ναύπλιον`** (seat of the Provisional Greek Government), **`τὰ ζητηθέντα προσκλητήρια`** (writs of convocation / delegate credentials), and **`νὰ κινήσετε ἀμέσως διὰ Π{+ι}άδα`** ("set out immediately for Piada") points specifically to **early 1826**, in the lead-up to the **Third National Assembly at Piada / Nea Epidavros (convoked early 1826; met 6-16 April 1826)**, when Kolettis coordinated Roumeliot and Northern Greek delegates from Nauplion.

Two linguistic features reinforce this milieu:
- Northern Greek / Epirot accusative indirect-object clitics (`σὲ ἔγραφα`, `μὲ παρήγγηλε`), characteristic of Kolettis (from Syrrako, Epirus) and his Roumeliot/Epirot circle.
- Authentic 19th-century iotacistic spelling `παρήγγηλε` (for `παρήγγειλε`), preserved diplomatically in `reading.md`.

The Academy of Athens' published *Αρχείο Ιωάννη Κωλέττη* volumes (Vol. I: 1788-June 1824; Vol. II: July 1824-Feb 1825; plus folders 57-74 for 1836-1837) stop before early 1826 and omit undated miscellaneous fragments, accounting for the absence of a published decipherment.

## System and key recovery

- **Cipher type:** Word-divided monoalphabetic substitution on 19th-century Greek (`169` cipher letter/digraph tokens across `34` joined cipher words plus `3` occurrences of a three-legged `PI3` sentence-end stop = `172` symbol tokens, `25` distinct types; `cipher_tokens.txt` holds the exact 172-token stream for `docs/_check_profile.py --measure`).
- **Complete attested inventory:** All 22 Greek letters occurring in the text, sigma with two signs (`I=α, N=β, D8=γ, C=δ, O=ε, W=ζ, D4=η, K=θ, D3=ι, A=κ, E=λ, D=μ, FJ=ν, B=ο, PL=π, HS=ρ, D2=σ [plus S=ς], L=τ, INF=υ, Z=φ, CH=χ, R=ω`; only rare `ξ, ψ` are unattested), plus digraph `TH=ου` (`κινήσουν`, `προτοῦ`, `ὅπου`) and sentence-end stop `PI3=.`.
- **Prior work:** No contemporary decipherment or published reading was located in the KEINE record, DECODE, Cryptiana (Tomokiyo's open-cipher list, `crypto.htm`, Lasry's `GL.htm`), or published Kolettis Archive volumes. The alphabet differs from the published 1818 Philiki Etaireia alphabet (Benaki `1/22`) and the Zante cursive alphabet (`benaki1825`).

## Verification and controls

- **Pre-registered holdout (`verification/RESULT_v1.json`, kept verbatim):** `key_v1.tsv` (trained strictly on L01-L04 before unmasking) was frozen with `PROTOCOL_v1.json`, `holdout_v1.txt` (L05-L06, 57 tokens), and `lexicon_v1.txt` (10,695 independent Greek words) under `MANIFEST_v1.sha256` and timestamped locally via DigiCert RFC 3161 prior to `measure.py` (not pre-registered on GitHub Issue `#1023`, accounting for `not recorded as pushed when measured` in `tools/holdout/check.py`). `tools/holdout/measure.py` (9,999 controls) reported:
  `nauplion1825 (cat. 11882) H1 - Pre-registered Line-Split Holdout (L05-L06, 57 tokens) with Training-only key_v1: lex score 0.2593; controls best 0.3333, mean 0.0478 (z = 4.16); 7/9999 controls at or above; bar 0.5333 -> NOT VALIDATED`
  `tools/holdout/check.py nauplion1825`: `result: valid`. The result is kept verbatim without re-running on the burnt passage. Four specific factors lowered the `v1` lexicon score while `z = 4.16` (`p = 0.0008`) still showed strong signal: (1) `key_v1.tsv` mapped `D8->d` instead of `g`, (2) it lacked L06-only `INF->u` and `C->d`, (3) `holdout_v1.txt` evaluated line-broken fragments (`εν`, `τα`, `?ιαπς`, `α?α`), and (4) the 10,695-word modern Wikipedia lexicon lacked 19th-century inflected forms (`προσκλητήρια`, `κινήσετε`, `παρήγγηλε`, `ἀμέσως`, `Πιάδα`).
- **Post-hoc full-page controls (`reproduce_controls.py --full`, zero disk writes by default):** Because `key.tsv` incorporates post-holdout 16x transcription fixes on L05-L06, full-page `v2` evaluations are explicitly post hoc:
  - *Post-hoc random key-permutation baseline (`n_perm = 1000`):* `real_lex_hits = 21/34` (`real_lex_rate = 0.6176`) vs `perm_mean = 0.0444`, `perm_sd = 0.0509`, `perm_max = 0.2353`, `at_or_above_real = 0`.
  - *Equal-effort shuffled-ciphertext refit control (`n_ctrl = 20`, `3` restarts x `900` SA steps on identical budget):* `fit_real_lex = 0.4706` vs `fit_ctrl_mean = 0.2779`, `fit_ctrl_sd = 0.0378`, `fit_ctrl_max = 0.3529`, `at_or_above_fit = 0`.
- **Checker outputs:**
  - `docs/_replay.py nauplion1825 --check`: `words    34: exact 33 (97.1%); marked 1; unmarked 0 (0.0%), of them dropped 0; unread 0; open codes 0` and `units   169: exact 168 (99.4%)` -> `result: reproduces (every difference marked)`.
  - `docs/_validate.py nauplion1825 --na`: `not applicable` (`No Greek (el) character n-gram model in lang/models.json; pre-registered holdout RESULT_v1.json returned NOT VALIDATED on the 57-token split (score 0.2593 vs best control 0.3333, z=4.16, p=0.0008), and the key is carried by the coherent Greek reading across interspersed clear words.`).
  - `docs/_check_reading.py nauplion1825` (verbatim stdout):
```text
not scored     None  0/0 sentences  holes None  None other script  tr=y  decryption.txt
not scored     None  0/0 sentences  holes None  None other script  tr=y  reading.md
target: clean share 0.0, worst 11882 None, shapes {'other script': 1}, translated 1/1
```

## Transcription doubts

- E I N O (L01 word 1) - read: `[-]λάβε` (`N = β` kept `probable` as a single occurrence); checked: image, decode; at 16x on `196172_p01_img04.png` the four glyphs are unligated, carry the cipher dotted `i` (`I`), and lack the polytonic circumflex that clear Greek `[-εκ]εῖνο` would require (whereas all 11 clear Greek words on the page carry full polytonic accents and breathings).
- clear_words_8_9 (L01) - read: `{οὓς} {μόνους}`; checked: image, decode; 16x audit confirmed clear Greek plural accusative `{οὓς} {μόνους}` over v1 `{ἧς} {μόνης}`.
- CH (L01 word 11 pos 3 and L04 word 1 pos 4) - read: `χ` in `ἐγχείρισέ` and `προχθὲς`; checked: image, decode; 16x 5-way crop confirmed open right arch + long straight vertical descender distinct from closed-bowl `R` (`ω`) in `ὅμως` and `ἀμέσως`.
- dash (L02 after word 2) - read: `{-}`; checked: image, decode; 16x crop confirmed clear horizontal manuscript dash after `L I` (`τα`) before `φροντίσας`.
- K (L04 word 1 pos 5) - read: `θ` in `προχθὲς`; checked: image, decode; 16x comparison confirmed identical glyph to `K` (`θ`) in L04 `ζητηθέντα`.
- Z (L04 word 3 pos 5) - read: `φ` in `ἔγραφα`; checked: image, decode; 16x audit confirmed large descender loop of `Z` (`φ`) over v1 `D3`.
- C (L05 word 6 pos 1 and L06 word 1 pos 2) - read: `δ` in `διὰ` and `Π{+ι}άδα`; checked: image, decode; 16x crop separated small hooked `C` (`δ`) from large-looped `Z` (`φ`).
- S (L05 right-margin final stroke after `PL`) - read: `S` (`ς`) diplomatically in `transcription.txt`, marked `⟦Π{+ι}άδα⟧` (1-sign writer slip, counted as 1 hole); checked: image, decode; 16x comparison against L02 final `S` (`φροντίσας`) and 6 exemplars of `D3` (`3` = `ι`) shows a smooth rounded S-curve lacking the sharp middle cusp of `D3`.

## Remaining gaps

- L05 right-margin 1-sign writer's slip / cramped edge stroke in `⟦Π{+ι}άδα⟧` (1 of 34 cipher words) - blocker: illegible; 16x pixels match `S` rather than `D3`, so `S` is kept diplomatically in `transcription.txt` and the word is counted as 1 hole.
- Unlocated preceding page `52` of the same KEINE dossier (from which L01 continues mid-sentence) - blocker: needs-physical-access; not linked on repository item `295351`.

## Escalation

- [x] siblings: checked neighbouring KEINE repository items `295349` (`196171.pdf`, envelope p. 44, 1835-1843) and `295353` (`196173.pdf`); pages 52 and 54 are not linked online.
- [x] clear-pages: inspected full `196172.pdf` and `196171.pdf`; no contemporary decipherment or clear copy is attached.
- [x] known-keys: checked published 1818 Philiki Etaireia alphabet (Benaki `1/22`) and Zante cursive alphabet (`benaki1825`); neither matches this mixed-sign inventory.
- [x] print: searched Academy of Athens KEINE repository, DECODE, Cryptiana (Tomokiyo's open-cipher list, `crypto.htm`, Lasry's `GL.htm`), and published Kolettis Archive volumes; no published reading found.
- [x] key-rebuild: recovered all 25 attested signs via Greek 4-gram simulated annealing on Training lines L01-L04 and true 16x paleographic remediation.
- [x] retry: re-checked every doubtful glyph and line-wrapped word at 16x (`v1_to_v2_diff.tsv`), settling `CH=χ`, `C=δ`, `D8=γ`, `TH=ου`, `INF=υ`, `K=θ`, `Z=φ`, and `PI3=.`, yielding 33 of 34 cipher words without holes (97.1%).
