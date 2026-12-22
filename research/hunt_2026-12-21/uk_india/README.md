# UK, Ireland and India lane, 21 December 2026

18 records in `ready.json` (1 page image viewed, 17 archive only) and 37 in `held.json`.

## Routes

- **TNA Discovery**, item level, all repositories, through its API. No 403 or 429 at one request every 2-3 s, but
  "cypher" at other repositories failed to parse for 1650-1829 and 1890-1950. The older local pool
  (`research/tna_discovery/hits.jsonl`, 15,121 records) covers that word. Item descriptions were read in full before
  a record went into either file.
- **BL archives catalogue**: script access works.
- **Qatar Digital Library**: 403 to scripts on `www.qdl.qa` and `iiif.qdl.qa`. Read in Chrome, where the check cleared by
  itself.
- **National Archives of India**, Descriptive List of Secret Department Records, vols III and VIII: text search and
  template matching of the footnote "written in cypher" over the page scans, then the hits read on the page.
- **Printed editions on archive.org**, text searched: Malmesbury I-II, Cornwallis I-II, Poona Residency
  Correspondence I-II, CSP Ireland 1574-85, Carew 1601-03, CSP Venetian II, Narrative of the Field Operations (Zulu War),
  Lewin Letters I, Doniol IV-V.

## Terms and hits

Held by other repositories, to 1950 (records returned): "sentence in code" 0; "sentences in code" 0; "message in code" 0; "note in code" 1; "notes in code" 1; "passages in a code" 0; "in a code" 1; "in a secret code" 0; "in shorthand and code" 0; "diary" "in code" 10; "letters in code" 2; "accounts in code" 0; "prices in code" 1; "memoranda in code" 0; "using a code" 0; "uses a code" 0; "coded passages" 0; "coded text" 0; "coded information" 2; "coded correspondence" 0; "coded telegram" 7; "coded telegrams" 4; "coded cable" 1; "code cable" 0; "coded references" 3; "coded postcard" 0; "code writing" 0; "cipher writing" 1; "secret language" 0; "secret message" 0; "secret messages" 1; "mirror writing" 5; "number code" 7; "numeric code" 1; "symbols" "secret" 37; "no key" failed; "cipher letter" 3; "cypher letter" 2; "cypher message" 2; "cipher message" 3; "code message" 0; "cryptogram" 2; "cryptograms" 1; cryptic 44; "in Greek characters" 3; "invisible ink" 9; "secret alphabet" 0; "in cifra" 0; "cifra" 0; zifra 0; "en chiffre" 0; "chiffre" 1; "chiffriert" 0; "enigmatic" 13; undeciphered 25; undecyphered 0; "undecoded" 0; "indecipherable code" 0; "code words" 13; "part cipher" 0; "part cypher" 0; "some cipher" 0; "partly cipher" 0; "partly cypher" 0; "in part cipher" 0; "messages in code" 1; "messages in cipher" 0; "messages in cypher" 1; cipher before the first band shown: 21, 1600-1649: 29, 1650-1699: 26, 1700-1749: 12, 1750-1799: 25, 1800-1829: 20, 1830-1859: 18, 1860-1889: 17, 1890-1909: 31, 1910-1919: 32, 1920-1929: 18, 1930-1950: 32, (wider bands) earliest: 48, 1650-1749: 35, 1750-1829: 40, 1830-1889: 30, 1890-1919: 53, 1920-1950: 41; cypher before the first band shown: 6, 1600-1649: 11, (wider bands) earliest: 14, 1830-1889: 29; ciphers before the first band shown: 48, 1650-1749: 35, 1750-1829: 40, 1830-1889: 30, 1890-1919: 53, 1920-1950: 41; cyphers 14, 1830-1889: 29; ciphered before the first band shown: 48, 1650-1749: 35, 1750-1829: 40, 1830-1889: 30, 1890-1919: 53, 1920-1950: 41; cyphered 14, 1830-1889: 29; enciphered 0, 1650-1749: 0, 1750-1829: 0; "numerical cypher" 0; "numerical cipher" 0; "cypher passages" 0; "cipher passages" 0; "passages in cipher" 0; "passage in cipher" 1; "passages in code" 0; "section in code" 0; "section in cipher" 0; "lines in code" 1; "lines in cipher" 0; "few words in cipher" 2; "postscript in cipher" 0; "in coded form" 0; "cypher notes" 0; "cipher notes" 0; "coded notes" 0; "coded diary" 0; "diary in code" 0; "diary in cipher" 1; "entries in code" 1; "entries in cipher" 1; "in secret writing" 0; "written in code" 15; "partly in code" 13; "mostly in code" 0; "part in code" 0; "coded letter" 6; "coded letters" 2; "coded message" 4; "coded entries" 6; "code letters" 10; "private code" 7; "secret code" 2; "not decoded" 1; "not deciphered" 8; "not transcribed" cipher 0; "unknown code" 0; "unknown cipher" 0; "unknown cypher" 0; "key missing" 3; "without key" 3; "untranslated" 8; "letter in code" 3; "letter in cypher" 9; "letter in cipher" 6; "telegram in code" 9; "telegrams in code" 0; "in numerical code" 5; "love letter" code 0; "code telegram" 7.

