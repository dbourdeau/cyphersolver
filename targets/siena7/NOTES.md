# Siena, Concistoro 2308 fasc. 2, no. 7 (DECODE R4796): the Sienese orator at Naples (Luca di Niccolò?), to the Officials of the Balìa, probably 1456

Status: read in part, 28 Dec 2026. Key recovered from ciphertext-only (homophonic, 47 sign types with nulls), completed from the clear words around the
cipher. 53 of 68 cipher words (78%) are given by the key with nothing supplied. The other 15 have a letter supplied, changed or doubtful: mostly one letter that the cipher itself lacks or has wrong.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Result (28 Dec 2026)

- **Key:** `key.tsv` (sign, value, grade). Several signs per vowel (a 5, e 5, i 5, o 3) but one for u; one or two signs per consonant; signs for bb, ll, rr, tt and
  zz; nulls 1, 4, 8 and a long-tailed a, perhaps also the heart (once, L09). Built like the Sienese keys filed in fasc. 1, but none of them.
- **Reading:** `text_it.txt` (cipher and clear together, cipher words in the double brackets), `translation_en.md`; `reading_it.txt` (by cipher run, for the replay),
  `decryption.txt` (the key's raw output, `python decode.py`).
- **Content:** the fleet is being hurried on but will not be in order before mid-July. Meanwhile, as the writer hears from the ambassador of Genoa, the Doge may do what people do not
  expect, "cioè: prima el Dug[e] n'uscise dare Castelletto e (altre) f[o]rtezze al re d Fr[a]nca (chome uorebono la maggior parte de gentiluomini d [Genova])". Otherwise the fortresses might go into the "mani di
  San Giorgio", or "gittarebbeno a tterra le fortezze". The exiles, "(e quali) la r[e]gia magesta fauorega", could make "acord[o] col re (che) l'[a]rmata si u[o]ltarebbe (altrui. Or doue si potesse) uoltare
  sarebbe (da pensare)".
- **Place and king (corrected 28 Dec 2026; earlier "probably Milan").** The clear text of p. 1 above the block, read on the enlarged photograph: line 5 "L'armata si solecita forte per mandarla a genoua senza dubio, perche ogni
  praticha d'acordo ch'era(?) la M.ta del [Re]", line 6 "[...] uia. [Sua M.ta(?)] à mandate le poste [struck: de cha.] cauallari fino a Porto Pisano", line 7 "Conte Iac.o è in puncto"; near the foot
  "in Napoli ad(i) [day and month uncertain: 17 or 25, magio or marzo]". The postscript, in another hand: "conte Iac.o abi cap(ito)lato con la M.ta del Re", "a la regia M.ta". So the letter is from the court of Naples, the king must be Alfonso of Aragon (inferred from place and date), and the fleet, his, is meant for Genoa.
- **Writer (not certain):** the signature seems to be "Seruitor v. Orator Lucas Nicol[...]", the surname torn; a blind reader (28 Dec 2026) could make out only "Seruitor". The filed key R4762 is docketed "Data a Luca di Nicolao mandato a Napoli, imbasciadore dela nostra ciptà di Siena". Perhaps the same man; but the values of R4762 are not
  those of no. 7. The last line of the letter speaks "de la nuoua cifara" (new cipher) and a Leonardo.
- **Genoa** is not spelled in the cipher (a short group after "d", G and a cross, L03, L05; L13 ends with the like), but it is written in clear in line 5 and over the postscript ("Genoua").
- **Date (inferred):** probably late spring or early summer 1456. The date line is torn. The fleet cannot be ready before mid-July; count Jacopo (Piccinino) has come to terms with the king. From web-search summaries only, 28 Dec 2026: Alfonso
  turned on Genoa in 1456 after ending Piccinino's war on Siena, and a letter of his of 10 August 1456 amounts to a declaration of war; he backed the Adorno and Fieschi exiles; Doge Pietro Campofregoso gave the city to Charles VII in 1458. 1457 is not
  excluded. Not opened: E. Basso, "Genova, 1457-1458. Voci da un assedio" (2015; the site shows a bot check).

Part of the Concistoro 2308 collection index: [`research/siena2308/`](../../research/siena2308/README.md). Split out
of the former `targets/siena1421` entry on 18 Oct 2026 under the one-key rule (George Lasry's report of 17 Oct 2026,
"one key, one entry"): no. 7 shares no key with any other piece of the fascicle.

## The document

- ASSi, Concistoro 2308, fasc. 2 "Lettere in cifra", pencil no. 7; DECODE R4796 (`Concistoro_2308_50`, 2 pp.,
  catalogued "1500-1599", no status).
- A long Italian despatch (c. 45 lines on p. 1) to the "Magnifici et excelsi domini Officiales Balie" of Siena, from an orator (signature above), at Naples (above). Line 4 names "messer Lionardo
  Benvoglienti" in the third person; the text also has the Duke of Calabria, count Jacopo, "el petruccio"(?) and the Duke of Milan. Postscript ("el polizuolo") on p. 2 in a second hand. Earlier notes placed it at
  Milan from Benvoglienti's embassy of 1454 (key R4750); that is withdrawn. Date line torn.
- The cipher is a block of 11 lines near the foot of p. 1 (L02-L12), with clear words between the runs. Faint
  interlinear letter glosses over parts of L04 and L08: a reader's partial decipherment. The gloss over L08 is
  "s a n o i e r o ? o" (second reader, blind, 28 Dec 2026; earlier read here "l a n o t e r o i o"). The key gives "san giorgio" there: the gloss has o over
  both crosses (g in the key) and e over the 2 (o in the key).

George Lasry's report lists it under heading H, "Pieces with an interlinear or separate plaintext": "c. 330 symbols, a
few words with interlinear plaintext — unsolved as of 17 October 2026" (`lasry_report.md`).

## Files

- `transcripts/no07_v4.txt` (current, 320 signs / 48 types counting the illegible one, measured on `no07_v4.tok`), `transcripts/no07_v3.txt` (326 signs, before the clear words were read again), `transcripts/no07_v2.txt` (the same day's
  transcription before the key was known).
- `key.tsv`, `decode.py`, `decryption.txt`, `text_it.txt`, `reading_it.txt`, `translation_en.md`, `replay.py`, `solver_out.txt`, `validation.tsv`.
- Solvers: `blm.py` (letter model), `solve4.py` (the one that gave the key), `solve5.py` (word model), `solve.py`, `solve2.py`,
  `solve3.py` (earlier versions), `scan.py` (scores each sign's values with the rest of the key fixed), `synth.py` (synthetic letters), `seqstat.py`, `hmm2.py` (sequence tests).
- `transcripts/no07.txt`: superseded transcription by agent J, 24 Sept 2026, with the sign legend and notes.
- `transcripts/no07.tok`: the cipher tokens only, 363 tokens / 45 sign types (measured; George Lasry counts c. 330
  symbols, the difference is in how look-alike and joined signs are split).
- `transcripts/no07_reading.txt`: agent G's sign-by-sign test of key R4750 against the gloss.

Moved here from `targets/siena1421/transcripts/` on 18 Oct 2026.

## What was tried (24 Sept 2026)

(Superseded on 28 Dec 2026 where it uses the gloss: its first letter is s, not l, so 7 with a cross = s; and not every filed key was compared, see
the list below.)

- Key R4750 (Milan ambassadors 1454) tested sign by sign on the image: does not fit. The L08 gloss contradicts it
  (R4750 gives 7 = o, 6 = i, + = s, 2 = f, c = u where the gloss has l, n, o, e, o); at least 73 of the 363 tokens
  (20%) are sign types R4750 lacks; its only e-sign would be 2.5% of the text. An earlier "milano" was a solver
  artefact from free signs and was withdrawn.
- Keys R4753, R4754, R4756, R4757, R4762 (transcribed in `research/siena2308/keys/`) fail the same gloss.
- The other filed keys of fasc. 1 compared by eye: no match.
- Homophonic annealing (`research/siena2308/homsolve2.py`) on 363 tokens / 45 signs: no convergence.
- 18 Oct 2026: the same solver with the nine gloss values fixed (12 restarts x 40,000 iterations, it-cinquecento order 3-4): no convergence; the restarts disagree and none reads (best -2.04 per token).
- The gloss gives a partial key: 7 = l, q = a, 6 = n, + = o, B3 = t, 2 = e, x = r, 8o = i, c = o (o has at least two
  signs, + and c): a homophonic cipher.
- 18 Oct 2026: compared with the key of no. 8 (`targets/siena8/`, c. 1440-41, rebuilt from its decipherment): a
  different key (no. 8 has 7 = d, + = c, 2 = a).

## How the key was found (27-28 Dec 2026)

1. **New transcription** from the full photograph (viewed in DECODE, not kept). The old one had joined distinct signs: the ringed 8
   (i) with 8 (a), and the hooked 7 with a cross (s) with the closed 4 (null); it also split the linked rings. 326 signs, close to
   George Lasry's c. 330, instead of 363.
2. **Solver calibrated.** `solve4.py` maximises the likelihood of an Italian 5-gram letter model over the key and reports the gain in
   nats over a model with no key. Synthetic letters of the same size mostly solve (+20 to +273), so the length was not the obstacle.
3. **False start.** With the gloss values fixed, as on 18 Oct, nothing came out (-17). Several were wrong: the first letter is s, not l, the
   letter over B3 is i, not t, and the o and e over the crosses and the 2 disagree with the key.
4. **Without the gloss**, and with two look-alike pairs separated, the text gave +33.8, a shuffled copy -10.7. The solver's own text had
   "questa" just before the clear word "mezo", hence "i questo mezo". The other values followed from words beside clear text
   ("acordo col re" after "potremo fare tale") and from "Duge", "forteza", "magesta".
5. **Image checks after the key.** The key asked for q in L02 and at the end of L06 but i in "a piu" (L06): the first two are rings joined by a
   bar, the third two rings touching. It asked for l in "prima el Duge" (L04): the blotted sign has the foot of the l sign.
   These corrections were made knowing the key; all are listed at the top of `no07_v3.txt`.

6. **Clear words read again** at 4x, after the key. San Giorgio (L08) corrected T3 (i, not t) and, with piglara, Duge and fauorega, the plain cross (g, not o); "Castelleto",
   "gitarebbeno" and "terra" corrected X% (t, not s; later tt) and TU (rr, not t); and `a f a H o` in L06 proved to be the clear words "a fatto".

7. **Four more values (28 Dec 2026, last).** The reading had stray letters ("daire", "pensar a e", "a a terra", "none a stimarlo a"), nearly all the sign 8. The two blind runs
   below had 8 as a null and 7 as zz from the start; both had been overridden by hand. Now 8 = null (it stands between points in L05 and L07, as 1 does in L06), the
   long-tailed a = null (only where clear and cipher meet), 7 = zz, X% = tt. The writer seems to go over to cipher inside a word in L07: "non e|stimarlo". The price: Fr[a]nca now lacks a letter, and
   r[e]gia, which had read ragia, lacks its vowel (l'[a]rmata lacked an a under either value). By place (claims review, 28 Dec 2026): null clearly in L03, L06 twice, L08 before
   "a tterra" and at the end; a clearly in Franca (L05); open in L05 ("altra f[o]rtezza e al re", with the clear word then read "altra", now "altre"), L07 ("non è a stimarlo"), L08 ("[c]apitula, o
   gittarebbeno"), L10 ("consegnarà el D[uge]") and L09; slightly null in L04 and L12; neither in L11. `scan.py` scores each sign's values with the rest of the key fixed.

## Tests

- **Blind run on the third transcription** (no fixed value, no crib, 48 restarts): +73.3 nats; ten shuffled copies gave -13.9 at best. Its key gives 283 of
  324 signs (87%) the value in `key.tsv`. That transcription had 13 signs corrected with the key known.
- **Blind run on the fourth transcription**, the two crosses taken as one sign (a choice made with the key known): +62.7 nats; ten shuffled copies gave -29.0 at best
  (`solver_out.txt`). 275 of 318 signs (86%) get the value in `key.tsv`.
- **Third blind run** (same transcription, another seed): +60.8 nats, next restart 14.3; 261 of 318 signs (82%); 8 again a null, 7 = ll.
- **The key itself under the same objective** (runs apart, the cross taken as o in three words): +24.1 nats; before the last four values -19.0. 7 = zz brings most of it. 8 as a null brings
  only about 1 to 3 nats, so it rests on the words it mends (piglarà, dire, pensare, gittarebbeno a terra) and on the blind runs. The blind runs score higher than the
  key because they are free to choose, among others, the cross = i or o.
- **Values that do not come out of the blind runs:** cross = g, X% = tt, TU = rr, T3 = i, the null aT, and k = e, 6 = n, A4 = a, H = ll, 2b = o. They rest on the words and the clear
  text around them.
- **The gloss** (12 letters) agrees with the key in eight (s, a, n, i, r, o over L08; o, e over L04), differs in three (o over both crosses, e over the 2) and has one blot. It was not
  given to the program, but the transcriber knew it when separating look-alike signs. The key itself needs o for the cross in three words (below), so the
  glossator may have had that value.
- **Second reader, blind** (a separate model run, images only, 28 Dec 2026): agrees on most clear words, among them "e potrebe andare", "uorebono la maggio(r) parte de
  gientiluominj", "a fatto", "dandole nele", "chentrando dentro ifuorusciti", "potrebono fare tale", "da pensare". Corrected here from it: "la quale chosa seghuendo", "e no(n)
  seghuendo questo", "senza". Not confirmed: "l'armata si solecita", "partito", "brighata", "luglo".
- `docs/_replay.py`: reproduces; 311 of 317 aligned units exact (98.1%), 58 of 70 words exact, every difference marked.
- `docs/_validate.py`: pass (key -2.493, before the last four values -2.541; random keys z 5.5, best refit to shuffled text -2.689).
- No held-out test: the whole block was used, and no other text in this key is known.

## Blind reading of the clear words, 28 Dec 2026

A separate model run saw only the enlarged strips. It confirmed "a genoua senza dubio", "le poste [...] e cauallari fino a porto pisano", "Jn Napoli", "a mezo luglio forse a la fine", "si potesse", "sapendo.. poi", "la m.ta del Re", "dela nuoua
cifra". It did not confirm the signature, "partito", "brighata" (it saw "proferta"), "uenire", "or doue" (it preferred "ordene"), "ueranno".

## Checked on 27-28 Dec 2026 without result

- **Filed keys, all of fasc. 1, compared with the full key** on the enlarged DECODE images, 28 Dec 2026: R4746, R4748-R4754, R4756-R4760, R4762-R4770, R4772-R4779, R4781,
  R4782, R4784, R4785, R4789. Seen only small: R4755 (the key of nos. 6 and 24), R4771 (the same "Fano" table as R4781), R4786 (16th c.). No alphabet: R4747, R4780, R4787, R4788.
  No image: R4783. None is the key of no. 7. R1858 (older photographs) was compared by eye with the gloss only.
- R4758 has a second slip (pencil 16), "Cifra con li signori di Siena di messer Antonio", docketed "Cu(m) Leonardo", with its own alphabet.
- Latin and reversed text, syllable values, and the cribs "milano", "come", "-ranno", "risposta": rejected.

## Transcription doubts

- last sign of L02 - read: ?; checked: image, decode; a faint sign at the torn edge, the word wants d ("nbasca[d]ore")
- G ? t (L03) - read: unread; checked: image, decode; a G, a blot and a cross after "nbascadore d"; the same group stands in clear text in L05 and L13; taken as Genova
- plain cross and cross with a taller stem - read: one sign, g; checked: image (all 16 side by side), decode; the shapes run into each other; the words want o, not g, in
  f[o]rteza (L05), stimarl[o] (L07) and acord[o] (L11), and the image does not show why
- the gloss over L08 - read: s a n o i e r o ? o; checked: image, decode, second reader; the key gives s a n g i o r g i o
- X% (L04, L08 twice) - read: tt; checked: image, decode; Castelletto, gittarebbeno, a tterra
- TU (L08, L09) - read: rr; checked: image, decode; "terra" good, "torr" in L09 uncertain
- 8 (14 times) - read: null; checked: image (all one plain shape), decode, scan.py; a in the earlier key; "Fr8nca" wants a, and in about five places either reads
- a with a long tail (L07, L09 twice) - read: null; checked: image, decode; only at the join of clear and cipher
- "l d fortezze" (L10) - read: 3 V p, e l d; checked: image, decode; "consegnare l[e] d[ette]" or "consegnar el D[uge]"
- ap (L09) - read: t; checked: image, decode; ap lacks its tail here, "torr sau.i" not settled
- clear "ordine" (L12) - read: or doue?; checked: image, decode, blind reader (prefers ordene/ordine, medium); the ending is the "do" of uolendo and dandole; "or doue si potesse uoltare" makes the sentence
- clear "altra" (L05) - read: altre; checked: image, decode; final a and e have one shape in this hand (chome, fare, chosa, senza), and the noun is fortezze
- clear words left marked [?] in text_it.txt - read: laghuelfa, e già, ueranno, partito, brighata, stima, uenire, doue; checked: image, decode, second reader; not settled

## Remaining gaps

- letters the cipher itself lacks or has wrong (n[b]asca[d]ore, Dug[e], f[o]rtezze, Fr[a]nca, stimarl[o], [c]apitulo, r[e]gia, acord[o], [a]rmata, u[o]ltarebbe) - blocker: no-key-material; the words are plain from the context, but no second copy exists to check them
- the end of L09 ("torr su..", a clear word after it), "laghuelfa" (L03), "ueranno" (L09), "e già" (L06) - blocker: illegible; a fast cursive on the only photograph known
- the clear words partito, brighata, stima, uenire, doue - blocker: illegible; read here from the context, not confirmed by the blind reader of 28 Dec 2026
- "a lore" (L06-L07), "l d fortezze" (L10), the group taken as Genova - blocker: no-key-material; the signs are clear, the word or abbreviation is not certain
- which filed or lost key this is - blocker: no-key-material; no filed key of the busta has these values

## Escalation

- [x] siblings: every record of the busta opened (keys R4746-R4789, letters R4790-R4814, R1858) on 24 Sept 2026; no other letter in this key.
- [x] clear-pages: the interlinear glosses on L04 and L08 used as a check; no decipherment elsewhere in the fascicle; the p. 2 postscript is clear.
- [x] known-keys: every filed alphabet of fasc. 1 compared with the full key on the enlarged images, 28 Dec 2026 (list above); the no. 8 key compared; none is this key.
- [x] print: Meister 1902, Cecchini 1952 inventory, Senatore 2009; no printed decipherment found.
- [x] key-rebuild: key recovered from the ciphertext with `solve4.py`, extended from context to all but two signs.
- [x] retry: every run decoded again with the final key and the doubtful signs looked at again on the image.

## Questions for George Lasry

- Does the clear text around the runs, and the setting (Naples, probably 1456), hold for a reader of the hand? What does the gloss over L08 say, letter by letter?
