# C13: not run (22 Dec 2026). Key v9 stays the counted key.

Under PROTOCOL_C13.md (FreeTSA 02:59:17 UTC; the "about 03:35 UTC" written inside it is wrong, the stamp is the time):
- **Mss/2414 no. 37** (13 Mar 1675, vol. 7 images 102-103, fetched 22 Dec): the letter is written entirely in clear on ff. 99r-100r.
  No cipher group is on its pages; the Inventario's "fragmentos en cifra traducidos" are already rendered in clear. Fewer than 40 groups:
  it cannot be held out, and it gives nothing for training.
- **Mss/2414 no. 79** (3 Jul 1675, images 246-247): 101 cipher groups in two fragments (f. 243r-v), mixed with clear text, with the
  translation of the time written in the margin beside them (seen as soon as the page is looked at), so it cannot be held out.
  Transcribed by the lead (`F0703_cipher.tsv`, one reader, after the margin had been seen). Every legible group has a key v9 value, and
  none is 82, 101, ec or another code missing from key v9. Decoded with key v9 it gives the margin's text almost word for word ("a los nauios
  [de Holanda] para Mecina ... medios y mala calidad de las letras ... y aora van letras de 200 mil escudos pagaderas en seis mesadas que es
  la cantidad mas pronta y a los menores plazos que se a podido aiustar"): a confirmation, not a test (the margin was seen first).
- **Mss/2411 no. 18** (8 Sep 1676, images 75-76, held since round 7): the cipher groups on f. 73r-v were inked over at the time and are
  illegible; the margin carries the translation. Nothing can be transcribed reliably.
Result: no fragment can be held out, and none contains a code that key v9 lacks. Key v10 was not built (it could not be tested);
key v9 stays. The codes no translation fixes (82, 101, ec, 29, 92, con, sou, i, 62, cin, #vbar, #ploop) now have an outside blocker:
every translated Constable item in Inventario VII has been looked at.

## Corrections after the independent recheck (22 Dec 2026)
An independent AI checker decoded no. 79 itself (output/constable_check9_2026-12-21/RECHECK_2026-12-22.md); the lead looked at the two
signs again on the image and agrees. `F0703_cipher.tsv` is stamped, so the corrections are in `fragments13/F0703_cipher_checked.tsv`:
- 246 R l19, group 5: `eb`, not `ep` (an ascender and no descender, unlike the `ep` three groups on). `eb` = en gives "pagaderas en
  seis", as the margin has; `ep` would have given "me".
- 247 L l1, last group: `3?`, not `31`; the second figure runs into the page edge and is not settled (`38` = do would give the margin's
  "podido").
The decode with key v9 still differs from the margin in two places the image does not change:
- 246 R l13, `36 ax y`: key v9 gives "de los letras" where the margin has "de las letras" (`ax` is lo 9 / la 8 in training).
- The margin word before "para Mecina" is cut by the binding and ends "...rra" (guerra?); `86` = Holanda is the key's value.
So no. 79 is not fully read: all its legible groups are in key v9 and the decode agrees with its marginal translation almost word for
word. None of this touches the count: key v9 is unchanged and no. 79 is not counted.