BL catalogue phrases: "written in code" 5, "not been deciphered" 4, "in numerical code" 4, "numerical cipher" 7,
"partly in code" 2, "encoded" 10, "coded passages" 0, "undeciphered" at least 50 (first page only; mostly seals and
photographs). QDL phrases: "not been deciphered" 12 records, "written in code" 4, "numerical code" 4, "in cipher"
516 (first page read).

## What was found

- Clinton to Mellish, 25 September 1776: scan and transcript online, eight number groups left unread.
- PRO 31/17/2/1: a parchment in Venetian cipher of 1519, probably the letter Rawdon Brown could not match to a key.
- Harris to Grantham, November 1782: marked "not decoded" by the archive, with decoded siblings.
- Charles II to Coventry, December 1665: in cipher, key in the same collection.

## Excluded after checking

- Malcolm's Persian letters of 1810 (IOR/L/PS/9/67/75, 77, 91) carry their plain text above the cipher, although the
  catalogue says two of them were not deciphered. /88 has no gloss, but the `morier1808` key reads the lines tested and
  /9/68/57 is a clear copy of a letter of the same date and opening. It could be added to that target.
- Cornwallis to Malet, 5 May 1789: printed in clear in Poona Residency Correspondence II.
- Pw Jd 2982: the next item is its decipherment.
- Henry VIII to Gardiner and Knyvet, 1541 (Borthwick CMAY/6/1/1): published deciphered in 1968.
- Shakespear, 1842 (RSAA): solved in the catalogue. Julius Green's prisoner-of-war letters: decoded in print.
- TNA files of 1900-1950 found by these terms: cipher administration or decoded telegrams.

## Calendars

Each record says in `vetting.prior_art.edition` whether a calendar or edition was opened. Opened: Harris, Lewin
(first volume), Malet, the 1519 parchment, Fort Pearson, Clinton (online transcript). Not opened or not found: the others.

## Blocks

Archives Hub, National Library of Wales, NLS manuscripts, Cambridge ArchiveSearch, National Library of Ireland, Library and
Archives Canada and Explore York return 403 to scripts. They were not opened in Chrome: earlier sweeps cover most of them.
British History Online returned 504.

## Left

- Descriptive List vols IV, V, VII and from IX on: not found on archive.org.
- Lambeth, "in code", "characters" and "figures".
- Commonwealth archives (Australia, New Zealand, South Africa, Canada): not reached in this lane.
- HMC reports: only searched for by title; no full-text pass.
- Idzerda, Lafayette III, for the Vergennes letter in `held.json`.
