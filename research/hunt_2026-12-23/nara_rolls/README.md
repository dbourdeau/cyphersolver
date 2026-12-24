# Lane nara_rolls: digitised NARA microfilm, whole-roll pass (23 Dec 2026)

Lane of the 23 Dec 2026 hunt (`../BRIEF.md`). Host: catalog.archives.gov only, one process, one request every
5 s or slower (a lock file and time stamp in the client). No 403, 429 or bot page was met in either pass; the log
has six 502s and two connection resets, all retried. catalog.archives.gov's robots.txt is `Disallow: /` (recorded,
as the brief says; not a stop). Downloads stayed in the session scratchpad (`h3_nara_rolls/`) and were deleted at
the end.

Breach to report: in the first pass two of the lane's processes shared the one lock for about three minutes (the 5 s
spacing held, but two processes ran); they were merged into one.

Output: `ready.json` (2 records), `messages.json` (their 7 messages), `attach.json` (21 entries on 19 catalogue
ids, 190 messages or frames), `held.json` (14 items: read, key held, or not assigned), `verified.json` (second reading).

## Route

- Series list: the RG 64 digital copies of the State Department decimal-file films (about 150 series) and their file
  units from `proxy/records/search?ancestorNaId=...` (8,212 file units listed).
- Page OCR: one request per file unit, `proxy/extractedText/<naId>?limit=1500` (the nara_242c route). RG 59 M367 roll
  182 by its record naId. Images only for frames to be looked at (`medialz/dc-metro/rg-064/...`, RG 65 M1085 under
  `rg-065/833664/`).
- Finders: per frame, counts of rare 5- and 10-letter words and 4-5-figure groups (`gaps.py`); in the second pass a
  stricter one (12+ four-five-figure groups making 35% of the words, tables discounted, or 15+ capital five/ten-letter
  groups) over every OCR file (`strict.py`). Hits read in OCR with the frames before and after; London's and the
  Department's replies searched by telegram number.

## Units read (page OCR, whole roll)

- M336 (Germany, 862.*): rolls 1-182, all.
- M316 (Russia, 861.*): rolls 1-39, 49-177 (40-48 were done by nara_other on 22 Dec).
- M274 rolls 45-60 and 13 further political/military units; M353 rolls 1-88; M363 all 29 units; M340 1-20; M333 1-7;
  M354 1-4; M355 1-4; M315 1-2.
- Country files 1910-29, political, military, espionage and telegraph units only: M329 China (18 units), M514
  Argentina (4), M519 Brazil (5), M487 Chile (2), M746 Peru (1), M715 Persia (2), M695 Austria-Hungary (7), M607
  Panama (5), M488 Cuba (9), M422 Japan (6). The Poland and Baltic films in the listing are 1940-44 and were not taken.
- RG 65 M1085 rolls 284-286 (all parts), 324 (part 4 of 4) and 375 (part 2 of 3); RG 59 M367 roll 182.

## Findings

Second reading, 23 Dec 2026: `verified.json` has the checks and corrections; this section gives the state after it.

**Ready (2).**
- M336 roll 44 f.0029: three German code telegrams from the Havana legation to Mexico, Chile and Peru, 29/31 March
  1917; London (f.0033): "Messages must be in another code for they cannot be deciphered here." They are in the code
  with key group 55515, which also carries Luxburg's May 1916 cables to "Germania, Washington" and some legation
  telegrams of 1917. London read other messages in it from the autumn of 1917; those decodes cover 9 of the 67
  distinct Havana groups.
- M316 roll 171 ff.0840, 0867-0872: four Turkish radiograms, Moscow to Angora, signed Aziz, Nov-Dec 1922, about 770
  groups of distinct text. A system of its own, not the 1921 cipher of catalogue 12071 (3 shared groups against 14 by
  chance). The figures look like pairs with a filler in the fifth place, open to attack without a key.

M336 roll 73 ff.0320-0325 ("number nine", 30 Aug 1916) moved to held.json: code 4401, key held in part.

