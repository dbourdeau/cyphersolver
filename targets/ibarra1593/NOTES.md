# Diego de Ibarra, Paris, 10 July 1593, in the Feria-Mansfeld cipher (BnF fr. 3984 no. 68, f. 145)

**22 Oct 2026, reading audit** (George Lasry's test: can a reader build coherent sentences and translate them?):
no. 68 is **decoded, not read**: a stream of syllables with the three-letter word codes unread in most clauses; a few
phrases are intelligible, no sentence can be built. Class read in part -> not read, method -> not solved (the known
key kept as a part); 37.5% withdrawn as a reading figure. The status line below is superseded.

**23 Oct 2026, re-read (REREAD_BRIEF, batch b28)**: still *decoded, not read*, but the key moved. The "Next" item
is done: **f. 130 is Mansfeld to Feria, Formentieres 7 July 1593, wholly in this cipher, and f. 131r-v holds its
contemporary French decipherment** (and that of Feria's own 10 July letter, cipher f. 143). The crib fixes 64 = ha,
63 = he, 62 = hi, 31 = jo, 19 = fa, 81 = vi and the codes xen = Infanteria, pun = hombre, mon = gente, tel = exercito,
fon = Flandes, dir = Magestad, Vas = señor (`texts/codes_b28.json`; mon and tel flagged for review). With them a third
of no. 68's sentences build ("A mi no me parece que puede con esta gente", "No estamos desesperados", "espero en Dios
que ha de acudir", "Supuesto el numero de ese exercito en Flandes ..."): partial reading
`texts/no68_reading_b28.md`, 0.258 clean / 0.355 explicit holes (before 0.000). The other three-letter groups (pra,
xur, gar, dur, var, tor, vis ...) were blank for the 1593 French decipherer too. `texts/no68_reread_log.md`.

**27 Dec 2026: a decipherment of the time of no. 68 itself found** (Andrew Sabo, issue #4445): BnF fr. 3986 no. 33, f. 75. It gives
eight more places of word codes and the addressee, Count Charles of Mansfeld. See the last section. Class unchanged.

Status: not read (decoded, not read; reading audit 22 Oct 2026). Earlier: read in part — 224 of 598 groups read as sense (37.5%) with Tomokiyo's Feria-Mansfeld table (keyM.tsv) and one
value added (57 = li); the three-letter word codes, which carry much of the sense, have no published table.

Split on 14 Oct 2026 from `sessa1593` under the one-key rule (George Lasry, 14 Oct 2026). Until then this letter was
filed with three Spanish despatches of 1593 in the Spanish office cipher of 1592-93 (Miranda to Feria, Sessa to
Ibarra, Sessa to Philip II; catalogue item 19): [`targets/sessa1593/`](../sessa1593/NOTES.md) (a different cipher,
with its own page). The work below was done in the sessa1593 sessions of 19 Sept and 5 Oct 2026 (the 19 Sept pass
with Arya Sanketbhai Patel's PR #8) and is carried over from its NOTES; the no. 68 files moved here on 14 Oct 2026.
Shared material stays in `../sessa1593/`: the Gallica fetchers (`fetch.py`, `fetchr.py`), `deskew.py`, `lines.py`,
Tomokiyo's pages and key images (`src/spanish3.htm`, `src/spanish3mansfeld.png`), and the git-ignored images
(`img3984/r0268_*`, in the main checkout's `targets/sessa1593/`).

Work date: 2026-09-19. Catalogue item 19 (removed from the catalogue on 20 Sept 2026 when the four were read in part).

## The letter

BnF fr. 3984 no. 68, f. 145 (ark `btv1b9060633d`, canvas 268): *"Lettre, avec chiffre, de «D. DIEGO DE IBARRA,... De
Paris, a 10 de julio 1593». En espagnol."* A clear Spanish opening (*"...V.S.a de 4 y 5 deste, y de buena gana
aguardara... espero que me dara V.S.a mas claridad"*) running into cipher. Tomokiyo's caption for the key,
*Syllabic cipher for Duke of Feria and Count of Mansfeld (1593)*, cites this folio: July 1593, Mansfeld / Feria /
Ibarra in Paris, fr. 3984 ff. 130, 145.

## The cipher (19 Sept 2026)

**no. 68 is in the other cipher**, as Tomokiyo's citation of fr. 3984 f. 145 says: the values run far higher
(97, 98, 800, 200, 7243, 9482) and the leaf carries **three-letter word codes** — *pra, rom, mon, xen, vul,
cil, denp, hes, dur* — which is exactly what he describes for the *Syllabic Numerical Cipher for Duke of Feria
and Count of Mansfeld (1593)* (`src/spanish3mansfeld.png`, "three-letter symbols representing words, *vas*
for *segnor*"). That key is downloaded but not yet transcribed into a key file.

**no. 68, f. 145** (Ibarra, Paris): a **different cipher** — the Feria-Mansfeld key, transcribed to
  `keyM.tsv`. Clear opening running into cipher: *aguarda cavalleria ... que aya recivido su ...*

Still open: a scatter of groups in every letter, the later lines, and **the nomenclature of the
Feria-Mansfeld cipher**, which is the one real gap left. Its three-letter groups (*pra, dur, hes, gar, pun,
rom, mon, xen, vul, cil*) carry much of no. 68's sense, Tomokiyo tabulates none of them, and the obvious
candidate was checked and excluded: **fr. 3995 f. 101 (canvas 194) is an Italian nomenclature**, not a
Spanish one (*Austria, Ambasciatore, Assemblea, Battaglia, Bisogno, Borbone, Cardinale di, Castello,
Cattolici, Concilio generale, Corte di*). It belongs to another correspondence.

## A test on one line (5 Oct 2026, superseded the same day)

**no. 68 tested again:** line 11 transcribed and decoded with `keyM.tsv`: *va le ri a no la vi o xur que le de di as
se ri as ...* - syllables, no Spanish, as on ll. 7-10. Tomokiyo's table does not give continuous text on the body;
ll. 12-31 not transcribed. Token count estimated (28 lines x ~22).

## 10. no. 68 transcribed in full and the Feria-Mansfeld key tested ciphertext-only (5 Oct 2026)

All cipher lines of f. 145 transcribed from the 3600-px crop to `ct68.txt`: **20 cipher lines (ll. 4-23; ll. 1-3 are
clear), 598 groups**, counted (the 620 of section 9 was an estimate from a wrong line count). Diacritics dropped.
`dec68.py` decodes with `keyM.tsv`.

**The earlier verdict was wrong.** On a full transcription Tomokiyo's table *does* give Spanish: *a mi no me parece que
puede*, *se [ha] de poner todo lo que se puede*, *lo que podemos*, *aliento, y si ella apareciera, y palabra*, *no
estamos desesperados*, *peligro*, *espero*, *de acudir a lo que esta*, *supuesto e numero*, *pareceria que venia a
ayudar ... y la cavalleria*, *no seria fuera de*, *a lo menos no parece sino*. Lines 7-10 had read badly in the
19 Sept pass because their transcription was truncated.

**Control** (`anneal68.py`, es-golden-age 5-gram, no spaces): keyM scores **-2.500** per character; 200 keys with
keyM's values shuffled among the numbers score at most **-3.378** (mean -3.805). The key is real.

**Rebuild:** an unconstrained hill-climb over all numbers collapses onto *que* (homophone collapse, score -1.59 but
nonsense) and was rejected. Constrained fill of the numbers missing from keyM (`fill68.py`): **57 = li** is top of
all candidates with a gain far above the median (3 occurrences: *peligro*, *aliento*) and is accepted (`fill68.json`).
64 (9 occurrences; *ha* by context: *se ha de poner*, *ha de acudir*) is not separated by the LM (na -2.549, ha
-2.569) and stays unread. 31, 77, 81, 95, 200T, 800T: no candidate stands out. Cribs: *Paris* and *Su Magestad* are
in clear on the leaf; *Feria*, *Mansfeld*, *Liga* fit no syllable run, so they would sit in the open three-letter
codes (pra, dur, hes, gar, pun, rom, mon, xen, vul, cil, var, vis, tor ...), which no crib fixes.

**Retry of nos. 45/79/47:** 57 = li belongs to the Mansfeld cipher, not to the 1592-93 office key, so it gives nothing
there; no new office-key value came out, and the ~75 doubtful groups stand.

| | before | after |
|---|---|---|
| no. 68 | ~12/620 = 0.02 (estimate) | **224/598 = 0.375** (measured) |
| all four | 1224/1930 = 0.634 | **1436/1908 = 0.753** |

Key files here: `keyM.tsv` (Tomokiyo's Feria-Mansfeld table), `fill68.json` (57 = li); decoders `dec68.py`,
`decodeM.py`; `anneal68.py` (shuffled-key control and the rejected free hill-climb), `fill68.py` (constrained fill);
transcription `ct68.txt`; sense count `sense68.tsv` (the no. 68 rows of sessa1593's `sense.tsv`); reading `reading68.md`.

## Remaining gaps
- no. 68 as a whole, decoded, not read (a third of the sentences build after b28) - blocker: no-key-material; the three-letter word codes have no table (see next line)
- no. 68, f. 145: 374 of 598 groups unread - blocker: no-key-material; the three-letter nomenclature (pra, dur, hes, gar, pun, rom, mon, xen, vul, cil, var, vis, tor ...) is published nowhere, fr. 3995 f. 101 is Italian and the f. 130/131 crib fixes only xen, mon, pun, tel, fon and 64, 31, 81 (b28); the contemporary decipherer left the rest blank; 95, 200T, 800T and the groups pra, xur, gar, dur, var, tor, vis ... stay open; 77 = pi from f. 143 (13 Nov 2026) gives no sense at its one place in no. 68 (l. 17)
- ner = necesidad, gur = -mente (f. 143, 13 Nov 2026): placed by context only, holes by the read bar - blocker: no-key-material (no further occurrence with a period decipherment)

## Escalation
- [x] siblings: the three office-cipher letters of sessa1593 are another key; fr. 3995 ff. 94-101 opened next to the office key (f. 101 another correspondence); fr. 3984 f. 130 (Mansfeld 7 July 1593) opened 23 Oct 2026 through openapi.bnf.fr and transcribed; its decipherment is f. 131r-v
- [x] clear-pages: no. 68's clear opening read; no decipherment on the leaf; canvases 232-303 searched for one (b28): only the f. 131 decipherments of f. 130 and f. 143
- [x] known-keys: Tomokiyo's Feria-Mansfeld table (keyM.tsv) applied; the 1592-93 office key (key92.tsv, fr. 3995 f. 97) does not fit (higher figures, three-letter word codes; 19 Sept 2026); Tomokiyo's Ibarra-Doria (1592) and Ibarra-Zúñiga (1593) key images listed with it are for other correspondences and were not applied; fr. 3995 f. 101 is an Italian nomenclature of another correspondence
- [x] print: Tomokiyo spanish3.htm (the key, no reading); BnF notice for fr. 3984
- [x] key-rebuild: keyM tested against 200 value-shuffled keys (-2.500 vs at most -3.378); unconstrained hill-climb rejected (collapses onto que); constrained fill accepts 57 = li, 64 (ha by context) not separated (5 Oct 2026)
- [x] siblings (13 Nov 2026, PR #548): Feria's f. 143 transcribed and aligned with its decipherment f. 131v: 89 = yu, 77 = pi, len = grand-; no other letter in this key is known in fr. 3984
- [ ] still to try: the Feria correspondence in other volumes (AGS Estado K 1587-1589, BnF fr. 3983-3999) for a nomenclature or another deciphered letter in this key
- [x] siblings (27 Dec 2026, issue #4445): the decipherment of the time of no. 68 itself is fr. 3986 f. 75; it leaves about half of the word codes as dots
- [x] retry: all 20 cipher lines transcribed (ct68.txt) and decoded with keyM + 57 = li; each line scored for sense (sense68.tsv); b28 re-decode with the crib values, marks re-read on the image

## Next

Done 23 Oct 2026 (b28): f. 130 opened and used as a crib. Done 13 Nov 2026 (PR #548): Feria's f. 143 against its f. 131v
decipherment (below). A nomenclature for this key has not been found.

## 13 Nov 2026: f. 143 transcribed and aligned with its decipherment (contributed by bdudout)

The "Next" item above is done: Feria's own letter of 10 July (f. 143, canvas 265), 150 cipher groups, transcribed
in two passes (`texts/f143_feria_ct.txt`) and aligned with the clerk's decipherment on f. 131v
(`texts/f143_alignment.md`, `texts/codes_f143.json`). From the period decipherment: 89 = yu, 77 + loop = pli,
len = grand-, mark ª = -n; 64 = ha confirmed ("se hallase"). By context (probable, unmeasured): ner = necesidad
(twice), gur = -mente ("encarecidamente"; in no. 68 l. 20 it gives "abundantemente"). pra stays open ("esperando a
pra con grandisimo deseo"). no. 68 moves from 0.258 to about 0.266 clean; still decoded, not read. No fresh portion
exists in this cipher for a measurement; the nomenclature remains the blocker.

**14 Nov 2026, verification and integration of PR #548.** The f. 143 transcription was compared with the Gallica image
(openapi.bnf.fr IIIF, canvas 265, 2400 px), all eight cipher lines: the groups agree; the doubtful places are those
the file flags (P1 `23 5?` may be `2 35`; the marks on 76 and ter* are of uncertain form). An own decoder (keyM.tsv,
the b28 values, 89 = yu, 77 = pi; marks ª -n, ° -s, . -r) reproduces the alignment: 22 of the 150 groups are codes
or unread. 89 = yu and 77 = pi fill the gaps of Tomokiyo's y- and p-rows; the mark ª = -n is the "v final -n" of
Tomokiyo's table (keyM.tsv header), confirmed rather than new. ner = necesidad and gur = -mente rest on the sense
alone: holes by the read bar. Counted strictly, no. 68 is unchanged (0.258 clean sentences, b28; class not read,
fraction 0); the contributor's "about 0.266" with gur = -mente is an estimate, not measured. f. 131v itself was not
re-opened (its text is the b28 transcription `texts/f131_decipherment.txt`). In no. 68, 77 = pi gives no sense at
l. 14 (`vis 77 11 cle`) or l. 17 (`43 11 77 90 8`): left open.


## 22 Dec 2026: no. 68 transcribed again with the clerk's marks (contributed by bdudout)

`ct68.txt` had dropped the marks. `texts/ct68_marks.txt` restores them (finals, inserted r and l, doubling, the v-mark)
from the Gallica image, and corrects a few groups. Two values are held by the f. 131 decipherment: 13 + v-mark = ze
("para haser"), 12 + v-mark = zi ("servicio", "negocio"); 67 is qui, not quo ("de aqui", "quales quiera"). pra = V.S.a by
the sense at all six places of no. 68 and in f. 143. Whole clauses now build: don Alonso de Idiaquez's cavalry, a man
back from the king of Navarre's side with 800 English, the truce, "ad judicium boni viri". Reading, English and value
table: `texts/no68_reading_marks.md`.

**The measure failed**: 0.212 clean sentences (b17_score, 7/33) against 0.258 before and a bar of 0.358 hashed
beforehand. The control (`marks68.py`) gives 0.633 of the letters in Spanish words with the marks, 0.501 without, at most
0.327 for 200 shuffled keys. Class unchanged (not read). About 45 word-code groups stay holes.

**After review of PR #3029 (22 Dec 2026).** The protocol and its hash are now in `protocol_marks/` (dating by local file
times only, committed after the measure; one departure, 95 = ru and 30 = ju, stated in the reading file). 13 + v-mark is
not always ze: on f. 130 L07 and L21 it is don ("a donde V.E.", "ira donde V.E."; review of PR #3029), and the image does
not separate the two signs reliably. 77 occurs once in no. 68 (l. 17), not twice: the sign once read 77 in l. 14 is II.

## 27 Dec 2026: the decipherment of the time, BnF fr. 3986 f. 75 (found by Andrew Sabo, issue #4445)

Andrew Sabo found that no. 33 of fr. 3986 (f. 75, ink number 74; Gallica btv1b9060631k, view 139) is a decipherment of the time of
no. 68. The BnF inventory gives its date as 20 July (quoted by the contributor); the leaf has "De Paris A 10 de Julio", and its text
follows no. 68 from the first line to the last. A struck line, upside down, reads "Al conde Carlos de Mansfelt": the addressee.
Checked here on the Gallica image; transcription `texts/f75_decipherment.txt`, reading with its words `texts/no68_reading_f75.md`.

The clerk had the syllables but few word codes: unknown groups stand above a row of dots.

- **Words he wrote:** var = para (L14, L20), denp° = franceses (L11), den + x = francesa (L20), çil° = cavallos (L12), ce = como (L17),
  vir = Paris (L18), xur = mas, "but" (L12; dots at L18 and L19); xen = infanteria (all three places) and "dañaria" (L08) confirmed.
- **Not settled:** mon = armada at L13, dots at L22 (gente also fits); vis = exercito at L14, dots at L19; pra = "nueva" at L07
  (twice) and L09, dots at L19 and L21, which does not support V.S.a but does not fit the sentences either; ú = "castello", one place.
- **Count:** 60 places of word codes, 42 different codes (II and 24= apart). With a word of the time: 9 before, 17 now.
- **Share:** 300 of the 352 words of the cipher part have no open code and no doubtful syllable (85%), but nearly every sentence
  still has a hole (1 of 18 is clean). The class was not changed.
- **Checked by the contributor, negative:** A. Bernard, *Procès-verbaux des États généraux de 1593* (1842); fr. 3983 nos. 102, 103
  and 109 are in a different table (23 = de).
