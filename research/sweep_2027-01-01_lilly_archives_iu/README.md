# Lilly Library, Indiana University (Archives Online) sweep (2027-01-01)

Run by William L. L. Williams V (willwilliams111) with Gemini (searches) and Claude Opus 5.5 (Anthropic; checks and write-up), 1 Jan 2027.
Catalogue searches, then (2 Jan) the first five images of the one candidate. One request at a time, at least 2 s apart, honest
User-Agent; any host that answered 403, 429, 503 or a bot check was left at its first answer (listed below).

The text below is the searcher's report, kept as written apart from formatting; the "Finds" summary and
`candidates.json` / `key_leads.json` are Claude's reading of it, checked against the repo copies of catalogue.json,
research/leads.json, RESULTS.md and the targets/ and research/ folder names.

## 1. Repo Prior-Work Check (dbourdeau/cyphersolver, branch main)

Checked read-only via GitHub raw/API on 2027-01-01:

- catalogue.json (streamed via curl, exit 0): **2 prior Lilly Library entries**:

- Line 60179: Indiana University, Lilly Library, Cryptographic manuscript 1780-1867 (repository: "lilly").
- Line 62441: Indiana University, Lilly Library, Latin American mss. Brazil (ArchiveGrid 914862295) (InU-Li-VAD4659, references Salazar 1814 "Modo en que me entenderé" key in Latin American mss. Argentina).
- *(Note: Ashmole 243 mentions "William Lilly", unrelated to Lilly Library.)*
- RESULTS.md: **0 hits** for Lilly Library / Indiana University.
- research/leads.json (streamed via curl, exit 0): **1 prior Lilly Library lead**:

- Line 34051–34082: Lilly Latin American mss. Mexico II: correspondence "between Maximilian and his government officials, some of it in code" (ArchiveGrid 929027581). Noted that archives.iu.edu returned 403/bot-check on 11 Nov 2026 — on 2027-01-01 archives.iu.edu returned HTTP 200 with zero bot-checks throughout all 37 requests.
- docs/_claims_remote.json: **0 hits**.

## 2. Term-by-Term Hit Count Table (archives.iu.edu, scoped to f[repository_ssim][]=Lilly Library, per_page=50)

