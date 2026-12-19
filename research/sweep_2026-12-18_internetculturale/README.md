# Internet Culturale sweep, continued (18 Dec 2026): blocked again; Manus route gives 9 rows from BNCF Ginori Conti

Brief: read the Internet Culturale (IC) hits beyond the manuscripts filter (COVERAGE.md "Started and not finished"), pre-1700 first,
with more cipher terms. Nothing outside this folder was written; no commit, no build, no merge. Rows are leads, not catalogue entries.

**Result in one line:** IC search still sits behind its WAF (arithmetic CAPTCHA to scripts; Chrome refused this session), so the
sweep ran through Manus Online, the ICCU database IC takes its manuscript records from: 97 terms, 961 records read in full,
**9 candidate rows** (`candidates.json`), all BNCF Ginori Conti (Michelozzi papers) letters of 1486-1515 with Teca images, 8 seen.

## 1. Internet Culturale itself

- `https://www.internetculturale.it/it/16/search?...` by curl: the "Firewall Captcha Authentication" page again (not answered).
  After about ten probe requests the host stopped accepting connections for a few minutes (curl status 000); the homepage answered
  again later. No search result was read on IC in this sweep.
- Chrome (Claude in Chrome) was refused by the session's permission check, so the Chrome lane was not tried. **Next pass: Chrome,
  with the user present**, route from `chrome_pass_2026-11`: `/it/16/search?q=<term>&pag=N`, facets as plain parameters.
- **Works by curl, no CAPTCHA:** the viewer metadata endpoint
  `https://www.internetculturale.it/jmms/magparser?id=<oai id>&teca=<teca>&mode=all&fulltext=0` (MAG XML with image list). It needs
  an OAI id, so it serves items already found, not search. No OAI-PMH endpoint answered (`/oaiProvider/OAIHandler`,
  `/it/oai`, `/jmms/oai` all 404 or refused).
- **COVERAGE.md is stale on this row:** `sweep_2026-11_A_halfdone` (4 Nov) already paged the full-text index in Chrome and closed it:
  27,443 of the 28,586 "cifra" hits are newspapers, 1,143 printed monographs, no manuscripts or archival units. What is left on IC
  is only its catalogue index outside the manuscripts filter (prints, music, graphics, a few archival units), which has not been
  shown to hold anything archival.

## 2. Manus Online (worked, plain HTTP, about one request a second)

`manus_terms.py` (POST `titles-search-post`, ONLY mode, then `GET title?id=` for each record), `screen.py` (flattens the detail
JSON, prints cipher-word contexts). The 97 MB detail dump is kept outside the repository (set `MANUS_HITS` to its path);
`raw/screen.txt`, `raw/strong.txt`, `raw/ginori_screen.txt` are the screen outputs (small; `raw/` should be git-ignored).

