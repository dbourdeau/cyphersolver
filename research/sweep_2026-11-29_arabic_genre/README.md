# Arabic cryptology: genre-level sweep for "another LJS 51" (29 Nov 2026)

Aim: find books like Penn LJS 51 (alphabet compendia, cipher-alphabet collections, `ʿilm al-ḥurūf` / `aqlām` /
`rumūz` works) that are catalogued under another heading, so the dots to cryptology have not been joined.
Earlier sweeps screened for the words cipher/cryptogram/secret script (see `sweep_2026-11-15_arabic`, `-22_arabic_hebrew_openn`).
This one screens by genre vocabulary instead. Nothing written to `catalogue.json`, `leads.json` or `docs/`.

## Routes that work (curl, no browser)

- Fihrist TEI: `git clone --depth 1 https://github.com/fihristorg/fihrist-mss` (15,644 records). `fihrist_genre.py` scores each
  record on Arabic and transliterated genre terms; `fihrist_hits.json` is the raw output.
- Princeton catalogue JSON: `https://catalog.princeton.edu/catalog.json?q=<term>&f[format][]=Manuscript&f[language_facet][]=Arabic`
  works from a plain `curl -A Mozilla/5.0` (was 403 from the cloud network). Record detail at `/catalog/<id>.json`
  (`notes_display`, `contents_display`, `holdings_1display`). `princeton.py` (24 terms x 5 languages, 560 records) and
  `princeton_detail.py` (245 of them answered) feed `princeton_hits.json` and `princeton_detail.json`.
- **DPUL item pages and manifests are behind a challenge page** (`/challenge?destination=...`): images need Chrome.

## Result

Fihrist: 1,399 records carried a term; after dropping authority files and weak terms, 74 carried a genre term and none was
a cipher compendium. Real but minor: Wellcome WMS Arabic 10 f. 4b (text "in a cryptic alphabet", 1580), WMS Arabic 449
f. 1a ("a cryptogram", in recipes), Delhi Persian 853 ("recipes for cryptography and writing in cyphers"), Cambridge Q 3
(a work using "cabbalistic secret writing" to hide words). The UK Islamicate catalogues are exhausted for this vocabulary.

Princeton holds three alphabet-compendium relatives of LJS 51 that no cryptology source connects:

| Princeton shelfmark | Date | What the record says | Why it matters |
|---|---|---|---|
| Garrett no. 52B (DPUL `bg257f09h`, digitised) | 17th c.? 46 ff. | "Treatise on ancient, alchemical and magical alphabets", tables of letters of each alphabet with their Arabic equivalent; fol. 1a-22a 24 scripts (language of Adam to Kufic), fol. 30a-b transcriptions of the secret scripts used in the Rasāʾil Ikhwān al-Ṣafāʾ; ends with "al-aqlām al-sīmīyā"; cataloguer notes it is **not** Ibn Waḥshiyya's *Shawq al-mustahām* | Same format as LJS 51 (alphabet + Arabic equivalent). A key corpus to compare against LJS 51's ~150 alphabets |
| Garrett no. 3069Y | 19th c. 100 ff. | Treatise of ʿAbd al-Khāliq ibn Abī al-Qāsim al-Miṣrī on extracting the natural and Indian letters and the *aqlām*; "alphabets of the seven sages" fol. 80b-88b; cataloguer ties it to GAL S II 995 | Named-authority alphabets (sages) as in LJS 51's cited authorities |
| Garrett no. 598Y | 1601/02 | "Secret/magic alphabet of Ikhwān al-Ṣafāʾ" fol. 171b | Third witness to the same alphabet as 52B f. 30 |

Also seen, magic rather than cipher: Garrett 4497Y (rumūz jafrīya, 17th c.), Wellcome WMS Arabic 609 (*Mafātīḥ asrār al-ḥurūf*),
WMS Arabic 716 (Ibn ʿArabī, *al-ʿIqd al-manẓūm fī ʿilm al-ḥurūf*), SOAS 65496 (*Bahjat al-īḍāḥ ... fī ʿilm al-ḥurūf wa-l-awfāq*).

## Next steps (in order of value)

1. Chrome: open DPUL `bg257f09h` (Garrett 52B), read fol. 1a-45b, and list the alphabet names; compare with LJS 51's alphabets
   (`targets/qaysarani1350/key.json`). A match would give LJS 51 alphabets an independent witness and names.
