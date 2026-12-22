# Lane nara_242b: T405, T136 and T1022 rolls after the first NARA lane

Continues `../nara_242/` with the same routes (catalog.archives.gov OCR in one request per roll, one request every 5 s
or slower, a shared rate lock with the old lane). No 403 or 429 came back. catalog.archives.gov's robots.txt is
`Disallow: /`; Daniel decided this does not stop the sweep. No request went to ww1ciphers.com.

Files: `ready.json` (3 records, one per key), `held.json` (7), `messages.json` (4 messages, full groups).
`python research/hunt_2026-12-22/check.py nara_242b` prints `result: pass`.

## Method

- Group finder on the page OCR (runs of rare 4/5-letter windows, 4/5-figure runs, long digit strings), plus two
  term passes: phrases saying a message could not be read ("nicht zu lösen", "nicht entschlüsselt",
  "nicht entziffert", "unlösbar" ...) and runs of four-letter groups (Enigma). Hits viewed with neighbours.
- Recall limits: frames with no OCR text, hand-written messages, and digit strings merged by the OCR are missed.
  A recall test against catalogue frames found 35 of 109; most misses were handwritten Greek-letter logs.

## Ready

1. FT 1942/97, Küstenkurzwelle Westnorwegen, 23 March 1941, 49 groups (roll 2706 ff. 616-626). Bergen and Stavanger
   could not decipher it; sender never identified. Leitnummer 97.
2. U-Jäger 171, FT 1328/51 and 1340/54, 16 February 1941, 31 + 24 groups (roll 2706 ff. 666-675). FT 1328
   was sent with the book indicator groups; FT 1340 has no reported error. The corrected Kenngruppen of 1328 (zchl, tolt) are in the report.
3. Chef des Admiralstabs to Ludendorff, 17 December 1917, about 100 code groups in German clear text (roll 948
   ff. 787-789). Mixed text as read on the scan: "1.) 32146 08629 als 43606 75318 ist durch 74472 noch so guten
   07648 43100 08629, wie 22113 und 59289 zu 28393 ... 4.) 55336 von 24117 würde bis zum Abschluß der 52553 oder des
   obengenannten 54351 zu dauern haben. Im übrigen verweise ich auf meine 12362 B 36232 vom 28.X.1917 ...".
   Stored lists of ww1ciphers.com: no T1022 item. One web search limited to that domain: general pages only. The site's deciphered
   lists were not consulted.

The two 1941 items are Enigma: each is an identified message with no known solution, one entry per key day.

## Held and excluded (see held.json)

- T136 roll 98 ff. 396-399, ALACHI from Nikolajew, Oct 1918: parts 7-8 not deciphered then. Same traffic as cat. 3619-3621, no separate entry.
- T1022 674 telegram 192 (Sofia, May 1917): read from the repeat No. 197, ff. 526-528.
- Roll 672 Bucharest attaché telegrams: probably the code of nara_242's record `gst_athens`, no separate entry.
- Kriegsmarine Enigma copies in the Kampfgruppe / Admiral Ostland / Nordmeer files (rolls 2763, 2798, 2799-2801,
  2817, 2818): decrypt or clear form on the next frame. Roll 2798 f. 553 (Kampfgruppe 426/43, 23 Dec 1943) is the
  office's own outgoing message. Frames without an adjacent decrypt were not each checked by eye.
- Roll 2865 ff. 395-399: more Vigo British consular telegrams, same key as cat. 705.
- Also seen, no ciphertext on the frames: 1183 f. 420 (three Russian FT of Oct 1914, attachments not found; a
  reconstructed 3-figure Russian code on f. 428); 1249 ff. 324-329 (Sept 1916 signal not solvable with the SVA key);
  2751 f. 722 (FT 2025/28 of M 253, 17 Nov 1942, wrong Kenngruppe); 2864 f. 847 (two figure telegrams of 23/24 Nov
  1938 to the attaché in Spain, not decipherable with W.f.S. 1930 / V-Mann-Schlüssel / Schlüssel E); T405 roll 47
  ff. 1021, 1049 (OBS Enigma messages of 31 Oct 1942, wrong plugboard); T136 rolls 97 f. 576 and 98 f. 480 (1918
  telegrams not decipherable, repeats asked). Worth a look by the next lane.
- Already catalogued and not re-entered: T136 43.58, 43.63, 67.30-31, 68.448, 98.239-240, 98.275; T1022 2865-2866
  (cat. 705, 706), 3391/3367/2864 (cat. 707).

## Rolls done

- T405 rolls 32-64: all, no cipher messages (tables, weather-cipher registers, procedure texts).
- T136: all 165 units.
- T1022 911-1033: group finder run, hits viewed. T1022 661-941 leftovers from nara_242 viewed: 672, 674, 662, 792,
  782 (partly), 796, 854, 760.
- T1022 1034-1699: only the rolls the old lane had cached (detector and phrase pass run on those).
- T1022 2700-2891: OCR fetched; phrase pass and Enigma pass run on 2700-2891, group finder on 2700-2830.

## What is left

- T1022 rolls 2892-3500 and 1700-2699, 3501 and up: OCR not fetched. Rolls 1034-1699: most not fetched.
- The group finder (`det7`) output for 2700-2830 was only read for letter-group kinds; figure-code hits not viewed.
- Log headings of 661-941 not worked beyond the detector hits.
- 782 ff. 692-693 (handwritten probable decode of kb 2453), 764 f. 326, 1249 ff. 580, 582, 639, 687, 800 f. 793,
  739 f. 937: not viewed.
- The attachments to 1183 f. 420 and the message of 1249 f. 324.

## Second reader (22 Dec 2026)

All 3 records checked against the scans: 3 corrected, 0 rejected (`verified.json`). No published February or March 1941
Heimische Gewässer settings found; Erskine (Cryptologia 32:3, 2008) says Hut 8 read individual February and March 1941
messages from the Krebs keylist, so British decrypts may exist (TNA, not checked). `wbh_d/lookup.py` on the opening groups: no hits.

## Independent re-check (22 Dec 2026)

The first second reader was the nara_242c writer, so all three records were re-read on the frames by another reader,
and the searches were rerun (`verified.json`):
- The cigp variant is removed: the frame reads ciqp.
- FT 1340 group 18 is now cdbz, the station's repeat on f. 668.
- 1942/97 is a time group with a serial number.
- Search lines that could not be rerun say "not checked".
