# Lambeth Palace Library, remaining terms sweep (2027-01-01)

Run by William L. L. Williams V (willwilliams111) with Claude Opus 5.5 (Anthropic), 1 Jan 2027. A small sweep. It takes
up the "What is left" list of `research/sweep_2026-11-13_lambeth/` (which followed `sweep_2026-11_uk_ireland`, "cipher",
and `sweep_2026-11_uk_retest`, "cypher") and runs the terms those sweeps did not. No login, no browser check, no claim
issue.

**Result: no new lead; `candidates.json` is `[]`. One bare key description goes to `key_leads.json` (MS 932 ff. 58, 60).**

## Route

The Lambeth CalmView catalogue, as in the 13 Nov sweep: GET `advanced.aspx?src=CalmView.Catalog`, POST the form with
the term in "Any Text", one request every 3 s, browser User-Agent, cookie jar. New this time: the result list is paged
20 at a time, and the earlier script followed a "Next" link that the page draws as a postback, so it stopped at 20.
`calm_all.py` posts back the page-size selector (`ctl00$main$TopPager$ctl15` = `0`, "All") and keeps every row.
Record pages were read with `../sweep_2026-11-13_lambeth/calm_record.py`. About 90 requests in all; no 403, 429 or 503.

## Terms and hit counts (CalmView "Any Text"; whole words in description text)

| Term | Records | What they are |
|---|---|---|
| in code | 462 | "in" AND "code": canon law, codes of practice, 20th-century files. Eight rows dated before 1850 read: MS 645 (Charles II's family letters, code-name key and "partly in cypher, with decyphering in the hand of Charles II": already judged in `sweep_2026-11_uk_retest`), MS 932 (below), MS 3273 (below), QAB and SPG volumes (rules, accounts) |
| code | 30,014 | The word is in the catalogue's "Persons Code" and "Places Code" fields, so it matches nearly every record. Rows carrying cipher, cypher, telegraph or code book: 2, both the surname Code (TA 676/2-3, leases) |
| characters | 35 | All read: Greek or Hebrew characters in manuscripts, "characters" in sermons and plays, the Carew MSS fonds |
| secret writing | 22 | "secret" AND "writing": Carew calendar items (secret letters in clear), MS 690 (Tillotson, below), MS 930-933 (miscellanies; MS 930 already in `uk_retest`), Talbot Papers MS 3199, 3206 (no cipher named) |
| figures | 267 | Statistics, drawings of carved figures, a book of figures sent by Tobie Matthew (MS 5194b p. 52); 40 rows dated before 1850 read, none a cipher |
| alphabet | 57 | Library catalogues, armorials, coronation orders; Pelham to Captain Yorke, 25 Dec 1579 (MS 597 p. 158a, "I have sent you an alphabet to write unto me hereafter in secret") and Pelham to the Queen, 31 Jan 1580 (MS 597 p. 228): the Pelham cipher, already tracked (`uk_ireland`; catalogue 866 names it as a key lead) |
| shorthand | 84 | Out of scope (shorthand): court and conference transcripts, MS 690 (Tillotson), MS 1719 ff. 53-62 (Secker's letters in shorthand, 1743-87), MS 3190 (Stillingfleet's sermons) |
| undeciphered | 4 | MS 615 p. 522, MS 624 pp. 224, 233, MS 3597: already judged in the 13 Nov sweep (the Carew Calendar gives the key; MS 3597 is illegible Latin) |
| deciphered | 10 | Same as the 13 Nov sweep, plus the Shrewsbury Papers fonds note (below) |
| decipher | 9 | Same as the 13 Nov sweep (hard-to-read minutes, a court roll, a portrait label) |
| Constantinople | 503 | Run only to find the Shrewsbury item named in the fonds note; only the Shrewsbury rows were read |
| ziffer, cyfer, cypher'd, cifer, cypherd, sypher, cryptogram, enciphered | 0 each | |

## Items opened

- **MS 694-710, Shrewsbury Papers (fonds record)**, left unopened by the 13 Nov sweep. Its "deciphered" is one sentence:
  Peter Proby sends the Earl news "from France, Italy, the Low Countries and from Constantinople, the last when
  deciphered" (MS 705 f. 37). The item record: Peter Proby to the Earl of Shrewsbury, 12 Dec 1592, 1 p., seal, torn. A
  letter that says news will follow once deciphered; no ciphertext is named. Not a lead.
- **MS 3273 f. 13 (Beloe Papers)**: Henry St John (Bolingbroke) to "-", Whitehall, 20 July 1711, "fortunes of various
  persons designated by code". It is the letter printed in Gilbert Parke, *Letters and Correspondence of ...
  Bolingbroke* (1798), vol. I, pp. 279-282, to the Earl of Orrery (the warrant for his title, the club of "ten or
  twelve places filled", Lord Nottingham, Sir Thomas Hanmer; archive.org `lettersandcorre00parkgoog`, OCR read). The
  print names the persons, so what the original gives in code names is read. Not a lead. (Whether every code name in
  the original is resolved in the print was not checked; no image is online.)
- **MS 932 ff. 58, 60**: "A code or method of secret writing, n.d. 1 + 1 ff.", bound among the papers of John Leyburn,
  Bishop of Adramite, Vicar Apostolic of the London district (letters of 1693-1695 on either side). A key or method with
  no ciphertext named: `key_leads.json`. Not searched before in the repository (`git grep` on "MS 932" and "method of
  secret writing" in every sweep README, candidates and key_leads file: no hit).
- **MS 690**: Tillotson's memoranda book, mainly in his shorthand, deciphered by Philip Gibbs and printed by Birch
  (1753). Out of scope (shorthand) and read.
- **MS 645**: judged in `sweep_2026-11_uk_retest` (Charles II's own decipherings, Birch).

## Duplicates and prior art

- `git grep` of every `research/*/README.md`, `candidates.json` and `key_leads.json` for "MS 932", "method of secret
  writing", "Beloe" and "MS 3273": no hit.
- Bolingbroke: Parke 1798 read for the letter of 20 July 1711 (above).
- Not run: DECODE, Tomokiyo's list and Lasry's papers for the MS 932 key (there is no ciphertext to find).

## What is left

- MS 932 ff. 58, 60 needs a look at the leaves (no images online; Lambeth's image service is by order). If the method
  belongs to the Vicars Apostolic, ciphered letters of Leyburn's circle (Westminster Diocesan Archives, the English
  College in Rome) may use it.
- Old spellings tried here found nothing. CalmView matches only whole words of the description, so cipher in the big
  letter series (Bacon, Shrewsbury and Talbot, Gibson, Fairhurst, Carew) is found only where a cataloguer wrote it;
  none of them has free images online, so paging is not possible from outside.
- `COVERAGE.md` still lists Lambeth as blocked; it is not (not edited here, as the brief says).
