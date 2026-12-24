# Catalogue 4559 — Santander to Valencia cipher intercept, SIFNE 9249, 17 May 1937

## The document

SIFNE (Servicio de Información del Nordeste de España, the Nationalist
intelligence service) report no. 9249, dated 17 May 1937, circulated from
Salamanca on 18 May 1937 as a "NOTA PARA AVIACION". It records an intercepted
radio telegram sent at 16:00 on 17 May 1937 by the Republican station SR
(Santander) to station EDV 1 (Valencia). The leaf is held at the Archivo
Histórico del Ejército del Aire, file A00122, stamped leaf 00062 (pencil 83);
the scan used is AHEA004, page 7 (PDF linked from the catalogue page).

The telegram's own heading, in clear, reads (faint line, see doubts below):
"ALBACETE DE ALBERICIAS3.- el 6 al 7.- Clave S[?].- Ñ.- 8.- numero …" —
Albacete from La Albericia (the Santander airfield). SIFNE's closing note on
the same leaf says the office would welcome any information about the
so-called "clave Ñ" with which this despatch appears to be enciphered: the
intercepting service did not have the key either. The leaf ends
"(Todas las Ñ acentuadas)" — all the Ñ are accented.

## The system

Four-figure groups, each group two two-figure units; the letter Ñ occurs
twice as a cipher symbol inside line 3. Read as two-symbol units the text is
126 symbols = 63 units, with 37 distinct units. Unit frequencies
(87×5, 76×5, 49×4, 40×4, 97×3, 54×3, eight units ×2, the rest ×1) and a
repeated unit sequence 76 59 40 76 59 40 76 (an ABCABCA pattern) fit the
standard Spanish Civil War homophonic letter table ("tabla de homófonos"):
each two-figure group is one letter, common letters have several groups,
groups are transmitted in fours (two letters). This is the system described
for a 26 July 1936 message in Boletín Enigma nº 11 (Taller de Criptografía,
UGR) and used by the published Clave Luna / Clave SAFO tables. No key for
this message is known, and no deciphered sibling was found: the neighbouring
leaves of AHEA004 carry other Santander→Valencia traffic in other systems
(15 May, SIFNE 9188: a variable-length numeric code and the 5-figure
"CLAVE C.A.M."; 16 May, SIFNE 9187: a variable-length numeric code), none of
which shares this payload or, so far as can be seen, this table.

## What was tried

1. **Prior-art search.** No published or contemporary decipherment of
   SIFNE 9249 or of this payload was found (web and literature search,
   18 Dec 2026: the cyphersolver catalogue page itself, García Larragan's
   Civil War cryptanalysis index, criptohistoria.es, Boletín Enigma).
   SIFNE's own note (above) is contemporary evidence the text was unread
   in 1937.
2. **Published and file-mate keys tested and ruled out** (scripts
   `table_tests.py`, `luna_test.py`):
   - AHEA011 "CLAVE VIGILANCIA" homophonic table (Republican air forces,
     filed in the same A00122 series, entry dated 17 May 1937): applied
     forward, with digits swapped, and to the reversed stream — 18–26 of
     63 units unassigned, output gibberish. Not this key.
   - Clave Luna (criptohistoria.es, IV Cuerpo de Ejército): 12 of 63 units
     unassigned or phrase-groups, output gibberish. Not this key.
   - Clave SAFO (Luna variant, same source): 19 of 63 units unassigned,
     output gibberish. Not this key.
   - Clave Lealtad (criptohistoria.es, dated 17 Mar 1939, XIV División)
     and Clave F (same source, unknown user): both tested forward,
     digit-swapped, reversed, and with the pairing shifted by one symbol
     — gibberish in every orientation. Not these keys either.
   - The other systems in the same file (SIFNE 9187/9188 codes, the
     December 1937 "Código Aviación M.N." decipherments on later leaves)
     are different systems and share no groups with this payload.
3. **Ciphertext-only solver** (script `solve3.py`): simulated annealing
   over unit→letter assignments, scored with the project's shared language
   model (`lang` package, model `es-modern`, order 5, no spaces — the
   cipher carries no word divisions), frequency-seeded and random restarts.
   A variant adding a dictionary-segmentation bonus (`solve4.py`, work
   files) performed worse and was dropped.
4. **Why the solver's scores cannot certify a reading here.** The true
   control plaintext scores −117.1 under the order-5 no-spaces model,
   while the solver's best *wrong* outputs score −82 to −89: the model
   prefers the solver's fabrications to real Spanish of this register
   (a genuine telegram-style sample scores −120.6). At 63 units the
   problem is underdetermined for n-gram scoring alone; a better score
   is not evidence of a better reading.
5. **Crib-seeded control.** With a correct 10-letter crib frozen
   (9 symbols), the same solver recovered 68.25% of the control text
   (the 26 letters from the crib onward nearly exact), against
   11–32% unseeded. A correct crib therefore rescues the attack in
   principle; a crib attack with formulaic candidates (PARTICIPO,
   COMUNICO, APARATOS, ALBACETE, ALBERICIA, SINNOVEDAD, …) at every
   symbol-consistent position was run on 18 Dec 2026 — see the results
   file. A candidate counts only if the whole 63-letter output reads
   as coherent telegram Spanish.
