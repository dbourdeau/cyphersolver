# philip1556 — reading of the cipher panel (Philip II to Juana of Austria, Brussels, 30 July 1556)

Revision of 20 Dec 2026, made after the signs were checked on Luo's facsimile (p. 113) and her printed table of cipher G
(p. 112). The text below is `decryption.txt` (the unedited output of `key_G.tsv` applied to `transcription.txt` by
`scripts/decrypt.py`) put into words, word by word as in `alignment.tsv`, counted by `scripts/count.py` (`count.txt`).

Notation: plain = read; {braces} = a hole (the key as transcribed does not spell the word: a sign with no value);
‹angles› = unresolved signs, one hole each, extent unknown; [null] = a null, not counted. An asterisk (*) marks the words of
Lobo Cabrera's printed quotation (c05 «para» to c10 «fronteras»): there a word is read from his text when every sign of
it has a key value. Spelling as the key gives it (yra, havia, Mossiur, escrivirlo); accents, capitals and punctuation are
added; a word broken across lines is counted once, on the line where it starts. «Se» (para que) is one code for two words.

| line | reading |
|---|---|
| c01 | [null] [null] por [null] |
| c02 | el capitulo de una carta de mi embaxador en Francia que he recibido |
| c03 | [null] y de lo ‹s co qui› deste mes que yra con esta vera Vuestra Al- |
| c04 | -teza el aviso que el havia tenido de que {Mossiur} de Van- |
| c05 | -doma levanta ‹ẋ› {quantidad} de gente para* intentar* de |
| c06 | hazer* algun* salto* {hazia}* Navarra* y* aunque* |
| c07 | el* no* se* afirma* en* ella* todavia* me* ha* parescido* |
| c08 | escrivirlo* a* Vuestra* Alteza* para* que* luego* mande* |
| c09 | avisar* al* duque* de* Alburquerque* [null] que* este* con* |
| c10 | el* recato* que* conviene* y* provea* a* las* {frontera[s]}* |
| c11 | de manera que no pueda suceder algun inconvenien- |
| c12 | -te [null] |

Notes on single words:

- Mossiur (c04): mo, ss (Luo's double-s sign), then a sign written ꝛ. with no value in Luo's table, then u, r. The word is
  clear from the context (Lobo Cabrera paraphrases the passage as «Monsieur Vendôme»), but the sign is a hole.
- quantidad (c05): qua n ti da, then a sign unlike mh (ha) with no value (probably d). A hole.
- ‹ẋ› (c05): a lone va sign between «levanta» and «quantidad»; no sense found. One hole.
- ‹s co qui› (c03): ρ (s), ż (co), 7 with a dot above (Luo's qui); no sense found; extent unknown (counted one word).
- de (c05, after «intentar»): the key gives de (4̣); Lobo Cabrera's quotation reads «para intentar hazer» without it.
- escrivirlo (c08): the cipher has e s c ri vi r lo; Lobo prints «scrivirlo».
- hazia (c06): its D has a dot below (Ḍ); the D of hazer has the dot above. Luo's table draws both ze and zi with a dot
  above, so the hazia sign has no value in her table; Lobo gives zi. A hole (a value taken from his text).
- fronteras (c10): the panel's right edge cuts the line after «ra»; Lobo gives the s. A hole (a supplied letter).
- c03 «deste mes que yra con esta» (de s te, me s, que, y ra): this revision's parse of signs the first transcription had
  left as an unresolved run.

Running text:

> Por el capítulo de una carta de mi embaxador en Francia que he recibido y de lo ‹…› deste mes, que yrá con esta, verá Vuestra Alteza el aviso que él havía tenido de que {Mossiur} de Vandoma levanta ‹…› {quantidad} de gente para intentar de hazer algún salto {hazia} Navarra, y aunque él no se afirma en ella, todavía me ha parescido escrivirlo a Vuestra Alteza para que luego mande avisar al duque de Alburquerque que esté con el recato que conviene y provea a las {frontera[s]}, de manera que no pueda suceder algún inconveniente.

Translation: "By the chapter of a letter from my ambassador in France which I have received, and of the ‹…› of this month, which will go with this one, Your Highness will see the warning he had that {Monsieur} de Vendôme is raising ‹…› {quantity} of men in order to attempt some raid {towards} Navarre. Although he does not affirm it, it has still seemed right to me to write it to Your Highness, so that you may at once order the Duke of Alburquerque [viceroy of Navarre] to be warned to keep the proper watch and to provide for the {frontiers}, so that no harm may come of it."

## Count

- **90 of 96 cipher words read (0.938)**, 6 holes (`count.txt`): ‹s co qui›, Mossiur, ‹ẋ›, quantidad, hazia, frontera[s].
  Outside Lobo Cabrera's passage 48 of 52 (0.923); inside it 42 of 44.
- Inside the passage a word is read from Lobo's text only when every sign has a key value and no letter is supplied;
  the key alone spells all 42 (escrivirlo is the cipher's spelling of Lobo's scrivirlo).
- Earlier figures: the contributor's 76 of 93 (0.82, estimated), the review's about 80 of 95, the first strict recount
  of 20 Dec, 73 of 95 (0.768, on the first transcription), and the image check of the same day, 92 of 96 (0.958), which
  counted hazia and fronteras as read; the write-up recount of the same day makes both holes.
