# Gual on Haiti, 21 July 1824, and Heres before Ayacucho, 15 October 1824: two Colombian dispatches printed in cipher

Status: read in part (every gap blocked from outside)

Page: https://cyphersolver.com/colombia1824.html (it also covers [revenga1822](../revenga1822/NOTES.md), the same key; that letter is decoded, not read, and not counted)

Two dispatches in *Memorias del General O'Leary*, tomo XXII (Caracas, 1884), are printed with passages in a letter cipher
and no decipherment. Both are in the Colombian government's cipher, whose key the same series prints in tomo III, p. 538.

- **G.** Pedro Gual, foreign secretary of Colombia, to the Secretary General of the Liberator, Bogotá, 21 July 1824,
  no. 1387, p. 407.
- **H.** Tomás de Heres, for Bolívar, to the Secretary of War of Colombia, Huamanga, 15 October 1824, no. 1538, "Del
  Copiador de la Secretaría", pp. 519-520.
- Images: Internet Archive `memorias-de-oleary-tomo-xxii`, leaves n409, n521 and n522.
- Files: `transcription.txt`, `key.tsv`, `decryption.txt` (key output, unedited), `reading.md`, `translation.md`,
  `crib_1822.txt`, `control.py`.
- Replay: `python targets/colombia1824/replay.py`.

## What they say

**Gual.** The Haitian envoy Desrivières Chanlatte had proposed a defensive alliance. Gual's answer puts it off. The cipher
says why: Haiti is recognised by no power and probably will not be soon, but it is not wise to offend it and so excite
"desconfianzas o rivalidades" in its government.

**Heres.** Between Junín (6 August) and Ayacucho (9 December) he gives Bolívar's true strength:
- the army has seven thousand men, five thousand of them Colombians (*siete* and *mil* in "seven thousand" are corrected words;
  *cinco mil* is not);
- the season has made it go into quarters on this side of the Apurímac, where it will stay while it has forces and until the
  season changes;
- of the troops promised by Colombia, at most two and a half to three thousand have come (*mil* is a corrected word both times);
- General Olañeta (the name rests on the sense), in Upper Peru, still proclaims the absolute king, but Bolívar hopes he will come over in the end.

## Extent

| Count | Gual | Heres | Both |
|---|---|---|---|
| **Read bar: every letter given by the key for the letter as printed** | **15 of 25 (0.600)** | **26 of 54 (0.481)** | **41 of 79 (0.519)** |
| Also allowing a printed n for ñ (a lost tilde), not claimed | 17 of 25 | 32 of 54 | 49 of 79 (0.62) |

- The print is clean, so the count from the image alone is the same as the first line.
- No key value comes from these two dispatches, so the count without new values is also the same.
- Each of the 38 holes has a proposed word in the reading; 26 of them are one letter off. They stay holes because the text
  as printed does not give them.
- Of the 41 words, 20 are given by the printed key of tomo III alone, as printed; 39 by it with the passage of 1822; the other
  two (*Haity*, *hombres*) also need r = h from revenga1822.

## The key
Every value was known before these dispatches were decoded (`key.tsv` says which source gives which):
- **The printed key.** "Clave secreta de correspondencia entre el Libertador y el General Santander", *O'Leary* III,
  p. 538. It gives 19 letters and says "á indica separacion de las palabras". The editors add that it is printed "para que
  sirva á la interpretacion de otros documentos que existan, escritos por la misma clave". Three of its signs do not fit
  the texts: g for plain i, u for s, ll for z.
- **The decipherment of 1822.** Gual's letter to Bolívar of 19 February 1822 (*O'Leary* XIX, pp. 191-192) is printed with
  its "Traduccion de la cifra" (`crib_1822.txt`). It gives q = i, ll = s, f = ñ and x = b.
- **`targets/revenga1822`.** The same cipher, recovered there from ciphertext alone by WAINUT in October 2026. It adds
  c = ll, j = v, r = h and u = f.

q = i rests on the passage of 1822 alone. The Clave and revenga1822 both have g for plain i; a handwritten q and g are
close, and the prints of 1822 and 1824 have q throughout.

How the cipher came to be shared: on 19 January 1822, from Popayán, Bolívar asked Santander for "una copia de la clave que
se tenía con Revenga" and for the true news to be sent in it (*Archivo Santander* VIII, p. 43). Gual's first cipher to
him is dated a month later.

The sign g is left open. revenga1822 observed plain z written with g, its sign of plain i, in all four words that have a z
(`targets/revenga1822/second_pass/z_sign_test.md`), as the order of the table predicts. Here g stands in *desconfian[z]as* and in *acantonarno[s]*, which a writer who did not tell s from z could spell
with z. Both words are counted as holes; with g = z the second would be read as *acantonarnoz* (42 of 79).

### Is the fit chance?
- `docs/_validate.py`: pass. The decryption scores -3.035 per letter; 200 random keys reach at most -4.727, and keys
  refitted to shuffled text at most -3.670.
- `control.py`: a search that does not use the key, run on these passages alone with the word spaces removed, reaches one
  solution in 11 of 12 starts. It agrees with the key on 19 of 24 signs, 92.6% of the text (c, f, j, n and ñ come out wrong). On shuffled text it reaches
  -4.112 at best, against -2.844. This was run after the key was known. It is a check and not how the key was found.

### Evidence from outside
- Gual wrote to Colombia's agent in London on 19 July 1824 that the aim was not to excite in Haiti "desconfianza o
  rivalidades" (quoted from the archive by D. Gutiérrez Ardila, *Secuencia* 81, 2011, p. 84).
