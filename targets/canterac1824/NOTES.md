# Canterac to Manuel Sánchez, Abancay, 12 September 1824: a royalist cipher letter in O'Leary's Memorias

Status: read in part (every gap blocked from outside)

General José Canterac, commander of the royalist army in Peru, wrote this letter at Abancay five weeks after his defeat
at Junín. It is printed as letter "7)" of a group of intercepted Canterac letters in *Memorias del General O'Leary*,
tomo XI (Caracas, 1883), p. 521. The body is in a letter cipher. A postscript in clear says that if the letter is opened
by "Caparrós, Horna ó Aballe" they are to get it to "Coronel Sánchez quien sabe la clave para su traducción". No
decipherment is printed with it, and none was found elsewhere (see Prior decipherment).

- Source: Internet Archive item `memorias-de-oleary-tomo-xi`, page image n523, which is printed p. 521.
- Transcription: `transcription.txt`, 328 cipher units. ll is counted as one unit.
- Key: `key.tsv`, a keyword alphabet, MERITOS.
- Decryption: `decryption.txt`, the key output, unedited.
- Reading: `reading.md`.
- English translation: `translation.md`.
- Replay: `python targets/canterac1824/replay.py` rebuilds the decryption and counts the reading.

## What it says

Canterac has no news of the patriot army's movements. He has already told Sánchez to march to the rear of Cuzco. Now he
tells him something more:
- if he is near Santo Tomás when this arrives, he is to go there;
- he is to pass the same word to Caparrós, Aballe(?) and the others coming from the coast;
- by way of Santo Tomás, at the bridges of Huacachaca and Cutuctay, they will find royalist forces.

Caparrós appears in the cipher as *crprrros* (each a printed as x), and probably Aballe as *rvrqe* (*avaqe* with both x
read as a). Both are names from the clear postscript, which played no part in finding the key.

## Extent

73 cipher words. The read-bar count leads; the other figures are history.

| Count | Words | How |
|---|---|---|
| **Read bar (README), MERITOS key** | **44 of 73 (0.603)** | `replay.py`; every bracketed word is a hole |
| The hashed key alone, before the keyword (22 Dec 2026) | 37 of 73 | x two-valued, a = r, ll = z |
| Frozen rule of 22 Dec 2026 (history) | 60 of 73 | x choices made by its own 4-gram rule, not counted as holes |

The 29 holes, each counted once by its first cause:
- 23 words in which a printed x has to be read a;
- 4 words with a misprint (p for o; u/v confusion), two of which (*advirtiendo*, *Cutuctay*) also have an x read as a;
- 2 words unread (*rvrqe*, a lone s).

## How the key was found

In order, and by whom. All the work was done by AI agents running for Andrew Beling.
1. **12 Nov 2026.** Two cipher-text-only attempts took x as a single letter. Both failed.
2. **22 Dec 2026, second look.** An agent set x aside and searched the other letters one-to-one. Spanish came out at
   once. A hand completion of that partial decode suggested x = a or r.
3. **The working search.** Simulated annealing with a Spanish 4-gram model of period letters, not O'Leary. x was allowed
   to be a or r, chosen per run.
   - Eight of ten restarts reached the same key, score −9.794 per 4-gram.
   - The best of 200 shuffles of the same letters reached −11.734.
