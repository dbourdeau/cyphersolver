# Nordic, Balkan and Alpine lane, 21 Dec 2026

Scope: Finland, Iceland, Sweden (beyond Riksarkivet Diplomatica), Switzerland, Liechtenstein, the Austrian provinces,
Slovenia, Croatia, Serbia, Bulgaria, Bosnia, Montenegro, North Macedonia, Greece. Ready: 16 (10 scan, 6 not online). Held: 26.

## Routes that work

| Source | Route |
|---|---|
| SearchCulture.gr (Greece) | GET `/aggregator/portal/advancedSearch/search?portalSearches[0].keywords[0].value=<term>&page=N` with Python; curl on Windows garbles Greek |
| Philatelic and Postal Museum, Athens | `repository.ft-museum.gr/index.php/MultiSearch/Index?search=` and `/Detail/objects/<id>`; dates are printed month/day |
| Slovenian archives (VAČ) | `searchResultsAjax` at vac.sjas.gov.si with curl, `pageSize=20`. Page sizes 50 and 100 return an error, and so did runs that sent `timePeriodTo=1950` |
| Kärnten KLAIS | landesarchiv.ktn.gv.at/klais, full-text form by POST; `*` works |
| NÖ Landesarchiv | noela.findbuch.net in the browser, `do_rech_start_with_words('chiffr')` |
| Swiss Federal Archives | POST `/recherche/api/Data/Search?language=de`; open items have IIIF manifests under `/recherche/files/manifests/` |
| Astia (Finland) | POST `ws/aineisto/read.php` with `searchString`; images by `ws/getFile.php?fileId=&aineistoId=` |

## Terms and hits

- SearchCulture (190 distinct records kept; long lists not paged to the end): κρυπτογραφημένο/-η/-α 36, κρυπτογραφικό 50, κρυπτογράφημα 12,
  κρυπτογράφηση 4, κρυπτογραφία 50, αποκρυπτογράφηση 19, συνθηματικό/-ά 14, κωδικοποιημένο 33, σε κώδικα 2, κρυπτό 255 (noise),
  chiffre 12, cipher 1, cifra 1, αποκρυπτογραφημένο 7, cryptogram 3, encrypted 6, coded message 1. None: κρυπτογραφικός
  κώδικας, κρυπτογραφικώς, συνθηματική γραφή, κώδικας τηλεγράφημα, μυστική γραφή, συμπαθητική μελάνη, αριθμητικός κώδικας, ακρυπτογράφητο.
- Postal Museum: κρυπτογραφ* 23, κρυπτογραφημένο 20, κρυπτογραφικ* 3, συνθηματικ* 1, Italcable 30, code 9, κώδικα* 59. Objects 57236-57335,
  43975-44014 and 45290-45324 read one by one.
- VAČ: šifrirana 2, šifrirane 17, šifrirani 4, šifriran 2, šifrirna 1, šifriranje 8, šifrirni 2, šifre 105, šifrant 38, tajnopis 1, tajni znaki 2,
  cifra* 4, radiogram* 1, depeša* 329, šifra 1000 and šifrah 1000 (mostly file codes, first 160 rows each). None: šifrirano, dešifriran/-o, nedešifrirano,
  nerazvozlan*, tajna/skrivna pisava, Geheimschrift, chiffr*, Chiffren, cifrat*, kriptogra*, kodiran*, zakodiran*.
- KLAIS: chiffr* 2, Geheimschrift* 10, verschlüssel* 3, entziffer* 4, Ziffern* 7, "in Ziffern" 5, cifra* 2, šifr* 1, Geheimzeichen* 1,
  unleserlich* 148 (first page). None: Ziffernschrift*, dechiffr*, Kryptogr*, cipher*, chiffré*.
- NÖ Landesarchiv: chiffr 13, Chiffre 5, Ziffern 5, entziff 1. None: Ziffernschr, verschlüssel, dechiffr, cifra, Kryptogr, Geheimzeichen.
  Geheimschr, Code and Telegramme gave no clean result (the page kept an older list): repeat them.
