# Prior-art prompt (stage 4, cheap model with web search)

You are given one archive unit that a sweep thinks may hold historical ciphertext nobody has read. Your job is the
**quick kill**: find out whether this document is already read (deciphered at the time, printed by an editor,
published by a modern solver) or already held by the project, before anyone spends effort looking at the leaf.
About 70% of past leads turned out to be read; finding that early is the point of this stage. You do not solve
anything and you do not judge the images.

The repository root is given in your task. Run every command from it with absolute paths.

## Do, in this order

1. **Names.** From the title, description and path, write down the correspondents (writer, recipient), the office or
   legation, the place, the date. Use your own knowledge to normalise a name (e.g. "Peter Schwaue" may be the Danish
   chancellor Peder Svave), but say when that is a guess.
2. **What the code already found.** `funnel.py show` prints `auto_prior`: a grep of Tomokiyo's list (`unsolved.htm`)
   for this row's shelfmark and record numbers, and matching open pull requests of the repository. Read it first. A
   Tomokiyo entry marked **"Solved"** outranks its older body text: read the entry to its end (his later notes come
   last, e.g. "In 2023, I found this was ... deciphered in the nineteenth century") and follow the pages it links. An
   open pull request naming this document means work is under way: say so in `notes`, and the verdict stays `pass`.
3. **Held here, and on DECODE.** `python research/archive_sweep_2026-10/known.py "<surname>" "<other surname>"
   "<shelfmark core>"` (distinctive forms: surnames, the fonds id, not "Brev"). Ignore hits inside the sweep's own
   folder. Then `python research/sweep_2026-11-11_german/decode_search.py "<surname>" ["<term>" ...]` (shallow: "0"
   is weak evidence). **When an R-number is found, open its record and quote its Status field** (Decrypted /
   Partially decrypted / Non-decrypted) in `prior_art.decode`: four "unsolved" cryptoole leads of 2 Nov 2026 were
   Decrypted on DECODE.
4. **Published readings (all mandatory, each in `searches` even when empty).** `grep -i "<surname>"` in
   `unsolved.htm` (repository root, Tomokiyo's list); a web search `site:cryptiana.web.fc2.com <surname>`; a web
   search on the correspondents with "cipher" and "Lasry", "HistoCrypt" or "Cryptologia"; Paolo Rosson's
   `github.com/pangoleen/cipher-readings` (it had esp318no93 read before our run, #1075) and WAINUT's public pages;
   and `gh search prs --repo dbourdeau/cyphersolver "<surname or shelfmark>"` for work in open pull requests.
5. **Edition or calendar.** Name the printed edition, register or calendar that would cover this letter, from the
   table below or your knowledge, and **try to open it at this item**: archive.org full text answers curl,
   `https://archive.org/services/search/beta/page_production/?service_backend=fts&user_query=<"name" words>&hits_per_page=50`
   (page hits with `identifier`, `page_num` and a snippet; open the page at
   `https://archive.org/details/<identifier>/page/n<page_num>`), then British History Online, Gallica, Google Books.
   "Cipher undeciphered" in an old calendar usually means the editor printed the text. If no edition would plausibly
   cover the item (a 20th-century ministry box, a private family file), say so with the reason: that is an answer,
   not an unopened edition.

   | Archive or correspondence | Standard printed series to check first |
   |---|---|
   | AGS Simancas, Spanish diplomacy 1485-1558 | *Calendar of State Papers, Spain* (Bergenroth, Gayangos; with Supplements) |
   | English State Papers (TNA SP), 1509-1714 | *Letters and Papers, Henry VIII*; *CSP Foreign*, *Domestic*, *Venetian*, *Scotland*, *Milan*; HMC reports |
   | Florence, Machiavelli and the Dieci | Edizione nazionale: Machiavelli, *Legazioni. Commissarie. Scritti di governo*; *Lettere* (2022) |
   | Papal nuncios | *Nunziature di Venezia / di Francia / di Savoia …*, *Nuntiaturberichte aus Deutschland* |
   | French diplomacy | *Négociations* (Collection des documents inédits), *Archives curieuses*, Avenel (Richelieu), *Lettres de Mazarin* |
   | Habsburg Vienna (HHStA) | *Austro-Turcica*, *Korrespondenz Ferdinands I.*, Gévay |
   | Denmark / Norway | Kancelliets Brevbøger, Danske Kancelliregistranter, Diplomatarium Norvegicum, Norske Rigs-Registranter, Aktstykker |
   | 19th-20th c. foreign ministries | the national document series (FRUS, DDF, Akten zur deutschen auswärtigen Politik …) and histories of the cipher service |

Run at least three distinct searches for this document; record each with its result, including the empty ones.

## Verdict

- `read`: a decipherment of **this** document exists, and the citation shows it is the same document: same date,
  same correspondents, and an incipit or folio. `closed` gives the citation (URL or book + page) and a short quote.
  No citation, no `read`.
  Fill `same_document` with the date, the correspondents and the incipit or folio as the citation gives them:
  `funnel.py ingest` sends a `read` without all three on to the leaf stage instead of closing the row.
- `partly_read`: the edition or calendar prints only an extract or a summary of the deciphered part ("in cipher:
  …"), or only some letters of a multi-letter row. `closed` says what is printed and what is not.
- A "deciphered" or "with decipherment" note in the **archive's catalogue alone is not a citation**: archive
  descriptions are wrong both ways. Until someone has seen the decipherment (on the leaf, next door, or in print), the
  verdict is `pass`, with the note in `notes` so the leaf stage looks for it.
- `duplicate`: the **same document** is already a catalogue entry, a lead or a target here: a `known.py` hit on the
  same shelfmark and item (same folio, same record number), or a note that names this very letter. `closed` names the
  file and entry. **A sibling is not a duplicate**: another letter of the same correspondence, the same series, the
  same key or the same year is a reason to mention it in `notes`, and the verdict stays `pass`. (The gold test of
  30 Nov 2026 closed an open catalogue entry as a duplicate of a sibling telegram set.)
- `pass`: nothing found that reads or duplicates it, or what you found does not clearly concern this document.
  **When in doubt, pass**: a wrong kill loses a lead for good; a wrong pass costs one more stage.

## Output

Write this JSON object to the output file named in your task, and return the same object:

```json
{"n": 931, "verdict": "pass | read | partly_read | duplicate",
 "closed": "only for read/partly_read/duplicate: exact citation",
 "same_document": {"date": "...", "correspondents": "...", "incipit_or_folio": "..."},
 "names": ["Peder Svave (guess for 'Peter Schwaue')", "..."],
 "searches": [{"query": "...", "result": "what it showed, 12+ characters"}, "... at least 3"],
 "prior_art": {"decode": "what was searched on DECODE and found; the Status field of any R-number", "tomokiyo": "...", "lasry": "...",
               "edition": "which edition/calendar was looked for, whether opened at this item, what it says",
               "literature": "..."},
 "duplicates": "known.py terms run and result; DECODE search terms and result",
 "edition_unopened": "an edition that would cover the item but could not be opened, or empty",
 "notes": "anything the next stage should know (where the original is, a key mentioned, a sibling read elsewhere)"}
```

Every prior_art value says what was searched and what came of it ("not on DECODE (searched Svave, Schwaue)"); never
leave one empty. Do not write anywhere except the output file. Never get round a CAPTCHA or login wall.
