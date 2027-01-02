# Pesqueira to Carranza, 27 April 1914 · catalogue 4202

Status: read in part. Both sheets of the telegram read as running Spanish: 46 of 64 cipher words across the whole telegram (71.9%, 18 holes: 25 of 39 cipher words on sheet 1 and 21 of 25 on sheet 2). The Museo Soumaya magazine caption prints the year as 1917, whereas the handwritten header on sheet 1, the place of receipt in Chihuahua, and the events reported in the cipher text establish the date as 27 April 1914.

> He tenido varias ⟦largas [entrevistas] con [Villa] y saco en limpio⟧ que está muy ⟦[alterado]; entre otros⟧ motivos ⟦[se] queja de [que] [usted] sostiene a Chao por encima de él⟧, que [¿quiso?] ⟦[dividirlo] su gente [mandando] cinco [mil]⟧ hombres con ⟦Pablo [González]⟧, y por último el ⟦[telegrama] [que] se [le]⟧ envió relativo a sus ⟦[declaraciones] lo ha excitado⟧ mucho. La gente que ⟦lo rodea lo hace [ver]⟧ como [¿una?] ⟦[amenaza]⟧ la [¿gente?] para esta ⟦[…] para⟧ la que tiene ⟦tremenda [mala] voluntad ya se ha exteriorizado⟧ bastante este Estado ⟦de cosas⟧. Me manifiesta ⟦Villa que llegando a esa pedirá su retiro⟧.

## Witness and date (27 April 1914, printed as 1917 by Museo Soumaya)

