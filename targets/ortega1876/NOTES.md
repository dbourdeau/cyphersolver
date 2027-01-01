# ortega1876: five telegrams of Coronel Pablo P. Ortega, Saltillo, August-October 1876

Status: **read in part · 60 of 71 cipher words from the image alone (84.5%); 63 of 71 (88.7%) with 3 signs settled by context.** Five telegrams, one of them received twice and counted once. 10 of the 63 are given by the clear copy of the time of s0830 where the form has faults, and 1 (*Palacios*) by the second received copy of s1021; 52 come from the key (3 of them on a c/e shape settled by the key and the sentence). 7 holes and 1 word we cannot read. By telegram: s0830 is read with its clear copy; s1020, s1021 and s1021b are read under the floor for short texts; s0907 (8 of 12) is read in part.

31 December 2026: 2 more telegrams (issues #5683 and #5730; 1 read, 1 decoded, not read), in the section "Two more telegrams, October and November 1876".

The key was recovered from s0907 with Escobedo's clear reply on the same form as a crib, confirmed on s0830 and its clear copy, and applied unchanged to the three October telegrams. This repository's hunt of 23 Dec 2026 had already named that clear copy (p. 63) and said that Ortega's other telegrams of exp. 11631 are in the same key. These are all the Ortega telegrams in this key that the hunt of 23 Dec 2026 lists, with s0907 besides.

[Transcription](transcription.txt) · [key](key.tsv) · [key output](decryption.txt) · [reading](reading.md) · [English](translation.md) · [decode.py](decode.py) · [sources](sources.tsv) · Hernández's telegrams of the same weeks, in another key: [hernandez1876](../hernandez1876/NOTES.md)

## The telegrams

AHSEDENA, Fondo Operaciones Militares, on Memórica México (links and checksums in [sources.tsv](sources.tsv)); forms of the telegraph office in the Palacio Nacional, Mexico City, written out by the receiving clerk. Exp. 10843 and 11631 were downloaded by script on 26-27 Dec 2026, one request at a time, at least 8 s apart.

| Label | Telegram | Page | Cipher words | Read | From the key | Given by the clear copy or the other copy | Holes | Image alone |
|---|---|---|---|---|---|---|---|---|
| s1021b | Ortega, Saltillo, 21 Oct 1876, 12.50 p.m. | [11631 p. 105](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11631.pdf#page=105) | 19 | 17 | 17 | - | 2 (one unread) | 14 |
| s1021 + s1021x | Ortega, Saltillo, 21 Oct 1876, 12.30 p.m., received twice | [11631 p. 103](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11631.pdf#page=103), [p. 104](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11631.pdf#page=104) | 8 | 7 | 6 | 1 (Palacios, from p. 104) | 1 | 7 |
| s1020 | Ortega, Saltillo, 20 Oct 1876 | [11631 p. 100](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11631.pdf#page=100) | 9 | 8 | 8 | - | 1 | 8 |
| s0907 | Corl. Ortega, Saltillo, 7 Sept 1876 | [10843 p. 26](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_10843.pdf#page=26) | 12 | 8 | 8 | - | 4 | 8 |
| s0830 | Corl. Ortega, Saltillo, 30 Aug 1876 | [11631 pp. 61-62](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11631.pdf#page=61); clear copy [p. 63](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11631.pdf#page=63) | 23 | 23 | 13 | 10 | 0 | 23 |
| **all** | | | **71** | **63** | **52** | **11** | **8** | **60** |

The telegram of 21 October, 12.30 p.m., was received and written out twice (pp. 103 and 104, two clerks). Both copies are transcribed. In the count it is one telegram: a word is read when either copy gives it from the key. *Palacios* is exact on p. 104 (p. 103 has u for v); *general* is exact on p. 103 (p. 104 has e q c b d); *han* is faulty in both. `docs/_replay.py` counts the six lines separately (79 words).

## What they say

- **s0830:** news in clear of skirmishes about Saltillo; in cipher: without resources or money, owing three hundred pesos, the telegraph cut, he does not know what to do with the garrison unless the minister helps. Escobedo answered that funds would be sent by draft.
- **s0907:** the mules can be had for six hundred pesos, though the sellers want seven hundred; may he take them? Escobedo: if they let them go at six hundred, take them.
- **s1020:** Charles reached El Venadito three days ago with at most three hundred and fifty men and is said to plan an attack on Saltillo; Ortega does not believe it.
- **s1021:** he asks that the first two companies of carabineers come to Saltillo to recover; they are reduced to a cadre, worn out by the character and policy of General Palacios.
- **s1021b:** a band took more than a thousand varas of wire from the Monterrey line; Charles is planning something against Saltillo; a campaign is being combined with Parras and Rosales.

## What was happening

From the documents: Ortega telegraphs from Saltillo (Coahuila) as coronel to the Minister of War, Escobedo. Our inferences, not from these files: 1876 is the year of the revolt of Tuxtepec against President Lerdo de Tejada; *Charles* is probably Hipólito Charles, a Porfirista leader in Coahuila, and *Fuero* Gen. Carlos Fuero, who commanded in the north-east for the government; general knowledge, not checked against a source here.

## How the cipher works

Simple substitution by reciprocal pairs: a and b, c and r, d and l, e and g, i and j, m and p, n and h, o and v, s and ll, t and ñ, u and x; q, y and z stand for themselves. The letters are written one by one without word breaks.

Worked line: `m g ll v ll`: m = p, g = e, ll = s, v = o, ll = s, so *pesos*.

Reciprocal alphabets were in use in the same files in 1876: [bandala1876](../bandala1876/NOTES.md) (only a/b shared with Ortega's) and Hernández's key ([hernandez1876](../hernandez1876/NOTES.md)).

## The key, and where it comes from

The pairs were first recovered on 26 Dec 2026 from s0907, with Escobedo's reply in clear on the same form (which repeats *las mulas*, *seiscientos pesos*, *tomarlas*) as a crib: *las, mulas, en, seiscientos, pesos, quieren, setecientos, tomarlas* come out of eleven pairs and q. They are confirmed by s0830, whose clear copy of the time is on p. 63: "Sin recursos y sin dinero. Debo trescientos pesos. Comunicación telegráfica interrumpida. Si V. no me ausilia no sé que hacer con la guarnición pues no tengo quien me preste." Against it the cipher gives *recursos, sin, dinero, Debo, pesos, ausilia, no, sé, que, con, la, quien, me* exactly with the same pairs. [key.tsv](key.tsv) names the words for each value. y and z were added on 27 Dec as letters written as themselves, like q: *plaza* (s1020, s1021b), *Monterrey* and *y* (s1021b); no pair contains them. No other value was added.

Applied unchanged to the October telegrams, the key gives *Charles, Venadito, trescientos cincuenta, ataque á esta plaza* (s1020), *quedado en cuadro, del general, aburrido* (s1021), *mil varas de alambre de la línea de Monterrey, Charles intenta algo, esta plaza, campaña sobre, Parras y Rosales* (s1021b).

`docs/_validate.py` (es-modern), the second copy of s1021 left out and the signs of every marked word left unread: 290 read signs, 244 letters; reading -2.209 against random keys -7.581 (z 6.8) and shuffled refits -3.980; the annealer on the real cipher text reaches -3.180, below the reading: **pass**. Pairs file: [validation.tsv](validation.tsv).

## Faults on the forms

### s0907: four holes

| Word | Signs | Key output | What the image shows |
|---|---|---|---|
| pueden | Ll x g l g h | sueden | the first sign is a clear capital Ll (a capital L and an l, as the clerk writes Ll at the start of a word); p needs m |
| conseguirse | r v c ll e x f c ll g | corsgu?rse | n is written c (needs h); the g of *e g* (needs g e) is missing; i is written f (needs j). f has no value in the key |
| aunque | b x c q x g | aurque | n is written c, firm; needs h |
| puedo | P x g l v | muedo | the first sign is the clerk's capital P (the same shape as the P of "Pablo P." in the signature); p needs m |

Each sign is firm on the image; none is a doubtful shape, so the project's context rule does not apply and the words stay holes. Two patterns point to the line, not to the key, but they do not mend the words: c for the h of n (twice here) and f for the j of i (once here, and in *trescientos* in the 30 August telegram). A hypothesis of ours: in American Morse, the code of the Mexican lines in 1876 as far as we know, h is four dots and c two dots, a space and a dot, so a badly spaced h is read c; j is dash-dot-dash-dot and f dot-dash-dot. Escobedo's reply repeats *las mulas en ... seiscientos pesos ... tomarlas*, all of which the key already gives; it does not repeat the four holes, and it is the minister's own wording, not a copy, so it does not give them.

### s0830: ten words given by the clear copy

The telegram is badly received (n for ñ, h for c, p for h, b for ll, o for v, a sign missing or extra in several words). Each faulty word is given by the clear copy of the time; none is a hole. Words and key outputs: *sin* (ll ñ: st), *trescientos* (trescienhos), *telegráfica* (helellañica), *interrumpida* (imhenrunpida), *hacer* (xacer), *guarnición* (cuarnicion), *pues* (puea), *no* and *tengo* (nv hengc), *preste* (prespe). A doubled first sign of *recursos* and two signs after *Debo* (g b) carry no letter (marked superfluous).

### The October telegrams: holes

| Telegram | Word | Signs | Key output | What the image shows |
|---|---|---|---|---|
| s1020 | un | k h | ?n | a clear k, where x (u) is needed; k has no value |
| s1021, s1021x | han | b p | am | p where n (h) is needed, in both copies; the sense is "le han quedado en cuadro" |
| s1021b | sobre (first) | a l v a c g | bdobre | a and l where ll (s) is needed; the a is round and low, clearly not an l |
| s1021b | […] | z n p ll p b ll | zhmsmas | after *campaña sobre*: a place or a person; we cannot read it |

In s1020 the *a* of *á lo mas* has a dot after it like the cipher letters but is taken as written in clear, like *lo mas* after it (as a cipher letter it would give b). Not counted.

## Transcription doubts

Every doubtful sign, one line each. s0907 was copied twice, once blind by a second agent before any decoding (26 Dec 2026). The telegrams added on 27 Dec were copied by the agent that decoded them, from the PDF at 2,200 px with 2x crops; an AI check of ours (27 Dec 2026, a separate agent) copied s1020 blind and agreed. Words resting on a doubt settled by context are left out of the image-only count (3 words, s1021b).

- c or e (s1021b *varas*, *Charles*, *Rosales*: the clerk's c with a loop) - read: c; checked: image, decode; e gives g, which makes no word in any of the three; the key is independent of this telegram; settled by context, not counted image-only.
- g or q, c or e (s0830, throughout: this clerk writes g and q alike and c with a loop) - read: as the clear copy of the time needs; checked: image, decode, transcription (clear copy p. 63); no count depends on it.
- q or g (s1020, s1021, s1021x, s1021b) - read: as transcribed; checked: image, decode, transcription (AI blind copy of s1020); these hands keep q (straight tail) and g (loop) apart; counted image-only.
- b or l (s1020 *ataque*, sign 1 after k h) - read: b; checked: image, decode, transcription (AI blind copy); at 1.8x it matches the b of sign 7; counted image-only.
- g or q (s0907 *aunque* sign 4, *quieren* sign 1) - read: q; checked: image, decode, transcription (blind copy); *que* elsewhere in Ortega's telegrams has the same q; counted image-only.
- overwritten x (s0907 *aunque* sign 2, written over another letter) - read: x; checked: image, decode, transcription (blind copy); the word is a hole either way.
- a for á (s1020 *á lo mas*, a dotted a among clear words) - read: written in clear, not counted; checked: image, decode; as a cipher letter it would give b.

## Checks

```
python targets/ortega1876/decode.py --check     # decryption.txt is the key output; every difference as declared
python docs/_replay.py ortega1876 --check       # 79 words (s1021 twice): 58 exact, 20 marked, 1 unread, 0 unmarked
python docs/_validate.py ortega1876             # pass (above)
```

## Who read them first

s0830: the clerks of the Ministry of War, 1876 (clear copy, p. 63). The others: us (Andrew Beling, with AI agents), 26-27 Dec 2026. This repository's hunt of 23 Dec 2026 lists Ortega's telegrams of exp. 11631 (pp. 61-62, 100, 103-105) among the held items, names the clear copy of the first on p. 63 and says the rest are in the same key ("Pablo P. Ortega, Saltillo, August-October 1876": `research/hunt_2026-12-23/mexico/held.json`); it does not mention s0907 and did not write out the key or a reading. Nothing else was found in this repository (gh search code and pull requests, 27 Dec 2026; the catalogue has no entry).

## Two more telegrams, October and November 1876 (issues #5683 and #5730)

Added on 31 December 2026 from issues #5683 and #5730 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5683-5730.md) · [English](translation_5683-5730.md) · [transcription](transcription_5683-5730.txt) · [word by word](words_5683-5730.tsv) · [check](decode_5683-5730.py) · [new signs](key_5683-5730.tsv)

That of 15 October has a clear copy (pp. 127-128) and is badly garbled: 23 of 43 words come straight from the key. That of 2 November has none; it was read in part in the hunt notes of 21 December 2026 (research/hunt_2026-12-21/digital/held.json) and is decoded only here. *f* is not in the key; it stands for itself in *falta* and *fondos*, a value taken from the sentence.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11364 pp. 125-126](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11364.pdf#page=125) | Col. Pablo P. Ortega to the Minister of War | Saltillo, 15 October 1876 | pp. 127-128 | 235 | 43 | 23 | 20 | 0 | read |
| [11632 p. 30](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11632.pdf#page=30) | Col. P. P. Ortega to the Minister of War | Saltillo, 2 November 1876 | none | 127 | 24 | 12 | 0 | 12 | decoded, not read |

Together: 362 signs, 67 cipher words, 35 from the key, 20 more from a clear text of the time, 12 holes (55 of 67, 82.1%).

Words that the signs do not give exactly (in brackets what the key gives):

- 11364 pp. 125-126: *guardas* (gzardas), *de* (ye), *sección* (seccixn), *venía* (benhaa), *de* (se), *escoltar* (escclñllaco), *familia* (facilfa), *familia* (famili), *á* (e), *exigir* (eoijir), *garantías* (aarantias), *que* (eue), *socorre* (sxcxrre), *fuerza* (fuerza), *tenerla* (nterla), *pagada* (pjagas), *plagado* (plagad), *de* (xa), *hasta* (vasta), *defeccionen* (sefeccionen); signs left over: ll m t e c t e h (spñgrñgn), b (a), p (m)
- 11632 p. 30: *chusmas* (chlsñas) hole, *de* (ae) hole, *cuatrocientos* (cuatvociemtos) hole, *columna* (colmnl) hole, *trescientos* (unescientxs) hole, *hombres* (oxmbnes) hole, *Rosales* (roslles) hole, *[?]* (dol) hole, *Parras* (panras) hole, *falta* (faltg) hole, *fondos* (fondcs) hole, *no* (mo) hole

Checks:

- The key was run over all the signs by script (decode_5683-5730.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issues #5683 and #5730): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## Remaining gaps

- s0907 *pueden, conseguirse, aunque, puedo*; s1020 *un*; s1021 *han*; s1021b *sobre* and one unread word - blocker: needs-physical-access; wrong or missing signs on the received forms and no clear copy; Ortega's copies as sent (his copybook at Saltillo) or decipherments in other files of the Ministry would settle them.
- 11632 p. 30: 12 of 24 cipher words: not sure or not read. Blocker: illegible; garbled on the only copy known; no clear text of the time was found.

## Escalation

- [x] siblings: every Ortega telegram of exp. 11631 that the hunt of 23 Dec 2026 lists is in this folder, with s0907 (exp. 10843) besides; the pages beside each were opened.
- [x] clear-pages: s0830's clear copy (p. 63) used; Escobedo's replies on s0907, s0830 and s1020 checked and are not copies.
- [x] known-keys: bandala1876 and hernandez1876 (other reciprocal pairs) and the other 1876 keys of these files compared; none is this key.
- [n/a] print: no edition of these telegrams is known; the AHSEDENA Operaciones Militares files of 1876 are unpublished.
- [x] key-rebuild: q, y and z written as themselves; no other value needed or supported.
- [x] retry: every hole and doubtful sign retried with the key against the 2,200 px pages (27 Dec 2026).

## Credits

s0830 read at the time by the clerks of the Ministry of War. s0907 found, and all transcribed, key written out and the others read, by Andrew Beling, with AI agents (Claude Opus 5.5 agents of 26-27 Dec 2026). The hunt of 23 Dec 2026 in this repository listed the exp. 11631 telegrams first, with their clear copy and the note that they share one key. An AI check of ours (27 Dec 2026, a separate agent that built none of the folder) recounted the target and found the readings and counts to hold. No person has checked the images or the reading.
