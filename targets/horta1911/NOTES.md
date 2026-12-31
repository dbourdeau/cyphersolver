# Telegram from Horta to the Minister of the Interior, 5 August 1911 (catalogue #13146)

Status: **read** by the floor for short texts (strict count: **14 of 15** code groups read as written, 93.3%; one hole in a text of fewer than 40 groups). The third sheet is lost. The 15th group (`48734`) maps literally to *Chemnitz* (p. 222, r. 44), which is geographically wrong after *passageiros destinados*; changing a single digit (`d3`: 7 -> 8) gives `48834` = *Horta* (p. 226, r. 44), the sending port. It is kept strictly as a hole. Sheet 3 of the 3-sheet telegram (continuing after *fazendo* and carrying the signature) is missing from the record.

Key state: **recovered** — the August-September 1911 Interior Ministry page rule for the printed *Diccionario Cryptographico especialmente coordenado para a correspondencia official* (Lisbon, 1890; [Google Books](https://books.google.com/books?id=zNuWr_gIfCoC)).

## The document

- **Archive:** Museu da Presidência da República, Lisbon, `PT/MPR/AAJA/CX257/0039`, [record 132177](https://www.arquivo.museu.presidencia.pt/details?id=132177), [viewer](https://www.arquivo.museu.presidencia.pt/viewer?id=132177&recordType=Description).
- **Files:** sheet 1 = `apaja_cx_257_doc039_002.tif` (FileID `595165`, marked `S 3`), sheet 2 = `apaja_cx_257_doc039_001.tif` (FileID `595166`, marked `3/2`). Handed in at Horta 5 August 1911 at 10:45; received at Lisbon 6 August 1911 at 1:50 a.m.; 143 words (`P.s 143`). The clerk's small `100` before `34623` on sheet 2 marks the 100th word count (matching ~51 address+clear words on sheet 1 and ~47 words before `34623` on sheet 2).
- **Sender:** unsigned on the surviving two sheets (very probably the Civil Governor of Horta). **Addressee:** António José de Almeida, Minister of the Interior, Lisbon.
- **Historical context:** The USRC *Itasca* (former USS *Bancroft*) served as the U.S. Revenue Cutter Service cadet practice/school ship on Atlantic-Mediterranean cruises through September 1911. The SS *Santa Anna* was a French Fabre Line transatlantic steamer on the Marseille-Azores-America route.

## The key (August-September 1911 Interior Ministry rule)

The codebook is the 1890 *Diccionario Cryptographico* (100 rows numbered `00`-`99` per page; words pp. 1-214; two unnumbered divider leaves; places pp. 217-238). The page rule differs from June 1911 (`interior1911`, catalogue `11999`), 1913 (`evora1913`) and the Funchal telegrams of 1905-06 (PR `#5569`), which use the same book with a running page number (found in the review of 31 December 2026).

For a five-digit group `d1 d2 d3 d4 d5`:
- `row = 10 * d5 + d1` (`00`-`99`)
- `d4d3 = 10 * d4 + d3`
- `seq_page = 4 * d4d3 + OFF[d2]`, where `OFF = {1: -38, 3: -37, 7: -36, 9: -35, 2: +69, 4: +70, 6: +71, 8: +72}`
- `printed_page = seq_page` if `seq_page <= 214`, else `seq_page + 2` (skipping the two unnumbered divider leaves before places p. 217).

Notice the clean two-half structure: the four odd `d2` digits `{1, 3, 7, 9}` map `d4d3` to pages `2..109` (`offset = -38..-35`), and the four even `d2` digits `{2, 4, 6, 8}` map `d4d3` to sequential pages `109..236` (`offset = +69..+72`, shifted by `+107`). Digits `0` and `5` do not occur in `d2` (two `d2=5` entries in the earlier `mpr/keys.json` gloss list, `35916` *mostrada* and `95624` *500*, are single-digit misreads of `36916` = p. 147 r. 63 *Mostrado* and `96624` = p. 175 r. 49 *Quinhentos*).

### How it was found and verified

1. Testing the groups directly against PR `#5569` (`funchal1905` codebook, additives `0`, `+11200`, `+14100`: same book, other page numbers) and all other Portuguese key tables in the repo gave zero hits except the three groups already glossed in `research/hunt_2026-12-22/mpr/keys.json` (`interior_aug_sept_1911`: `97829` *devo*, `69824` *dia*, `11723` *des-*).
2. Permutation search across the 122 single-word entries of `interior_aug_sept_1911` immediately exposed `d2d4d3d5d1` (`106/121` raw adjacent pairs in order), proving `row = d5d1` and `page = f(d4, d3, d2)`.
3. Cross-matching `interior_aug_sept_1911` against known 1890 *Diccionario Cryptographico* coordinates from `targets/interior1911/key.tsv` and `targets/evora1913/key.tsv` yielded 14 exact `(word, row=d5d1)` anchors spanning pp. 18-230, uniquely determining `OFF = {1:-38, 3:-37, 7:-36, 9:-35, 2:69, 4:70, 6:71, 8:72}`.
4. Direct visual inspection of Google Books `zNuWr_gIfCoC` scans verified every one of the 15 lookups on record `132177` (plus pre-1911 orthographic checks on `Hespanhol` p. 115 r. 47, `Hontem` p. 116 r. 24, `Kilometro` p. 130 r. 79, `Mostrado` p. 147 r. 63, `Quinhentos` p. 175 r. 49, `Vem` p. 211 r. 72, `Dinheiro` p. 78 r. 56, `Gente` p. 110 r. 59).
5. `control.py` (seed `13146`, deterministic) verifies alphabetical order against 2,000 word-shuffle and 2,000 `OFF`-permutation controls, cross-target exact hits (`13/13` unambiguous; `91515` *gente(?)* in `mpr/keys.json` flagged), and shared `lang/lexicons/pt.json.gz` coverage.

## Transcription doubts

- `87030` (sheet 2) - read: `87030`; checked: image, decode; by the contributor at 2x zoom; an earlier copy (`mpr2`) flagged the last digit as doubtful. At p. 84 r. 08 it decodes to *Embarque*, completing `11723` (*des*) + `87030` (*embarque*) = *desembarque*, decisively confirming `0`.
- `48734` (sheet 2) - read: `48734`; checked: image, decode; clearly written on the Lisbon receiving form, by the contributor. Maps literally to p. 222 r. 44 (*Chemnitz*), which does not fit *passageiros destinados*. Changing one digit (`d3`: 7 -> 8) gives `48834` = p. 226 r. 44 (*Horta*), the port of dispatch. Counted strictly as a hole.

## Remaining gaps

- `48734` - blocker: illegible; as written *Chemnitz*, probably a single-digit slip for `48834` (*Horta*); kept strictly open.
- Missing sheet 3 - blocker: needs-physical-access; record `132177` stops after *fazendo*; neighbouring records `132173`-`132185` were checked and do not contain sheet 3.
