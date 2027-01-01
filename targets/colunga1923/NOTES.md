# Enrique Colunga to Álvaro Obregón, Gobernación 17, 8 November 1923

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

**Read in part.** On 8 November 1923 Enrique Colunga forwarded a question from the Procurador, who lacked a key. Should the Procurador take up an allegation against the garrison commander, or should the War Department refer it to military judicial authorities? Colunga concurs with the official’s preference for the second course. The message reports an allegation. It neither establishes a plot nor names the two officials.

**113/124 firm cipher words.** The 635 pairs give 625 matching letters on the provisional 79 reading. Ten words require repairs, including a supplied *i* in the second *militar*. The eleventh hole is *funcionario*, whose last pair could be 79 or 89. The standard replay reports 114 exact words because it mechanically uses 79. Only 113 are secure. It also separates the i/y difference in *recybido* from other changes. All ten repaired words remain excluded here.

Compare the complaint and replies in [UNM 6695, pp. 38–43](https://econtent.unm.edu/digital/api/collection/fapecft/id/6695/download#page=38), the senators’ no. 1131 in [6696, pp. 37–48](https://econtent.unm.edu/digital/api/collection/fapecft/id/6696/download#page=37) and the denial in [6697, pp. 25–33](https://econtent.unm.edu/digital/api/collection/fapecft/id/6697/download#page=25). They document the controversy without supplying a parallel text.

## Sources and texts

The Fideicomiso Archivos Plutarco Elías Calles y Fernando Torreblanca (FAPECFT) holds the originals. The University of New Mexico Libraries (UNM) and partners digitized them. The copies repeat the same typing. The transcription records each numeric body once with the intervening clear text. Dots between pairs are separators.

- [8575](https://econtent.unm.edu/digital/api/collection/fapecft/id/6697/download#page=10) · FAPECFT, Archivo Fernando Torreblanca, Fondo Álvaro Obregón, inventory 786 (4), fols. 157–162, UNM 6697, PDF pp. 10–15, Gobernación 17 / 679. [Spanish](8575/reading.md) · [English](8575/translation.md) · [Word ledger](8575/words.tsv) · [Strict text](8575/strict.txt)

  PDF SHA-256 `ea80606e79e069f0aa6840583bbc7305774f839db6e2bab6524995586836421f`

In each catalogue directory, `transcription.txt` gives the figures and `decryption.tsv` aligns the unedited key output to each numeric line. The Spanish text marks the cipher spans with ⟦ ⟧. Only whole cipher words supplied by the figures count. In the ledger `[x>y]` replaces x by y, `[>i]` supplies a letter and braces flag a doubtful reading. Each affected word counts as one hole. For texts with holes, `strict.txt` replaces each uncertain cipher word by `[…]`.

## Key recovered from ciphertext-only

The [table](key.tsv) uses four forward A–Z alphabets beginning at 01, 27, 53 and 79. Count 00 after 99. At each pair take its zero-based offset in its row and advance that many letters from the row head, wrapping after Z. The label AMIO lists the heads, with a dash for an unobserved row. It is a description of the shifts. No historical keyword is inferred.

The heads are A, M, I and O. For example `16 32 59 03 21 62 71 04 15 82` gives *Procurador*. The two sheets separately select AMIO among 456,976 settings on 431 and 204 pairs. The break falls inside run 6, seven signs before *por medio de*. Replacing the last 79 with 89 preserves the winning table. These are retrospective checks. They cannot resolve the overstrike.

Gemini searched the row shifts with Spanish letter scores trained on Mariano José de Larra. The internal check used a separate implementation and Cyphersolver’s `es-modern` model. [fit.py](fit.py) reproduces the latter search with NumPy. It uses four consecutive letters at a time, restarting at clear spans and masked signs. It reads only the numeric rows. Spanish word breaks, clear text and printed parallels play no part in scoring.

## Transcription doubts

- El/En (sheet 1, clear words before run 2) - read: E[l/n], checked: image, decode, transcription. Page 10 appears to show *El*. The syntax suggests *En*. The reading marks this uncertainty and retains the clear *se sirvió decirme*.
- 26 (sheet 1, line 9) - read: 26, checked: image, decode, transcription. The darker final 6 yields *z* in *ejerza*.
- 09 (sheet 1, line 15) - read: 09, checked: image, decode, transcription. Low zero before 9, giving *i* in *Procuraduría*.
- 69 (sheet 1, line 16) - read: 69, checked: image, decode, transcription. A circle on p. 10 surrounds the pair giving *y* in *recybido*. Neither its author nor its purpose is known.
- 58 (sheet 1, line 21) - read: 58, checked: image, decode, transcription. A darker 8 gives *n* in *con*.
- 45 (sheet 2, line 6) - read: 45, checked: image, decode, transcription. The dark final 5 gives *e* at the end of *procedende*. The preceding 74 still gives *d*.
- 79/89 (sheet 2, last pair) - read: 79?, checked: image, decode, transcription. Overlapping strokes permit *o* or *y*. The transcription and literal output use 79 provisionally. Context favors *funcionario*, which remains a hole.

## Remaining gaps

The run and pair indices below are one-based. A slip with no parallel requires another office copy or an original draft. The repeated impressions cannot establish the intended correction or where an error arose.

- 8575 run 1, pairs 13–20, justscia → Just[s>i]cia - blocker: needs-physical-access. No independent copy settles this repair.
- 8575 run 2, pairs 12–18, seroret → se[r>ñ]ore[t>s] - blocker: needs-physical-access. No independent copy settles this repair.
- 8575 run 2, pairs 19–27, diputatos → diputa[t>d]os - blocker: needs-physical-access. No independent copy settles this repair.
- 8575 run 2, pairs 100–108, funciqnes → funci[q>o]nes - blocker: needs-physical-access. No independent copy settles this repair.
- 8575 run 3, pairs 121–128, recybido → rec[y>i]bido - blocker: needs-physical-access. No independent copy settles this repair.
- 8575 run 5, pairs 3–4, mm → m[m>e] - blocker: needs-physical-access. No independent copy settles this repair.
- 8575 run 5, pairs 5–9, avqco → av[q>o]co - blocker: needs-physical-access. No independent copy settles this repair.
- 8575 run 6, pairs 23–29, miliuar → mili[u>t]ar - blocker: needs-physical-access. No independent copy settles this repair.
- 8575 run 7, pairs 54–59, miltar → mil[>i]tar - blocker: needs-physical-access. No independent copy settles this repair.
- 8575 run 8, pairs 28–37, procedende → proceden[d>t]e - blocker: needs-physical-access. No independent copy settles this repair.
- 8575 run 10, pairs 34–44, funcionari[o/y] → funcionari{o} - blocker: illegible. The overstrike could be 79 or 89.

## Escalation

- [x] siblings — Compared the two-sheet sets beginning on pp. 10, 12 and 14. The neighboring Breceda and Montes messages and the later denial do not reproduce this wire.
- [x] clear-pages — Screened UNM 6695–6697. Pani and Torreblanca messages have glosses or clear copies in adjoining files. None supplies this text.
- [x] known-keys — Checked earlier Mexican tables and the limits of UNM 7272 p. 3 and Clave Enrique. The Serrano wire [5510](../obregon1923/NOTES.md) uses alphabetic substitution.
- [x] print — No matching edition was located. A separate draft in the Interior Ministry or Procurador’s files could settle the proposed repairs. Those papers have not been physically examined. See [the search record](PRIOR_ART.md).
- [x] key-rebuild — All combinations of four heads, including a refit on each sheet.
- [x] retry — Rechecked the images and replayed every group against the table. The final overstrike and ten repaired words remain uncertain.

## Reproduction

Run from the repository root with Python 3.10 or later. The model loader can fetch the registered corpus on first use. Validation uses every pair in order, including those in damaged words, with the literal value before editorial changes.

```sh
python targets/colunga1923/fit.py
python targets/colunga1923/replay.py
python docs/_replay.py colunga1923 --check
python docs/_validate.py colunga1923
```

## Credit and AI disclosure

Daniel Bourdeau with Codex identified the sources in [#2206](https://github.com/dbourdeau/cyphersolver/pull/2206). Prabal Gupta and impossiblebearclaw established earlier examples of this family in Mexican telegrams. Craig Vander Galien directed the work and reviewed the reading. Google Gemini transcribed the images and recovered the key. OpenAI Codex reviewed the figures, key and reading internally and prepared the edition and translation. The model review is internal. The maintainer assigns the reading grade.
