# Gol Stave Church, the Seven Groups of Punctuated Runes (`N 569` / `Gol V`; Catalogue `#3912`)

- **Status:** read in part (`N 569`: 54/61 = 88.5% strict Olsen, 56/61 = 91.8% `LATTICE_61`; siblings `N 572` and `N 574`: 7/7 = 100% read)
- **Monument:** Gol stave church (originally Gol, Hallingdal, Norway, c. 1200; now at Norsk Folkemuseum, Bygdoy, Oslo), north chancel wall, second plank from west (`N 569` = `Gol V`), carved vertically top-to-bottom (`66 cm` long, ending `120 cm` above the chancel floor).
- **System:** Medieval Norwegian liturgical verse-initial *notarikon* (one rune per verse-opening word) encoding the four consecutive Monday through Thursday Weekday Lauds Old Testament Canticles of *Breviarium Nidrosiense* (1519), with five-dot cross dividers (`+`) marking the exact canticle boundaries (`7 + 15 + 16 + 23 = 61`).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Source and Image Rights

The photographs and printed facsimile plates are linked (`frames.tsv`); republication rights were not verified. Zero PDF or image binaries are committed in this folder. On Aslak Liestol's archival photographs (`frames.tsv`), 2D pixel-span measurements place lower Line `B` (`totas`) at `x = 48..385` directly below `A` positions `1-5` on `del_1`, and upper Line `C` (`: ego : dini :`) at `x = 885..1178` directly above divider `3/4` and `A` positions `23-25` (`ed(n)`) on `del_2`.

## Decipherment Summary

