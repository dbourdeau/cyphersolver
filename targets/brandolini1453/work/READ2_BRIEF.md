# Family C (catalogue 2630), second reading pass: one letter of Tiberto Brandolini to Francesco Sforza

Context. Family C is nine cipher letters in one hand (ASMi Carteggio Sforzesco cart. 1598), signed in cipher
"servitor ... Tiberto Brandolinus": the condottiere, captain of Venice until 4 Nov 1452, who went over to Sforza in
December 1452 and took refuge at the Mirandola (DBI, P. Partner 1972). Conte Iacomo = Jacopo Piccinino, Venice's
captain-general in 1452; ser Cristoforo = Brandolini's cancelliere; Iacomo Antonio Marcello = Venetian proveditore.
The letters read as reports from inside the Venetian camp. A first pass (`hand/read_<REC>.md`) read 31-57 % of letters
as words; this pass aims at a reading a second reader can check, as far as the image and key allow.

## What you have (<repo>/targets/sforza1598/famC/)
- `hand/read_<REC>.md`: the first-pass reading, line by line (tokens, decryption, reading, changes, sign notes).
- `hand/fix_<REC>.txt`: the corrected tokens, one cipher line per line (page-2 lines start `%P2`).
- `hand/lat_fix_<REC>.txt`: a **lattice decryption** of the same lines: where a token is known to cover two look-alike
  shapes the scan cannot separate, a 5-gram Italian model chose the value from context. Sets used:
  t = o/i/a, + = a/o, p = l/u, E = f/t, e = t/f, q = e/i/m, o = a/u, 4 = i/m, h = m/i, 1 = c/h, r = b/a, L = r/h,
  D1 = a/t/null, 3 = g/m, y = u/q, d = e/o. Word signs: SS = che, l and A = con; nulls: P, c (ct), ct, u, m, BYG, k.
  Unassigned (decrypt to nothing): w, olo, Xd, B6, <, TT and other new shapes.
- `hand/key_h7.json` and `python hand/d.py "tokens" hand/key_h7.json` for a plain decryption.
- Page images `<PAGE>.jpg` and line crops `crops/<PAGE>/Lnn.png` (automatic, may be offset by one line).

## Task
For each cipher line: put the first-pass reading and the lattice decryption side by side, and write the best reading.
A word counts as **read** when its letters come from the tokens under the key, allowing only (a) the look-alike value
sets above, (b) the word signs and nulls above. A word that needs anything else (a token change, an extra or missing
letter) is read only if you check the spot on the image crop and the image supports the change (then list the change);
otherwise it goes in < > as a conjecture with the decrypted letters. Unread letters stay in [ ].
Look at the image for every line whose reading still has [ ] or < > runs of 4+ letters: often a token was misread.
Unassigned signs: if their places across the letter point to one value (a word sign such as "et", "per", "non",
"Venetiani", "conte Iacomo", "la signoria vostra", or a null), say so with the places.

## Findings of earlier second-pass letters (check them on yours)
- R5518: the group "2 o" (with or without the barbell w) behaves as a null ("servit[2 o w]or", "piu [2 o] stare",
  "ri[2 o w]dure"); Xd (crossed x over d) stands right after the clear salutation and before "servitor": a salutation
  word sign?; Q (doubly crossed q) = n, re-check q vs Q on the image; the 7-shaped y = v; "fosa" before the date may be
  Fossa near the Mirandola; signature lines use a different tall looped sign from the body's SS.

- R5515 (first pass): q reads m in about 25 words ("tempo", "largamente", "meser", "inimici"): test m wherever q stands
  in an unread run; "fosa/fose" before the date in several letters is probably the place of writing; phi (o with a
  vertical) 19 times, no value; w stands before titles and "per" ("[w] ser Francesco"): perhaps "et" or a title sign.

- R5503 (second pass, 57 % -> 78.5 %): L = h unlocks "ha", "hano", "ho", "havuto"; w and the "2 o" group are nulls in
  six places each; Xd is an opening mark or null; q = e gives the frequent single-letter "e".

- R5514 (second pass, 42 % -> 63.5 %): a six-armed star `st` (x with a bar, typed X before) is a null/separator;
  `olo` always opens a clause (io? et?); the automatic crops drift by a line or more lower down the page: cut your own
  strips (rotate the page by about -1 degree if the lines slope); clear words were missed in the first pass ("benche").

- R5517, R5502, R5506 (second passes, to 64-69 %): w null almost everywhere; "2 o" null (but can be plain "e ancora");
  Xd opening mark; L = h and 1 = h unlock ho/ha/havere/hora; new sign Z (2 with a horizontal stroke) = z/cc ("Brazio",
  "aconziarme"); B6 stands where a party noun is wanted ("per haverme tolto [B6] tuti li mei cavali"): probably a word sign
  for "the Venetians / la Signoria"; `<` fits "como"; BYG ("b y 3", 3 with a raised cross) may be a word sign. The letters
  are dated "Fosa, [day] ianuari/februari": written after Brandolini left Venice (Dec 1452), so Jan-Feb 1453.

## Output: `hand/read2_<REC>.md` (append every few lines)
Per line: `Lnn` / `tok:` (final tokens) / `read:` (word-divided, [ ] and < > marked) / `chg:` (token changes with the
image evidence, or none). Then `## Text` (running Italian, punctuation, clear text in { }), `## English` (close
translation, [...] for gaps), `## Sign notes`, and `## Count` (letters in read words / in [ ] / in < >, computed by a
short script over the `read:` lines; clear text and nulls not counted).

Write only `hand/read2_<REC>.md`, `hand/fix2_<REC>.txt` (final tokens) and files in your scratch folder. No git, no web.
