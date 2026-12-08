# BnF Hébreu 882 and Hébreu 881: French and Latin written in a Hebrew-derived letter alphabet (c. 1600)

Status: read in part (Hébreu 882 p. 1, lines 1-17, and Hébreu 881 p. 33, lines 1-5; sign table of 22 values; the rest of both volumes not transcribed). Next step: transcribe further pages with key.tsv and settle the rare signs.

**Not a cipher in the strong sense.** Both volumes are written in a secret alphabet: French (882) and Latin (881)
are spelt letter for letter in signs taken from Hebrew letters, from left to right. The alphabet is the whole key.
**The script was already read by H. Zotenberg in his 1866 catalogue, who quotes the incipits** of both texts in
clear and names their languages. What this folder adds is the sign table, a sign-by-sign transcription and reading
of the first lines of each text, and the identification of 882 as an alchemical treatise.

## Documents

Images: Gallica, Source gallica.bnf.fr / BnF. None are committed here.

- **Hébreu 882**: [ark:/12148/btv1b10546350j](https://gallica.bnf.fr/ark:/12148/btv1b10546350j) (267 views);
  page 1 = [view f6](https://gallica.bnf.fr/ark:/12148/btv1b10546350j/f6.item). Parchment binding; old notes
  "St mart.", "fond saint-martin des champs, N° 105" (provenance: abbey of Saint-Martin-des-Champs). About 246
  written pages (view f258 is numbered 246), all in the sign alphabet, with marginal notes in the same signs,
  signs such as +, Σ, ≡, Arabic numerals and apothecary weight signs, as expected in alchemical recipes.
  BnF notice: [cc12424k](https://archivesetmanuscrits.bnf.fr/ark:/12148/cc12424k).
- **Hébreu 881**: [ark:/12148/btv1b10550794r](https://gallica.bnf.fr/ark:/12148/btv1b10550794r) (91 views);
  page 33 = [view f38](https://gallica.bnf.fr/ark:/12148/btv1b10550794r/f38.item). Pp. 1-32 are in clear: the
  *Sefer Yetsirah* in Hebrew with a Latin version, and Latin commentaries ("Finis et Deo sit gloria", p. 32). The
  sign text begins on p. 33 ("Arcanum sacrorum cabal."), alternates with longer and longer Hebrew passages in clear
  (view f50: a conjuration with the 72 names of angels), and runs on to a second pagination 1-24 (views f51-f79).
  BnF notice: [cc12423b](https://archivesetmanuscrits.bnf.fr/ark:/12148/cc12423b).

## The script (key.tsv)

- Most signs are Hebrew letters keeping their sound: shin = s, lamed = l, nun = n, tav = t, mem = m, bet = b,
  gimel = g, dalet = d, pe = p, qof = q, kaf = c. Vowels are written as full signs, as in Yiddish spelling
  (ayin = e, vav = u/v), or with altered vowel marks (vav with an accent = o, two dots = i, a stroke = e, a T = a).
  A barred shin stands for "st" and a pointed V for "ai".
- **Direction: left to right**, with European punctuation and line-end hyphens. The Hebrew in clear in 881 is
  written right to left in the normal way. A first reading of 881 taken right to left was an artefact of the
  bidirectional display of Hebrew letters; word crops settle it. The transcriptions therefore use Latin letter
  codes only.
- One alphabet for both volumes, monoalphabetic. The second e, second l, "ai" and "st" are variants, not
  deliberate homophones.
- Not met in the passages read: h (sure), x, y, z, k, a j distinct from i. No separate capitals.

## How the values were found

Frequencies of 882 p. 1 (304 signs) fit French (e about 18 %, then s, i, r, a, u, n; final -e and -s). The run
`DV ST P:VRR- DVW WTGVW` was taken as *de la pierre des sages*, which gave d, e, l, a, p, i, r, s, g; the short words
(la, de, ie, ne, ni, et, les, des, par, qui, que, mon) gave the rest. The same table reads 881 p. 33 as Latin
(endings -um, -em; *ad* five times) and was checked by direct reading on 881 views f75, f77, f79 and at the end of
882. Zotenberg's incipits were seen only after this (see Prior work).

## What is read

- **Hébreu 882 p. 1** (`reading_882_p001.md`, `translation_882_p001.md`): "A [?Iersando]. Préface du livre. Mon
  fils, ie vous escris sans ambiguïté la pratiq[ue] de la pierre des sages, qui contie[n]t les plus belles
  cognoissances de la nature..." An alchemical preface: a father to his son, on the stone of the sages and "our
  first matter". 74 words, 62 unmarked.
- **Hébreu 881 p. 33, lines 1-5** (`reading_881_p033.md`, `translation_881_p033.md`): "Arcanum s[a]crorum
  cabal[ae]. Operare in loco ad orientem [?sito], versa facie ad occidentem. Ad [?hoc] sis sanctus, vel ad minus
  בעל תשובה [?n.] penitens, et iam ad [...]". The opening of a ritual. 26 cipher words, 20 unmarked.

Each passage has its transcription (letter codes), the unedited decryption and the reading. Marks: `[x]` supplied
by the reader, `[?word]` probable, `[...]` unread. The transcriptions and readings were made by an AI agent
(Claude Fable 5.2) from the Gallica images and have not been checked by a person. The `reading_review` blocks are
the author's preliminary ones and are to be replaced by the maintainer's.

## Prior work

- **H. Zotenberg, *Catalogues des manuscrits hébreux et samaritains de la Bibliothèque impériale* (Paris, 1866),
  nos. 881, 882, 1294.** Quoted from the OCR of the archive.org copy (`manuscritsorien00bibl`), to be checked
  against the page image:
  - no. 881, 5° (p. 33): "Arcanum sacrorum cabal.", beginning "Operare in loco ad orientem sito versa facie ad
    occidentem..."; "Ce traité est écrit en langue latine et en caractères cryptographiques." Zotenberg ascribes
    the pieces of the volume to a monk of Saint-Martin-des-Champs living after Guillaume Postel.
  - no. 882: "A Iersando... Mon fils, je vous escris sans ambiguité la pratique de la pierre des sages, qui
    contient les plus belles connaissances de la nature..."; "Ce traité cabalistique, appartenant sans doute au
    même auteur que les traités contenus dans le n° précédent, est écrit en français et en caractères
    cryptographiques."
  - So Zotenberg read the script, at least for the incipits. No sign table, transcription or translation of
    either text was found in print or online.
- **BnF notices** (Archives et manuscrits, read 7 Dec 2026). They repeat Zotenberg's incipits, and they disagree with
  him in places:
  - 881: "Guillaume Postel. Recueil d'œuvres diverses", c. 1600, "écriture cryptographique".
  - 882: "Traité de kabbale chrétienne", **18th century**, "en français ? en caractères cryptographiques".
  - Points of disagreement:
    - date: the 882 notice gives the 18th century, while Zotenberg gives the same hand and author as 881, which
      the BnF dates c. 1600;
    - language: the notice queries French, which Zotenberg states and the reading confirms;
    - contents: both catalogues call 882 cabbalistic, while its first page is alchemical.
- **Author.** The BnF notice of 881 reports a signature in Hebrew, כיפס מסלע לבן ("Peter of the White Rock"). It
  cites G. Vajda's identification of the signer with Pierre d'Aulberoche and judges that identification
  improbable. The signature was not located on the views examined here; nothing is claimed about the author.
- Repository: neither shelfmark is in `catalogue.json`, `research/leads.json`, the solved ledgers or DECODE.
  `research/sweep_2026-11_arabic/README.md` notes Hébreu 881 (BnF Archives et manuscrits pass of 6 Nov 2026) as
  out of range for that sweep.
- **Not consulted**:
  - the page image of Zotenberg's catalogue (only the OCR was read);
  - G. Vajda (the source of his identification is not cited by the BnF);
  - C. Sirat;
  - the literature on Postel's circle (F. Secret, *Les Kabbalistes chrétiens de la Renaissance*, and his notes on
    Postel);
  - the Ktiv catalogue (microfilm IMHM F 23086).

  A study of the script may exist there, so this folder makes no claim of a first transcription.
- **Related manuscript, not seen**: Zotenberg no. 1294 (formerly Supplément 153, Saint-Martin-des-Champs 105
  bis), described as written in the same hand and the same signs (Latin), including a list of Postel's works.

## Transcription doubts

- `?` in *choses* (882 p. 1 l. 8): read h; checked: image, decode. One occurrence, unresolved.
- `M`/`K` (both volumes): read by the sense where they are confused (881 p. 33 l. 2 `MO` read *[?to]* of *sito*);
  checked: image, decode, Zotenberg's incipit (OCR). Shapes not yet separated.
- `DANRE` (882 p. 1 l. 12): read none (decodes `dainre`, no word); checked: image, decode. Unresolved.
- `?` in the title (882 p. 1 l. 1): read d (*A Iersando*); checked: image, decode, Zotenberg's incipit (OCR).
- `A`, pointed V (882 p. 1 l. 8, 17): read *ai*; checked: decode (dirai, apprendrai). Two occurrences.
- `H` (881 p. 33 l. 4): read h (*hoc*); checked: image, decode. One occurrence.
- `·N·` (881 p. 33 l. 5): abbreviation between the Hebrew *baʿal teshuvah* and its gloss *penitens*; not resolved.
- Right margin of 882 p. 1 (level with l. 15), 5-7 signs beginning `DRVICW`: not transcribed.

## Remaining gaps

- The rest of both volumes: about 245 pages of 882, and the sign text of 881 from p. 33 l. 6 (with the second
  pagination 1-24). This is transcription work with key.tsv, not cryptanalysis.
- Rare signs: h, x, y, z, and the doubts listed above.
- Zotenberg's quotations to be checked on the page image; Vajda, Sirat and Secret to be consulted.

## Files

- `key.tsv`: sign table (code, shape, probable Hebrew model, value, status, evidence).
- `transcription_882_p001.txt`, `decryption_882_p001.txt`, `reading_882_p001.md`, `translation_882_p001.md`.
- `transcription_881_p033.txt`, `decryption_881_p033.txt`, `reading_881_p033.md`, `translation_881_p033.md`.
