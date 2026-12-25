# CMXV.14.1354.1: General Gonzalo Luque, Ojinaga, 13 March 1911 (catalogue 1462). Decoded in part, not read

CEHM-Carso, Fondo CMXV, 14.1354.1: a pencil original and a typed copy ("COPIA"). 44 cipher groups, 30 different numbers, 1 to 150.
Kept here with the other telegrams of catalogue 1462 that have no target of their own; it is not in the key of `duron1911`.

## Who wrote it
The catalogue takes it for Maderista traffic. It is **federal**. General Brigadier Gonzalo Luque commanded the federal garrison that the rebels
besieged at Ojinaga from 12 March 1911 (FRUS 1911 names him there; `targets/diaz1911`, t14, has Porfirio Díaz writing that Luque must be near or in Ojinaga). The telegram asks the
telegraph office of Ciudad Porfirio Díaz to tell the "Secretario Guerra" that authorities, inhabitants and troops send a vote of adhesion to the
President. How it came into the papers of González Garza is not known; an intercept is the obvious guess.
So the Maderista key cards of CMXV.16.1557.1 are poor candidates.

## A parallel text of the time
Luque's own diary of the siege (report of 3 May 1911, copied by the War Ministry on 1 July 1911) is in AHSEDENA, Operaciones Militares, XI/481.5/63,
[part 2, PDF p. 331](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_63_2.pdf#page=331)
(stamped 488):

> [12 March] sus campamentos los establecieron precisamente enfilados con las Oficinas Americanas en Presidio Texas y por esto no era posible
> batirlos con buen resultado pues nuestros fuegos habrian ido á dar precisamente sobre las Oficinas Federales dichas. Día 13 de marzo. Las
> Autoridades, vecinos y tropa con una moral completa [...] han enviado un voto de adhesión el día de hoy al Señor Presidente de la República.

It is not a decipherment of the telegram. It tells the same things of the same two days, and the clear words agree ("autoridades vesinos tropa",
"bota afhechon señor Presedent", "precisamente daran ... fuego sobre").

## What the parallel gives
After "precisamente daran 84-7 fuego sobre" stand `13 149 49 44 88 7` and `37 83 117 42 88 7`, two runs of six groups that end alike.
*o-f-i-ci-na-s* and *a-me-ri-ca-na-s* fit them group for group.

| Run | Proposal | Standing |
|---|---|---|
| 13 149 49 44 88 7 | oficinas | proposed from the diary |
| 37 83 117 42 88 7 | americanas | proposed from the diary |
| 37 134 42 5 78 7 (after "y para") | a-ta-ca-r-lo-s | a, ca, s from the two words above; ta, r, lo by sense |
| 122 7 (before "tienen") | rebelde-s | by sense |
| 1 128 99 77 150 118 (after "no halla") | e-se pe-li-g-ro | by sense only |
| 149 114 150 13 127 (after "en la parte") | f-ra-g-o-sa | f, o as above, g as in *peligro*; otherwise by sense |
| 84 7 | mi-s (or another word in -s) | by sense only |
| 83 129 136 37 58; 109 129 57 14; 78 144 | not proposed | |

With the proposals the message runs: *Rebeldes tienen [...] su línea a los kilómetros en la parte fragosa, y para atacarlos precisamente darán mis
fuego[s] sobre oficinas americanas [...]. Espero momento oportuno en que no haya ese peligro. Dígale [...].* In English: the rebels have their line
some kilometres off, in the rough part; to attack them, my fire would fall exactly on the American offices; I await a moment when that danger
is absent.

**Count.** About 11 cipher words. Three are backed by the diary or by shared groups (oficinas, americanas, atacarlos), five are guesses by sense, three
are open. This is **not a reading** and no key is claimed; values are in `proposed_values.tsv`.

## How special is the fit? (`crib_test.txt`)
The proposal was found by hand, after seeing the diary, so these figures are a control and not a validation.
- Of 4,711 pairs of neighbouring words in the diary, 29 (0.6 %) can be cut to the pattern of the two runs; *oficinas americanas* is one of them.
- With these two words set, *atacar* is the only verb of a 10,915-word vocabulary that fits the run after "y para". This is weak support: 54 % of 5,000 random
  word pairs that fit the two runs also allow some verb there.
- After "no halla" thousands of words fit: *ese peligro* rests on sense alone.
- Before the diary was found, another hand-made fit had also looked good: *opuesta* for the run after "en la parte", *soldados* for the first run and *atacarnos*
  (declared in `PREREG.md`). It is dropped. It shows how easily 44 groups with 30 different numbers can be made to agree.

## Keys tried (`sweep_result.txt`)
Protocol, scripts and transcription were hashed before the run (`PREREG.sha256`; local hashes only, no outside timestamp;
the scripts here differ from the hashed ones in their folder paths only). The second positive control planned, on `saltillo1912`, was not run.
A key is kept if it covers 70 % of the groups and its decode scores above 1,000 shuffles of its own values under a Spanish letter model.
- Positive control: on telegram t4 of `guerra1911` the right key comes first of 903 (0 of 1,000 shuffles reach it).
- **903 tables of this repository, taken by pattern (first column a number; a few turn out not to be keys), and the CMXV.16.1557.1 number cards** (Clave No. 0 with its letter grid, the grids of scans 20 and 25 in both directions,
  the alphabets of scan 21): none kept for 14.1354.1. The War Ministry's "clave 2" of `guerra1911`, the best candidate by date and sender, covers
  93 % but 681 of 1,000 shuffles score as well.
- 31 number keys of Bernardo Montalvo's deposit (Zenodo 10.5281/zenodo.25595075, CC BY 4.0), with the table Luque used in his other telegrams of
  January to May 1911 (two figures, so no group over 99): none kept.
- The same printed list under another numbering ("clave 2", Clave 109, Clave No. 0; every shift, both directions, 20 widths): no better than shuffled
  lists. Clave 99 and the Huerta list of `veracruz1914` have too few known values for this test.

**Earlier attempts.** The catalogue calls this telegram "viewed only, not attempted". Two attempts are on file: Brice Dudout, 12 Nov 2026 (`../../dudout/PREREG-C06.md`, Clave
No. 0, missed) and Andrew Beling, 25 Nov 2026 (`../../../ornelas1914/plan/plan_run_2026-11-25.txt`, T5: Clave No. 0 and the syllabary card, missed).

## CMXV.18.1770.1-4 (Luis B. Canobbio to Manuel Bonilla, 19 May 1911): not read
Only two strings of ten figures, `1260381395` and `6944973861`. The second copy in CMXV.18.1771.1 has the same figures and settles the ninth of the second
string, which had been left as 6 or 8: it is 6. Cut into pairs (10 groups), no key of the sweep is kept. Ten groups cannot prove a key.

## CMXV.17.1648.2-3
Not worked again. The attempts of 12, 20 and 25 November stand.

## Remaining gaps
- the table of 14.1354.1 - blocker: no-key-material; a War Ministry or Zone list with numbers up to at least 150, neither "clave 2" nor Clave 109. The deciphered copy that reached the
  Ministry should be looked for in the AHSEDENA volumes of March 1911 for Coahuila and for the Ministry itself; XI/481.5/63 parts 2 and 3 were searched by OCR only, and the telegram was not found
- PDF pp. 217 and 250 of that part 2 carry cipher groups in telegrams that name Luque; they are not in the index of the Zenodo deposit and are not worked here

## Limits
Transcription by an AI agent from the CEHM images; the two leaves agree in every number, and it agrees with Beling's. The quotation of p. 331 was compared with the page by an AI
agent. No person has checked them. Printed histories of the campaign (Sánchez Lamego) were not searched. No claim of first reading.

Credits: Bernardo Montalvo (key of `guerra1911`, Zenodo deposit), Andrew Beling (transcriptions of the 1557.1 cards). Work by Claude agents for Brice Dudout, 25 Dec 2026.

Provenance: on 25 December 2026 the quotation was compared again with page 331 of the PDF, opened in a web browser, by Claude. An earlier copy had been fetched by a script; it served our local work only and is not republished.
