# philip1556 — reading of the cipher panel (Philip II to Juana of Austria, Brussels, 30 July 1556)

Recount of 20 Dec 2026 against the unedited key output (`decryption.txt`, made by `scripts/decrypt.py` from `key_G.tsv`
and `transcription.txt`), word by word in `alignment.tsv`, counted by `scripts/count.py` (output in `count.txt`).

Notation: plain = read; {braces} = a hole: the key as transcribed does not spell the word (a second value chosen for a
sign, a value taken from context, or a sign with no value); ‹angles› = unresolved signs, one hole each, extent unknown;
[null] = a null, not counted. An asterisk (*) marks the words of Lobo Cabrera's printed quotation (c05 «para» to c10
«fronteras»): there a word is read from his text when every sign of it has a key value, and is a hole otherwise
(«intentar», «fronteras»). Spelling as the key or Lobo gives it; accents and capitals not marked; a word broken across
lines is counted once, on the line where it starts. «Se» (para que) is one code for two words.

| line | reading |
|---|---|
| c01 | ‹cüy+› [null] por ‹∓› |
| c02 | el {capitulo} de una {carta} de mi embaxador en Francia que he {recibido} |
| c03 | [null] y de lo ‹s ti pi de s :8 me s re› y ‹ra› con {esta} {vera} Vuestra [null] {Al- |
| c04 | -teza} el aviso {que} el havia {tenido} de que {Mosiur} de {Van- |
| c05 | -doma} {levanta} ‹ẋ› {quantidad} de gente para* {intentar}* |
| c06 | hazer* algun* salto* hazia* Navarra* y* aunque* |
| c07 | el* no* se* afirma* en* ella* todavia* me* ha* parescido* |
| c08 | scrivirlo* a* Vuestra* Alteza* para* que* luego* mande* |
| c09 | avisar* al* duque* de* Alburquerque* que* este* con* |
| c10 | el* recato* que* conviene* y* provea* a* las* {fronteras}* |
| c11 | de manera {que} no pueda {suceder} algun {inconvenien- |
| c12 | -te} [∓: null or punctuation] |

Why each braced word is a hole (key value as decrypted → value the reading takes):

- capitulo, carta (c02): `8` = pe in Luo's table; the reading takes ca. carta also takes `9` = ta for the key's pa.
- recibido (c02): `3` = di in the key (Luo: di/bi not separable); the reading takes bi.
- esta (c03), levanta (c05): `9` = pa → ta.
- vera (c03): `∝` has no value.
- Alteza (c03-c04): `8` = pe → te, and no sign for the initial a (the `v̈ꝕ` before it is taken as a dotted null).
- que (c04, c11): `8̄` = re → que.
- tenido (c04): `8̄` = re → te; `r` = ni is a panel-only value.
- Mosiur (c04): `Ⱥ` and `ꝛ.` have no value.
- Vandoma (c04-c05): `ż` = co → do.
- quantidad (c05): `7` = pi → ti; `ṡ` has no value.
- suceder (c11): `4̇` has no value.
- inconveniente (c11-c12): `ẑ` has no value.
- intentar (c05), fronteras (c10): Lobo gives the word, but `∴8` and `.9` have no value (and fronteras has no sign for its s).

Running text (holes in braces):

> … por … el {capítulo} de una {carta} de mi embaxador en Francia que he {recibido}, y de lo … y … con {esta} {verá} Vuestra {Alteza} el aviso {que} él havía {tenido} de que {Mosiur} de {Vandoma} {levanta} … {quantidad} de gente para {intentar} hazer algún salto hazia Navarra, y aunque él no se afirma en ella, todavía me ha parescido scrivirlo a Vuestra Alteza para que luego mande avisar al duque de Alburquerque que esté con el recato que conviene y provea a las {fronteras}, de manera {que} no pueda {suceder} algún {inconveniente}.

Translation (holes in braces): "… by … the {chapter} of a {letter} from my ambassador in France which I have {received}, and of the … and … with {this} Your {Highness} {will see} the warning {that} he had {had} that {Monsieur} de {Vendôme} {is raising} … {quantity} of men in order to {attempt} some raid towards Navarre. Although he does not affirm it, it has still seemed right to me to write it to Your Highness, so that you may at once order the Duke of Alburquerque [viceroy of Navarre] to be warned to keep the proper watch and to provide for the {frontiers}, so {that} no {harm} may {come} of it."

## Count

- **73 of 95 cipher words read (0.768)**, 22 holes (`count.txt`). Outside Lobo Cabrera's passage 31 of 51 (0.608);
  inside it 42 of 44.
- Inside the passage the key alone (first values) spells 32 of the 44 words, and 40 with the alternatives the key
  file states for conflated labels; those alternatives were themselves taken from Lobo's text, so this is a
  consistency figure, not a control.
- Earlier figures: the contributor's 76 of 93 (0.82, estimated) and the maintainer review's about 80 of 95 (0.84)
  graded words by the transcriber's sign labels, not by the key file. The difference is ten words the key file does not spell
  as transcribed: nine take a second value for one transcribed label (capitulo, carta, recibido, esta, Alteza c03,
  que c04, Vandoma, levanta, que c11) and suceder has a sign with no value; against «y de lo», now read (the key gives y, de, lo, and ç = y is confirmed twice by
  Lobo's text).
