# Connecticut Museum of Culture and History, Silas Deane papers sweep (2027-01-02)

Run by William L. L. Williams V (willwilliams111) with Claude Opus 5.5 (Anthropic), 2 Jan 2027. The lead came from a
Gemini scouting report on the Connecticut Historical Society (now the Connecticut Museum of Culture and History,
CMCH); Claude checked it, listed the collection and looked at the leaves.

**4 rows** in `candidates.json` and **2 key leads** in `key_leads.json`. The Silas Deane papers (Ms Deane (Silas)) were
digitised in 2026 on the Connecticut Digital Archive (CTDA) and are new since `research/dpla_smithsonian/` noted the
1780 code books as bare keys.

## Routes

- `ctdigitalarchive.org` in an ordinary browser (Claude in Chrome). The site shows a Cloudflare "Verifying connection"
  page to scripts: three script requests got it on 2 Jan and were stopped; in the browser the check cleared by itself
  and nothing was clicked. `collections.ctdigitalarchive.org` showed the same check and was left.
- Folder lists were read as the pages the browser itself shows (`/node/<id>?page=%2C<n>`), one at a time, 2.5-3 s
  apart; manifests at `/node/<id>/iiif-p/manifest`; images through the site's IIIF server at 1,400 px.
- About 75 requests in all. No 403, 429 or 503.

## What was searched

- **Series 1, Silas Deane correspondence 1761-1795, undated** (8 folders, about 730 item titles) and **Series 6, Barnabas
  Deane papers 1767-1794** (about 200 item titles): every item title, matched for cipher, cypher, code, secret,
  invisible, sympathetic, decipher, key.
- Hits, beyond "Secret Committee" / "secret correspondence" titles: the 4 rows, the 2 code books, the two John Jay
  letters below, and "Carmichael ... and secrets" (clear).
- Series 2-5 (writings, business papers, accounts, memorials) were not listed.

## Finds

| Row | Item | Seen | Notes |
|---|---|---|---|
| 1 | Bancroft to Deane, 21 Feb 1777 | all 3 images | numbers and letters for persons and places ("through 70", "O", "32", "33", "105", "106", "176") |
| 2 | Silas to Barnabas Deane, Nantes, 8 Aug 1780 | both images | 4-line postscript in code numbers, underlined letter groups and clear words |
| 3 | Barnabas to Silas Deane, Philadelphia, 14 Nov 1781 | image 1 | numbers in the body and a 4-line coded postscript |
| 4 | Barnabas Deane to Jacob Sebor, 11 Nov 1781 | both images | a draft: code numbers written over the clear words (pairs below) |

**Key leads.** Two code books of Barnabas Deane, both of 1 Dec 1780, one-part codes in alphabetical order:
"America ... Governor of New Jersey" (17 images; numbering jumps from 529 to 600) and "Abby ... Zealous" (12 images;
e.g. 550 Franklin, 338 Deane, 685 Jay).

**Pairs from the Sebor draft (row 4).** 25 America, 116 Congress, 136 S[ilas] D[eane], 174 England, 212 France,
250 he, 251 (over a struck-out "this Country"), 457 Ruin, 630 Arnold; 701 and 702 over struck-out names. America <
Congress < Deane < England < France < he < Ruin: a one-part alphabetical code of about 600 words, with names from about
600 up. It is not either 1780 book (book 1 has America = 1, book 2 has Congress = 300 and Deane = 338), so the
family used at least a third code in 1781. The 1781 postscript to Silas (row 3) has numbers from 2 to 606 and is
probably in this third code.

**First decoding test (not a reading).** Neither book reads the 1780 postscript: book 1 has no numbers 530-599 and the
postscript uses 530, 534, 564, 577, 581, 582, 594; book 2 gives words that do not make sense. The 1780 letter predates
both books, so another code (or a book code) is likely. For the 1781 postscript, book 2 gives 550 = Franklin, but the
rest does not read, and the Sebor pairs show a different code, so that match is taken as chance. The underlined letter
groups in the 1780 postscript ("Pkrg", "Dum", "uv", "cq", "vu", "mkz", "uly") are not a Caesar shift (all 25 shifts
tried).

## Checked and set aside

- John Jay to Deane, Madrid 28 Mar 1781 and Aranjuez 16 Jun 1781, "partly in code" (nodes 4115489, 4115505): the
  Jay-Deane code (Columbia, Jay Papers EJ 7590), already decoded by the editors of *The Selected Papers of John Jay*
  vol. 2 (founders.archives.gov, Jay/01-02-02-0165 and -0198). The 16 Jun letter mixes code numbers with words in a
  Caesar shift of one letter ("Tjuvbujpo" = situation), the supplement alphabet the editors describe.
- The code books are keys, not ciphertext; they are key leads only.

## Prior art

- `known.py "Silas Deane" "Barnabas Deane" "Edward Bancroft" "Ms Deane" "Jacob Sebor"`: only
  `research/dpla_smithsonian` (the code books as bare keys), `research/us_societies` (Barnabas Deane to Greene 1781,
  Princeton, printed) and lead 2054 (Wharton to Bancroft 1778). No row here is in the repo.
- Not yet checked: the printed *Deane Papers* (New-York Historical Society Collections 1886-90) for rows 1-3, and
  Cryptiana.

## What is left

- Collect more pairs for the third code (other Barnabas Deane drafts in Series 6, and the printed *Deane Papers* vol. 5,
  which prints Barnabas's 1781-82 letters); then decode row 3. Open image 2 of row 3.
- Transcribe both 1780 code books in full as keys.
- List Series 2-5 of the Silas Deane papers, and the other CMCH American Revolution collections on CTDA.
