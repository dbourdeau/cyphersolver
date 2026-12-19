# A messenger overdue in Nayarit, 3 March 1924

**Credit and verification.** [fauxnatty](https://github.com/fauxnatty), AI-assisted by OpenAI Codex, checked the names in `source/named-key.png` and the five flagged scan crops in the research README by eye. Those crops cover the initials and surname, month expression, messenger, place and abbreviation, and the faint verb on line 4. The remaining bulk transcription and archive screening were AI-assisted. This visual check covers only those details. A full human transcription and a sentence-level reading review remain outstanding. The scans and local research README are excluded from this contribution.

**Status: read in part.** Key recovered from ciphertext-only. CypherSolver [10816](https://cyphersolver.com/solve/10816.html). One message, with a second transmission now identified. The proposed reading follows the message to its end. Its wording still needs 27 letter changes in 21 of 67 encrypted words.

Roberto Hernández Fernández, signing as assistant for the communities of Nayarit, relays a request to General Plutarco Elías Calles at Torreón. A man sent to report local conditions and seek instructions has had time to return. His principal has heard nothing of him or of the orders he asked for. The principal now wants an answer. The form gives **3 March** at Tepic and the **8 March 1924** stamp of the Torreón office. The interval is real on the page. Its cause is unknown.

**Follow-up.** [A separate file, the reply and fixed-key comparisons](WITNESSES.md) document a second transmission at Mexico City. On 5 March Hernández identified **J. M. Terán and Samuel Yúdico** as the holders of the key. Calles’s office said that it lacked it. The service exchange supplies no decryption. The two forms share a message, so only the original Torreón sheet is scored.

## Witness and texts

FAPECFT, Archivo Plutarco Elías Calles, [El Colegio de México, MX CM_CFCE_0020_3430](https://repositorio.colmex.mx/concern/archival_documents/ht24wp44m?locale=es), [persistent record](https://hdl.handle.net/20.500.11986/COLMEX/10042912), [PDF](https://repositorio.colmex.mx/downloads/p2677087g?locale=es). The 10,344,559-byte PDF has SHA-256 `bc4eb9f4c33ca83ca1748f20d30073044c0494c15aeb75188c0881f1d1a540aa`. Its front image is 6120 × 4807 pixels. Page 2 is a labeled cover bearing 72. [UNM 3520, identifier 2708](https://econtent.unm.edu/digital/api/collection/calles/id/3520/download) duplicates the scan, including the folds, marks and diagonal overlay. It supplies no independent copy. The archive credits FAPECFT and indicates CC BY-NC-ND 4.0. Only links to scans belong in the contribution.

* [Diplomatic record](diplomatic.txt) and [seven-line transcription](transcription.txt). The latter gives a single working letter in every cell. See the register below for choices.
* [Key](key.tsv), [unedited output](decryption.txt), [reading in Spanish](reading.md) and [English translation](english.txt).
* [Each altered word](replay.tsv) and [each altered letter](edits.tsv). Coordinates start at 1, count spaces and the dash, and restart on each cipher line. The reading folds accents and ñ for comparison, with no i/j or u/v merger in verify.py.

## The break

The final transcription has 340 letters in 24 forms, with IC 0.0678293. C and M occur 47 and 38 times. AMOM and YV occur three times each. The ending DCI occurs four times and CDUC three times, including the group with a dash. The short units initially invited FC = de and YV = un, which fail across the page. PYC = que and AMOM = para work together. With OYCZSGC = ruegole and OCGMUKTS = relativo, the repeated M YV can be read as a Ud. FC is me, VC is de. Placing cipher values in ordinary alphabetic order exposes the keyboard.

~~~text
ordinary    ABCDEFGHIJKLMNOPQRSTUVWXYZ
encrypted   MNBVCXZLKJHGFDSAPOIUYTREWQ
~~~

Read the letter keys from bottom right to top left, omitting punctuation. This gives a single fixed substitution. No distinct Ñ is needed for SEÑOR, and the letters of the LL in CALLE each take G. The proposed CH in Chavarría takes two signs. Accents are editorial. This reconstructs the rule. No surviving table, particular machine, code name or general official practice is claimed. The 22 cipher forms with at least one unchanged occurrence support their assignments to varying degrees. H and Q are absent. E and R would give x and w by the rule, yet none of their five positions support those values in the edited Spanish. Treat those four mappings as predictions of the layout.

**Retrospective reconstruction.** Only the first six groups of line 5 are used in [recover.py](recover.py). In the project Spanish lexicon, IYXKBKCDUC has two pattern matches, *manifieste* and *suficiente*. Enforcing a single injective substitution on all six groups leaves one phrase, **obrar sabiendo pasado tiempo suficiente para**. The 39 letters give 15 assignments, `MNBVCX..K...FDSA.OIUY.....`. Of 52 rotations of A–Z or Z–A and 48 orders and directions of the three QWERTY rows, only the reversed keyboard fits. It gives the deposited mechanical output on the other 301 letters as well. This exercise was designed after the entire message was visible. It is neither a blind prediction nor a registered holdout. The 100 alternatives are a defined comparison set, not all possible substitutions.

## How much reads

| Quantity | Result |
|---|---:|
| Cipher positions assigned and re-enciphered | 340/340 |
| Letters unchanged against the proposed Spanish | 313/340 (92.1%) |
| Letters changed by the editors | 27 |
| Words unchanged after folding and joining | 46/67 (68.7%) |
| Further words repaired with a strong contextual reading | 15 |
| Name repairs supported by the March reply or exact repetition | 2 |
| Further words with explicit conjecture marks | 4 |
| Blank word slots / unmarked alterations | 0 / 0 |

All 21 changed words remain marked. The four question marks identify the least secure restorations. The exact counts compare two recorded strings. They cannot establish the lost sender's wording. In particular, re-enciphering proves the transcription-to-output calculation only. The project's word measure counts all 21 bracketed words as holes. There is no claim to a 95% reading. The ordinary Spanish sense is more continuous than the exact word count suggests.

**Statistical test (17 Dec 2026, write-up).** `python docs/_validate.py tepic1924` on `validation.tsv` (each of the 340 cipher letters paired with its key output, es-modern, order 4): the key output scores -3.037 per letter, random keys of the same structure -7.786 (z 7.4), a key annealed onto the shuffled ciphertext at best -4.343 (z 16.2). Verdict: pass. The test scores the mechanical output, not the 21 emended words.

There are 70 whitespace groups. One is 13. Join VSFYOK BMON as one damaged word and KDZSO / FC across the line break as another. Neither join has a printed dash. The sole internal dash in IKZY-KCDUC already falls inside a group. These operations leave 67 encrypted words. The apparent header figure 86 can be obtained with 6 addressee words, 70 body groups, 42 and 10 clear closing words, counting the line wrap as one word instead of two. That arithmetic is consistent with a service count, though other counting choices exist and the service fields are faded.

## Reading decisions

In reading.md double brackets ⟦ ⟧ delimit the encrypted words. The numbers and closing are in clear. Square brackets mark every corrected word. For Te[r]án and Jim[e]nes they isolate the exact repaired letter. A whole bracketed capitalized name can be missed by the upstream hole counter. A question mark flags conjectural identification or expansion. Accents, punctuation, case, ñ for n, quotation boundaries, removal of the internal dash and the two word joins are editorial.

* The clear follow-up names J. M. Terán. UCIMD is kept as TESAN in the unedited output.
* The repeated surname JKFCDCI reads JIMENES without repair. It constrains JKFEDCI independently of the proposed first name. The surname is retained as Jimenes in the Spanish reading. Its documented candidate spells it Jiménez in modern cataloguing.
* The figures have no letter substitutions. FECHA 13 PPMD MES supports a day. The expansion of the damaged abbreviation to *ppdo.*, próximo pasado, would give 13 February. Compare the [abbreviation list in First Spanish Book](https://upload.wikimedia.org/wikipedia/commons/f/f7/First_Spanish_book_%28IA_firstspanishbook00robe%29.pdf#page=216). CALLE DURANGO runs exactly into the clear 42 on the next line. It reads as a street address without a city. The earlier DUG after the proposed town is separately interpreted as Dur., possibly intended Dgo.
* The least literal stretch is PELEGWAGO DOMURI CARB. The reading *telégrafo comunicara* changes three letters in each word. It fits both the syntax and the documented route. *Comunicar[a]* also fits the following *a Ud.* better than an infinitive with a surplus letter. Keep the telegram's awkward switch to *y pedirle*, and *sabiendo pasado*, in the reading. A smoother version might supply *que ha* or use *habiendo*, but the visible S in *sabiendo* is well supported as plaintext by cipher I.
* Eight of the 27 discrepant signs equal the proposed clear letter itself. All three printed E's sit where the sentence wants e, and both R's where it wants r. Some letters may have passed through in clear. Adjacent-key confusions, notably X/Z and B/V, are possible too. The two forms of *órdenes* have single defects at different positions, each preserving the letter lost in the other. The intended reading is supported by their combination. No exceptions were built into the key. Even the two forms together cannot allocate errors among encipherer, operator, clerk and modern reader.

## Historical checks

[Jiménez and Salazar, 7 December 1923, and reply, 17 December, UNM 3755, pp. 1–2](https://econtent.unm.edu/digital/api/collection/calles/id/3755/download) link Basilio Jiménez of Nayarit's Agrarian Party directly to Calles. His letter offers armed support for Calles's candidacy and asks for military supplies. The reply acknowledges the offer. His name differs from BARILIO by one letter. The evidence is for the identification, not the trip.

[Zárate, circular 611, Colmex 1445, p. 1](https://repositorio.colmex.mx/downloads/kk91fq35h?locale=es#page=1) orders suspension of service at Tepic. The date 8 December 1924 appears corrected to 1923, the year on the adjacent circular. On [15 February 1924, Colmex 4980, pp. 13–15](https://repositorio.colmex.mx/downloads/0c483p11f?locale=es#page=15), Calles circulated Obregón's previous-day report that communications with western Mexico had been restored following operations from Tepic to La Quemada. This is evidence of disruption, without fixing which office was open on the 13th.

[Sebastián Cuevas to Calles, UNM 2425, p. 1](https://econtent.unm.edu/digital/api/collection/calles/id/2425/download#page=1) uses the route Tepic via Chavarría, Durango, to Torreón and records deposit at the Chavarría office. Cuevas describes agrarian fighting in support of Obregón and reports shots fired at José Terán at Hacienda Tetitlán. [Calles to Cuevas, UNM 1530, pp. 1–2](https://econtent.unm.edu/digital/api/collection/calles/id/1530/download#page=1), dated 19 February 1924, acknowledges the previous day's information by the reverse route. The pair strongly dates the first telegram to 18 February. Both and the March sheet appear marked *Nay 17*. A filing mark alone cannot establish a common operation.

These records support two separate one-letter repairs, TESAN to Terán and CHAEARRIA to Chavarría. The principal’s initials JM are clear and the surname is now supported by the same sender’s March 5 reply. José María Terán, a [former municipal president of Tepic](https://cea.nayarit.gob.mx/Descargas/transparencia/convocatorias/files/787_da41bf_TERMINO_019-18.pdf#page=16), is a candidate. Cuevas gives no middle initial. No document found proves the full identification, places Jiménez at the office or shows what instructions were sought. The March message itself names no battle, candidate, faction or appointment. It adds a specific inquiry about a missing communication in the rebellion period. The February pair is in clear, so it tests the historical interpretation only. The subsequent discovery of file 3752 is discussed in [WITNESSES.md](WITNESSES.md).

## Transcription doubts

The lead made a rough pass before reading B's text. B worked from the same scan and brief in a separate AI context and then exchanged hypotheses with the lead. Neither was a human check. The subsequent comparison used the key, both transcripts, enlarged impressions and the nearest other cells in R, G and B. Scores are normalized correlations, not probabilities. The archive watermark remains in the source.

- I and M (1.14, 1.26) - read: I M, checked: image, decode, transcription. Heavy possible overstrike on I, faint M with a trailing mark. B agreed. At 1.25 the sign is I, close to 5.7 (0.94 red), not the O needed for Terán.
- M/N and worn capitals (1.3–7, 1.15, 1.32–34, 1.44–47) - read: BMOZM, C, M space M, ZY-K, checked: image, decode, transcription. B corrected N at 1.7. The two faint M's finish DIGA and start A UD. The dash is strong.
- X and L (2.1, 2.4) - read: X L, checked: image, decode, transcription. Red rule crosses the first character. B tried Y and K at 2.1 and I at 2.4. The red plane favors X narrowly, and XCBLM gives FECHA. L resembles 3.2 and 4.46. AAFV is legible, even though PPMD is problematic.
- BSFAMBDOS and NMOKGKS (2.25–41) - read: M at 29, space at 34, NM at 35–36, O at 37 and K at 40, checked: image, decode, transcription. B initially IT and M at 35–36 and 40. NM is partly obscured. Red-plane neighbors for 35 and 36 have N and M. O at 37, not I, gives BARILIO. The contiguous first draft at this point was mis-spaced.
- E (2.46, 4.52, 7.30) - read: E E E, checked: image, decode, transcription. Squared stems, middle bars and mutual matches in red favor E over B or C. All three x's remain in the literal file.
- B and L (3.1–2) - read: BL, checked: image, decode, transcription. B's first pass LL. The faint first bowl resembles B at 3.45 and 2.3 (0.93 and 0.92 in red). Second letter like L in FECHA. 3.4 matches C at 6.25 (0.95). Keep CHAEARRIA.
- R (3.33 and 6.41) - read: R R, checked: image, decode, transcription. Right legs and mutual resemblance favor R, with D a competitor at 6.41. At 3.48 the last letter is N, not the M needed for *comunicara*.
- M, I and L (4.13, 4.26, 4.46) - read: M I L, checked: image, decode, transcription. B initially Y at 26, later I. At 46 B tried L/I/D. L resembles 2.4 in every channel, 0.88 red. The other transmission also has L, clearly printed in ACVKOLC. Preserve PEDIRHE.
- X and G (5.32, 5.57) - read: X G, checked: image, decode, transcription. Crossed strokes favor X over first-pass Y. G has a rightward spur. The U at 55 gives VTELVA, left uncorrected in the output.
- M (6.21 and 6.37) - read: M M, checked: image, decode, transcription. The diagonal overlay at 21 suggests V at first. Its nearest examples are M. A very pale middle letter at 37 in GMI gives LAS.
- F, O and B (7.29, 7.35, 7.43) - read: F O B, checked: image, decode, transcription. Crossbar, closed oval and faint bowls respectively. B's first pass had C and L at 35 and 43. These changes restore SOBRE and PARTICULAR.
- Other faint forms (3.3,5,16,31 / 4.7,16,58 / 5.4,8,35 / 7.46,58) - read: MMMC / MKM / MMK / MM, checked: image, decode, transcription. Fixed pitch separates narrow or broken M's from N and K from H. B's revised readings agree. Outside the body the header and cursive alternatives remain in diplomatic.txt.

## Remaining gaps

- Words 5 and 17 - blocker: illegible. Both need a letter changed. The reply on 5 March names J. M. Terán. Word 44 supplies JIMENES exactly. Neither repair is a direct match in its first occurrence. Garbled in transmission: the Mexico City copy repeats every one of the 27 defects, so there is no independent witness.
- Words 12, 16 and 19–20 - blocker: illegible. The expansion of PPMD, the given name Basilio, the precise place and the intended abbreviation remain unconfirmed. A sending draft, dated report or specific reply could settle them. Garbled in transmission: the Mexico City copy repeats every one of the 27 defects, so there is no independent witness.
- Words 14–15, 18, 23–25, 28, 31–32, 35–36, 45, 49, 55 and 63 - blocker: illegible. No original encipherment sheet or parallel clear text explains the departures from the rule. All 15 repairs are in edits.tsv. Garbled in transmission: the Mexico City copy repeats every one of the 27 defects, so there is no independent witness.
- Worn impressions, chiefly 1.26, 2.1, 2.35–36, 3.1, 4.46 and 6.21 - blocker: illegible. Best readings are given above. A different photograph or original sheet would help.
- H/Q absent and E/R exceptional - blocker: no-key-material. The second transmission repeats the text. A different cryptogram from this group could test the four rule-only values. None located.

## Escalation

- [x] siblings — Both pages, UNM duplicate, Calles material indexed under Tepic, Nayarit, Cuevas, Jiménez, Terán and Hernández. File 3752, pp. 17–20, adds another transmission and a clear service exchange. Yúdico’s file and the separate telegrams in WITNESSES.md supply no independent second message under this alphabet.
- [x] clear-pages — The cover and annotations give no plaintext. The clear February exchange is separately signed. The 5 March reply names the holders of the key.
- [x] known-keys — No same-system key located. Earlier numeric Calles traffic has a different sign inventory. In the [Obregón 1923 telegram](https://cyphersolver.com/obregon1923.html) all 20 published signs disagree with this layout. Applying our rule unchanged to its 139 letters starts NJIGVBEGJI instead of PERMITOMER.
- [x] print — Searched the shelfmark, names, route, ciphertext fragments and date in scholarly, press and public indexes. No prior reading located. The newspaper search is incomplete.
- [x] key-rebuild — Reconstructed the substitution, tested the line-5 dictionary solution and compared keyboard orders and shifts.
- [x] retry — Rechecked every departure, compared repeated forms and matched uncertain type. File 3752 supports several faint signs, including L at 4.46. Attribution of individual slips remains open.

## Reproduce

From this directory run `python3 -B verify.py` for paired lines, frequencies, counts, an exact round trip and the edit audit. `python3 -B replay.py` prints just the mechanical text. `python3 -B recover.py /path/to/lang/lexicons/es.json.gz` reruns the line-5 derivation using [the pinned project lexicon](https://github.com/dbourdeau/cyphersolver/blob/9c29b1df573d80abf3545365ce30b4f8d7169dba/lang/lexicons/es.json.gz), SHA-256 `0c49f0d49d93f8531fef0ea5f32419e302a3a1fecb196735f108588c3d1368df`. For the optional image check use `python3 collate.py /path/to/3430.pdf` with Poppler, NumPy and Pillow.

From the project root run `python3 docs/_replay.py tepic1924 --check`, `python3 docs/_check_profile.py tepic1924` and `python3 docs/_check_reading.py tepic1924`. From the target directory run `python3 -B witnesses.py` to compare the two forms and other telegrams. The contribution has no independent reading grade yet.
