# Settling rule for the 17 Jul 1675 cipher (Mss/2410 f. 259r-v), written before the two readings are compared

20 Dec 2026, lead agent (Claude Opus 5.5), second Villahermosa FINISH follow-up. Local only.

Readers: Y (blind helper agent, Claude Opus 5.5; `helper/Y_0717_cipher.tsv`, not yet saved when this rule was written) and L (the lead agent,
shapes only; `lead_0717/L_0717_cipher.tsv`, sha256 9d8697ae58240dddb77e05059c9b9cf0986ca20b6324e43d9727e597e7e4d356,
saved 21:40 UTC before Y's file was opened). L has read the 1675 NOTES (some key values are quoted there) but has not
decoded this letter or seen any decode of it.

1. Pivot: reader Y. Lines are aligned by content (the two readers may number lines differently); a final group that one reader marks `[lost]` at the gutter and the other gives as a partly visible group follows rule 3; groups by sequence.
2. At every place where the two readings differ, L looks at an enlarged crop of the image (no decode, no key open).
   The pivot is changed only where the crop clearly shows the other reading. Where the crop does not decide, the pivot
   stands, and the place stays listed.
3. A group at the gutter that is only partly visible becomes `[lost]` (illegible) whatever either reader wrote, unless
   both readers give the same group. A struck group is kept as struck (`~`), as the readers mark it.
4. A sign one reader saw and the other did not (a group missing in one reading) is settled by rule 2.
5. Doubt marks (`?`) do not decide a place; prep_tokens drops them.
6. The settled file, the decision list and this rule are hashed and stamped (FreeTSA) before the first decode.
7. Clear text is not settled (it does not enter the decode); the pivot's clear text stands.