- Miguel de Santamaría, Colombia's envoy in Mexico, wrote to the minister Alamán on 12 January 1825 in words that nearly repeat
  Gual's, clear and cipher parts alike: it was thought fit to put the matter off indefinitely, "tratando al mismo tiempo con
  cortesía a un gobierno que probablemente no será reconocido tan pronto", but "no nos conviene disgustar en manera alguna"
  (same article, p. 86, from DT2, t. 393, f. 185). This supports *conviene* and *disgustar*. It is another letter, so both stay holes.
- Heres to Sucre, Sañaica, 6 October 1824 (*O'Leary* XXII, no. 1526, p. 508), nine days before his dispatch, in clear: Sucre may "acantonar el
  ejército durante la estacion de las aguas". This supports *estacion* and *acantonarnos*. The letter
  before it, of the same day, lets Sucre treat with General Olañeta for an alliance.
- All of these were found after the decode.

## Wrong letters in the text as printed
Where they arose is not known. For Heres the Archivo del Libertador's edition cites the manuscript copybook and has the same 337
letters, so the faults may stand in the copybook already, unless that edition copied O'Leary.

- n for ñ (the tilde lost; l): *alguna, el, rivalidades, colombianos, obligado, lado, mil* (twice), *General, absoluto,
  declararse, los, declarará*. The print has ñ correctly in *lo, mil, del, la*.
- o for v (a), only in Gual: *disgustar, exitar, desconfianzas, rivalidades*.
- *reconocido* (o for e), *no* (c for e), *conviene* (s for j), *siete* (ll for l), *mil* (b for d; y for q), *ellos* (e for
  c), *estacion* (ll for lll; later v for e), *acantonarnos* (g for ll), *Apurimac* (r for y), *tengamos* (ll for l), *varie*
  (u for v), *rey* (y for h).
- *fuerzas*: d, which is m, where z is needed.
- *desconfianzas*: lll for tll, n for e twice, o for v twice, and g.
- *rivalidades*: p for q, f for j, o for v twice, n for ñ, and an e too many (the key gives "-dens").
- *execsiva* (for *excesiva*): one letter, a for i (printed *tatyllqjva*, expected *tityllqjva*).
- *permaneceremos*: ll for ty; a stray ú before it. *hombres* lacks its last sign, *lado* its o.
- *yaú* before *permaneceremos* is in italics in the print. It is probably the clear "y aún", but that rests on the sense only. Counted as two holes.
- *declarará* is cut up as "zt y nvnavmv", with na for m.
- *General Olañeta* (*etemvnaprvelv*) is the worst case: in *General* the first s is printed e, a t is missing and n stands
  for ñ; in *Olañeta* r stands for ñ and e for f, and a t is missing. It rests on the sense only: the letter names Olañeta in
  clear at its start as the general whom the royalist Valdés was fighting.
- *por* in Gual and *ha* in Heres seem to be clear words or wrong signs inside the cipher. Both are holes.

## Transcription doubts
Two copies were made from the page images. The second was made by a helper who had neither the key nor the reading. They
agree in every letter but two:
- n in *dvllanbtazp* (H9) - read: n, first copy u; checked: image, decode, transcription; a worn n with flat feet, and the
  other edition has n.
- n at the start of *npllovlmqplvll* (H16) - read: n, first copy c; checked: image, decode, transcription; a broken n, and
  the other edition has n.
- third tall letter in *atlllvyqpv* (H8) - read: lll; checked: image, decode, transcription; thin, but no dot.

Independent AI check; no person has compared the readings with the scans.

## Prior decipherment
None found.
- **Heres.** The standard modern edition (Archivo del Libertador, document 9836, which cites the manuscript copybook)
  prints the cipher and says: "la Comisión Editora no ha dado con el código para descifrarla".
- **Gual.** No other edition found. The Archivo del Libertador's search finds nothing for Chanlatte. The article by
  Gutiérrez Ardila does not cite this dispatch.
- Searched on 1 January 2027: O'Leary's volumes, the Archivo Santander, Lecuna's *Cartas del Libertador* (five volumes),
  Blanco-Azpurúa (two volumes), the web, this repository.
- Not seen: P. Verna, *Petión y Bolívar* (1970); Lecuna's volumes of documents on Peru; the other volumes of his *Cartas* and of
  Blanco-Azpurúa; the manuscripts.

## Remaining gaps
- Gual: 10 words with a wrong or supplied letter in the print - blocker: needs-physical-access; the original in the O'Leary papers (Archivo del Libertador, Caracas), or Gual's register in the Archivo General de la Nación, Bogotá, would settle them.
- Heres: 28 words with a wrong, missing or supplied letter in the print - blocker: needs-physical-access; the dispatch as received, which should be in Bogotá (Archivo General de la Nación), would settle them. The copybook (Archivo del Libertador, Sección O'Leary, tomo 37, ff. 191r-192r) may have the same wrong letters.

## Escalation
- [x] siblings: every O'Leary volume with a text on the Internet Archive (all but XXVIII) was searched for this cipher with the key. Only the passage of 1822 and these two were found.
- [x] clear-pages: no clear copy in the series; the clear text of both dispatches was read for names.
- [x] known-keys: the printed Clave, the 1822 decipherment and revenga1822 were compared and fit; they differ on plain i, s and z (see The key).
- [x] print: see Prior decipherment.
- [x] key-rebuild: the search without the key (`control.py`) gives 19 of the 24 signs again and no value for g.
- [x] retry: every hole was looked at again on the image; the letters are clear; the faults are in the text as printed.

## Credits
- WAINUT recovered this cipher from the Revenga letter (`targets/revenga1822`).
- Daniel Florencio O'Leary collected the documents; Simón B. O'Leary published them and the key.
- Transcription, matching, reading, counts and write-up: AI agents run by Andrew Beling (1 January 2027).