- Swiss Federal Archives: chiffriert 4, chiffrierte 12, chiffriertes 2, chiffrierter 2, Chiffretelegramme 2, Geheimschrift 22, Geheimtinte 2,
  entziffert 2, Entzifferung 3, dechiffriert 2, verschlüsselt 4, en chiffres 6, télégramme(s) chiffré(s) 2, chiffrée 1, chiffrés 2,
  Funkspruch 12,709 (not read). None: chiffrirt, Chiffrebrief, Ziffernschrift, unentziffert, lettre chiffrée, cryptogramme, cifrato/-i/-a, cipher, Kryptogramm.
- Astia to 1950: salakirjoitu* 436 and salakieli* 417 (first 100 of each read), salasähk* 60, salasanom* 11, chiff* 10. шифр* 61,388 is noise.

## Finds

- Philatelic and Postal Museum: two telegrams of 1922 in the Interior Ministry key "Διοικητικόν 1922" (same family as
  `targets/dioikitikon1925`), and file Ε66, the inquiry into the "Via Eastern Italcable" stamps, with commercial code telegrams of 1928.
- Bentley's Complete Phrase Code is the main code of the 1928 telegrams: its five-letter words cover most halves of the ten-letter
  groups (OCR text from archive.org). These six entries are look-up work and of low importance.
- Academy of Athens note naming Nauplion: six lines of cipher signs, probably a simple substitution.
- NÖ Landesarchiv, Lamberg papers: Rinaldo d'Este (82 letters, partly cipher) and the Duke of Moles, with cipher tables in K 069-072.
- Kärntner Landesarchiv: two Khevenhüller items of the 1650s, one with a key of 1863 in the bundle.
- Swiss army cipher file "Chiffrierte Meldungen, keine Dechiffrierungen", 1944-45; Slovenian unit of Cairo-London dispatches, 1943.

## Looked at and left out

- Finnish "salasanomavihko" books (six in the war diary collection, open scans): three opened on a text page carry clear text only (2395062463,
  2395066813, 2395425854); only the title page of 2387979603 was viewed. Finnish "salasähkeet" units are therefore not taken as ciphertext.
- Soviet army cipher telegrams of 1939-40 (RGVA fond 34980 on film in Helsinki): title only, reading room only.
- Swiss slide series E5565-05#2020/38#5 (72 training slides): titles read and the "Geheimschrift" and "Geheim Code" slides opened. Spy tools and invisible ink.
- Postal Museum 57245, 57247, 57248, 57258, 57259, 57260, 57268, 57298, 57318, 57326, 57327: clear text or a few odd words. 57251 not viewed.
- OTE Museum mt-021862, Venizelos 35607 and 162669, KEINE 288077: reading present, contents described, or veiled language.
- KLA 118-A-5/42 (charm roll), NÖLA Lamberg K 069-072 (cipher tables), J. T. Molander diary of 1813 (Astia: deciphered by Granit-Ilmoniemi).

## Blocks

- 403, stopped: handrit.is, doria.fi, digitalna.nsk.hr, digar.ee. Captcha on the search form: Geneva AEG.
- No answer: arhinet.arhiv.hr, pavs.sik.gov.si, arxeiomnimon.gak.gr, archives.gennadius.gr, electronic.archives.bg, digital.nb.rs, arhiv.rs,
  arhivyu.gov.rs, dlib.si, dizi.nbs.bg, digital.nlcv.bg, arhivmontenegro.me, archives.benaki.gr, archives.ge.ch.

## Weak points

- DECODE was checked only in the batch and out files of this checkout, Tomokiyo and Lasry only on three Cryptiana pages.
- Readings of the 1928 telegrams come from 700-pixel images; some letters are doubtful. The six archive-only items were not seen.

## Left

- Croatia, Serbia, Bulgaria, Bosnia, Montenegro, North Macedonia and Iceland: nothing searched successfully. Sweden: no new search.
- Swiss Funkspruch hits, the rest of the Astia lists, SearchCulture pages after the first, other telegrams in Postal Museum files Ε17 and Ε19.
- Not searched: dodis.ch, elia.org.gr, dais.sanu.ac.rs, archives.government.bg, Ticino.
