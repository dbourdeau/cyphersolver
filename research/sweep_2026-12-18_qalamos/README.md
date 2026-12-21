# Qalamos full-text sweep, first pass (18 Dec 2026)

Qalamos (181,462 manuscript records: Berlin, Leipzig, Gotha, Munich, Göttingen, Halle, Tübingen, Basel and others) was
unreachable to every earlier sweep, from curl and from the user's own browser (`sweep_2026-11-26_qalamos`,
`sweep_2026-11-30_german_chrome`). On 18 Dec 2026 it opened in Claude in Chrome: a proof-of-work page that the browser
cleared by itself, with nothing clicked. Nothing written to `catalogue.json`, `leads.json` or `docs/`.

## Route

- In a Chrome tab on qalamos.net: same-origin `fetch('/servlets/solr/select?wt=json&q=allMeta:<term>&fq=objectType:manuscript')`.
  `allMeta` is the full-text field; it is not stored, so highlighting returns nothing. The context comes from the record
  page: `/receive/<id>?XSL.Style=xml`, tags stripped. `/api/v1/search` is 401; `/servlets/solr/find` is refused.
- The tool output filter blocks strings with `? & = :`; replace them before returning.
- Images: Qalamos's own IIIF is `/api/iiif/presentation/v2/<derivate>/manifest`, but only where a `qalamos-iiif` derivate
  exists (rare). Berlin records list "Scan Digitalisat Dubai" (Juma al-Majid scans, not public) or microfiche only.

## Terms and counts (manuscript records)

Geheimschrift* 15, Geheimalphabet* 5, Geheimzeichen 1, Chiffre*/chiffr* 13, Kryptogra* 1, verschlüssel* 15, rätselhaft* 8,
cipher* 9, cryptogra* 1, تعمية 3, معمى 2, Spiegelschrift 5, "unbekannte Schrift" 2, "unbekannten Zeichen" 1, "secret script" 1,
"secret writing" 1, "unknown script" 1, "in cipher" 1, Zahlenzeichen 3, Punktschrift 1, "nicht entziffert" 2,
"nicht zu entziffern" 2. Not yet read: geheime 72, secret 64, unbekannte 45, Abjad 10, aqlam 8, الأقلام 6,
Brillenbuchstaben 63, unleserlich* 437, unidentified 2,628. 76 records read in context for the strong terms.

## What they are

