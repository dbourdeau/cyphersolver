# Reading of Gallio to Dandini, Rome, 4 April 1580 (Modena, Biblioteca Estense, Autografoteca Campori, Giovio, Paolo [misfiled], c. 7r)

Cipher passages stand in `⟦...⟧`; plain Italian phrases written in clear on c. 7r stand outside `⟦...⟧`. Spelling inside `⟦...⟧` follows the cipher letters mechanically (single consonants as enciphered: `fata`, `indrizo`, `lefeto`, `arivo`, `confesore`, `oficio`, `lofesa`, `boti`, `neli`, `colegi`, and `essere le` from `988+ 28 52` = `essere` + `le`, matching `esserle` in the c. 5r decipherment). Four places where the raw figures depart from standard Italian are marked explicitly: `[?seguito]` (L06 encipherer slip `22` `n` for `12` `g`, giving `senuito`), `[?quanto]` (L07 `188+ 44 50` = `quantota`, where the c. 5r clerk wrote `quanto` and added interlinear `se è quanto hora`), and `gener[a] scand[a]lo` (L11 two small ink-corrosion holes eating one two-digit group each). All four are confirmed by the contemporary clerk's decipherment on c. 5r (`contemporary_c5r.txt`).

## Reading

La proposta che V.S. scrive : ⟦essere le fata dal padre giesuita nel negotio di Scotia⟧ intorno il liberar ⟦quello re e stata altre⟧ volte fatta ó simile ó poco diversa per altri ⟦a N.S. ricercandolo di spendere et perche S.S. non⟧ puo et non vuole haver cura de lo ⟦indrizo del impresa et che il denaro sia⟧ realm.te maneggiato si è lassata intendere che ⟦[?seguito] che sara lefeto⟧ satisfarà à la ⟦spesa in quello [?quanto]⟧ che si può aspettare da la benignità ⟦di S.S. et⟧ tuttavia persevera nel med.mo proposito. ⟦scrivendo V.S. che la pratica del re con quella monaca⟧ tuttavia seguita et viene in cognitione de le ⟦genti et gener[a] scand[a]lo⟧ risolve ⟦N.S. che havendone parlato V.S. al arivo di questa al confesore di S.M.ta⟧ come le scrissi à li giorni passati non debba tardar piu à parlarne, ó replicar l'off.o se q.o lo troveranno fatto, parlandogline apertam.te ⟦et per nome di N.S. incaricandogli a farne oficio tale con S.M.ta che⟧ conoschi l'errore ⟦et lofesa che ne fa a dio et se ne astenghi in cosi⟧ fatto proposito potrà V.S. similm.te dirgli ciò che ella intende ⟦de le radunanze di ugonotti in parigi⟧ secondo il segno che se ne sente ⟦la sera con boti di campane⟧ et anco ne stanno publicam.te ⟦neli colegi⟧ acciò possa et debba farne officio ⟦con S.M.ta⟧.

## Notes on cipher quirks

- **L01 leading `9`**: a single stray digit `9` precedes `988+` (`essere`), analogous to the stray leading digit `1` noted in `dandini1580` (R72). Treated as a null/false-start in `key.tsv`.
- **L01 `988+ 28 52`**: `essere` + `le` (`esserle`, elided final `e` of `essere`, matching c. 5r `esserle`).
- **L02 `388+`**: `quello` (`quel re` on c. 5r).
- **L06 `32 18 22 82 26 44 34`**: decodes mechanically to `senuito`; `22` (`n`) is a single-digit encipherer slip for `12` (`g`), confirmed as `seguito` on c. 5r.
- **L07 `188+ 44 50`**: decodes mechanically to `quantota` (`quanto` + `ta`); on c. 5r the contemporary decipherer wrote `in quello quanto` and added interlinear `se è quanto hora`.
- **L09 `388+`**: `quello` used for feminine `quella` (`con quella monaca` on c. 5r).
- **L11 paper holes**: two small ink-corrosion holes destroy one two-digit group each in `gener[a]` and `scand[a]lo`; both letters are confirmed by c. 5r (`et genera scandalo`).
- **L22 closing padding**: `12 36 32 42` = `gpsb`, four nonsense letters after the final `224+` (`S.M.ta`) before the closing virgule `/`, paralleling the four-letter closing pad `dlps` at the end of R73 (`dandini1580r73`).