6. **Matched control (the decisive test).** Before any real-cipher output
   was trusted, the same solver was run on a synthetic control: a 63-letter
   Spanish plaintext enciphered with a random homophonic table with the
   same number of distinct symbols (37 in the real cipher; the control
   text used 33 of its 37) and the same symbol-count profile. The solver
   does **not** recover the control: at 300,000 iterations × 3 restarts
   the best run reached 31.75% letter accuracy; at 5,000,000 iterations
   the first three restarts reached 15.87%, 11.11% and 19.05%, producing fluent but
   false Spanish ("lapmaternadasdepanaytantealavueltandoenelcasolasmano…"
   for a plaintext beginning "dadnocursabantodoselmismoano…"). Full log:
   `results/control_and_solver_runs.txt`.

## Result

**Not solved.** Method: not solved. Extent: none (text not read); key: none.

Because the matched control fails, no solver output on the real cipher is
reported as a reading: at 63 units the text is too short for this solver,
and its best-scoring outputs are known to be fluent fabrications on the
control. The contribution of this attempt is the verified transcription,
the system identification, and the five published/file-mate keys ruled
out above. The crib attack was completed on 18 Dec 2026: all 694
symbol-consistent placements of the 26 candidate cribs were annealed
(250k iterations, 2 restarts, crib assignments frozen); no placement
produced a coherent 63-letter reading (best score -78.2, VALENCIA at
position 2, fluent but false), so no crib is confirmed.

## Transcription doubts

- L1 group 6–7 (line 1) — read: 6517, 6497; checked: image at 400 dpi.
  The catalogue page's snippet gives 6317/6437; the enlarged image shows
  6517 and 6497 (the 5 and the 9 are clear against neighbouring digits).
- L3 group 4 (line 3) — read: Ñ82Ñ as one four-symbol group; checked:
  image. The line as typed is "Ñ82 Ñ"; counting Ñ as one symbol, the line
  has 36 symbols = 9 four-symbol groups only if Ñ82 and Ñ form one group.
  The grouping is an inference from the line length, not a mark on the page.
- Preamble (line above L1) — read: "ALBACETE DE ALBERICIAS3.- el 6 al 7.-
  Clave S[?].- Ñ.- 8.- numero"; checked: image at 400 dpi. The line is
  faint; "S" in "Clave S" and the "3" after ALBERICIAS are uncertain.
- L3 group 8 (line 3) — read: 8828; checked: image. Typed spaced
  ("8 8 28") on the leaf; read as one group by position in the line.
- L4 group 3 (line 4) — read: 16, then "V.B.-" in clear; the group is
  incomplete (two symbols) at the end of the message. No completion
  attempted.

## Remaining gaps

- The key ("clave Ñ") is not in the A00122 leaves examined and was already
  unknown to SIFNE in May 1937. A copy may survive in Republican air-force
  records (Archivo Histórico del Ejército del Aire, or the Salamanca
  Archivo General de la Guerra Civil) — needs the archive.
- More ciphertext in the same table would change the problem: further
  Santander→Valencia "clave Ñ" telegrams, if they exist in the SIFNE
  series (reports around no. 9249, May 1937) or in the CTV intercept
  files, would let a homophonic solver pass a matched control. The AHEA
  scan batches beyond AHEA004 were not exhausted.
- A stronger homophonic solver (AZdecrypt-class) might do better, but
  any future attempt must first pass the same matched control at this
  length before its output is read as evidence.

## Escalation

- Archivo Histórico del Ejército del Aire: ask for the full A00122 file
  and any SIFNE/CTV intercept of Santander→Valencia traffic in the
  "clave Ñ", May 1937 (more ciphertext, or the key sheet itself).
- García Larragan's index and criptohistoria.es: watch for a published
  "clave Ñ" table or a decipherment of SIFNE 9249.

## Files

- `transcription.txt` — the transcription, line by line, with notes.
- `scripts/solve3.py` — the homophonic annealer and the matched control.
- `scripts/table_tests.py`, `scripts/luna_test.py` — the key tests.
- `scripts/pattern_search.py` — corpus pattern search over the unit
  stream (equality-constraint windows; produced candidates only, no
  reading drawn from it).
- `results/control_and_solver_runs.txt` — solver and control log excerpts.

## A00122 published series — full sweep (21 Dec 2026)

All eight published A00122 batches (AHEA004–AHEA011, historiatelefonia.com
index) have now been read page by page. Beyond 004 (this telegram) and
011 (Clave Vigilancia): 005 is a printed anti-aircraft instruction
leaflet; 006 and 008 are January 1938 correspondence about the enemy
air-alarm network and about obtaining flight data to aid deciphering;
007 holds Íñiguez' deciphered examples, all in the Teruel "paso aviones"
3-digit place code (406/478 = Teruel sector), January 1938; 009 holds one
Nationalist cipher telegram in variable-length code groups (February
1938) and correspondence on creating a deciphering section; 010 holds
CTV intercepts of February 1938 in other systems ("Clave 15" letter
cipher with interlinear decipherment, C. Aviación "Sur", Red Alarma
Aérea), preserved as plaintext bulletins. None of it is the Santander
May 1937 two-digit homophonic table: no further "clave Ñ" ciphertext,
no deciphered sibling, no key sheet. Caveat: the site editors state
they reproduced only a significant sample of similar documents, not the
whole file, so the physical A00122 at Villaviciosa de Odón may contain
further SIFNE reports; see ## Escalation.