2. Same for Garrett 3069Y fol. 80b-88b and 598Y fol. 171b (check whether digitised).
3. Chain: Hitti, *Garrett coll.* 749 (cited for 52B) and the Brockelmann GAL S II 995 entry for the Miṣrī treatise.
4. Not yet run: Digital Bodleian search (`digital.bodleian.ox.ac.uk/search/?q=` answers 200), BSB `digitale-sammlungen.de`
   (200), archive.org full text for printed catalogues of Arabic MSS, Wikimedia Commons categories of Arabic cipher pages.
   Still refused to curl: loc.gov, CUDL, Gallica SRU; unreachable: Qalamos, Orient-Digital.

## Garrett 52B seen on images (29 Nov 2026)

Route: the DPUL page carries the figgy manifest id; after the user cleared the bot check in Chrome, plain curl fetched
`https://figgy.princeton.edu/concern/scanned_resources/a80932f7-4c13-4a1d-873c-7afd8d5c02db/manifest` (100 canvases) and
the IIIF images at `iiif-cloud.princeton.edu/.../full/!1100,1100/0/default.jpg` (14 MB for all). Canvas 5 is the preface,
canvases 6-20+ are one alphabet per page: a red-ruled grid of 28 letters, each cell a sign with its Arabic letter written
above it, headed "the letters of the Syriac, which is the language of Adam", then Seth, Idris, Noah, Ham, Shem and so on
(each alternate page "and these are the letters of his script and hand"). Some grids use pictographic signs, some
distorted Arabic letters. Canvases 6-40 seen as contact sheets: the pattern holds, with prophet/script names in the headings.

**Correction (same day, after viewing LJS 51 ff. 1r-5v):** this is NOT the LJS 51 format. LJS 51 holds running
ciphertext letters (lines of stroke- and numeral-like signs with dotted word dividers) followed by Arabic plaintext;
Garrett 52B holds one alphabet table per page (pictographic, Greek-like and distorted-Arabic signs). No sign set of 52B
looks like LJS 51's at contact-sheet scale. So 52B is a sibling in the alphabet-tradition (named alphabets with Arabic
equivalents), not a witness to LJS 51's alphabets. Only a transcription of both sign inventories can settle overlap;
not done. Value as found: an uncatalogued-as-cryptology table of ~40 named alphabets with Arabic values, for the
alphabet-names question (LJS 51 cites al-Jindi, al-Qudsi, al-Husayni as sources of its alphabets).

## Garrett 52B: date and place (29 Nov 2026)

Hitti, Faris and ʿAbd-al-Malik, *Descriptive catalog of the Garrett collection of Arabic manuscripts* (Princeton 1938), no. 749,
p. 246-247, section "Epigraphy and Palaeography" (DPUL `dc8s45qq11b`, figgy manifest `3cf87cd8-8b45-41c9-a223-d3f6dcbb2f3d`,
776 scans, scan = page + 20): Garrett call number 52 B; "Anonymous. Risālat fī al-Aqlām al-Qadīma [A Treatise on Ancient
Alphabets]"; 45 fols, 20 x 14 cm, written surface 15.5 x 10.4, 8-19 lines, glazed European paper, naskhi, catchwords, entries
in red; "A collection of 24 ancient alphabets together with the significance of the various letters in magic"; beginning
"asmāʾ ḥurūf al-suryānī wa-hiya lughat abīnā Ādam"; ending "al-qalam al-ḥādī wa-l-ʿishrūn min aqlām al-sīmiyā"; incomplete at
the end; "Evidently unique. Probably from XVIIth century"; acquired from Bārūdī, Beirut, 1925; "Cf. Cairo V, pp. 331, 340"
(Dār al-Kutub catalogue vol. 5). The date is Hitti's estimate; there is no colophon (the end is lost) and no scribe or place.
Place: none stated; provenance Beirut dealer 1925 only. Preface (canvas 5, read from the image): addressed to "my brother",
says these alphabets must be known by whoever works at *ḥall al-aqlām* so as to understand the language of every community
with revealed books, calls it a secret to be kept from the unworthy; introduces the "languages invented from the letters".
Open: Cairo V pp. 331, 340 (what Dār al-Kutub copies are meant), the watermarks, other copies by incipit.

### Follow-up: Cairo V and other copies (29 Nov 2026)

- **Date discrepancy:** the Princeton record's "[17--?]" means 1700-1799 (18th c.), and the new Princeton digital-collections
  page says 1700-1799; Hitti (1938) says "probably from XVIIth century" (1600s). Earlier lines in this README that read
  "[17--?]" as the 1600s were wrong. Range: 17th-18th c.
- **Cairo V:** archive.org has only vol. 7 of *Fihrist al-kutub al-ʿarabiyya bi-l-Kutubkhāna al-Khidīwiyya* (`09787pdf1889`) and
  the Turkish catalogue (`AAlexandrina-140977`); vol. 5 (pp. 331, 340) is not found there or on ar.wikisource. Not read.
