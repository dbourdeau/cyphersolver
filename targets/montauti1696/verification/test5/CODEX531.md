# Penn Oversize Ms. Codex 531 and montauti1696 (22 Dec 2026)

**What it is.** 16 dated letters of Cosimo III to Montauti (July 1694 - May 1696, ff. 3r-41v) and three undated cipher sheets
(c531/INVENTORY.tsv). Eleven items carry cipher, about 480 lines, nearly all with the recipient's interlinear decipherment.
Decided on the page (f. 6r, before any value was tried): it is **this target's plain-number cipher**. The interline gives
"Ser.mo Pr.pe Gio. Gastone" over 142 127 10 20 28 10 8 21 22 28 15 12, as key v5 reads them. It is not the two-sign cipher of
targets/montauti1692 (whose notes call this one "System A"); one item, the bare letter of 17 July 1694 (3r-4r), was not checked
for system.

**The ten codes without a value.** Every interlined page except f. 20r (held out) was searched (c531/CODES.tsv, 456 rows,
121 numbers from 41 up). Nine of the ten (65, 76, 91, 116, 122, 124, 129, 132, 145) do not occur under an interline. 158 occurs
once, f. 24v line 16 ("di 158 occorrere"); the interline over it is a blotted letter with "do" or "to" raised: q.do (quando) or
q.to (quanto). Not legible enough to take (crops/c531_158_full.jpg, from the full-size image). A second attestation is on f. 20r
(the held-out letter, seen after the test by the independent check): again a q-abbreviation. Quando or quanto; no value taken.
Other numbers glossed there: 80 denaro, 72 Conte (as in the key), 47 (doubtful), 106 (a name beginning K); 127 also glossed
Pr.ssa after "la". Not added to the key (none is among the open codes of these letters).

**The dot.** Both readings the rules allow appear in the interline (c531/DOTS.tsv): a figure lent to the next number
(3 4^ 0 = il u, f. 10r; 7 2^ 6 = Conte non, f. 18v) and a letter repeated (2 1^ 4 = ssa, 5^ = bb; ff. 19r-24r). The rule
of key v5 stands as written.

**Held-out test 5 (f. 20r, 7 Jan 1696): failed, 72.6% against a pass mark of 90%** (control: permuted keys mean 36.6%,
best 44.0%). c531/HELDOUT_RESULT_test5.md. The misses come mostly from the frozen automatic decoder's division (it chose
14 28 7 "mod" where the interline and the key give 34 142 87 "la Serenissima Elettrice"), not from a key value.

Images: the 1600-px set of 13 Nov 2026 (sources/raw/montauti_penn/codex531); full size of ff. 20r and 24v fetched 22 Dec, one
request at a time, 6.5 s apart (sources/raw/cosimo_c531_2026-12-22, SHA256SUMS); no refusal.