Most hits are not ciphertext: copying dates encoded in fractions (the Ritter convention, about 10 records), treatises and
alphabet pages (Sachau 53, 70, 93, 116: Syriac Bardesanes/Simon alphabets; Leipzig B. or. 38-31: Ṣafanāfī's treatise
on numeral secret script, composed 862/1457-58; Landberg 637 and Mss simulata orientalia 17: Ibn Bādīs, ʿUmdat al-kuttāb,
already in `sweep_2026-11-21_arabic`), magic collections with secret alphabets (Ms. orient. A 780, Ms. or. oct. 519,
Wetzstein II 1539, Cod.pers. 133), Göttingen Michaelis 314-5 (read: Wüstenfeld 1879, "Eine arabische Geheimschrift
entziffert"), Topkapı G.İ. 101 (Samaritan Pentateuch cryptograms, published by Girón), Javanese/Balinese "cipher" =
numerals, and riddle (muʿammā) books.

## Rows worth vetting (none seen on an image)

| Record | Shelfmark | Date | What the catalogue says | Images |
|---|---|---|---|---|
| DE1Book_manuscript_00013916 | Berlin, Sprenger 1605 (Pertsch pers. 254) | copy c. 1150/1737 | "a longer and two shorter notes written in secret script" on the flyleaves, and one more on the third flyleaf and f. 1a | microfiche only |
| DE39Book_manuscript_00002100 | Gotha, Ms. orient. A 2094 | 6 Šaʿbān 1068 / 9 May 1658 | ff. 1v-2r: "some lines in secret script which, especially held upside down, seems modelled on Latin capitals" | **digitised** at UFB Erfurt/Gotha (`archive.thulb.uni-jena.de/ufb/receive/ufb_cbu_00005257`); the Jena bot check needs the user's click |
| DE1Book_manuscript_00021586 | Berlin, Ms. or. quart. 1322 | not given | magic collection with "enciphered texts (dot-and-stroke system)" | none listed |
| DE1Book_manuscript_00018885 | Berlin, Ms. or. oct. 2466 | not given | many hands; "encryption tables" among magic squares | none listed |
| CH0000047Book_manuscript_00000233 | Basel UB, M VI 44a | 19th c. | f. 1r: "4 lines of numbers and sigla, presumably Ḥurūfī secret script" | not on e-manuscripta |
| DE1Book_manuscript_00064230 | Berlin, Wetzstein II 1706-24 | 1150/1737-38 | f. 66b: after a Galenic remedy, "10 lines of number signs"; cf. Ms. or. quart. 124 f. 24a (Arabic and Indian numerals table) | Dubai scan only |
| DE1Book_manuscript_00028347 | Berlin, Hs. or. 1070 | not given | f. 360b: an entry "partly in unknown characters" (Ottoman miscellany) | microfiche only |
| DE1Book_manuscript_00010206 | Berlin, Sachau 163 (Syriac/Garshuni) | 1824 | ff. 58r-71v: two secret alphabets "used here and there" (the mushajjar script and a dot script) | none listed |

Already known to earlier sweeps and still unseen: Wetzstein II 203 (Dubai scan only), Minutoli 179 (microfiche),
Leipzig Vollers 32 f. 1r (the only Qalamos IIIF canvas is a grey placeholder, not f. 1r).

## Prior mentions in this repo

- Sprenger 1605 and Minutoli 179: already listed as unviewed in `sweep_2026-11-30_italy_germany_arabic` (via a Qalamos mirror record found by WebSearch); this pass adds the catalogue text, not an image.
- Basel M VI 44a: already a raw hit (term Geheimschrift) in `sweep_2026-11_swiss_cantonal`, not followed up there.
- Ms. or. quart. 1322, oct. 2466, Sachau 163, Gotha A 2094, Wetzstein II 1706-24, Hs. or. 1070: new to this repo
  (checked against origin/main of 19 Dec 2026 as well as this checkout).
- `sweep_2026-11-26_qalamos` (on origin/main, not in the checkout this sweep ran in) could not reach qalamos.net and
  used the K10plus SRU route instead, whose Berlin records are dummy catalogue entries with no description. This pass is
  the full-text search that sweep named as the route still open; it does not repeat it.

## Leads

Merged 18 Dec 2026 as leads 11301-11307 (Gotha A 2094, quart. 1322, oct. 2466, Basel M VI 44a, Wetzstein II 1706-24,
Hs. or. 1070, Sachau 163). Sprenger 1605 and Minutoli 179 were already candidates of `sweep_2026-11-30_italy_germany_arabic`.

## Next

1. Gotha A 2094 ff. 1v-2r: open in Chrome after the user clears the Jena check, then view the two pages.
2. ~~Read the remaining term sets~~ done 19 Dec (below). Left: unleserlich (437) and unidentified (2,628), only with a second term.
3. The Berlin rows have no public images; per the project rule, no image requests. They stay catalogue-only leads.

## Second-tier terms (19 Dec 2026)

Same route. geheime, secret, unbekannte, Abjad, aqlam / الأقلام and Brillenbuchstaben: 235 manuscript records, every
record page read for the term in context (one request at a time, 250 ms apart), Chinese, Javanese and Tibetan records set
aside. **No new lead.** What the hits are:

- "Secret power of letters" (geheime Buchstabenkräfte, asrār al-ḥurūf): letter-magic treatises, al-Būnī and others
  (Wetzstein II 1539, 1198, 1704; Petermann I 694; Sprenger 869; Landberg 587; Glaser 150; Cod. orient. 460).
- Ṣafanāfī's treatise on numeral secret script (Leipzig, 862/1457-58): already in the first pass.
- *Shawq al-mustahām fī maʿrifat rumūz al-aqlām* (Ibn Waḥshiyya's alphabets): Munich Cod.arab. 789, Berlin Ms. or. fol. 708.
  Alphabet tables, not ciphertext; the treatise is published (Hammer 1806).
- Javanese *aksara buda* list "for secret writing" (Ms. or. quart. 2126): not Arabic script, a sign list.
- Abjad: chronograms, verse numbering in Sanaa Qurʾān fragments, abjad-ordered dīwāns, raml notes.
- Brillenbuchstaben (63): the seven magical "spectacle letters" as dividers or seals, nearly all on Ethiopian protective
  scrolls (Kriss collection) and Arabic amulet books. Ms. orient. A 780 (secret alphabets among magic) was in the first pass.