Only terms that earlier Manus sweeps had not run (`sweep_2026-11_manus_italian_libs`, `_B_unswept_south`, `wave17_chrome`,
`undeciphered_phrases`). Hits: diciferata 1, discifrata 1, contrassegni 16, contrasegno 6, cifera 2, ciffre 1, gergo 13,
con cifre 49, cifre e 20, cifrista 1, "segretario della cifra" 4, "cifra del" 3, "cifra di" 105, "decifrato da" 3,
"decifrazione di" 2, cifrare 1, "cifrata in" 1, "righe cifrate" 1, "lettera in cifre" 1, "in cifre" 2,786 (first 200 only,
numeral noise), "parte cifrata" 6, "in parte cifrata" 5, "testo cifrato" 2, "parte in cifra" 1, "in parte in cifra" 1, and
re-runs of cifrata 14, cifrate 12, cifrati 7. **0 hits:** every old spelling and foreign form tried (deciferat-, dicifrat-,
discifrato, contrasegni, contracifra, contrazifra, zifera, ziffera, ziffre, zyfra, ciffra, chiffre/chiffré/déchiffré,
cifrado/descifrado, "en cifra", zifris, cifris, "in zifra") and 30 phrase forms ("nomi in cifra", "passi in cifra", "poscritto
in cifra", "chiave della cifra", "caratteri segreti", "inchiostro simpatico" ...). Manus cataloguers write modern Italian.

Then the whole **Ginori Conti** fund (521 records) was read, because every real hit of the term runs came from it and its
item-level descriptions use free wording ("CIFRATA" in a carte field, "[cifrata]", "LETTERA CIFRATA", "una riga in linguaggio
cifrato") that word searches miss. That screen found the four best rows (29.79, 29.91.d, 29.91.e, 29.105.b).

## 3. Finds, best first

1. **Ginori Conti 29.79, Roberto Acciaiuoli, Amiens, 10 Sept 1513**: about 24 lines of homophonic-looking cipher with superscript
   digits on c. 1v, no gloss. The ASF Mediceo sweep holds Acciaiuoli's glossed pair from Amiens, 23 Oct 1513 (items 190/191 in
   `sweep_2026-11_asf_florence_2`): very likely the same key.
2. **Ginori Conti 29.111, Giovanni Ridolfi, Blois, 20 Jan 1508**: a whole page (about 28 lines) in cipher, no gloss; the sibling
   letter cc. 1r-2v (25 Nov 1507) is in the same system with an interlinear decipherment, seen on c. 1r.
3. **Ginori Conti 29.91.e c. 62r, Carlo Martelli ("amicus noster"), Rome, 15 Oct 1496** to Domenico Bonsi: about 22 lines, mostly
   a single-alphabet letter cipher with clear words between. A plain ciphertext-only target.
4. **Ginori Conti 29.140, Bernardo Rucellai, Naples, 24 April [1486?]** to Lorenzo: about 12 cipher runs in a clear letter.
   ASF holds Rucellai's glossed Milan letter of 15 Jul 1482 (`asf_florence_2` item 201), a possible key.
5. Ginori Conti 29.91.d c. 40r (Antonio da Colle, 27 Jan 1491, about ten runs); 29.137 c. 16r (Medici circle on the Baglioni, about
   1488-89, a 50-sign run).
6. Minor: 29.107 c. 10r (1514, one figure line), 29.105.b c. 27 (Bibbiena, Venice 1513, one line, not viewed), 29.137 c. 96r
   (Manus says partly cipher; the scan shows at most a few code groups).

Prior art: `known.py` on every shelfmark (no hits; lead 2217 is a different piece of 29.137). One web search each for the Ridolfi
1507-08 and Acciaiuoli 1513 letters found no edition or decipherment. Not searched: Lorenzo de' Medici, *Lettere*; Desjardins,
*Négociations* II; Tomokiyo; Lasry; DECODE by correspondent. So no row is vetted.

## 4. Excluded

Already in the repo: Ginori Conti 29.104, .125bis, .132, .136, .137 c. 13r, .141 (an "Extracto di cifra", a decipherment), 29.114.a
(key sheets); Casanatense 1309, Gesuitico 204, Bigazzi 303, Marsili 75/C, Reale Varia 244, Ambrosiana G 275 inf. and G 309(32)
inf., APUG 242rec, Cascia 4, Roncioniana U.IV.12, Triv. 1054, Moreniana Palagi Libri 432, the Carte Machiavelli. With an
interlinear or modern decipherment: Ginori Conti 29.18, 29.125, 29.111 cc. 1-2 (used as key source), Carte Machiavelli II/63,
III/5, III/8, IV/84, V/70. Not cipher: "contrassegni" (hallmarks, postal marks, library stamps), "gergo" (slang glossaries),
"cifra di" (sums), "con cifre" (monograms), colophon ciphers (Pisa Cathariniana 156, Ferrara Cl. I 215), Corsini 188/190/193
(Alemanni as Secretary of the Cipher, clear papers), Ginori Conti 29.10.h (a request for a cipher alphabet, 1490s, no cipher).

## 5. What is left

- IC catalogue index outside the manuscripts filter: Chrome lane with the user present (one tab, one request a second).
- The rest of Ginori Conti 29.x not described as cipher: the screen reads descriptions only. The four Florentine pieces from
  1486-1496 (29.140, 29.137 c. 16r, 29.91.d, 29.91.e) may share a Medici-chancery family; transcribe them together.
- The key tests in section 3 (ASF 190/191 for 29.79; 29.111 cc. 1-2 for cc. 3-4; ASF 201 for 29.140).
- `python research/_index.py` at merge time, from an up-to-date checkout: run here, it rewrote `research/README.md` from a checkout
  2,811 commits behind `origin/main` and did not file this folder, so the change was restored.
- COVERAGE.md: the Internet Culturale row should say "full text closed 4 Nov (A_halfdone); catalogue index beyond manuscripts
  still WAF-blocked" (not edited here).

Requests: about 1,600 to Manus (one at a time, 1.2 s apart), 15 to IC, 26 to BNCF Teca; 12 page images read.
