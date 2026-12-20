# Manuscripta.at and ÖNB Vienna catalogue sweep (2026-12-19)

Sweep by fauxnatty's Codex session with gpt-6.3-astra (xhigh) workers. This is the bounded follow-up to the Austrian access probe during the Naples Arianna4View sweep, kept in its own folder because it uses a different portal. Historical catalogue and image discovery. Coverage and duplicate searches used base `10b6e5b`. The lead is unreserved.

## Access and coverage

The 2 November and 8 December coverage notes recorded manuscripta.at 403. The site [now rendered in Chrome](https://manuscripta.at/) and the public Detailsuche search (`https://manuscripta.at/bibliotheken_detailsearch.php`, `Anmerkung (Freitext)`, parameter `anmerkung`) returned HTTP 200 on all tested terms. Searches for open GitHub issues and pull requests naming manuscripta.at and Austria found no overlapping sweep.

| Term | Hits |
| --- | ---: |
| Geheimschrift | 9 |
| Geheimschr | 9 |
| chiffriert | 1 |
| Chiffr | 1 |
| Geheimzeichen | 1 |
| zifra | 16 |
| Chiffre, chiffr*, Ziffernschrift, Geheimschriften, Geheimschr*, geheime Schrift, verschlüsselt, Chiffer, Chiffrat, Kryptograph, Kryptograf, cifra, cifrato, cifrado, Zifferschrift, Chiffrierschrift, Geheimschreibung, ciphra, in zifra, chiffré, déchiffré, Schlüsselbrief, Geheimkorrespondenz | 0 each |
| Czifra (control) | 16 |

29 distinct free-text terms, plus one surname control and one `Geheimschrift` structured checkbox search (7 records, 5 full-digitization flags). One repeated `Geheimschrift` free-text request tested the form. There were 29 distinct records. None was titled as correspondence. The `Czifra` control accounted for the apparent `zifra` hits as surname mentions; sampled rendered records included Innsbruck 71 ID 7652, Göttweig 188 ID 36891 and Wien Schottenstift Cod. 205 ID 28706.

### Records opened or excluded

- Vienna 5278 (ID 13466): divination by a name on f. 27r, Hebrew-script transcriptions elsewhere reported by Loewe, and a distinct letter draft at f. 173v; no catalogue evidence of enciphered diplomatic correspondence. Not image-checked.
- Klosterneuburg Cod. 1246 (ID 283): magic ritual and digital flag; Cod. 1248 (ID 285): magical signs; Cod. 440 (ID 604): undated later writing and no full-image flag. None provided a specific citable diplomatic cipher. No images screened.
- Former Kremsmünster CC 381 / Penn LJS 382, ID 39294, alchemical text ff. 57r–60v, already solved on the project's [Cermann people page](https://cyphersolver.com/people/cermann.html); `git ls-tree HEAD:targets` confirmed `ljs382`. Exact known.py queries for LJS 382 and CC 381 had returned no hits because the target notes are outside the sparse checkout. This was excluded before further image inspection.
- Vienna Cod. 3064 (ID 12052): flagged recipe sections ff. 7r–8v and 93v. The first is read in print (below); the last contains a short open passage. Initial `https://data.onb.ac.at/rec/AL00167918` returned HTTP 403, so that host was stopped. The separate public ÖNB Alma SRU search `Büchsenmeisterbuch` yielded 13 hits and located record AC13951474, viewer 131ABDAF and the [IIIF manifest](https://api.onb.ac.at/iiif/presentation/v3/manifest/131ABDAF) (HTTP 200). No attempt to pass a gate was made.

## Image-confirmed candidate

**Österreichische Nationalbibliothek, Wien, Cod. 3064 [Philos. 145], f. 93v.** The 15th-century anonymous manuscript is commonly catalogued as *Büchsenbuch / Büchsenmeisterbuch*. The folio is a separate later-hand addition on a purported protective recipe. It is not individually dated. Menhardt 1961 p. 853 dates the manuscript around 1430; Leng, as cited in KdiH, places it around 1440. The year 1440 in the row is a manuscript-context sort estimate, not the date of the addition.

A worker opened the [native image](https://api.onb.ac.at/iiif/image/v3/131ABDAF/uk4nGb4ngFZdq3d3/full/max/0/default.jpg) (canvas 194/206, actual 3431×4991 px), and zoomed to inspect the top at native size. Three lines of German script contain a few alphabetic coded words interspersed with ordinary text. No marginal or interlinear decipherment was visible. The remainder is blank except for the modern pencil folio label 93v. A second reader inspected the full [1800×2619 image](https://api.onb.ac.at/iiif/image/v3/131ABDAF/uk4nGb4ngFZdq3d3/full/1800,/0/default.jpg) and also reported the extent and absence of gloss visible on the leaf. The readers were part of the same AI-assisted session. The smaller IIIF derivative returned HTTP 200. The main reader's separate native-image browser replay returned an upstream 502; direct viewer https://viewer.onb.ac.at/131ABDAF reached `/error` with Fehler 500. During submission preparation on 19 December, a further Codex session reopened the 1800 px image (HTTP 200) and checked the three lines at the top and the blank remainder marked 93v. The 1800 px derivative is a working access route despite intermittent server errors.

The folio has only a few coded words amongst three total lines. It is of modest historical interest and is not reserved. Manuscript images and print scan downloads stayed outside the repository.

## Prior-art examination

Menhardt, Hermann, *Verzeichnis der altdeutschen literarischen Handschriften der Österreichischen Nationalbibliothek*, Bd. 2 (Berlin, 1961), pp. 853–854 ([digital excerpts](https://manuscripta.at/_scripts/php/cat_onb2pdf.php?cat1=menhardt&lit=8196&ms_code=AT8500-3064)) explicitly labels the f. 93v text as secret writing and retains the unintelligible letter groups in the transcription. It neither expands nor translates them. On p. 853 the published reading is explicitly attributed to f. 7r, and on p. 854 the description of Heinrich Schulte's Easter 1909 manuscript notes lists decipherments for ff. 7r, 7v and 8v. The appended notes themselves were opened by the worker (canvases 198–203). The main reader also checked the printed pp. 853–854. This establishes prior deciphered passages in the same manuscript but does not establish the cipher's identity on f. 93v.

[Rainer Leng, KdiH 39.1.9](https://kdih.badw.de/datenbank/handschrift/39/1/9) likewise describes an appended partially enciphered recipe and prints it with opaque groups, but calls it 73v rather than 93v. The text corresponds to Menhardt p. 853 and the digitized leaf marked 93v. It also reproduces a reading of the unrelated folios 7r–8v using Menhardt but misreferences p. 859 rather than p. 853.

The actual [canvas 154, f. 73v](https://api.onb.ac.at/iiif/image/v3/131ABDAF/uk4nGb4neG2wX5WZ/full/1650,/0/default.jpg) was viewed in Chrome at 1651×2425 px and is blank. Its lower-left pencil foliation is 73v. KdiH's different folio number appears to be a reference error, rather than a separate enciphered recipe or proven renumbering.

Duplicate checks: `known.py` returned no exact item for Cod. 3064, Büchsenmeisterbuch, Philos. 145, Unverwundbarkeit, Heinrich Schulte, 131ABDAF, AC13951474, Junkchfrauen, Wien 3064, ÖNB 3064, Cod 3064 or the distinctive opaque word from the printed transcription. `decode_search.py` returned an unrelated British Library R3064 on `Cod. 3064`, and no rows on `Büchsenmeisterbuch`, `Unverwundbarkeit`, or `AL00167918`. No exact open GitHub issue/PR or local `unsolved.htm` result, and target tree names include no matching shelfmark. Full-repository public GitHub code searches for `"Cod. 3064"`, `"Büchsenmeisterbuch"`, `"131ABDAF"` and `"AC13951474"` each returned zero. The shallow DECODE index and sparse working tree remain limitations.

Searches recorded for this item:

| Tool | Query or route | Result |
| --- | --- | --- |
| Exa | `Wien ÖNB Cod 3064 Büchsenmeisterbuch 93v und 7r-8v Rezept Unverwundbarkeit Geheimschrift Textedition Fischköder` | Menhardt and MeSch VI references; no printed expansion of f. 93v. |
| Tavily | `"Cod. 3064" "Geheimschrift" Wien Büchsenmeisterbuch 93v 7r 8v Rezepte Unverwundbarkeit Edition` | KdiH record, checked at item 7. |
| Scite | `("Cod. 3064" OR "ÖNB 3064" OR "Büchsenmeisterbuch") AND ("Geheimschrift" OR "Unverwundbarkeit" OR "Fischköder" OR "cipher")` | Two DOI records for one book, *Magia daemoniaca, magia naturalis, zouber* ([DOI](https://doi.org/10.13173/9783447104951), [second DOI](https://doi.org/10.2307/j.ctvc16rsv)); no relevant excerpt, book not inspected in full. |
| Live web | Wien ÖNB 3064 Büchsenmeisterbuch Menhardt 93v on archive.org; 3064 Geheimschrift Büchsenmeisterbuch Wien and ainer Junkchfrauen Unverwundbarkeit Geheimschrift on Google Books | KdiH/BAdW and Menhardt catalogue references. No additional reading found. |
| Live web/Tomokiyo/Lasry | Cod. 3064 Wien and distinctive incipit with site searches of cryptiana.web.fc2.com, ecp.ep.liu.se, Lasry and HistoCrypt | No exact decipherment located. |

No new bare key sheet was viewed. The deciphered sections in the manuscript and their 1909 explanatory notes are related historical evidence. No cipher or key tests were performed. Because the separate Schulte manuscript Cod. Ser. n. 3270 and the Scite-identified book remain unchecked, the row is deliberately left without a full vetting block.

## What remains

Complete search for other published treatment of the three-line addition, including the remaining bibliographic sources named above and recipe parallels, and verify any associated reading without assuming it from other folios. The exact date of the later hand is open. Other non-correspondence manuscript records in the search results have not been paged; the term searches themselves are bounded and complete for the listed inputs. The 8 Dec 2026 ÖNB SRU sweep already covered broad manuscript terms, so no broad rerun was undertaken.
