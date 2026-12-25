# Reading: Guido Rangone to Montmorency, Venice, 24 Dec 1529 and 10 Jan 1530

Key: `key.json` (sign → letter), rebuilt here ciphertext-only (see NOTES.md). Signs as in `cipher.txt`.
Clear text in plain type; the decipherment in bold, spaced and punctuated by me. `[?]` = sign or run not read.
Spelling as enciphered (single consonants, Lombard forms).

## B. BnF fr. 3082 f. 42r, Venice, 24 December 1529 (Clair. 330 f. 206 is a copy)

Clear: "La S.ta di N. S. haura saputo che non si mancava cercar di satisfarli et n'haura obligo a S. M.ta senza
dubio sopra le cose di Ravenna et Cervia; ancora che la recuperi per questa altra via, haura visto sua bona
voluntade"

B1 **il Fre[·]goso** (the fifth sign, `vt`, is a null)

Clear: "li giorni passati con spada et cappa"

B2-B5 **tolse fare la cosa de [?]en; mai piu olse; r[u]i[n]a le cose ben disposte in casa, e hara il [?] di
roui[n]are; s'ho una pratica di lei mi dispiacera.**

- "de [?]en": the sign `a` occurs once (Fregoso's Genoa enterprise, "la cosa de Gen[ova]", would give `a` = g, but
  the word is then cut short; "de ben" is as good).
- "r[u]i[n]a": `c` and `9` occur only here and get u and n from this word; the sign between them is an ordinary theta (i).
- "il [?] di roui[n]are": the sign after "il" (`c2`) is an open e crossed by a long stroke, a sign of its own; "di", not
  "da" (`L`, not `I`); the n of "rouinare" is not enciphered.
- "s'ho": the last sign of B4 is the small `p` (s), not a second `P` (e).
- "di lei": her, or a polite "you".

Translation (the sure part): "... will have seen his good will. Fregoso, in these past days, 'with sword and cloak',
undertook to do the business of [?]; he never wanted to again. He ruins the things well arranged in the house, and
will have the [?] of ruining them; if I have a dealing with her (or: with you), it will displease me."

## A. BnF fr. 3070 f. 81r, Venice, 10 January 1530 (Clair. 331 f. 15 is a copy)

Clear: "Io vi scrissi ultimamente Ill.mo S.re uno certo caso acaduto mi et non li dissi piu oltra per alhora;
adesso lo diro piu brevemente che io potro. Mons.r"

A1-A5a **'l fa instancia [? p] de ven[i]re al servicio loro [?]. L'è c[h]i è malissimo satisfato di lui; ha
mandato a dirlo al [s]ignore Cesare [e] farli grande oferte.**

Clear: "Vida V. Ex. che tratti sono questi"

A5b-A6 **esendo seguito la [?]ison puorano atenderui.**

Clear: "Hora lassamo andare questi mei particulari; a qualche tempo faro cognoscer a V. Ex. che non mancaro al
debito mio ..."

- "instancia": sign 10 of A1 is the dotted oval `O` (c). After it stand `y A`, that is [?] and p (perhaps "per"); `y`
  stands both times at the end of a phrase and may be a stop. The older readings "[a m]e" and "me" are withdrawn.
- "L'è c[h]i è" (there is one who is): sign 11 of A2 is two signs, the dotted oval `O` (c) and a filled oval `Q` that
  occurs only here. The older "le mie" is withdrawn.
- "ven[i]re": the sign `6` is h everywhere else ("ha mandato", "e hara", "ho una"); here it stands for i
  (encipherer's slip, or h/i share a sign).
- "al [s]ignore": enciphered with ɸ (t) for ρ (s), probably a slip between the two long-tailed signs.
- "Cesare e farli": θ (i) for "e".
- "la [?]ison puorano atenderui": `xo` occurs once; no word was found. "atenderui" = "attendervi".

Translation (the sure part): "My Lord, he presses [?] to come into their service. There is one who is very ill satisfied with him;
he has sent to tell it to Signor Cesare [Fregoso] and to make him great offers. See, Your Excellency, what
treatment this is, it having followed [?] ..."

## Context

Cesare Fregoso married Rangone's sister Costanza in autumn 1529 (DBI, "Fregoso, Cesare"); he had commanded Ravenna
and Cervia for Venice since September 1528, the towns the clear text of B is about, and in January 1530 the Venetian
Senate made him military governor of Verona at 2,500 ducats a year: the "grande oferte" of A. Rangone's grievance
("che tratti sono questi") is that Venice courted his brother-in-law while slighting him. In October 1530 the French
dismissed Rangone over his complaints about a reduced pension (condottieridiventura.it).

## Measure

`python measure.py` (25 Dec 2026): 265 cipher signs; a sign is counted read only inside a corpus word. Unread: A1 2
(`y A`), A2 4 (`y`, "c[h]i"), A6 12 ("[?]ison puorano"), B3 3 ("[?]en"), B4 1 (`c2`) = 22. A 132/150 = 88.0%, B 111/115 =
96.5%, overall 243/265 = 91.7%. By cipher words: A 27 of 36, B 28 of 32.

History: 245 of 264 (92.8%) until 25 Dec 2026, when a check of every sign on the scans (Jacob Houtrouw, with Claude, issue
#3866) corrected nine places. A blind shape check by a human (Brice Dudout, 29 Nov 2026; NOTES.md) had fixed three
others: the A1 star is `A` (p), the straight X of A6 is `N` (s), and the B4 sign after xi is not the f of "oferte". It
took that last sign for the c of "ruina"; at full size it is a sign of its own.