4. **The freeze.** The rule and the key were frozen and hashed before the count (contributor's record).
5. **After the freeze.** a and ll were set from context: a = z (*Cuzco*, *fuerzas*) and ll = j (*dirija*, *dirijirse*).
6. **The keyword.** An independent checker of this package then saw that the key is a keyword alphabet. Write the cipher
   alphabet backwards (z y x v u t s r ... a, with ll and k, without j) and it reads M E R I T O S, then the unused plain
   letters in order (`key.tsv`).
   - The searched key agrees with it on 20 of its 22 units.
   - The two exceptions are a and ll. There the keyword gives exactly the values set from context.
   - x has the keyword value r. The printed r is a.

### Is the keyword chance?
Every word of distinct letters in two Spanish word lists was set up the same way and compared with the searched key
(code in the contributor's record). There were 6,345 such words, from period letters and the Archivo Santander.
- MERITOS agrees on 20 of 22 units.
- The next best word, *uerimos*, agrees on 17.
- 100,000 random keywords of seven distinct letters agree on at most 15.

### Evidence for the key from outside the text it reads
- **The keyword itself.** A word of the period ("méritos") generates the whole table.
- **The clear postscript.** Its names appear in the cipher, in the right place in the sense: *crprrros*, Caparrós with
  each a printed as x, and *rvrqe* (Aballe? *avaqe* with both x read as a) beside it.
- **A split test.** It was made after the whole decode had been seen, so it is not registered.
  - Method: the key was fitted on runs 1-2 alone and applied to runs 3-4.
  - Result: the best of ten fits agrees with the full key on 96.8% of the letters.
  - Controls: fits on 200 shuffles agree on at most 43.2%.

### The x
The key gives x = r. In the reading, the sense wants r 20 times and a 34 times; 3 more x stand in the two unread words.
So the print's x stands for both letters. The likely cause is that the manuscript's r and x were confused by the copyist
or the printer: Canterac's own cipher has x for r, and r for a. This cause is inference; the manuscript was not seen.

## Transcription doubts
- Every cipher line (22 Dec 2026) - read: as `transcription.txt`; checked: image, decode, transcription; the seven printed
  lines were compared letter by letter with image n523 at 2x. The independent checker made a separate copy, which
  agrees in all 328 units.
- p (line 4, before *Santo Tomás*) - read: p as printed; checked: image, decode, transcription; the print plainly has p (gives c); the
  sense wants o (gives d). A misprint, marked [d].
- u (lines 5-6, in *advirtiendo* and *dicho*) - read: u as printed; checked: image, decode, transcription; the print has u (gives t)
  where v (gives i) is wanted. Marked [i].
- v (line 6, in *pevepuxb*) - read: v as printed; checked: image, decode, transcription; the print has v (gives i) where u (gives t) is
  wanted for Cutuctay. Marked [t].
- f (line 5, *rvrqe*) - read: f as printed; checked: image, decode, transcription; the name in the postscript (Aballe) wants ll. Unread.

## Prior decipherment
Searched on 12 Nov and 22 Dec 2026, and by the checker on 22 Dec; none found.
- Paz Soldán, *Historia del Perú independiente* (1868), document 10: the Ricafort and Raulet alphabets. Neither fits.
- Lohmann Villena's study of Spanish American cryptography, in the edition of 2018. Pp. 182-185 discuss a Canterac-Rodil
  key of August 1824 that the author did not know; this letter is not discussed.
- O'Leary XI pp. 519-521: the surrounding letters, in clear.
- Isabelle Tauzin, "José Canterac. De la historia local a la historia global", *Fénix* 46 (2017), pp. 233-250: no cipher
  discussed.
- Web searches for the heading, the cipher strings, the names and the bridges: nothing.
- This repository: nothing on Canterac.
- Second copy: every Internet Archive copy of the *Memorias* is the same Caracas edition (1879-1888), so the same
  typesetting.

Not seen:
- O'Connor, *Independencia americana. Recuerdos* (1905), p. 122;
- the Rodil volume of 1955;
- the *Colección documental de la Independencia del Perú*;
- the O'Leary manuscripts in Caracas.

## Context
Sources are given for each point. The geographical points are inference and are marked so.
- **Junín, 6 August 1824.** Canterac commanded the royalist army in the cavalry battle of Junín, fought in Bolívar's
  presence, and lost it. He then ordered a retreat of forty leagues in under three days and lost about 3,000 men to
  desertion (Tauzin 2017, p. 243). O'Leary XI pp. 519-521 prints his report of the battle to Rodil (Acobambilla, 19
  August 1824). It repeats a report of the 9th, from Huayucachi, and on p. 521 orders horses and men towards Ica and the
  coast.
- **Abancay, 12 September.** Abancay lies on the road from Huamanga to Cuzco, west of the Apurímac. Canterac had not yet
  crossed the river towards Cuzco (general geography). That he is gathering a detachment from the coast is inference
  from the letter.
- **Santo Tomás and the bridges.** Santo Tomás is the chief town of Chumbivilcas, south-west of Cuzco (inference). The
  bridges of Huacachaca and Cutuctay would be crossings of the Apurímac between that country and the road to Cuzco
  (inference). Kutuctay is a crossing on the Cotabambas-Anta boundary today; no period source was seen for either name.
- **Ayacucho, 9 December 1824.** The royalist army was defeated at Ayacucho. Canterac, as chief of staff, signed the
  capitulation (Tauzin 2017, pp. 242-243).
- **The people.** Colonel Manuel Sánchez, Caparrós, Horna and Aballe are not identified here. Aballe may be a form of
  Avalle or Lavalle; Canterac's private letters went to Juan Bautista Lavalle, intendant of Arequipa (Tauzin 2017, p.
  234). This is a possibility only.

## Remaining gaps
Each hole is counted once, by its first cause. The total is 29.

- A printed x where the sense wants a, 23 words - blocker: needs-physical-access; the print has x for both r and a. The manuscript (O'Leary papers, Caracas) or another copy would settle it.
- Misprints: p for o (*de*); u/v (*advirtiendo*, *dicho*, *Cutuctay*), 4 words - blocker: needs-physical-access; the fault is in the print. The manuscript would settle it.
- *rvrqe* (Aballe?), 1 word - blocker: needs-physical-access; the name as printed does not fit the key. The manuscript, or the man identified, would settle it.
- A lone s before *fuerzas*, 1 word - blocker: needs-physical-access; the manuscript would settle it.

## Escalation
- [x] siblings: the other Canterac letters in O'Leary XI were read; they are in clear.
- [x] clear-pages: the postscript of this letter, used as a check.
- [x] known-keys: Paz Soldán's Ricafort and Raulet tables were compared; they do not fit.
- [x] key-rebuild: the keyword alphabet MERITOS explains the whole table.
- [x] print: O'Leary editions, Paz Soldán, Lohmann/Narváez, Tauzin, the web. Not reached: O'Connor 1905, Rodil 1955, *Colección documental*, the Caracas manuscripts.
- [x] retry: the letters set from context after the search (a = z, ll = j) were checked against the keyword, which gives the same values; the 29 marked words stay as listed above.

## Statistical test
`docs/_validate.py`, 22 December 2026 (maintainers): verdict pass. The reading scores -2.401 per letter against a mean of -5.800 for random keys and -3.335 for keys refitted to shuffled text (`validation.tsv`).

## Credits
- Daniel Florencio O'Leary collected the documents; Simón B. O'Leary published them, Caracas 1879-1888.
- Isabelle Tauzin's article gave the context.
- Transcription, key search, reading, counts and write-up: AI agents run by Andrew Beling (22 Dec 2026).
- The keyword MERITOS was recognised afterwards by an independent AI checker working for Andrew Beling.
- No person has checked any of it.
