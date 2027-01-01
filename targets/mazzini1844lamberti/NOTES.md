# Giuseppe Mazzini to Giuseppe Lamberti, London, 3 January 1844: the place names of a plan for a rising in Italy, key Ariosto, Orlando furioso XIX, 1

Status: read (1 Jan 2027). 20 of 24 cipher words (83.3%) in 1 text are exactly what the key gives; 167 cipher signs. Key state: recovered: the stanza of Ariosto.

Contributed by Alex4DB, with Claude Opus 5.6: [issue #5915](https://github.com/dbourdeau/cyphersolver/issues/5915).

## The text

A plan for a rising in Italy that Mazzini sent from London to Giuseppe Lamberti on 3 January 1844. It is printed in D. Giuriati, [*Duecento lettere inedite di Giuseppe Mazzini*](https://archive.org/details/duecentolettere00giurgoog) (1887), pp. XXXI-XL, and in the Edizione Nazionale, [*Scritti editi ed inediti* XXV](https://archive.org/details/scrittieditiedin25mazzuoft), p. 302 ff. The text is in clear, the names of places and of Garibaldi are in cipher.

| Text | Date | Cipher words | As the key gives | Holes | State | Grade |
|---|---|---|---|---|---|---|
| Giuriati 1887, pp. XXXI-XL (`1844-01-03`) | 3 January 1844 | 24 | 20 | 4 | read | A |

The grade is that of the review (an AI agent, not a person).

## How the cipher works

The key is the first stanza of canto XIX of Ariosto's *Orlando furioso*. The Roman number names one of the eight verses; each Arabic number is a letter of that verse, counted without the spaces. So I. 12 is *s*, the twelfth letter of "Alcun non può saper da chi sia amato". Mazzini writes double letters once: *Masa*, *Carara*.

## What the key adds

- I. 12. 21. 3. 23. 2. 21. 1., printed twice as [Romagna], is *Sicilia*: seven letters of seven.
- The next group is *Stati Papali*, not "Stato Papale".
- *Massa* and *Carrara*, which the editors give with a question mark, are certain.

## The count

24 names, repeats included. Four are holes. *Abruzzi*: the two editions print different numbers, and neither gives the word. The second *Corsi*: both print 15 for the last letter, which gives n. *Montevideo*: the print has verse VII where verse III gives all seven letters. *Garibaldi*: 1 is printed for 11. *Geno-ve-sato* is one word, as the Edizione Nazionale has it. The contributor lists 27 pieces and does not have the second Corsi.

## Other keys

`mazzini1868dagnino` uses another stanza of the same poem (XLI, 8).

## Transcription doubts

- Abruzzi - read: VI. 5. 10. 11. 9. 7. 20 (Giuriati); checked: image of another page only, machine text, decode; the Edizione Nazionale has 5. 11. 10. 9. 7. 7. 20; hole in both.

## Verification

- The stanza applied by script to all numbers of the contributor: 141 of 145 letters, as he says.
- Not checked: the manuscript, the later editions, and the note in Scritti XXVI, p. 19, on a pencil list of the names by Lamberti, which the contributor quotes and the review did not find in the machine text.
- `python decode.py --check`: 20 of 24 words, no unmarked difference. `docs/_replay.py mazzini1844lamberti --check` reproduces.

## Remaining gaps

- four words: Abruzzi, the second Corsi, Montevideo, Garibaldi - blocker: needs-physical-access; each has one or more wrong numbers, by the writer or the printer; only the manuscript can settle them

## Escalation

- [x] siblings: `mazzini1868dagnino` has another stanza; the census of the Epistolario (`research/mazzini_epistolario_census_2026-12`) does not list this text.
- [x] clear-pages: the editors' names in brackets were used.
- [x] known-keys: no key held here fits; the key is a printed poem.
- [x] print: both editions compared, by machine text and one page image.
- [n/a] key-rebuild: the stanza is complete.
- [x] retry: the four holes were tried with the numbers of both editions.