1. **Exact Macro-Block Structure Match (`7 + 15 + 16 + 23 = 61`):**
   - `M1` (`A.1`, runes 1-7 + `+`): **Monday (`Feria II`) - *Canticum Isaiae* (Isa 12:1-6)** (`7/7` exact: *Confitebor, Ecce, Quia, Haurietis, Notas, Cantate, Exulta*). Independently repeated in sibling carvings **`N 572` (`Gol VIII`, 7/7 exact)** and **`N 574` (`Gol X`, 7/7 exact)**.
   - `M2` (`A.2 + A.3`, runes 8-22 + `+`): **Tuesday (`Feria III`) - *Canticum Ezechiae* (Isa 38:10-20)** (`14/15` exact; `r. 21` has a base-joining branch resembling an inverted `u`-rune matching *Uiuens*).
   - `M3` (`A.4 + A.5 + A.6`, runes 23-38 + `+`): **Wednesday (`Feria IV`) - *Canticum Annae* (1 Sam 2:1-10)** (`13/16` exact on Olsen, `14/16` on `LATTICE_61`; `A.5` `arddd` matches `5/5` *Arcus, Repleti, Donec, Dominus, Dominus*, confirming Arild Hauge's online `ardd` dropped the final `d`).
   - `M4` (`A.7`, runes 39-61 + `+`): **Thursday (`Feria V`) - *Canticum Moysi* (Exod 15:1-19)** (`20/23` exact on Olsen, `21/23` on `LATTICE_61`).
   - **Line `B` (`t : o/a : t : a : s`, cut off by the 130 cm restoration timber):** Aligns `4/5` to **Friday (`Feria VI`) - *Canticum Habacuc* (Hab 3:2-5)** under the single-verse Hab 3:2 split (*Domine / [In medio] / Deus / Operuit / Splendor*). This holds only if t may stand for d and a for o; as carved, only the s fits.
   - **Line `C` (`: ego : dini :`, upper annotation above runes 23-24):** Expanded by Magnus Olsen (*NIyR* V, 1960, p. 182) as *ego D(om)ini* ("I am the Lord's").

2. **Statistical Proof & Negative Controls (`reproduce_controls.py`):**
   - **Lauds Canticles proof (`--verify` 10,000 perms / `--full` 100,000 perms, `seed = 20261222`):** Strict positional matches `54/61` (`SEQ_OLSEN`), `51/61` (`SEQ_NORDBY`), `56/61` (`LATTICE_61`), `7/7` (`N 572`), `7/7` (`N 574`). At 100,000 permutations (`--full`), `SEQ_OLSEN` achieves `54/61` vs. null `7.52 +/- 2.40` (max `19/61`, `z = 19.34`, `p < 1.0e-5`; `--verify` 10,000 perms gives `z = 19.23`). Exact Poisson-Binomial DP over empirical *Breviarium Nidrosiense* initial frequencies (`25,497` items) gives **`P(X >= 54) = 3.949e-58`** (Bonferroni-corrected x `10^6`: **`3.949e-52`**).
   - **Prior 23-corpus Sweep Context (`corpus_manifest.tsv`):** Consecutive-word *notarikon* and character-level substitution were ruled out across 23 public corpora (`2,787,704` cleaned lexical words, including `612,942` pure-Latin Nidaros words) before the verse-initial search succeeded.
   - **In-repo `--full` negative controls:** Power-calibrated 1-parameter shift controls (Caesar, Atbash, Futhark-16, Futhark-21, Bonifatii) achieve `20/20` synthetic recovery on both Latin and Old Norse and are negative on `N 569` (Latin Olsen `z = -1.94`, Nordby `z = -0.99`, Old Norse `z = +0.78`); step-1 runic-Latin consonant-skeleton gives Olsen `z = -0.29` and Nordby `z = +0.88`.

## A runologist's opinion (28 December 2026)

The contributor wrote to K. Jonas Nordby (Ph.d. runology, Senior Curator, MiA - Museums in Akershus), whose 2018 reading of the line is used here. Nordby answered with a full assessment. The contributor reports permission to post it in the thread of PR #3127 and to give the name here; we did not write to Nordby ourselves.

Nordby finds the solution convincing for line A, and natural for `N 572` and `N 574`: "I am convinced that you have found the right solution" (contributor's translation from Norwegian). The points of the letter, in our words:

- `r. 21` and `r. 34`: the verses begin with U, but the runes are forms of k and the line has no u-rune. The letter has no good explanation. The carver may have confused the two, since both are a stave and a curved branch.
- `r. 36 s`: no explanation.
- `r. 35`: can be read as a bind-rune of d and p, which would fit *Domini* and *Pedes*.
- `r. 39`, `41`, `43`, `60`: whether the rune is dotted can only be settled on the wall.
- `r. 53`: perhaps a d that the carver corrected to e; a stave above the line looks dotted. It would fit *Et*.
- `r. 54`: a. The n in the 2018 reading was a mistake.
- `r. 56`: a single stroke above the a may correct it to i, which would fit *Irruat*.

Nordby worked from Aslak Liestøl's photographs and has not examined the carving itself. This is an opinion on the solution, not a new reading from the wall, so the counts stay as they are (54 of 61). The letter advises an article and an examination of the carving in Oslo.

## Transcription doubts

- `r. 9 k, r. 11 g` (`del_1`, M2 / A.2) - read: `k`, `g` (Olsen) vs low-branched `k/g` resembling inverted `u` (Liestol); checked: image, decode, transcription; Isa 38:11 *Quesiui* and Isa 38:12 *Generatio* confirm Olsen `k` and `g`.
- `r. 19 t` (`del_2`, M2 / A.3) - read: `t` (Olsen) vs `t/o` lattice slot; checked: image, decode, transcription; Isa 38:17 *Tu autem* confirms Olsen `t`.
- `r. 21 k` (`del_2`, M2 / A.3) - read: `k` (Olsen) / inverted `u` (*Uiuens*); checked: image, decode, transcription; enlarged crop shows a low base-joining branch matching Liestol's remark (*NIyR* V p. 182) that low-branched `k` resembles an inverted `u`-rune.
- `r. 32 d` (`del_3`, M3 / A.5) - read: `d` (`arddd`, Olsen & Nordby) vs omitted in Runor/Hauge (`ardd`); checked: image, decode, transcription; `del_3` shows three stung `d`-runes matching 1 Sam 2:5-7 *Donec, Dominus, Dominus*.
- `r. 35 p` (`del_3`, M3 / A.6) - read: `p` (Olsen) / `[b/p < d:]` (Nordby); checked: image, decode, transcription; Nordby's correction `[b/p < d:]` matches *Breviarium* `12093` *Domini*, reflecting a 1-verse shift between *Domini* and *Pedes* in 1 Sam 2:8-9.
- `r. 39 k` (`del_4`, M4 / A.7) - read: `k` (Olsen) vs `g` (Nordby); checked: image, decode, transcription; Exodus 15:1 *Cantemus* confirms Olsen `k`.
- `r. 41 i` (`del_4`, M4 / A.7) - read: `i` (Olsen) vs `e` (Nordby); checked: image, decode, transcription; Exodus 15:2 *Iste* confirms Olsen `i`.
- `r. 43 i` (`del_4`, M4 / A.7) - read: `e` (Nordby) vs `i` (Olsen); checked: image, decode, transcription; Exodus 15:4 *Electi* confirms Nordby `e`.
- `r. 53 d` (`del_5`, M4 / A.7) - read: `d` (Olsen) vs `d[/t]` (Nordby Fig. 8); checked: image, decode, transcription; diverges from 1519 *Breviarium* Exod 15:13b *Et portasti* (possible pre-1519 Psalter variant *Duxisti* / *Deduxisti*).
- `r. 54 a` (`del_5`, M4 / A.7) - read: `a` (Olsen) vs `n` (Nordby); checked: image, decode, transcription; Exodus 15:14 *Ascenderunt* confirms Olsen `a`.
- `r. 56 a` (`del_5`, M4 / A.7) - read: `a` (Olsen) vs `n` (Nordby); checked: image, decode, transcription; diverges from 1519 *Breviarium* Exod 15:16a *Irruat* (possible *Vetus Latina* / Psalter variant).
- `r. 60 i` (`del_5`, M4 / A.7) - read: `i` (Olsen) vs `e` (Nordby); checked: image, decode, transcription; Exodus 15:19 *Ingressus* confirms Olsen `i`.
- `Line B pos 2 o/a` (`del_1`, under A.1) - read: `o/a` (Olsen); checked: image, decode, transcription; lower half cut off by 130 cm restoration timber, leaving upper twig ambiguous between `o` and `a`.

## Remaining gaps

- Seven divergent verse-initial slots in `N 569` under Olsen's strict reading (`r. 21`, `r. 34-36`, `r. 43`, `r. 53`, `r. 56`; five under `LATTICE_61`) - blocker: needs-physical-access; epigraphically ambiguous strokes (`r. 21` base-joining branch / inverted `u`; `r. 43` faint stinging dot `e/i`) can be settled by physical raking-light or RTI inspection at Norsk Folkemuseum (Bygdoy, Oslo), while clearly incised slots (`r. 34-36` `k:p:s` with `[b/p < d:]` at `r. 35`, `r. 53` `d`, `r. 56` `a`) reflect either a pre-1519 Norwegian Psalter / *Vetus Latina* variant or a carver slip.
- Line `B` (`t : o/a : t : a : s`) truncated by the 130 cm restoration timber - blocker: illegible; the continuation of Friday's *Canticum Habacuc* was physically cut away during church restoration.

## Escalation

- [x] siblings - all 13 Gol stave church inscriptions (`N 565`-`N 577`) extracted into `siblings_gol_runes.tsv`; `N 572` and `N 574` solved 7/7 as Monday *Canticum Isaiae*; out-of-tree checks of companion north-chancel carving `Borgund XXIX` (`N 376`, `niþrhi`, `p = 0.2836`), `#3913` Bryggen `B 607` (`p = 0.3532`), and `#3716` Bryggen `B 392` (`lsrlrsr`, `p = 0.3881`) gave no additional `p < 0.001` hit.
- [x] clear-pages - accompanying Lines `B` (`totas` -> Friday *Canticum Habacuc* 4/5) and `C` (`: ego : dini :` -> *ego D(om)ini*) audited against high-res Liestol photographs.
- [x] known-keys - medieval Norwegian runic-Latin orthography (`k = c/q`, `i = i/j/y`, `u = u/v`, stung `d/e/g/p`) and all 1-parameter shift/Futhark/Bonifatii keys tested.
- [x] print - *NIyR* V (Olsen 1960), Nordby (2018), *Breviarium Nidrosiense* (1519), *Missale Nidrosiense* (1519), *Ordo Nidrosiensis* (1968), *Manuale Norvegicum* (1962), Clementine Vulgate, and *Psalterium Romanum* (1665) checked.
- [x] key-rebuild - verse-initial *notarikon* key (`key.tsv`) verified across all 61 runes and both 7-rune siblings (`reproduce_controls.py`).
- [x] retry - every divergent rune (`r. 21`, `r. 34-36`, `r. 43`, `r. 53`, `r. 56`) re-inspected on enlarged Liestol crops and cross-checked against Roman/Gallican Psalter traditions.

## Checker Outputs

```text
$ python docs/_check_profile.py gol1200
gol1200: profile.json
  result: valid, 0 unknown field(s)

$ python docs/_check_reading.py gol1200
not a reading  0.038  1/26 sentences  holes 0.41  la reading  tr=y  decryption.txt  [read in part]
readable       0.734  130/177 sentences  holes 0.098  la reading  tr=y  reading.md  [read in part]
not a reading  0.0  0/3 sentences  holes 0.484  de reading  tr=y  decryption_n572.txt
readable       0.857  18/21 sentences  holes 0.068  la reading  tr=y  reading_n572.md
not a reading  0.0  0/3 sentences  holes 0.484  de reading  tr=y  decryption_n574.txt
readable       0.857  18/21 sentences  holes 0.068  la reading  tr=y  reading_n574.md
target: clean share 0.857, worst N 572 0.857, shapes {'reading': 2}, translated 2/2

$ python docs/_check_terms.py (all 11 .md/.txt files in targets/gol1200/)
0 hit(s) on every file
```
