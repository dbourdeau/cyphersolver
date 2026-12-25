# Whaling logbooks on archive.org sweep (24 Dec 2026)

Reserved in issue #3727. Whaling and maritime logbooks and journals digitised on the Internet Archive, searched through
their catalogue descriptions. No earlier sweep covered them (grep of research/ for the collections, ship and keeper
names found only one unscreened `ia_meta/filt.txt` line for `journalofgeorgem00geor`).

## Method

- `harvest.py <collection>`: archive.org `advancedsearch.php`, `collection:<name>`, fields identifier, title,
  description, date; 500 rows a page, 3 s between requests. No 429 or 403.
- Collections found with a query for whaling/logbook titles and subjects (6,302 texts) and harvested in full
  (`collection_counts.json`, 7,227 records): providencepublicnicholson 751, newbedfordwhalingmuseumlogbooksandjournals
  2,072, newbedfordwhalingmuseummanuscripts 273, newbedfordfreemaritimelogbooksandjournals 454,
  nantucket-historical-association 843, pemlogbooks 338, pemphillips 1,964, marthasvineyardmuseum 109, mmmlibrary 348,
  essexlogbook 75.
- Title + description grepped for cipher, cypher, "in code", code(d), cryptogram, secret writing/alphabet/code,
  shorthand, hieroglyph, unknown script, private code/signals, signal book. 22 hits: 11 USS Essex log summaries
  (navy signal codes, International Code), 5 printed PEM signal books and codes, and the 4 rows below.
- Every hit item opened on archive.org; the four rows' PDFs downloaded and screened as contact sheets (12-30 dpi), the
  code pages at 110-250 dpi. Page images are not committed.

## Rows (`candidates.json`)

1. **Marcus of Fairhaven, 1844-46** (Nicholson, `journalofmarcuss00marc`): two pages of code with the keeper's own key
   on the leaf (a e i o u y t n s r = 1-9, 0). Letters to "Dear sister" and probably "Dear Isabel", plus two songs used
   as cribs. Read since: `targets/marcus1844/` (PR #3734).
2. **Moctezuma of New Bedford, 1844-47** (`journalofmoctezu1844moct`): a later slip gives first mate Moses G. Tucker's
   key (1-9 = a e i o u l m n r); coded phrases stand inside the log lines from leaf 0014 on
   (found after the sweep, issue #3727; about 150 phrases by the finder's count, reading in progress).
3. **George and Martha / Phoenix, 1821-24** (`journalofgeorgem00geor`): "contains entries in code"; not found on the
   low-resolution screen, pp. 33-78 to read.
4. **Georgia of New London, 1833-35** (`KWM-721`): "occasionally kept in a form of shorthand"; probably abbreviation,
   low priority.

## Limits and what is left

- Only catalogue descriptions were searched. Many Nantucket and PEM records have short descriptions, so a code page
  that the cataloguer did not mention is missed; archive.org full text does not help (handwriting OCR is noise).
- Mystic Seaport (research.mysticseaport.org) was looked at first: site search for cipher, cypher, code, cryptogram and
  secret gives only Coll. 238 (Goddard Family), Box 4 folder 7, Henry E. Sprague "Private Telegraphic Code", undated,
  a codebook, not digitised (a key lead with no ciphertext). archives.mysticseaport.org did not connect;
  Phillips Library (PEM) site did not connect; whalingmuseum.org returns 403 to a script.
