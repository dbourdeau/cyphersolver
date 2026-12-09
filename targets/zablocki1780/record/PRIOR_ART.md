# Zabłocki (Berlin) to Stanisław August, 1780-1794: prior art

Checked by a Claude agent on 2026-12-03 (UTC), for Malcolm McBratney's Code Breaking project. Checks were done with AI tools; no person checked each record by hand.

## Verdict

**CLEAR as far as checked, with a RISK flag.** No key, transcription or reading of the Zabłocki cipher despatches (AGAD ZbPop 20, 19, 13, 423, 14, 21) found anywhere checked. RISK: Andrew Aymeloglu (with Claude agents) surfaced the scans on 30 Nov 2026 (Cyphersolver issue #1098); his record so far is a survey (scan counts, samples), and no Zabłocki PR, target or claim exists as of HEAD 9175ed23 (2026-12-03T05:11:33Z). Brice Dudout has worked the sibling Deboli files with the cabinet keys (ZbPop 444, 445/452, 451, 453/454), so he could move onto Berlin quickly.

Gaps: DECODE not searched (needs Malcolm's login); HistoCrypt 2026 proceedings: 20 of 28 items seen; Google Books/HathiTrust phrase searches not run; Tomokiyo searched only via web search.

## Sources

| # | Source | Query / method | Date | Result | URL | Quotation |
|---|---|---|---|---|---|---|
| 1 | Cyphersolver catalogue.json | entries 422-427, fresh sparse shallow clone HEAD 9175ed23 | 2026-12-03 | all six: "no decipherment noted"; 30 Nov update from #1098: online, "no decipherment seen on the pages checked"; 425 (ZbPop 423): "Scan 253 has interlinear French over most cipher lines, with two lines unglossed; scans 309 and 421 are clear French. Whether unglossed pieces exist elsewhere in the unit was not established." prior_art: "open as far as checked: no edition of the Berlin correspondence found (checked 26 Oct 2026 ...)" | https://github.com/dbourdeau/cyphersolver/blob/main/catalogue.json | "Keys in the same fonds: ZbPop 445/452 \"Chiffre François ancien avec Mr. Kwilecki ... allant a Berlin\" 1772, 453-454." verify: "compare with the clear Zabłocki files ZbPop 372/373 (1790-91, with the King's answers)" |
| 2 | Cyphersolver targets/ | git ls-tree grep zab/popiel/zbpop | 2026-12-03 | no Zabłocki target; siblings: deboli1786-1791, jablonowski1791 (attempted, nothing transcribed) | repo tree | |
| 3 | research/leads.json | grep Zabł/Zabl/Kwilecki/Popiel | 2026-12-03 | 0 hits | | |
| 4 | archive_requests.json | ar-184..189 | 2026-12-03 | status "received", volunteer null; history: "Andrew Aymeloglu (issue #1098), Claude agents" | | ar-187: "interlinear French over most cipher lines on scan 253, two lines unglossed" |
| 5 | SOLVED_CATALOGUE.md | grep Zabłocki | 2026-12-03 | no Zabłocki row (only an unrelated "Zabern") | | |
| 6 | GitHub search (gh api search/issues) | repo:dbourdeau/cyphersolver is:issue/is:pull-request: Zablocki, Zabłocki, ZbPop, Popiel, "Stanislaw August", Berlin, Aymeloglu | 2026-12-03 | Zabłocki: 0 issues, 0 PRs. ZbPop: issue #1098 (open, aaymeloglu, 30 Nov) and Deboli PRs #169, #261, #283, #293, #298, #372. Aymeloglu's other items: none on Zabłocki. PR #1112 (dbourdeau) "Apply issues #1098-#1103 ..." | https://github.com/dbourdeau/cyphersolver/issues/1098 | |
| 7 | Cyphersolver targets/deboli1786/NOTES.md | grep 445 | 2026-12-03 | Dudout checked the cabinet keys against Deboli table 3865 | | "known-keys: ZbPop 444 (older code, targets/deboli1787), 451, 445/452, 453/454 (key collections 1765-1792), deboli1788 K4 and deboli1789 keys: none is table 3865" |
| 8 | Zenodo API | Zablocki; "Zabłocki"; Deboli; Kwilecki; Zbior Popielow; "Stanislaw August cipher"; "Polish diplomatic cipher"; "Berlin cipher 1789" | 2026-12-03 | nothing on Zabłocki/Berlin despatches. Nearby AI-solver deposits seen: 24234623 Wackerbarth-Flemming cipher (14 Nov 2026), 24233428 Wąsowicz 1662-63 | https://zenodo.org/api/records | |
| 9 | arXiv API | all:Zablocki; all:nomenclator; all:"historical cipher" | 2026-12-03 | nothing relevant | https://export.arxiv.org/api/query | |
| 10 | HistoCrypt 2025 (Poznań) proceedings | table of contents, 18 papers | 2026-12-03 | none on Polish 18th-century ciphers | https://dspace.ut.ee/bitstreams/cc917f29-31e6-49e6-8380-3951ae32837a/download | |
| 11 | HistoCrypt 2026 (Amiens) proceedings | collection page, 20 of 28 items seen | 2026-12-03 | none on Polish ciphers; page 2 not reachable (robots.txt) | https://dspace.ut.ee/collections/70b1d875-afc3-46a7-819a-cb425b29689d | |
| 12 | HistoCrypt 2018 etc. | web search hits: Turing 2018; Grajek; Borowiak & Grajek; Megyesi et al. keys paper | 2026-12-03 | none on Zabłocki or 18th-century Polish codes | ep.liu.se/ecp/149/018; ecp.ep.liu.se articles 158, 391, 404 | |
| 13 | Dorota Dukwicz, "Nadrabianie zaległości? ...", Przegląd Historyczny 115/1 (2024) | web search, fetched | 2026-12-03 | a 2013 plan by Ewa Zielińska with mathematicians to decipher the King's cipher-only correspondence was not funded and came to nothing; no decipherment published | https://przegladhistoryczny.uw.edu.pl/wp-content/uploads/sites/213/2025/03/PH_2024_1_Dukwicz.pdf | p. 71: "pomysł odszyfrowania zachowanej jedynie w cyfrach królewskiej korespondencji politycznej"; "zaszyfrowanej tajnej korespondencji dyplomatycznej z Wiedniem i Berlinem"; "Projekt jednak nie znalazł uznania w oczach tych, którzy decydowali o finansowaniu nauki" |
| 14 | Jerzy Łojek, "Materiały do historii polskiej służby zagranicznej w latach 1788-1795", Przegląd Historyczny 53/3 (1962) 520-530 | web search, fetched | 2026-12-03 | names Zabłocki as minister-resident at Berlin (1792 list); lists decipherers; no cipher systems | https://bazhum.muzhp.pl/media/texts/przeglad-historyczny/1962-tom-53-numer-3/przeglad_historyczny-r1962-t53-n3-s520-530.pdf | "decyfranci: Józef Giedroyć, Szczęsny Grodzicki, Kazimierz Wygonowski, Karol Zamforzycki" |
| 15 | Maria Rymszyna, "Gabinet Stanisława Augusta", Czasopismo Prawno-Historyczne 11/2 (1959) | fetched | 2026-12-03 | cabinet made and used cipher keys; no systems described | https://pressto.amu.edu.pl/index.php/cph/article/download/56278/45042/142901 | "sporządzanie kluczy cyfrowych i ich użycie" |
| 16 | Zielińska & Danilczyk (IH PAN) edition | via catalogue and Dukwicz | 2026-12-03 | edits Deboli 1780-82 clear letters only; no Berlin volume | rcin.org.pl | |
| 17 | Web searches (Polish/English) | "Zabłocki Berlin szyfr korespondencja Stanisław August depesze"; "Bernard Zabłocki rezydent Berlin 1780 1794"; "Zablocki cipher Berlin Stanislaw August decipherment Popiel"; "Zabłockiego raporty z Berlina 1789"; "szyfry dyplomacji Stanisława Augusta deszyfrowanie"; "\"Bernard Zabłocki\" Berlin sekretarz legacji rezydent" | 2026-12-03 | no edition, key or decipherment found (Wikipedia "Bernard Zabłocki" is a 20th-century microbiologist) | | |
| 18 | Tomokiyo (cryptiana) | web search "cryptiana ... Polish cipher Warsaw 1780s Stanislas" | 2026-12-03 | no Polish 1780s item surfaced (site not crawled directly) | | |
| 19 | Lasry | web search "George Lasry Polish diplomatic cipher 1780s"; HistoCrypt TOCs | 2026-12-03 | nothing on Polish 1780s | | |
| 20 | DECODE (de-crypt.org) | NOT DONE: needs Malcolm's login | | | https://de-crypt.org | Search terms for Malcolm: Zabłocki; Zablocki; Popiel; Popielów; Stanisław August; Stanislas Auguste; Berlin 1780..1794; Warsaw/Warszawa 1789; AGAD; Kwilecki; Deboli |

## Not done
- DECODE live search (login). Google Books / HathiTrust phrase searches: "chiffre" "Zabłocki"; "Zabłocki" "Berlin" "1789" "dépêche"; "Kwilecki" "chiffre" 1772.

## Issue #1098 read in Chrome (2026-12-03)
Read in the user's Chrome (API and curl blocked). Author Andrew Aymeloglu, opened 30 Nov 2026; one author comment attaching the cited scans; one owner comment (dbourdeau: edits applied in #1112). No other participants; "No branches or pull requests".
Quotations: "Nothing above is a reading." / "ZbPop 423, 573 scans: scan 253 has interlinear French over most cipher lines, with two lines unglossed." / "Whether unglossed pieces exist elsewhere in the unit was not established."
Reading: a survey of access, not a decipherment effort. No sign of anyone working the Zabłocki code.
