# Qalqashandi and the Mamluk chancery manuals (4 Dec 2026, cloud session)

Result: **0 leads.** Closed at the printed-edition level; the manuscripts themselves were not reachable from this network.

## Searched
- archive.org advancedsearch (title/subject, Arabic and Latin spellings) for *Subh al-a'sha*, al-'Umari *al-Ta'rif*, Ibn Nazir al-Jaysh *Tathqif al-ta'rif*, al-Nuwayri *Nihayat al-arab*: about 45 scans of the Cairo Amiriyya print (1913-1920) and of later editions; no manuscript scan of any of the four.
- Cairo print, vol. 9 (`Subhu_Alasha/09-0091`, text via `https://archive.org/stream/<id>/<file>_djvu.txt`, OCR poor but legible): the cipher chapter ("al-Darb al-thani ... ma yata'alliq bi'l-mukatabat", defining *ta'miya*, two rules: how to encipher, how to solve) sits at about chars 263,000-290,000 (printed pp. 229-). Read the worked part: the two worked cryptograms in sign-script (the Qur'an-frequency example and the second example from Ibn al-Durayhim) are each solved on the page, step by step ("hadha bayan li-musannif hadha al-kitab, 'Ali b. al-Durayhim"; plaintext *la taqul qad asa'a fi'l-wajh minhu sayyi'atin shabbahu bi'l-sayyi'at*). Confirms the Mrayati-series finding (27 Nov): nothing left unsolved in print.
- Web search for digitised manuscripts of the *Subh* cipher volume, of *Tathqif al-ta'rif* (Richards, "The Mamluk Chancery Manual, Tathqif al-Ta'rif: Its Author's Identity and Manuscripts" lists the witnesses; not read) and of al-'Umari: no shelfmark with images found.

## Blocked (egress policy, not a bot check)
`gallica.bnf.fr`, `archivesetmanuscrits.bnf.fr`, `digi.vatlib.it`, `digital.bodleian.ox.ac.uk`, `digital.staatsbibliothek-berlin.de`, `e-rara.ch`, `loc.gov`, `shamela.ws`, `waqfeya.net`, `al-maktaba.org`, `dlib.nyu.edu`, `digital.library.upenn.edu`, `catalog.hathitrust.org`, `qdl.qa`: connection refused by the proxy (000). archive.org's file mirrors (`dn*.archive.org`) are denied; only the `archive.org/stream/` text view and the API work.

## Left (outside blockers)
- Manuscripts of *Subh al-a'sha* vol. 9 with the cipher chapter, and of *Tathqif al-ta'rif* (Richards's list): need BnF/Gallica, Dar al-Kutub, Suleymaniye, BL, Bodleian. Any marginal cryptogram a copyist added would show only there; no source says one exists.
- No surviving Mamluk chancery cryptogram is named in Schwartz, Cryptologia 33 (2009), so manuscripts of the manuals are a long shot.

## Addendum: hosts re-probed after the allowlist was widened (4 Dec 2026)
Allowed in the `cyphersolver` environment after the first pass: gallica.bnf.fr, archivesetmanuscrits.bnf.fr, digi.vatlib.it, digital.bodleian.ox.ac.uk, digital.staatsbibliothek-berlin.de, content.staatsbibliothek-berlin.de, www.loc.gov, tile.loc.gov, www.e-rara.ch, shamela.ws, waqfeya.net, www.qdl.qa, digital.library.upenn.edu, catalog.hathitrust.org, dlib.nyu.edu.

| Host | curl result | Route |
|---|---|---|
| gallica.bnf.fr, archivesetmanuscrits.bnf.fr, www.qdl.qa, catalog.hathitrust.org | 403 (site bot check) | Chrome |
| digi.vatlib.it | 200 on the front page, 403 on `/mss/search` | Chrome |
| digital.bodleian.ox.ac.uk | 200, but search results are JavaScript-rendered (empty shell) | Chrome |
| digital.staatsbibliothek-berlin.de | 200, "You must have Javascript enabled" | Chrome (the SBB content server by PPN still works, see sweep_2026-11-16_arabic_2) |
| www.loc.gov | 429, Cloudflare challenge | Chrome |
| commons.wikimedia.org API | 429 after a few requests | slow down, or Chrome |
| shamela.ws, waqfeya.net, www.e-rara.ch, dlib.nyu.edu | 200 | not searched: no ciphertext source expected there |

archive.org advancedsearch, title and description queries for cipher/cryptogram/secret writing with Arabic, Ottoman, Persian, Moorish, Mahdist, Sudan and Egypt terms: 2 hits, both textbooks. Arabic-term title queries (`المعمى`, `مفتاح رموز`, `حل الرموز`, `كشف المعمى`) match Quran-recitation audio on *miftah*; useless without a phrase search. No Chrome session was available, so the Chrome-only list in COVERAGE is unchanged.

**Next session, in Chrome:** Digital Bodleian and DigiVatLib searches (ta'miya, mu'amma, rumuz, cipher), Vat. ar. 34 f. 288v, Berlin Ms. or. oct. 3629 f. 1a and f. 72b, Gallica BnF Arabe copies of the *Subh* and *Tathqif*, QDL, HathiTrust, and the Ktiv Turnstile page (the user clears it).

## Addendum 2: PARES by curl (4 Dec 2026)
`pares.cultura.gob.es/ParesBusquedas20/catalogo/find?nm=&texto=<terms>` answered 200 by curl from the cloud container (earlier sweeps recorded 429/reset). Multi-word queries behave as AND over title and scope text.

Run (11 terms, 4 s apart): "cifra morisca" 0, "carta en arabe cifra" 1, "cifra Marruecos" 0, "cifra Argel" 0, "cifra Berberia" 0, "cifra turca" 1, "cifra sultan" 1, "arabigo cifra" 0, "aljamia cifra" 0, "cifra Fez" 0, "cifra Tunez" 0.
The three hits are not Arabic cipher: AGI Filipinas 18B R.9 N.132 (letter of the king of Borneo to Tello, written in Arabic, plain); AGI Diversos 50 N.73 (Azanza, Russia, 1784); AGI Filipinas 454 N.29 (letters for the kings of Jolo, 1748). Also seen: AGI MP-ESCRITURA_CIFRA (a series of cipher drawings, 1598-1863; not Arabic).

**Not run:** a second batch ("escrita en arabe", "caracteres arabes", "letra arabe", "cifrada arabe", "cifrado Marruecos", "cifrado Argel", "zifra", "cifra emperador Marruecos"). The first attempt was interrupted by the user and the retry was denied by the session's permission classifier; not retried. Leave for a session where it is allowed, or for Chrome.

## Addendum 3: web searches (4 Dec 2026, WebSearch, standard mode)
Three searches (undeciphered Arabic cipher letters in Ottoman/Maghrebi/Mahdist context; Arabic-script cryptograms with *mu'amma*; Arabic numerals/abjad codes) and two on Bodleian MS. Thurston 36. No unsolved Arabic-script ciphertext found. Checked with `known.py`:
- Bodleian MS. Thurston 36 (miniature Qur'an, three pages of cipher symbols): **solved**, English plaintext (praise of Margaret More, 1531), Berthold and Colini, CSMC Hamburg, *Moreana* 60 (2023). Not Arabic ciphertext; no lead.
- D'Ottone's SOAS MS 12217 and Babur Shah's coded Qur'an (Mashhad): already logged (sweep_2026-11-15_arabic, `read`, article not opened).
- Zinger's Geniza letter with an alef-prefixed cipher (ENA 4100.7): already in `catalogue.json`.
- Penn LJS 51: already swept (212 pages).
- Maghrebi numeral-codification study (Jordan J. of History & Archaeology, 2022, "al-nizam al-numeri ... fi al-Maghrib"; also emarefa BIM-1387044): not in the repo; documentary Maghrebi examples, not yet read. Candidate for a Chrome/PDF pass (jjournals.ju.edu.jo article 2452).
- TNA Prize Papers: Arabic letters of 1759 "disregarded as unintelligible": plain Arabic, not cipher; not followed up.

## Addendum 4: Triki and Annak, Jordan J. History & Archaeology 19/1 (2025) (read 4 Dec 2026)
"The Numerical, Calculative, and Codification System in the Maghreb", doi 10.35516/jjha.v19i1.2452, PDF read in full by curl after `jjournals.ju.edu.jo` was added to the allowlist (the WebFetch subagent still got DNS errors; curl from the shell works). A 16-page secondary survey of Ghubar numerals, abjad value tables and the "Fasi pen" (Colin 1933) used for numbering and, later, concealment in Moroccan shari'a-court documents. It names **no primary cipher document, shelfmark or unread cryptogram**; its sources for Moroccan cryptography are Tazi, *Les Codes Secrets des Correspondances Marocaines* (Rabat 1983) and Azizi & Azizi, "Instances of Arabic Cryptography in Morocco II", *Cryptologia* 37/4 (2013) 328-337. No lead.
Primary-source threads that stay open (already named in sweep_2026-11-14_africa_north_east_literature, still unopened): Tazi 1983 (printed Makhzen letters) and Azizi & Azizi, Cryptologia 2011 and 2013 (Taylor & Francis; host not allowed here). Those two are the best next Moroccan reads.
