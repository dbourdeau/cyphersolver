# US newspapers sweep (27 Dec 2026): New York Herald pilot

Question: are the personal columns of US newspapers worth sweeping in full for unread ciphers? Daniel Bourdeau, with one Claude Code session
(the model is named in the session, not here). This is a **sample of one paper**, not a sweep of US newspapers.

## Result

Two short enciphered notices in 223 personals sections read by eye. Both are unsolved and neither is long enough to solve alone. No longer cipher was seen.

1. **19 June 1871**, page 1, column 1: `101.—JHDF IVB VBO UHBVRGGA 11 15 A. M` signed `MPL`. 18 cipher letters and a time, so probably an appointment.
   The print is worn; B, R and H in the last group are not certain.
2. **24 June 1869**, page 1, column 1: "HARRY—PARCEL RECEIVED. ... Will explain if I can see you. UKWDKA, 91 Lqmgn-kod street, second floor."
   14 cipher letters: a name and a street.

## Tried on them

- All 25 shifts and all reversed-alphabet shifts (`shifts.py`): no words in either.
- "101" as a letter-for-letter substitution with its word breaks kept: 39 combinations of English words fit, none makes sense (best-known words only;
  proper names, abbreviations and misprints were not covered).
- "Lqmgnkod" shifted by two gives "jokelimb", but the signature then gives "siubiy". A random eight-letter string has some shift that splits into two
  words in 0.3% to 1.9% of cases, depending on the word list, so this is most likely chance.
- Neighbours. June 1869: column 1 of 14 June to 2 July read by eye, nothing related, but on several of these days the personals are on an inside page
  that was not opened. June 1871: the archive's text of 16 days between 10 and 30 June was searched for "101" and "MPL" and showed nothing, but the text
  is too garbled to rule a notice out. Of the page images round it only 9 and 28 June 1871 were read.

## Source and route

- Collection `newspaperarchive-new-york-herald` on archive.org: 2,036 issues, nearly all April 1869 to June 1878, with gaps (January-June 1873 and
  January-June 1874 missing; 1875-78 only April-June; a few of 1896-1902).
- Text: `https://archive.org/stream/<id>/<id>_djvu.txt`. `/download/` redirects to hosts that were blocked from this network.
- Page images: `iiif.archive.org` (`im.py`; some issues are `tif`, not `jp2`).
- archive.org's full-text search was tried with 25 phrases ("cipher personal", "cipher advertisement" and so on): 15 were refused (HTTP 400), and the
  others brought mostly books. It is no way into the newspapers.
- **Library of Congress: not touched.** That lane is closed until Daniel decides otherwise (`research/hunt_2026-12-23/us_papers2/README.md`).
- Requests: 281 to archive.org, 348 to iiif.archive.org, at least 2.5 s apart, no 403 or 429. The second is over the guideline of about 300 a host.

## What was read

- 239 issues sampled evenly over the run. Column 1 of page 1 of each was cut out and its personals section read by eye.
- 223 of them have a personals section in column 1. In the other 16, column 1 is news or property advertisements, and their personals, on another page or column,
  were **not** read: 10 Apr, 5 Jun, 15 Jun, 7 Oct 1869; 1 Feb, 16 May, 16 Jun, 13 Jul, 5 Dec, 29 Dec 1870; 4 Apr, 30 Jul 1871; 9 Jun, 25 Jun 1875; 3 Apr, 22 May 1876.
- The right edge of column 1 is cut off in a few images (22 Jan 1870 most of all), so line ends there were not seen.

## Reading by eye is needed

A letter-pattern filter over the text missed both notices. A script that looked for the "PERSONAL" heading also missed 55 of the 223 sections, the one with
the 19 June 1871 notice among them; it came to light only when every column was looked at. Do not rely on a filter for a full run.

## Seen, not rows

- 15 Oct 1869: "Have you forgotten uvitlwftrctl bookstore on Broadway? See personals Oct. 8." Either cipher or a printer's garble; letters uncertain;
  no shift reads. The 8 October column has nothing enciphered.
- Numbers too short to work on, mostly initials or private marks: 14 Oct 1869 "A. H.—1 3 5."; 8 Sept 1872 "4. 15. 21.—GOODBY. 7, 5"; 2 Oct 1874 "1-2-3-4";
  29 Dec 1874 "MARY.—6, 15, 29, 2."; 7 June 1876 "JOSIE—11732."; 27 May 1877 "13, 36, 8. look". Lone numbers (28, 101, 114, 401, 882, 886, 995) are used as names.
- 26 Dec 1869 "KOOFONDEKENIFF", 26 Oct 1873 "CONSTANCEJACKALANTERNSOURGRAPES...": nonsense or run-together words, not cipher.
- 24 Sept 1870, an advertiser wants "a practical, reliable cypher"; 5 Dec 1870 mentions a "cypher key". No ciphertext in either.
- Lottery drawings (rows of numbers under Special Notices) are not cipher.

## Prior art

`known.py` and the DECODE keyword search have neither notice; web searches for the strings and for Herald cipher personals found no reading.
Klaus Schmeh and colleagues say they have collected hundreds of encrypted advertisements from England, France and the United States
(talk "Breaking 19th Century Encrypted Newspaper Ads With Modern Means", HOPE 2022). Their US examples were not found as a list and were not checked.

## What is left

- About 1,800 more Herald issues in the same collection. At the rate seen here, two in 223, that would bring roughly 15 more notices of this kind
  (a loose range of about 2 to 55), for about 1,800 image requests and a reading by eye.
- Companions to the "101" notice. **Will Williams (with Claude) read the front-page personals of 45 issues, 1 June to 20 July 1871, by eye and reports no
  other notice to or from "101" or "MPL" and no other enciphered notice** (comment on PR #4395, 27 Dec 2026; not re-read here). Not covered by that reading:
  26 June (personals not in column 1), the blurred start of 9 and 14 July, the cut right edge of 12 June, 5 and 8 July, and 4, 5, 11, 18 and 25 June (not in the
  collection). What remains is 1871 before June and after 20 July.
- **1887.** The Plainfield Evening News of November 1887 (archive.org `pevening_1887-11`) mentions "a series of cipher 'personals' in The Herald". That year is not in
  this collection; it needs another source for the Herald.
- Inside-page personals of the 16 issues above and of 14-30 June 1869.
- Every other US paper, on archive.org or elsewhere, and state newspaper portals: not looked at.
