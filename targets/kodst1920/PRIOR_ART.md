# kodst1920: prior art

Searched 11 December 2026. Result: no earlier reading of catalogue 6730, 6731, 6806 or 6841, and no published key,
code book or decipherment method for Kod St I, was found. Two printed sources that could hold a plaintext or the code's
location were not available in full, so `prior_solution.exists` stays "unknown".

| Where | What was searched | Result |
|---|---|---|
| Cyphersolver catalogue (`catalogue.json`, upstream main of 11 Dec 2026) | entries 6730, 6731, 6806, 6841 and their vetting blocks | open entries from the WBH I.301.8.652 sweep of 8 Dec 2026; "Original cipher sheet visually verified. No exact reading was located"; key check: "No applicable key was found" |
| Cyphersolver `targets/` | folder names with kod, st19, polish, pol19, caw, warsaw, 1920, wbh, oddz, stansl | `bucharest1940`, `cpa1920`, `gowna1920`, `warsaw` (a 1627 letter): unrelated; no folder for this code |
| Cyphersolver pull requests and issues, all states (`gh search prs/issues`, `gh pr list --state open`) | 6730, 6731, 6806, 6841, I.301.8.652, "Kod St", 11794A, 8563, 222a, Myszkowski, "Polish General Staff", CAW, WBH, Stanslicki, "1920 Polish" | no PR or issue on these telegrams or this code. Open PRs on CAW material (#1864, #1868, #1879, #1880, #1890) concern Soviet radiograms intercepted by Polish radio intelligence, a different system |
| Cyphersolver `research/` (sweeps `sweep_2026-12-08_scans1000_wbh652_*`) | READMEs and candidate rows for these four entries | scan links, identifiers and checks for duplicate witnesses and prior readings only; no analysis of the system |
| DECODE public record search (de-crypt.org/decrypt-web/RecordsList?search=) | "Polish 1920", "Warszawa 1920", "Polish General Staff", Myszkowski, Stanslicki, "Copenhagen 1920", "Helsinki 1920", "Constantinople 1920", "Riga 1920", "Kod St" | no record of these telegrams or of a Polish code of 1919-1920; the "1920" queries return only an unrelated Vienna record of 1669-1674. Records visible only after login not checked |
| Cryptiana (Tomokiyo): code/index.htm, code/unsolved.htm, code/crypto.htm | Polish, Poland, polonais, 1920, Warsaw, Latvia, Myszkowski, Stanslicki | nothing on Polish ciphers of 1919-1920 (the 1920 hits are Japanese codes) |
| Lasry's list on Cryptiana (code/GL.htm) | same terms | Polish hits are 16th-17th-century letters only |
| Lasry's WWI cipher repository (ww1ciphers.com: home, collections non-German and military attaché, unidentified messages, sitemap) | Polish, Poland, polonais, 1920, Warsaw, Latvia | no Polish material; the 1920 entries are Soviet and German-communist traffic |
| Zenodo API, quoted phrases | "Kod St", "I.301.8.652", "Stanslicki", "szyfr St" | 0 records each; unquoted searches on Myszkowski, "Biuro Szyfrów", "Polish General Staff cipher 1920" return unrelated records |
| GitHub code search | I.301.8.652, 8563/II, 11794A/II, 222a/II, "Kod St I", Stanslicki, "Myszkowski Riga" | hits are the Cyphersolver catalogue's "help solve" pages and sweep files, the contributor's own private working files, and unrelated text; no reading |
| Google Books full text (volume feed) | "niemożliwa do odszyfrowania" Helsingfors; "Depesza No. 402"; "nazwiska oficerów niemieckich" Kopenhaga; "Myszkowski mu do Warszawy"; "Kapitan Myszkowski" Łotewską delegacją; "sam szef sztabu armii łotewskiej"; "starszy miarodajny oficer"; "nasz No. 11794"; "11794/II"; "8563/II"; "222a/II"; "Kod St I"; "Kodu St I"; "szyfru St I"; "Szyfry St I-XL"; "rozdzielnika do Szyfru"; Stanslicki szyfr kod 1920 | no printed text of any of the four telegrams. The code's name occurs in Nowik (2004) and in *Przegląd Historyczno-Wojskowy*; *Dokumenty i materiały* II (1961) and *Materiały archiwalne* (1957) have snippets of protocols of Polish-Latvian military talks naming Captain Myszkowski (see below) |

## Literature on the code and the Cipher Bureau

- **Grzegorz Nowik, *Zanim złamano "Enigmę"... Polski radiowywiad podczas wojny z bolszewicką Rosją 1918-1920*
  (Warsaw 2004).** Snippets only. Names "Kod St I" and "Szyfr St I-XL" (forty variants for traffic between the
  Supreme Command, posts abroad and district and front commands), the army codes St II and St IV and the ciphers Jota I
  and Jota V, and gives in footnotes 165-170 the CAW signatures of the code and cipher papers. It describes the
  Polish systems in outline; no snippet gives code values or a decipherment of an outgoing telegram. Not read in
  full: whether the book prints any of these four telegrams, or says where a copy of Kod St I is, is not known.
- **Marek Grajek, "Documents of Polish-Soviet War of 1919-1920 Codebreaking", HistoCrypt 2021
  (doi 10.3384/ecp183158).** Inventories the WBH files of the Cipher Bureau (including the outgoing cipher sheets);
  describes the Soviet keys, not the Polish ones.
- **"Kryptologia w II RP - od Rewolucji do Enigmy"** (niepodlegla.gov.pl, read from the Internet Archive copy), after
  Nowik: Capt. Józef Stanslicki, head of the Cipher Section from February 1919, made "the station code St." and the
  ciphers "St. I-XL". No technical detail.
- **Adam Adrian Ostanek, "Rozszyfrowana wojna...", 2021 (doi 10.31648/pw.6860).** The Cipher Section first worked on
  enciphering Poland's own correspondence with posts abroad. No code values.
- **Jacek Tebinka, *Acta Poloniae Historica* 84 (2001).** British codebreakers read the Polish military attachés'
  code "only sporadically" (summary seen; the period covered not checked). No published decrypt located.
- **The WBH files themselves.** The issuing order of 17 Sep 1919 (I.301.8.647 part 2, PDF p. 24, Sz. No. 11401/II)
  introduces "Kod St I i Szyfry St I-XL", the cipher indicator at the head of each telegram and the distribution list
  on pp. VIII-IX of the code; the draft of 11794A/II concerns the return of an unopened new distribution list for
  "Szyfr St I". No copy of the code or of a cipher table was found in I.301.8.640 (all 907 pages viewed at
  contact-sheet resolution) or among the form pages of I.301.8.629, 630 and 647 (read by docket).

## Printed sources not available in full

- Nowik 2004 (above) and its 2010 continuation.
- *Dokumenty i materiały do historii stosunków polsko-radzieckich* II (Warsaw 1961) and *Materiały archiwalne do
  historii stosunków polsko-radzieckich* (1957): snippets of a protocol of Polish-Latvian military talks ("kapitan
  Myszkowski oraz czterech polskich oficerów ... Delegacja łotewska przedkłada po kolei zmiany ..."). This is the
  context of 6806 (a Latvian delegation to Warsaw); whether the volumes print the telegram is not known.
- The 1964 volume III of the same series was used for telegram 6442 (credited); it has no text of these four.

## Contamination

The wording of the drafts of 222a/II and 11794A/II was known to the analyst before the table was applied to their
sheets (both had been read on the scans while looking for cribs), and the wording of the other drafts was partly
seen during the draft search; the one draft opened only after the table was frozen is that of 3897A/II, which is not
in this target. The OCR of the draft pages was in the letter model used to build the first tables; the model was later
rebuilt without it, but most of the earlier values were kept. The numbers in NOTES.md ("The key") are therefore retrospective checks of values on cipher text the
table had not been fitted to, not blind tests of wording.


## Additional telegrams checked on 11 December 2026

The WBH 640 and 652 catalogue sweeps list 6655, 6756 and 7020 as open cipher sheets. The 6756 entry
identifies p. 130 as another witness to the Bucharest message. The 41748/II and 25400a/II drafts are
contemporary sources. The order on 647/2 p. 8 is related to 3842/II but has different wording.

| Search | Result |
|---|---|
| Cyphersolver PRs in all states, 6655, 6756, 7020, Kod St, I.301.8.640 and I.301.8.652 | This contribution and an unrelated result on Alessandrino. The earlier issue search for rzymdwa, Militpologne and the shelfmarks found no relevant issue. |
| Zenodo records, exact phrases I.301.8.640, I.301.8.652, Kod St I, 41748/II with Rewal, 3842/II with Bukareszt, 25400a/II, rzymdwa, Militpologne | No records returned. The earlier depositor checks for Shobrook and Prizmic found no matching deposit. |
| GitHub code, first six Zenodo queries | Only research scripts for the shelfmarks. No reading located. |
| Web search, “W depeszach Witka” “szyfrowany” 41748 Rewal, “Wyszkolić” “z Dow. Armji” “Suryna” 25400 1920, “3842/II” “Szyfr” Bukareszt 1920 kurjerem, “Kod St I” “I.301.8.640” 1920 cyphersolver | No matching reading located. |

The searches of DECODE, Cryptiana, Lasry and the literature above apply to the system. The printed-source
limits still apply. The 7020 draft and related correspondence had entered the earlier OCR corpus. All three
readings use information seen during reconstruction. None is offered as a blind test.


## The printed texts for Lida and Helsinki

The catalogue entries 7169 and 6559 list the sheets as open. Two earlier publications give the contents,
in whole or in part. Neither publication inspected here shows a numerical decryption of the WBH sheet.

* **7169.** The searches “7401/III” Wilna Szeptycki, “29285/II” “7401/III” and “Sprawa Wilna w lipcu 1920 roku”
  locate Wacław Jędrzejewicz, [Zeszyty Historyczne 17 (1970), pp. 140–141](https://kulturaparyska.com/pl/publication/download/2226#page=142).
  The dispatch number, date, recipient and quoted wording match. The opening is also cited in Nowik (2004).
* **6559.** Google Books fragments for Andrzej Pepłoński, *Wywiad w wojnie polsko-bolszewickiej 1919–1920*,
  text at note 58, quote the question and summarize the telegram of 26 August to Col. Pożerski. Searches for
  “czy w związku z obecną naszą sytuacją” Finlandia and “38106a” “38555” located no second decipherment.
  The AAN document behind the quotation has not been inspected.
* **Repository and deposits, 11 December 2026.** Cyphersolver PR numbers searched as text, 6559 and 7169.
  Issue terms 38106a and 7401/III. GitHub code and Zenodo searches paired 38106a with Helsinki and 7401/III
  with Lida. No earlier unit alignment appeared. The wider searches and limits above still apply.

## 7168, 6850, 6843 and the Vienna sheet of 6732 (searches of 11 December 2026)

The catalogue lists all four sheets as open ("No exact reading was located in the sources checked"). Its vetting
fields record DECODE, Tomokiyo, Lasry, the editions and the literature as checked with no match.

* **Cyphersolver PRs and issues (all states).** Searched for 29198, "7168", 12480, "6850", 11970, "6843",
  "279/II", "6732", Fleissner, Sewastopol and "Kod St": the only hits were #1926 (this target), #761 (dudout_dorffler1773)
  and #442 (mccarty1911), both unrelated.
* **GitHub code.** "12480/II" and "11970/II" occur only in the catalogue's own solve pages and the sweep candidates of
  8 December 2026, plus an unrelated record; "29198" Bukareszt 1920 and Fleissner "Handbuch der Kryptographie" 1920 szyfr
  returned nothing.
* **Zenodo.** The exact phrases "29198/II", "12480/II", "11970/II" and "Kod St I": no records.
* **The draft of 279/II.** 630/1 PDF p. 79 (folio 78), items 3 and 4, was read on the scan for the Vienna and Washington
  orders. It is an unpublished draft, not a decipherment.

No earlier reading of these four sheets was found. `prior_solution.exists` stays "unknown" because neither the 1920
volume of the PISM series nor every Polish-Romanian or Polish-Yugoslav documentary edition was searched in full text.

## Budapest, Paris and Riga, 11 December 2026

The Cyphersolver catalogue listed 6258, 6408 and 6419 as open. In the repository PR search, 6419
returned two unrelated Mediceo discussions. Searches for 6258, 53984, 6408, 48778, 49533 and 57352
returned nothing. Issue searches for 53984, 48778 and 57352 also came up empty. GitHub code and
Zenodo searches paired “53984/II” with Budapest, “49533/II” with Dowbor and “57352/II” with Riga.
No corresponding decipherment appeared.

Web searches used “53984/II” “Ukraińców” Rumunję 1920 depesza “naddnieprzańskich”, “48778” “49533”
Dowbor 1920 “wizy” pułkownikowi rozejmu Wrangla, “udzielenie wizy” “wskutek zawarcia rozejmu” 1920
Wrangla telegram Paryż Kuliński, “57352/II” “Ryga” Matuszewski 1920 depeszy, “57352” “sprawdzić
i powtórzyć” 14 grudnia 1920 Matuszewski szyfr 640 and “I.301.8.640” “Riga” 57352 Polish cipher
December 14 1920. No earlier reading was identified. The limits on the searches above still apply.

## Helsinki, 11 December 2026

The catalogue listed 7039, 7034 and 6678 as open. Searches of Cyphersolver PRs for those identifiers and
28161/II, 27717/II and 43030/II returned no matching PR. Issue searches for each office number were also
empty. GitHub code and Zenodo searches paired each quoted office number with Helsinki. No matching records.

Web searches used “nie walczy żaden fiński oddział” “1920” Helsingfors 7499, “po naszej stronie” “fiński oddział”
“1920” 24729 depesza Finlandja, “Helsingfors” “nazwiska” “oficerów niemieckich” “42973” 1920 attache and
“I.301.8.640” “27717/II” “28161/II” cipher Polish military Helsinki. No matching decipherment was identified.
The two July messages carry the same reference. The September request resembles the earlier draft 222a/II
but has a different date, reference and closing phrase.

## 6405, 6388 and 6367 (searches of 11 December 2026)

The catalogue lists all three sheets as open ("No exact reading was located in the sources checked").

* **Cyphersolver PRs and issues (all states).** Searched for 47522, 46925, 47548, 46929, 58407, 58935, "6405", "6388", "6367"
  and Korosteń: no hits.
* **Zenodo.** "46925/II" and "46929/II": no records; "58935": ten unrelated records (biology, medicine, transport).
* **Print.** The 6442 print (15 October 1920) reports the raid on Korosteń and its date, the same event as 6405, and
  names Savinkov; it is a different telegram, used here as a parallel, not as the plaintext of 6405.

No earlier reading of these three sheets was found; `prior_solution.exists` stays "unknown" for the reasons above.

## 6396 and 6311 (searches of 11 December 2026)

The catalogue lists both sheets as open.

* **Cyphersolver issues and PRs (all states).** 46977, 47528, 51260, 45838, "6396" and "6311": no hits.
* **Zenodo.** "46977/II" and "51260/II": no records.
* **Google Books full text.** "tekst umowy o rozejmie" finds the printed armistice texts of October 1920 (for example
  *Dokumenty i materiały do historii stosunków polsko-radzieckich*, 1964), not this telegram; "46977/II" and
  "51260/II" find only unrelated catalogue numbers; "odpowiednią sumę pieniędzy" with Ryga and 1920 finds no telegram.

No earlier reading of either sheet was found; the limits on the searches above still apply.

## 7035 (searches of 11 December 2026)

The catalogue lists the sheet as open.

* **Cyphersolver issues and PRs (all states).** 27376, 27740 and "7035": no hits.
* **Zenodo.** "27740/II": no records.
* **Google Books full text.** "27740/II" finds only unrelated tables; "wobec ataków bolszewickich na linję Dniestru"
  finds general histories of the 1920 war, not this telegram; "stan oblężenia" with Besarabji, 1920 and rząd rumuński
  finds nothing.

No earlier reading of the sheet was found; the limits on the searches above still apply.

## 6435, 6481 and 6410 (searches of 11 December 2026)

The catalogue lists the three sheets as open.

* **Cyphersolver issues and PRs (all states).** 23525, 23919, 31148, 31739, 46932, 47000, "6435", "6481" and "6410": no hits.
* **Zenodo.** "23919/II", "31739/II" and "47000/II": no records.
* **Google Books full text.** The three register numbers find only unrelated tables. "Gazeta Warszawska" with Lüttwitz,
  Bauer, Bischoff, Budapeszt and 1920 finds nothing; "belgijskich oficerów" with 1920 and wojska polskiego finds general
  histories of the war; "sztab generała Nolleta" finds printed documents on the Inter-Allied commission in Berlin
  (for example *Bitwa warszawska 13-28 VIII 1920*), not this telegram.

No earlier reading of these sheets was found; the limits on the searches above still apply.