| **Term** | **Search URL** | **HTTP Status** | **Hit Count** | **Notes** |
| --- | --- | --- | --- | --- |
| cipher | [Lilly cipher](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=cipher&per_page=50) | 200 | 25 | Mix of qualifying historical ciphers, Max Katz (Jay mss. IV), and fiction/surname noise. |
| cypher | [Lilly cypher](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=cypher&per_page=50) | 200 | 6 | 2 qualifying Lafayette mss. items; rest are arithmetic cyphering book, silver monogram, story title, collection root. |
| ciphered | [Lilly ciphered](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=ciphered&per_page=50) | 200 | 25 | Stemmed identically to cipher in Arclight/Solr. |
| "in cipher" | [Lilly "in cipher"](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=%22in+cipher%22&per_page=50) | 200 | 2 | Lafayette 1782 + War of 1812 dispatch (1814 May 26). |
| decipher | [Lilly decipher](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=decipher&per_page=50) | 200 | 8 | Mostly handwriting/paleography notes, plus Jay mss. IV and Latin American mss. --Brazil. |
| deciphered | [Lilly deciphered](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=deciphered&per_page=50) | 200 | 8 | Stemmed identically to decipher. |
| cryptogram | [Lilly cryptogram](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=cryptogram&per_page=50) | 200 | 7 | Jay mss. IV (wheel, boards, cryptexes), Slocum mss. puzzles, play script *The Cryptogram* (1994). |
| "secret writing" | [Lilly "secret writing"](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=%22secret+writing%22&per_page=50) | 200 | 1 | "Crypto-Set" - a mechanical system of secret writing (Jay mss. IV, Box 14). |
| "invisible ink" | [Lilly "invisible ink"](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=%22invisible+ink%22&per_page=50) | 200 | 0 |   |
| "sympathetic ink" | [Lilly "sympathetic ink"](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=%22sympathetic+ink%22&per_page=50) | 200 | 0 |   |
| code letter | [Lilly code letter](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=code+letter&per_page=50) | 200 | 14 | Includes War of 1812 Telegraphic dictionary (1812) and Latin American mss. --Brazil (already in repo); rest are legal/organizational codes, censused log data, literary essays. |
| code telegram | [Lilly code telegram](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=code+telegram&per_page=50) | 200 | 2 | Collection-level hits: Philippine mss. II, 1594-1908 (LMC 1833) and Welles mss., 1930-1950. Not item-opened. |
| code diary | [Lilly code diary](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=code+diary&per_page=50) | 200 | 5 | Notes for Death on Short Wave (Morse code), plus 4 broad collection/index hits (Hays, Holland, U.S. History, Index to Titles). |
| shorthand | [Lilly shorthand](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=shorthand&per_page=50) | 200 | 42 | Shorthand collections, notebooks, transcriptions, and Miniature shorthand Bible - Abraham Bassano, 1655. |
| "key to" | [Lilly "key to"](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=%22key+to%22&per_page=50) | 200 | 72 | Metaphorical book/article titles (*Key to the Door*, *Key to the Morgue*, *Keys to the Candidates*, etc.). |
| chiffre | [Lilly chiffre](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=chiffre&per_page=50) | 200 | 1 | Literary translation: *La Femme Que Egrene des Chiffres Allemands* (2000–2001). |
| chiffré | [Lilly chiffré](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=chiffr%C3%A9&per_page=50) | 200 | 1 | Same item (normalized). |
| cifra | [Lilly cifra](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=cifra&per_page=50) | 200 | 0 |   |
| cifrado | [Lilly cifrado](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=cifrado&per_page=50) | 200 | 0 |   |
| Ziffer | [Lilly Ziffer](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=Ziffer&per_page=50) | 200 | 2 | Surname in White mss. (Wyc-Zu; Miscellaneous Correspondence). |
| chiffriert | [Lilly chiffriert](https://archives.iu.edu/catalog?f%5Brepository_ssim%5D%5B%5D=Lilly+Library&q=chiffriert&per_page=50) | 200 | 0 |   |

## 3. Qualifying Cipher Candidates Table (Lilly Library)

| **Title** | **Date** | **Shelfmark** | **Exact Catalogue Words** | **Verbatim Link** | **Digitised (Yes/No/Unknown)** |
| --- | --- | --- | --- | --- | --- |
| 1814 May 26 (Bermuda. To Robert Saunders Dundas, 2nd viscount Melville) | 1814 May 26 | War of 1812 mss., 1776-1879 (InU-Li-VAC1213_aspace_VAC1213-01508) | General: Accompanied by a duplicate of above letter dated May 27, 1814, Autographed letter signed. 6 p. 32 cm.; an extract of a letter from a confidential friend to Sir Cochrane, Autographed letter. 2 p. 32 cm.; a dispatch in cipher, Autographed document. 1 p. 32 cm.; and a letter from Robert Barclay, April 1, 1814, Autographed letter signed. 3 p. 32 cm.; the original of which was in cipher. | [Archives IU VAC1213-01508](https://archives.iu.edu/catalog/InU-Li-VAC1213_aspace_VAC1213-01508) |  Unknown (no dlib link on item page) |
| Lafayette to Robert R. Livingston, U.S. Secretary for foreign affairs (partly in cipher) | 1782, June 25 | Lafayette mss., 1572-1939 (LMC 2326), box 2, folder 7 | Lafayette to Robert R. Livingston, U.S. Secretary for foreign affairs (partly in cipher) - "The news of Count de Grasse's defeat has been very much felt in France and the whole Nation has been made truly unhappy by this disagreeable event", 1782, June 25 (Photostat 11 p.) | [Archives IU Lafayette 1782](https://archives.iu.edu/catalog/InU-Li-VAE2148_aspace_e41998e086d203c080efdd66f0fc0336) |  Unknown (no dlib link on item page) |
| Col. John Laurens to Washington | 1781, March 24 | Lafayette mss., 1572-1939 (LMC 2326), box 1, folder 26 | Scope and Contents: "NOTE - A portion of the letter is in cypher." (Photostat 3 p.) | [Archives IU Laurens 1781](https://archives.iu.edu/catalog/InU-Li-VAE2148_aspace_797e46210a42275db716ae73c0fbcd77) |  Unknown (no dlib link on item page) |
| Washington to Lafayette | 1785, September 1 | Lafayette mss., 1572-1939 (LMC 2326), box 2, folder 15 | Scope and Contents: "The cypher referred to is evidently one used by Livingston during the War and which Washington in his letter of February 15, 1785, states taht he still has and will use when advisable." (Photostat 2 p.) | [Archives IU Washington 1785](https://archives.iu.edu/catalog/InU-Li-VAE2148_aspace_c797333c61d68be6c439e9b645c660a0) |  Unknown (no dlib link on item page) |
| Jay mss. IV (Max Katz cryptography collection; includes ciphers & solutions by Katz, John F. Byrne 1951, SHERLAC 1942, HELCRYPT 1948?, PICCOLA 1934?, THE SHADOW, AB-STRUSE 1948?, cipher keys, cryptogram wheel/boards, "Crypto-Set") | 1928–1964 | Jay mss. IV (LMC 3099), boxes 1–14 | Scope and Contents: The Max Katz series consists of ciphers, articles, lecture materials, and publicity by and for Max Katz, both as a cryptographer and as a magician. Research and Reference Material includes clippings and publications relating to cryptography as well as ciphers and solutions by colleagues of Katz... | [Archives IU Jay mss. IV](https://archives.iu.edu/catalog/InU-Li-VAE7682) |  Unknown |
| 1812 (Telegraphic dictionary — Rodgers' flotilla) | 1812 | War of 1812 mss., 1776-1879 (InU-Li-VAC1213_aspace_VAC1213-01021) | Scope and Contents: Telegraphic dictionary. General: Printed by Thomas Kirk in 1812 at Brooklyn for use... (328 p. 17 cm. Folded plate; subject: Cipher and telegraph codes) | [Archives IU VAC1213-01021](https://archives.iu.edu/catalog/InU-Li-VAC1213_aspace_VAC1213-01021) |  Unknown (no dlib link on item page) |
| 1812 (Signals to be used by the Squadron under the Command of...) | 1812 | War of 1812 mss., 1776-1879 (InU-Li-VAC1213_aspace_VAC1213-01019) | General: Printed by Thomas Kirk in 1812 at Brooklyn for the use of Rodgers' flotilla. Bound in lead. The key or indicator to each of the signals is added in manuscript. Page one contains hand-drawn colored signal flags. | [Archives IU VAC1213-01019](https://archives.iu.edu/catalog/InU-Li-VAC1213_aspace_VAC1213-01019) |  Unknown (no dlib link on item page) |
| Hulme, F. Edward, 1841-1909, cryptographer. To "dear sir." | 1897, October 1 | InU-Li-VAE1866, box 6 | Scope and Content: Removed from Hulme's Cryptography; or, The history, principles, and practice of cipher-writing (Lilly Z104 .H91) | [Archives IU Hulme 1897](https://archives.iu.edu/catalog/InU-Li-VAE1866_aspace_7677ee8c0845443d47431b9163e670f2) |  Unknown |

*(Note:* *Latin American mss. --Brazil, 1639-1871* *[LMC 1607,* *InU-Li-VAD4659] also surfaced on* *decipher/code letter* *— already recorded in* *cyphersolver* *catalogue.json* *line 62441.)*

## 4. Noise Summary

- **Fiction / book titles / plays:** *Dead Sea Cipher* (Elizabeth Peters, Mertz mss., 7 items), *Clue of the Cipher Key* (Dodd, Mead mss.), *"The Maskeleyne Cypher"* (White mss.), *The Cryptogram* (1994 play, Jay mss. III), *La Femme Que Egrene des Chiffres Allemands* (literary translation).
- **Personal names / monograms / arithmetic:** Stone Cipher, Donna (correspondent surname), Cipher (for bookplate?) (Smith, H.W. mss.), Johnson, William B., teacher. Cyphering book., 1810-1811 (arithmetic cyphering book), An Epistle to the Honourable Henry Hervey Esq. (*"with his own Name in a Cypher"* = monogram on silver), Ziffer (surname in White mss.).
- **Paleography / handwriting:** Most decipher hits (1822 Mar. 20, George Washington Lafayette 1830, French bill of sale, John Quick 1701, Book of Hours 1440, *Flowers in the Attic* draft).
- **Non-cipher codes / shorthand:** "key to" (72 hits — book/essay titles and League of Women Voters guides), code letter (organizational/legal codes, census logs, classification code 'AA'), code diary (Morse code notes), shorthand (42 hits — stenography/phonography/Bassano 1655 miniature shorthand Bible).

## 5. UNSEEN / GAPS

- **Request counts:** archives.iu.edu = **37** requests (all HTTP 200, 0 stops, 0 bot-checks).
- **UNSEEN:** Only the top 10–15 results were inspected for high-count noise terms (shorthand = 42, "key to" = 72); the remaining items in Philippine mss. II (LMC 1833, hit on code telegram), Welles mss. (code telegram), and individual folders inside Jay mss. IV (LMC 3099, e.g., box 1, folder 8, 11–14, 17–18, 23–26) were not opened at item level. No digitised images were opened or requested. Lilly Library's separate rare-book catalog (IUCAT) was not swept in this finding-aid pass.



## Finds (Claude's reading)

- **One candidate** (`candidates.json`): War of 1812 mss., item VAC1213-01508, a letter from Bermuda to Viscount Melville
  of 26 May 1814, enclosing "a dispatch in cipher" (1 p.) and a copy of Robert Barclay's letter of 1 Apr 1814, "the
  original of which was in cipher". No trace of it in the repo.
  - **It is digitised** (the catalogue page shows no link): 23 images,
    [digitalcollections.iu.edu r207v756g](https://digitalcollections.iu.edu/concern/archival_materials/r207v756g)
    ([IIIF manifest](https://digitalcollections.iu.edu/concern/archival_materials/r207v756g/manifest)).
  - Images 1-5 were looked at on 2 Jan 2027: a typed note (the letter covers "the political effects of the blockade;
    the raid on New London, Connecticut; and spy money") and the covering letter in clear, beginning "I enclose your
    Lordship a Despatch in Cypher". It reports a confidential agent's advice against the Northern States, the blockade,
    Captain Paget off New London, and a boundary putting the Lakes in British America. The writer is probably
    Vice-Admiral Sir Alexander Cochrane, commander at Bermuda from spring 1814; his signature page was not reached.
  - **The cipher page itself has not been seen.** After five images the image server (iiif.uits.iu.edu) stopped
    answering (connection reset); it was left, and one later retry also failed. Images 6-23 are the next step.
- Not added: the Lafayette mss. items (Lafayette to Livingston, 25 Jun 1782, "partly in cipher"; John Laurens to
  Washington, 24 Mar 1781, "a portion of the letter is in cypher") are **photostats** of letters whose originals are in
  other archives. Washington to Lafayette, 1 Sep 1785, only mentions a cipher. The Jay mss. IV (Max Katz) are 20th-century
  puzzle ciphers with their solutions. The 1812 Telegraphic dictionary and squadron signals are printed signal codes.
- Latin American mss. (Brazil, Mexico II) are already in catalogue.json and research/leads.json.