The [Museo Soumaya magazine facsimile](https://www.museosoumaya.org/multimedia/2004/2004-12Diciembre/2004-12Diciembre.pdf#page=2) (December 2004, PDF pp. 2–3, printed pp. 1–2) reproduces both sheets of one signed Telégrafos Nacionales form (Modelo C-2): sheet 1 on PDF p. 2 and sheet 2 (marked with a circled 2) on PDF p. 3. The magazine cites the Centro de Estudios de Historia de México, CONDUMEX, Fondo MXV, *Miscelánea de noticias*, and captions the document 27 April 1917. Three things show that the date is **27 April 1914**:

1. **The year on sheet 1.** The form prints `191` and the clerk adds the last figure by hand. It is written in two strokes like the `4` of `4.20` in the box just below, and unlike the `7` of `27` on the same line. The heading reads `Núm. 26 De Juarez el 27 de Ab 1914`.
2. **The place.** The form says `Recibido en Chih` and is addressed to `V. Carranza`. Carranza's office wrote from Chihuahua in April 1914 (Fabela's telegram of 14 April, [*Foreign Relations of the United States, 1914*, document 1388, p. 806](https://history.state.gov/historicaldocuments/frus1914/d1388)).
3. **The content.** Sheet 1 says that somebody complains of support for *Chao* over himself. Carranza had named Manuel Chao governor of Chihuahua to hold Villa back, and Villa took it as a slight (Pedro Siller Vázquez, ["A cien años del primer gobernador constitucionalista de Chihuahua"](https://erevistas.uacj.mx/ojs/index.php/cuadfront/article/download/1823/1604), *Cuadernos Fronterizos*). That this is the Chao of the telegram, and that the man who complains is Villa, is our inference: the name Villa is an open word on sheet 1 and is read on sheet 2.

[Transcription](transcription.txt) and [mechanical decryption](decryption.txt) preserve the physical lines of both sheets. Within `⟦ ⟧` each two-digit pair yields one letter, `?` before a pair flags a faint reading retained on sheet 2, `_` marks an unread digit, and `/` marks a pen stroke or dash on the sheet. In [Spanish](reading.md) and [English](translation.md) square brackets mark every open word.

## Recovery and checks

[fit.py](fit.py) scores all 456,976 four-row cyclic shifts of A–Z (`01–26`, `27–52`, `53–78`, `79–99`) on the first four runs of sheet 2 using Spanish bigram counts from eight readings in `carranza1916`, `castro1916` and `trevino1916`, ranking `EMCA` first and `EMCK` third on sheet 2's upper runs alone (where only `83` and `98` sample row 4).

[sheet1_fit.py](sheet1_fit.py) repeats the exhaustive 456,976-key search and fourth-row test on the 171 undoubted figure pairs of sheet 1 alone, with zero input from sheet 2. On sheet 1 alone, `EMCK` ranks first out of all 456,976 tables. Across all 26 fourth-row shifts (`EMCA`–`EMCZ`) scored with the `es-modern` order-4 character model on sheet 1's undoubted pairs, `K` ranks first and none of 1,000 within-run shuffled texts reaches its score under the best of the 26 shifts. Six letters of row 4 stand on undoubted two-digit figures on sheet 1: `82 → N` (*cinco*), `83 → O` (*cinco*, *Pablo*, and `[mandando]`), `87 → S` (*sostiene*), `88 → T` (the slip `dividirto` for `[dividirlo]`), `98 → D` (`[declaraciones]`), and `99 → E` (*queja*, *gente*, `[le]`). Because each row is a cyclic shift of A–Z, these undoubted occurrences fix row 4 = `K` (`79 = K` through `99 = E`), upgrading row 4 in [key.tsv](key.tsv) from provisional grade `M` to inferred grade `I` and confirming `83 = O`, `98 = D`, and `80 = L` (*rodea*, *voluntad*, *Villa*) on sheet 2.

The transcription of sheet 1 was made by a model that had not opened the key, the folder or the magazine caption; it read `26` and `1914` in the heading. An earlier copy, made by another model that knew the key, is not used here. Both are AI models working for the same contributor, so this is not an outside check.

| Input to docs/_validate.py | Scope | Result |
|---|---|---|
| [conjectures.tsv](conjectures.tsv) | Sheet 2 first-pass guesses, cipher runs concatenated | weak |
| [runs.tsv](runs.tsv) | Sheet 2 first-pass guesses, breaks at clear text | fail |
| [runs_rechecked.tsv](runs_rechecked.tsv) | Sheet 2 recheck, breaks at clear text | pass |
| [validation.tsv](validation.tsv) | Complete telegram (sheets 1 and 2, 300 pairs, 19 incomplete pairs left as `?`) | pass |

`sheet1_fit.py` needs the Spanish text `es-gutenberg` (fetch it with `python -m lang.corpora es-gutenberg`). From the repository root run `python targets/pesqueira1917/sheet1_fit.py`, `python targets/pesqueira1917/replay.py`, `python docs/_replay.py pesqueira1917 --check`, and `python docs/_validate.py pesqueira1917`. Running `python targets/pesqueira1917/fit.py` also requires sibling folders `carranza1916`, `castro1916`, and `trevino1916`.

## Word count

Sheets 1 and 2 form one continuous telegram (`La gente que` at the bottom of sheet 1 continues directly into `⟦lo rodea ...⟧` at the top of sheet 2) and are counted together:

- **Sheet 1 (runs R1–R7, 185 pairs):** **25 of 39 cipher words read (64.1%, 14 holes)**. Four words carry clear period digit slips on the sheet (`[se]` = `VE`, `[dividirlo]` = `DIVIDIRTO`, `[mandando]` = `MANDAVDO`, `[González]` with `29 = O`), one has an unread glare pair (`[entrevistas]`), and nine contain a digit blurred by the magazine halftone or an overlapping deciphering check mark (`[Villa]`, `[alterado]`, `[que]` in line 6, `[usted]`, `[mil]`, `[telegrama]`, `[que]` in line 13, `[le]`, `[declaraciones]`).
- **Sheet 2 (runs R8–R13, 115 pairs):** **21 of 25 cipher words read (84.0%, 4 holes: `[ver]`, `[amenaza]`, `[…]` in R10, `[mala]`)**, with *rodea*, *voluntad*, and *Villa* confirmed by row 4 = `K`.
- **Whole telegram (runs R1–R13, 300 pairs):** **46 of 64 cipher words read (71.9%, 18 holes)**. Because 71.9% is below the 75% read threshold, the telegram remains **read in part**.

## Remaining gaps

Every open word (14 on sheet 1 and 4 on sheet 2) is listed with its signs, mechanical decode, and blocker in [gaps.tsv](gaps.tsv):

- **Period digit slips on sheet 1 (`[se]`, `[dividirlo]`, `[mandando]`, `[González]`):** The surviving figures on sheet 1 clearly decode to `VE`, `DIVIDIRTO`, `MANDAVDO`, and `GONZAL_Z` (`29 = O`); no sending copy is known.
- **Halftone and check-mark losses on sheet 1 (`[entrevistas]`, `[Villa]`, `[alterado]`, `[que]` L6, `[usted]`, `[mil]`, `[telegrama]`, `[que]` L13, `[le]`, `[declaraciones]`):** One or two digits in each word are washed out by glare, broken by the magazine halftone screen, or crossed by contemporary pencil check marks; the original manuscript in CEHM Fondo MXV is not digitized online.
- **Halftone losses and faint figures on sheet 2 (`[ver]`, `[amenaza]`, `[…]` `CONURTHA`, `[mala]`):** Five digits in `[ver]` and `[amenaza]` are lost in the magazine print, eight faint pairs across the printed rule yield `CONURTHA`, and `?39` yields `Y` where `[mala]` needs `M`; the CEHM original is not digitized online.

## Escalation

- [x] siblings - Checked CEHM online catalogue cards (1914 and 1917), Fondo XXI and Fondo MXV searches, and dated Mexican cipher targets. The physical neighbours in Fondo MXV remain undigitized.
- [x] clear-pages - Checked the accompanying December 2004 Museo Soumaya article (pp. 1–3) and the February 2017 reprint (p. 68). Both state that the cipher content was unknown.
- [x] known-keys - Compared the numerical tables from 1914–1920 in other Mexican targets and Prizmic's 2026 CEHM study (1885–1886, 1912–1913, and 1915 weekday tables). None matches `EMCK`.
- [x] print - Checked Spanish historical indexes and the searches recorded in [PRIOR_ART.md](PRIOR_ART.md).
- [x] key-rebuild - Confirmed all four row shifts (`EMCK`) independently from sheet 1's undoubted pairs.
- [x] retry - Transcribed and collated both sheets from native PDF images (`pdfimages -png`). Closing the remaining halftone holes requires consulting the physical sheet in CEHM Fondo MXV.

## Credit and AI disclosure

Craig Vander Galien directed the work. Google Gemini and Anthropic Claude assisted with transcription, shift recovery, internal review, replay, and translation; OpenAI Codex assisted with the earlier sheet 2 review and packaging. All model checks are internal reviews; no outside verification or human sign check is claimed. Credit CEHM-Carso and Museo Soumaya for the published facsimile, Daniel Bourdeau with Codex for catalogue record 4202, Prabal Gupta for the 1915 comparison family (`carranza1915`), and impossiblebearclaw and Craig Vander Galien for the 1916 comparison readings.
