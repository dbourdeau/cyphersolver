# Settling rule for Monterrey's cipher of 10 Apr 1675 (Mss/2414 f. 171r-v), written before the two readings are compared

20 Dec 2026, lead agent (Claude Opus 5.5), third Villahermosa FINISH round. Local only.

Readers: Z (blind helper agent, Claude Opus 5.5; `helper/Z_0410_cipher.tsv`, its sha256 in `helper/Z_0410_cipher.sha256`,
written before Z opened the translation) and L (the lead agent, shapes only; `lead/L_0410_cipher.tsv`, sha256
35ed774f3db35ace96763190f83afd2afac1746a72506afa39b6142ac70e626f, saved before Z's file was opened). L has read the
1675 NOTES (some key values are quoted there) and has seen the translation of the time only as a page preview (the
translation of f. 168r-v was not read word by word); L has not decoded this letter.

This letter is TRAINING material for key v5 (cipher against the translation of the time, f. 168r-v), not a held-out.

1. Pivot: reader Z. Lines are matched by page and line number; groups by sequence (difflib per line).
2. At every place where the two readings differ, L looks at an enlarged crop of the image (no decode, no key open).
   The pivot is changed only where the crop clearly shows the other reading. Where the crop does not decide, the pivot
   stands, and the place stays listed.
3. A group at the gutter that is only partly visible becomes `[lost]` (illegible) whatever either reader wrote, unless
   both readers give the same group. A struck group is kept as struck (`~`), as the readers mark it.
4. A sign one reader saw and the other did not is settled by rule 2.
5. Doubt marks (`?`) do not decide a place.
6. Naming differences for the same shape (for example `go`/`po`, `gem`/`pem`) are unified to the pivot's name.
7. The settled file, the decision list and this rule are hashed and stamped (FreeTSA) before the first decode and before
   the pair enters any key.
8. Clear text is not settled; the pivot's clear text stands.