- **Other copies:** web searches on the incipit and on "aqlām al-sīmiyā" found nothing beyond the Princeton record.
  Princeton's own Garrett 3069Y (seven sages' alphabets) is the nearest relative.

### Princeton second pass and Bodleian (29 Nov 2026)

14 subject-style queries (cryptography, ciphers, alphabet, writing, secret writing, occult, palaeography, magic squares, cabala,
alchemy symbols) over Princeton Special Collections manuscripts added 828 records not in the first pass (`princeton2_hits.json`).
Title screen: nothing cipher-like; only awfāq/wafq/magic miscellanies and about 250 Ethiopic magic scrolls (Garrett/Willsie).
Digital Bodleian's search page returns the same 11 KB shell to curl for every query (JS or bot wall); its Islamic MSS are in
Fihrist, already screened. Conclusion: catalogue-text routes for Princeton, Fihrist and OPenn are exhausted.

## Garrett 598Y f. 171b seen (29 Nov 2026)

598Y = *Majmūʿat fawāʾid* (DPUL `xg94hp60q`, figgy manifest `b0b10754-20b0-402a-8196-d4ac8f9b623c`, 352 canvases; f. 171b is
canvas len-5), copied 1010 AH (1601/02) per Princeton. 3069Y and 4497Y are not on DPUL. f. 171b carries, in red and black, a
two-row alphabet headed "qalam rasāʾil Ikhwān al-Ṣafāʾ" (the Arabic letters in abjad order with a sign under each, last cells
including lam-alif and a few extras), then a note "copied from the treatise of Dhū l-Nūn al-Miṣrī al-Akhmīmī ... on the
knowledge of unveiling the sciences of the scripts (ʿulūm al-aqlām)", a dialogue with Jaʿfar al-Ṣādiq about Adam's and other
prophets' scripts and the number 21. So the same Ikhwān alphabet that Garrett 52B f. 30 transcribes, and a citation of the
Dhū l-Nūn al-Miṣrī aqlām tradition, which 52B's 24 prophet-named scripts also resemble (Adam, Seth, Idris ...).
Not checked: whether the Dhū l-Nūn attribution is known for 52B or for LJS 51; transcription of the sign row; the 598Y
catalogue note names it only as "secret/magic alphabet of Ikhwān al-Ṣafāʾ". Single row, about 28 signs: a key, not a ciphertext.

## Literature check: Dhū l-Nūn and the aqlām tradition (29 Nov 2026, web search snippets only, not read in full)

- Search results (UCLA Encyclopedia of Egyptology, "Medieval Arabic Reception of Egyptian Hieroglyphs", escholarship `qt9j83j7mv`,
  403 to curl; Muslim Heritage; Toral-Niehoff and El-Daly cited) say a treatise attributed to Dhū l-Nūn al-Miṣrī, *Ḥall al-rumūz
  wa-barʾ al-aqlām fī ʿulūm uṣūl lughat al-aqlām*, is **known from a single manuscript**, and that Ibn Waḥshiyya's *Shawq
  al-mustahām* is the large catalogue of cipher/ancient alphabets (93 in one description). Hammer's 1806 English translation is
  `archive.org/details/ancientalphabets01ibnw` (full text downloads: 101 KB).
- Nothing found on the Ikhwān al-Ṣafāʾ script or on a Dhū l-Nūn link for 52B, 598Y or LJS 51.
- **Lead to test:** 598Y f. 171b quotes "the treatise of Dhū l-Nūn al-Miṣrī al-Akhmīmī on unveiling the sciences of the scripts".
  If that is a passage of *Ḥall al-rumūz*, 598Y (copied 1601/02) would be a second, dated witness to a text said to survive in one
  copy. Needs: the full f. 171b text transcribed, the single known manuscript identified, then a text comparison. Not done.
- Heading names on 52B (read from thumbnails only, uncertain): Syriac of Adam, Qaynān, Nūḥ, Sām, Hām, Yāfith, Ibrāhīm, Isḥāq,
  Ismāʿīl, Yaʿqūb, Hārūn, Dāwūd, Sulaymān, ʿĪsā, Shamʿūn ... Comparing with Hammer's alphabet names is a cheap next test.

### Name comparison with Hammer (29 Nov 2026): not done

My heading crops of 52B were unreadable at the scale tried, so the prophet-script names were not compared with Hammer's
translation of Ibn Waḥshiyya. Needs each name page (canvases 6, 8, 10 ... ) viewed at 1100 px and the heading read by eye.
Large manifests (`hitti.json`, `m52b.json`, `m598.json`) and `princeton_detail.json` are kept out of git; re-fetch with the ids above.
