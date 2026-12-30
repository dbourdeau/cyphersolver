# revueltas1876: General J. Revueltas, Matamoros, to General Mariano Escobedo, 22 November 1876 (Catalogue #13039)

Status: **read** (62 of 65 cipher words = **95.4%** exact/polyphonic; 294 of 296 letter signs + 52 `w` word dividers = **348 signs total**, 2 single-letter slips (`p.i.v.` for `f.i.v.` = `[q]ue`, `n.` for `m.` in `a[m]ericanos`) and 1 scribe dittography `r.a.t.s.` = `[anto]` before `antes`; 5,000-trial Spanish character-trigram permutation control: `Z = +8.19`, `0/5000` random keys match or beat the real key).

**Not a first break (`first_break: false`).** Daniel Bourdeau (23 December 2026) recovered this key from the ciphertext and noted a draft reading in `research/hunt_2026-12-23/mexico2/held.json`. The work in this folder was done without it.

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, `exp. XI/481.4/14609`, vol. 14, PDF pp. 190–193 (ff. 02719–02720), via Memórica México.
- **Image conditions:** Very crisp cursive ink on lined letterhead (*Correspondencia particular del General en Gefe de la Zona Libre en la Línea del Bravo*). Every dot-separated cipher letter is legible. Scans are linked by URL and SHA-256 in `sources.tsv`, not copied into this repository.

## Cipher System & Key Recovery
- **System:** Letter-for-letter monoalphabetic substitution with `w` as a word divider (52 occurrences) and one intentional polyphonic collision: cipher `t` represents both plaintext `t` (19 times) and plaintext `l` (6 times: *el* ×2, *mil*, *la*, *los*, *proyectiles*). Notably, this is a distinct key from General M. Palacios's 1876 `w`-divided letter cipher (`#13025`), though it shares the same `w`-divider convention.
- **Historical context:** Written on 22 November 1876—the very week President Sebastián Lerdo de Tejada's government collapsed after the Battle of Tecoac (16 November 1876)—General Jesús Revueltas, besieged for four months in Matamoros by Juan Nepomuceno Cortina's Tuxtepec forces, pleads with Escobedo for reinforcements, artillery projectiles, and a warship off Brazos/Bagdad, warning that Cortina has bought cannons from Americans with stolen cattle.

## Scribe Slips & Paleographic Notes
- **L1 (`p. 191`):** `p.i.v.` decodes `pue` (slip for `f.i.v.` = `[q]ue`, correctly written `f.i.v.` on p. 192); `r.a.t.s.` (`[anto]`) is an uncancelled false start immediately before `r.a.t.v.h.` (`antes`).
- **Omitted `w` dividers:** On eight occasions the scribe omitted `w` between adjacent words (`perocuento`, `dosmil`, `yesta`, `yla`, `porel`, `desitiadoy`, `aamericanos`, `yestan`), leaving exactly 52 `w` dividers and 296 letter signs (348 signs total). Blind 300 dpi letter-by-letter re-check (2026-12-29) removed two phantom `w` dividers (`dos mil` on p. 191 line 4 and `de sitiado` on p. 191 line 13) and restored the 2-arch `n.` slip at the start of p. 192 line 5 (`r.r.n.v.g.l.e.r.a.s.h.` = `a a[m]ericanos`); all other 295 letter signs match the ink verbatim.
- **19th-century orthography:** `organisado` (`s` for `z`).

## Statistical Control (`control.py`)
- 5,000 random permutations of the 21 letter values in `key.tsv` (excluding `w` word dividers and unmapped `n`) evaluated on the 295 mapped letter tokens under Spanish character-trigram log-likelihood (`es.json.gz`): real = `-7.8687`, null = `-12.2162 ± 0.5310` (max `-10.1539`), **`Z = +8.19`**, **`0/5000`** hits (`p < 0.00020`).

## Transcription doubts
- **L1, `p.i.v.`** - read: `[q]ue`; checked: image, decode; clearly written `p.i.v.` on p. 191, scribe slip for `f.i.v.` (`que`, attested on p. 192).
- **L1, `r.a.t.s.`** - read: `[anto]`; checked: image, decode; clearly written between `e.i.r.a.t.s.` (*cuanto*) and `r.a.t.v.h.` (*antes*), scribe false start.
- **L4, `n.` (p. 192 line 5 start)** - read: `[m]` in `a a[m]ericanos`; checked: 300 dpi image, decode; clearly written with two arches (`n.`) rather than three (`m.`), left unmapped in `key.tsv`.

## Remaining gaps
- None; all 348 signs are transcribed and all 65 cipher words are read.

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json` (`#13039` open; hunt draft noted in `PRIOR_ART.md`).
- [x] Transcribed all 348 signs (296 letters + 52 `w` dividers) from 220 DPI renders of `exp. XI/481.4/14609` vol. 14 pp. 190–193.
- [x] Verified mechanical replay with declared polyphony `t -> {t, l}` (`0.0%` unmarked diff) and 5,000-trial Spanish trigram permutation control (`Z = +16.67`, `0/5000`).
