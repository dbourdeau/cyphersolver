# Carlos V to Empress Isabel, Ratisbona, 11 June 1532

Status: in progress. A court decipherment survives. This folder transcribes and translates that witness and documents an existing-key check across the five images of the original.

## Witnesses

Archivo General de Simancas, Estado, legajo 636, doc. 145 is the signed cipher original, with clear and enciphered passages. Doc. 146 is the contemporary clear copy. Archivo de la Frontera embeds the five numbered images of doc. 145 at PDF pp. 9–13 and the eight of doc. 146 at pp. 14–21. The ending of doc. 145, image 5, gives Ratisbona, 11 June 1532. The copy's ending confirms 11 June and 1532. The edition's filename and opening heading say 1536, while the description and dated item entry give 1532. The formal Trinitarian valediction and the address are visible in the original. The clear copy shortens the valediction to the salutation and “etc.” [Cipher original](https://www.archivodelafrontera.com/wp-content/uploads/2015/04/003-1-CARTA-A-LA-EMPERATRIZ-DE-JUNIO-DE-1536.pdf#page=9) · [Signed date](https://www.archivodelafrontera.com/wp-content/uploads/2015/04/003-1-CARTA-A-LA-EMPERATRIZ-DE-JUNIO-DE-1536.pdf#page=13) · [Clear witness](https://www.archivodelafrontera.com/wp-content/uploads/2015/04/003-1-CARTA-A-LA-EMPERATRIZ-DE-JUNIO-DE-1536.pdf#page=14).

The transcription of doc. 146 follows all eight manuscript images and records 178 lines including the initial cross. Parentheses identify expansions of contractions. Square brackets identify a deletion or a doubtful expansion. The court manuscript's spelling is retained. The translation is based on that manuscript. All five cipher images were examined and located in the passage inventory. The [clear spans from doc. 145](clear_spans_145.md) preserve directly legible passages and mark the intervening cipher runs. For doc. 145, the sign transcription is restricted to the eight tested spans in this folder.

## Previous readers and the key

The period decipherer is unidentified. Emilio Sola published the continuous reading and several paired June snippets; he is credited in the profile as a prior solution. He also places the March example in the wider context of the 1532 Ratisbona correspondence. Manuel Fernández Álvarez's *Corpus documental de Carlos V* indexes the June letter as volume I, item CXLIII, p. 360. Mikel García Larragan published a partial alphabet and syllabary from the distinct 7 March 1532 dispatch, Estado 636 docs. 128–129. He says his chart records forms encountered in March. It has homophones for some letters, raised numerals selecting vowels in syllables, and pointed nulls. [Sola's June examples](https://www.archivodelafrontera.com/wp-content/uploads/2015/04/003-1-CARTA-A-LA-EMPERATRIZ-DE-JUNIO-DE-1536.pdf#page=22) · [Sola's family discussion](https://www.archivodelafrontera.com/wp-content/uploads/2016/04/1530-aprox-cifra-general-de-Carlos-V.pdf#page=3) · [Fernández Álvarez index](https://eusal.es/omp/index.php/eusal/es/catalog/download/891/5589/6414?inline=1#page=150) · [García Larragan's March study](https://mikelgarcialarragan.blogspot.com/2026/01/criptografia-cccxxix-la-cifra-de-carlos.html).

The repository's 7 December source screen logged the PDF. Its existing 30 April Isabel item and same-day Lope Hurtado letter are distinct. The contribution is a manuscript transcription, a date check, and evidence for how the existing key works on selected June lines.

## Sample replay

The frozen first round transcribed a distinct span on each cipher image. The line from image 2 already checked in the initial survey is excluded from these figures. The March chart supplied values at 124 of 138 positions. Three sample strings met the predeclared threshold of 75% normalized letter edit similarity and exceeded all 1,000 shuffled mappings. The Portugal and Alba samples fell short at 70.3% and 74.5%. Every fixed sample exceeded all 1,000 controls. The June glyph stream sometimes spells a word differently from doc. 146. Neither omissions nor emendations were filled to improve the scores.

A separate Codex session, requested under the Sol high-effort setup, froze its reading of the first fully ciphered line of image 1 before using the clear copy. After comparing its initial output to the court text, it identified four tight hooked superscripts as 5. The other reader's diagnostic span improved from 34 of 38 letters to 38 of 38 after those visual corrections. The unscored three groups at the start of that line remain open. For three fresh lines we applied the visual distinction between the narrow hooked 5 and the crossed 4, keeping the same published lookup. All three passed at 90.0–92.9%, with best shuffled similarities of 33.3–44.2%. The three lines had 79 mapped positions out of 85.

These are sample scores. A mapped position has a published lookup value, which can still give a misread. The exact output and witness reference are in the result files. The lookup can be rebuilt locally from the cited chart using the labels in [KEY_INPUT.md](KEY_INPUT.md) and [replay_samples.py](replay_samples.py). The two protocols were locally hashed in order. No complete mechanical replay or cipher word share is measured.

The sample scores cannot be rerun from this folder. `replay_samples.py` and `audit_samples.py` need a local transcription of García Larragan's March chart (`KEY_INPUT.md`). That table of values is his published work, and it is not included here because we have no agreement from him to copy it. For the same reason the cipher samples are recorded as *decoded, not read*: the reading of the letter is the court decipherment, doc. 146.

## System fields

- Nomenclator: recorded as absent in the sampled spans. In the eight samples, names and words are spelled out sign by sign (Portugal, turco, Melfi, Andrea, dieta), and no sign stands for a whole word. The rest of the cipher was not transcribed, so a nomenclator elsewhere in the letter is not ruled out.
- Nulls: recorded as present, because García Larragan's March chart marks pointed nulls. In the June samples one dotted mark in the mota span (`DOT?`) is left unassigned; their number is not counted.
- Distinct signs and cipher length stay unknown. The chart is not in this folder, and only eight spans of the June ciphertext are transcribed.

## Transcription doubts

- U4 (doc. 145 image 1, first cipher run position 5) - read: hole; checked: image, decode, transcription; the manuscript witness reads estubiese. The 2-shaped base with raised 4 has no assigned value in the March chart.
- TAU (doc. 145 image 1, first cipher run position 20) - read: hole; checked: image, decode, transcription; its position is between ci and n. The court transcript supports o in context.
- Narrow hooked numeral (doc. 145 image 1, first fully ciphered line, four placements) - read: 5 provisionally; checked: image, decode, transcription; a second session distinguishes it from the crossed 4. Its four outputs agree with the historical clear copy after the graphic correction. This is a correction to deciphering the written numeral.
- Other unmatched forms in the eight spans are explicit question marks or unmapped labels in the two sample files. The witness transcription independently flags doubtful monetary abbreviations and an unread deletion.

## Remaining gaps

The full June ciphertext has five legible images. Its untranscribed signs outside the listed spans cannot be counted or replayed from these files. The historical clear copy covers the communication, with manuscript and scribal differences identified above. The source of the manuscript figures is credited in the links. In this draft, the full witness transcription has one reader, and the separate independent check covers only the first-page cipher samples.
