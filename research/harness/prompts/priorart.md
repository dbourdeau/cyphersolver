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
2. **Held here?** `python research/archive_sweep_2026-10/known.py "<surname>" "<other surname>" "<shelfmark core>"`
   (distinctive forms: surnames, the fonds id, not "Brev"). Ignore hits inside the sweep's own folder. Then
   `python research/sweep_2026-11-11_german/decode_search.py "<surname>" ["<term>" ...]` (DECODE; shallow, "0" is
   weak evidence).
3. **Tomokiyo and Lasry (all mandatory).** `grep -i "<surname>" unsolved.htm` in the repository root (snapshot of
   Tomokiyo's list), **and grep it for the shelfmark core and every record number** (e.g. `LEG,54,DOC.13`,
   `2208053`, the DECODE R-number): when the writer is unknown, the shelfmark is the only key. (The gold test of
   30 Nov 2026 missed Tomokiyo's own "solved" note on PTR,LEG,54,DOC.13 because only names were grepped.)
   A heading or label **"Solved"** on the entry outranks its older body text: read the whole entry to its end (his
   later notes come last, e.g. "In 2023, I found this was ... deciphered in the nineteenth century") and follow the
   pages it links. If it names the decipherment, the verdict is `read` with that citation. a web search `site:cryptiana.web.fc2.com <surname>`, and a web search on the correspondents with
   "cipher" and "Lasry" or "HistoCrypt" or "Cryptologia". All three go in `searches`, even when empty.
4. **Edition or calendar.** Name the printed edition, register or calendar that would cover this letter
   (for Danish/Norwegian material e.g. Kancelliets Brevbøger, Danske Kancelliregistranter, Diplomatarium Norvegicum,
   Norske Rigs-Registranter, Aktstykker; for 20th-century foreign-ministry files, published document series and
   histories of the cipher service). **Try to open it at this item**: archive.org full text answers curl,
   `https://archive.org/services/search/beta/page_production/?service_backend=fts&user_query=<"name" words>&hits_per_page=50`
   (page hits with `identifier`, `page_num` and a snippet; open the page at
   `https://archive.org/details/<identifier>/page/n<page_num>`), then Google Books. "Cipher undeciphered" in an old
   calendar usually means the editor printed the text. If no edition would plausibly cover the item (a 20th-century
   ministry box, a private family file), say so with the reason: that is an answer, not an unopened edition.

Run at least three distinct searches for this document; record each with its result, including the empty ones.

## Verdict

- `read`: a decipherment of **this** document exists: written on it or filed with it per the catalogue, printed in
  an edition, or published. `closed` must give the citation: URL or book + page, and a short quote or exact
  description. No citation, no `read`.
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
{"n": 931, "verdict": "pass | read | duplicate",
 "closed": "only for read/duplicate: exact citation",
 "names": ["Peder Svave (guess for 'Peter Schwaue')", "..."],
 "searches": [{"query": "...", "result": "what it showed, 12+ characters"}, "... at least 3"],
 "prior_art": {"decode": "what was searched on DECODE and found", "tomokiyo": "...", "lasry": "...",
               "edition": "which edition/calendar was looked for, whether opened at this item, what it says",
               "literature": "..."},
 "duplicates": "known.py terms run and result; DECODE search terms and result",
 "edition_unopened": "an edition that would cover the item but could not be opened, or empty",
 "notes": "anything the next stage should know (where the original is, a key mentioned, a sibling read elsewhere)"}
```

Every prior_art value says what was searched and what came of it ("not on DECODE (searched Svave, Schwaue)"); never
leave one empty. Do not write anywhere except the output file. Never get round a CAPTCHA or login wall.
