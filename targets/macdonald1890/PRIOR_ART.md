# Prior art: Macdonald to Bowell, 21 July 1890 (catalogue 5299)

Searched on 11 December 2026. Result first, then each source with what was asked and what came back.

**No prior reading located in the sources below.** The telegram is known and listed as unread: by Matthew Brown (2021, no key, no plain text), by
Undeciphered.ca ("Key unidentified", "I have recommended Carling to [six undeciphered words]"; page fetched again on
11 December 2026) and by this catalogue (5299, open). What existed before: the transcription (Brown; corrected by
Jeff Fedor to "Use McGee cypher"), the identification of the book (Brown), the six Slater numbers with "remand" as
the first word (Undeciphered.ca), and Undeciphered.ca's statement that an exhaustive sweep of 25,000 numbers and the
five printed methods found nothing. With "remand" the first word gives *recriminatory* at 300; the other five give
Elliot, on, bureau, statistics, staff.

## Sources searched

| Source | What was asked | Result |
|---|---|---|
| Matthew Brown's list of Macdonald's coded telegrams (Google Sheet linked from Klaus Schmeh's Cipherbrain post of 30 June 2021, "Wie Matthew Brown die verschlüsselten Telegramme des ersten kanadischen Premierministers löste"; 122 rows) | the row of 21 July 1890 (IdNumber 559036) | present; key and plain text empty |
| Comments under that post, among them George Lasry's of 3 July 2021 | the telegram, its code words | Lasry reads four other telegrams there (25 June 1890, 29 March 1890, 13 December 1890, 7 February 1891); nothing on this one |
| Undeciphered.ca (Prabal Gupta): the site's data file of 865 entries, its reference catalogue, the GitHub repository prabal-rje/undeciphered-canada (issues #1-#12, all closed; no pull request; last push 30 November 2026); the entry page fetched 11 December 2026 | the entry macdonald-1890-07-21-lac559036; issues #6 and #10 | "Key unidentified"; issues #6 and #10 are corrections of the transcription and of the shelfmark, both closed; no solve issue |
| Cyphersolver: `catalogue.json`, `targets/`, `research/`, issues and pull requests (open and closed) | Macdonald, Bowell, Caron, Langevin, Colville, McGee, the LAC image numbers | catalogue 5299 (open; `docs/solve/5299.html` is its help-solve page); the Canada sweep note of 8 December 2026 records the lead; no target, issue or pull request |
| DECODE: list of all 10,106 records | Macdonald, Bowell, Caron, Langevin, Colville, Slater, Ottawa | no record |
| George Lasry's list on Cryptiana (GL.htm) | Macdonald, Slater, Canada | nothing |
| Cryptiana (S. Tomokiyo), "Codebreaking" and the list of unsolved ciphers | Macdonald, Slater | describes Matthew Brown's work of 2021 only; no reading of this telegram |
| Zenodo (records API) | `Macdonald AND Bowell`; `McGee AND (cipher OR cypher)`; `"Slater" AND "Telegraphic Code" AND Macdonald`; `"Knights of Labor" AND Elliott AND "Labour Statistics"` | 0 records for each |
| GitHub code search and repository search | Macdonald Bowell McGee cipher; "McGee cipher"; "Moluccas" "oxygenated" "capitulated" | only the Undeciphered.ca repository |
| Google Books feed (full text) | "Elliot on Bureau Statistics staff"; "McGee cypher" / "McGee cipher" Macdonald Bowell; "put Elliot" Carling statistics | nothing relevant |
| Joseph Pope, *Correspondence of Sir John Macdonald* (1921), full text at archive.org (`correspondenceof00macduoft`) | Elliot, bureau, statistics, 21 July 1890 | no Elliot; no letter or telegram of that day |
| Web search | the plain text and the names | nothing |

## Recheck before submission, 12 December 2026 (04:40-04:55 UTC)

| Source | What was asked | Result |
|---|---|---|
| Cyphersolver `main` at f1c8b7c2 | catalogue (5,210 entries), `targets/` | 5299 open; no target for Macdonald, Bowell or the McGee cypher |
| Cyphersolver open pull requests | the changed files of all 41 open pull requests | no file under a Macdonald, Bowell, Caron, Slater or McGee folder; `hill1893` (Slater, offsets 200 and 400) is the only Slater target and is not touched |
| Cyphersolver issues and pull requests, all states | 5299, Macdonald, Bowell, Caron, McGee, Slater, Langevin, the LAC image numbers, Moluccas | 5299 only as an unrelated number in #357 and #424; Slater only in #1938, the reader check of `hill1893` |
| Undeciphered.ca, live pages | the entry macdonald-1890-07-21-lac559036, the Macdonald-era page, the unsolved page | "Key unidentified", "STILL UNSOLVED"; no reading |
| prabal-rje/undeciphered-canada | commits and issues | last push 30 November 2026; issues #1-#12, all closed; nothing new |
| Zenodo records API (through a fetch agent; direct calls get HTTP 403 here) | `Macdonald AND Bowell`; `McGee AND (cipher OR cypher)`; `"Slater" AND "Telegraphic Code"`; `Macdonald AND telegram AND 1890` | 0 records for each |
| DataCite | Macdonald Bowell cipher; McGee cypher; Slater Telegraphic Code Macdonald | 0 records for each |
| GitHub code and repository search | "Moluccas" "oxygenated"; "McGee cypher"; "McGee cipher"; "Bureau Statistics staff"; e008466002; lac559036; repositories: macdonald cipher, slater telegraphic code, mcgee cypher, macdonald bowell | only the Undeciphered.ca repository and Cyphersolver's own catalogue pages |
| Google Books feed (full text) | "Elliot on Bureau Statistics"; "McGee cypher"; "McGee cipher" Macdonald; "Moluccas oxygenated"; "put Elliot" Carling | nothing relevant |
| Comments under Schmeh's post of 30 June 2021 | Bowell, Caron, McGee, 1890 | none |

The public prior-solution status stays unknown because of the access limits below.

## Access limits

- Bowell's papers (LAC MG 26 E, vol. 8, pp. 3770-3989): not digitised. A decode on the received copy would be a
  reading of the time.
- Canadian newspapers of 1890 beyond the Toronto World and the Montreal Echo (used for Elliott, not for the
  telegram).
- The LAC catalogue itself: it refused scripted requests (HTTP 403 at the first request); the images were fetched
  by number from the image server.