**Attached (attach.json), first pass.** 3359 (ten-letter consular code: Honolulu, Shanghai, Manila, San Francisco);
3425 (Chapultepec 1918); 3369 (Luxburg 100xx code, roll 67); 7454 (Swedish channel); 3628 (Persian, Moscow 1922);
3585 (Soviet radiograms 1922-23, M316 r141).

**Attached, second pass** (attach.json now has 21 entries on 19 catalogue ids, 190 messages or frames).
- M336 r73, sorted by the last group of the head: code 12900 under 654 (70 frames), 4401 under 3388 (13), code 97 with
  additive (1219) under 2964 (2), heads 0101 and 1416 under 2970 and 2976, 9689 under 3493, telegrams to the
  consulate-general under 656 (6, uncertain). The spelled-number code under 3416 (17); copies under 3379 (16), 3077
  (2) and 3401 (1). The Abteilung II code under 3091 (4). The hansa/lola telegram under 656 (2). Seven frames are
  unassigned (held.json). `targets/stockholm1918` holds partial keys for 12900, 4401 and code 97; nothing was
  deciphered here.
- M316 roll 171 (861.9111, Constantinople despatches, Sept 1922 - Feb 1923), not in the catalogue before:
  - 7 German Embassy Moscow-Berlin sheets (Radowitz, Muth, Rantzau, Hauschild, Hesse), under 3495.
  - 17 Soviet sheets (Karakhan, Aralov, Shumiatsky from Teheran, the Lausanne delegation), under 3585.
  - Two "unaddressed" letter-digit messages on f.0890 are the two Hauschild telegrams repeated in Morse cut numbers
    (A=1 U=2 V=3 B=7 D=8 N=9 T=0). Not a new system.
- Images opened for 17 attachments that rested on OCR alone. All fit their system except two:
  - M336 r59 ff.0605-0606: British warship intercepts with the call sign hsid. Not supported as Chapultepec;
    now in held.json.
  - M336 r67 f.0160: Lima (Perl) to Buenos Aires, no 100xx groups. It may belong with catalogue 658, not 3369; ff.0160-0173
    are now in held.json.

**Held (held.json), added in the second pass.**
- M336 r50-51: Luxburg's 1916 cables to Germania Washington. London decoded nine and more. Codes 13040 and 55515 are mixed in them.
- M336 r55 ff.0191-0203: the Zimmermann telegram with its group-by-group decode. These are the "13042" hits.
- M316 r36 ff.1117-1120: Karakhan and Lezhava to Sheiman, Tiflis, 11 Nov 1920, with an English copy of the text.

**Checked and not entered.**
- US government code and cipher, excluded: State Gray/Green, consular confirmations, Beirut and Panama Department
  telegrams. Found on M336 r62, r68, r132 and M353 r9.
- The rest of the strict finder's hits are OCR misreadings: tables, statistics, Fraktur newspapers and Cyrillic
  bulletins. They were on M336 r86-119, r128-182; M316 r105-148; M353 r52-57; M329 r76; M422 r14; M695 r16.
- M336 r73 ff.0728-0751 are a printed German pamphlet; f.0208 is a US consul's confirmation copy.
- The 1910-29 country files listed above gave no foreign cipher in their political and military units.

## Left

- The r73 telegrams in codes 12900, 4401 and 97 and "number nine" could be tested with the keys in
  `targets/stockholm1918`, and the Turkish 1922 messages with an attack on the figure pairs. Both are outside a hunt lane.
- Havana 1917: the decoded messages in code 55515 (Luxburg no. 131 of 1916, no. 108 of 1917) have not been aligned
  group by group. The photographic copy of the code promised by Hall (r51 f.0600) was not looked for.
- Image check still owed for the other OCR-only attachments (about 110 frames of r73, about half of r171, the rest of r67).
- Not fetched or not read:
  - M1085 r375 parts 1 and 3 (f.1123, a commercial-code telegram, is in one of them).
  - M1085 r324 parts 1-3.
  - The non-political units of the country files.
  - M341, M976 and M424 (China and Japan relations).
- Tomokiyo, the edition and the literature were not checked for the two ready records beyond the searches listed in
  their vetting blocks.
