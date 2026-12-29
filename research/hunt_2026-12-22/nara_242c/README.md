# Lane nara_242c: T1022 rolls after nara_242b

Continues `../nara_242b/` with its scripts (scratchpad `nara242c`, copies of `ocr.py`, `det7.py`, `tri.py`,
`fx.py`, `img.py`, `fr.py`, `ctx.sh`): catalog.archives.gov page OCR, one request per roll
(`/proxy/extractedText/<naId>`), frame images from the `medialz` route, one request every 5 s through the rate
lock shared with nara_242 and nara_242b. catalog.archives.gov's robots.txt is `Disallow: /`; the brief records
Daniel's decision of 21 Dec that this does not stop the sweep. No 403 or 429 was met (one 502 on roll 2903,
retried). No request went to ww1ciphers.com.

**Read `corrections.json` first**: record 6 (Havelland) duplicates catalogue no. 707 and is to be withdrawn, and
several vetting lines in the other records claimed searches that had not yet been run.

Files: `ready.json` (13 records, one per key or system), `messages.json` (34 messages, full groups),
`held.json` (29 entries with the clear text on the same or a neighbouring frame, or a public code).

## Method and terms

- `det7`: rare four- and five-letter windows, four- and five-figure runs, long digit strings, on every roll;
  `tri.py` drops KTB, table and coordinate templates and keeps the strong kinds. Every kept hit was read in OCR
  with its neighbours (`ctx.sh`). Messages 003, 004, 007 and the end of 015 were read in OCR only.
- `fx.py` / `terms.py`: "aufgefangen", "Geheimsender", "Agentensender", "nicht zu entziffern",
  "nicht gelöst/geloest", "nicht entschlüsselt", "Zahlenfunkspruch", "Zahlentelegramm", "Schlüsselmaschine",
  "Dora". Most hits are U-boat KTB lines about the boat's own FTs (no groups on the frame).
- Recall limits as in nara_242b: frames without OCR, handwritten W/T logs (OCR poor), digit strings merged.

## Ready

1. Roll 2941 ff. 1069-1074 + roll 3052 ff. 221-222: Nauru and Ocean Island government figure telegrams,
   9-16 Dec 1940, taken by Komet and Orion, not read (Orion read only the Bentley-code ones).
2. Roll 2844 f. 966 (copy 2845 f. 12): clandestine transmitter near Fedje, 19 May 1942, 16 groups.
3. Roll 3051 f. 728: Admiral Colombo to the Norwegian Thelma, 25 Sep 1941, 22 groups "nicht geloest", next to
   a message Kormoran did read "nach Tafel 13".
4. Roll 2947 ff. 230-231: Schleswig-Holstein's W/T log at Danzig, two Enigma messages of 1 Sep 1939 (0203 and
   0449/27).
5. Roll 3131 f. 229: VKYI to all British warships, 9 Sep 1940, 36 groups (Atlantis, Athelking).
6. Roll 3391 ff. 877-878: two telegrams for the auxiliary cruisers, 1 and 3 Aug 1940, which the supply ship
   Havelland could not decipher (report f. 856 ff.).
7. Roll 3414 ff. 44-45: U 35's FT 1132 and 1140 of 6 Mar 1938 on the sinking of the Baleares. The Dora key
   list for March and April 1938 is on roll 3480 ff. 523-528 (read in OCR; the image is faint and rotated).
   Strongest lead for a reading.

## Held (see held.json)

Attaché and Ausland IV traffic with clear copies (2864, 2865, 2866, 2913, 2917, 2955, 3367, 3368, 3391),
Tirpitz 1944 (2907), Natal 1941 (3026), Orion Bentley code (3052), MND 1944 (3103), Atlantis own FTs (3130),
Orion deception telegrams (3134-3135), prize ships of Admiral Scheer (3241).

## Excluded

Procedure examples with their clear text (2851 ff. 178-179, 2955 ff. 215-222, 2862 ff. 156-160, 2968 ff. 461,
491, 3413 ff. 814-825 and 3414 copies to f. 134 "Kammwürfel"); key and code material, not messages (2941
ff. 1087-1102 Merchant Navy recoding tables, 3133 ff. 870-911 and 3134 ff. 49-102 code leaves, 3480 ff. 523-528
Dora key lists, recorded under record 7); test strips and training forms (2706 f. 367, 2782 f. 65); B-Dienst
logs with clear traffic only (2943 ff. 779-823, 2941 ff. 1036-1068); tables, call signs, bearings, positions
(2839, 2857, 2886, 2883, 2936, 3322, 3324, 3326, 3354, 3404, 3413 ff. 922-977); clear text in Russian,
Polish, Estonian, Finnish, Italian, Croatian, Dutch, Spanish, Turkish (2863, 2869, 2870, 2908, 2911, 2916,
3226, 3277, 3284, 3483, 3488); single scattered groups (2865 f. 470, 3387 f. 765, 3279 ff. 743-750, 3029 f. 26).

## Still to look at on rolls already fetched

- Roll 2947 ff. 233-302, 405-497 (Funktagebuch Nr. 56/89, from 26 Jun 1939) and ff. 557-634 plus roll 2948
  (Funktagebuch Nr. 45 Kurzwelle, 7-26 Sep 1939): more key days of four-letter traffic, not transcribed; the
  ship's war diary (PG/48523-48526) not compared. 29 Dec 2026: ff. 259-268, 404-411 and 494-497 are
  transcribed by Bryce Adams (issues #4919, #4924 and #4908): targets/gryf1939, bda1939 and kreisel1939.
- Roll 3414 ff. 46-48: FT 1843 and 1910 of 6 Mar 1938 (same key day as record 7), not transcribed.
- Roll 3368 f. 449 (Caracas, 2 Dec 1938, HALOY ...): clear text not matched.
- Roll 2865 ff. 888-890 ("Winnetou", 21 Mar 1940): clear draft not found.
- `fx.py` output after roll 2914 read only in part (first 60 of 321 lines for 2971-3099; not run for 3100-3564); `unread.py` and `enig2.py` not run here.

## What is left (not fetched or not triaged)

- OCR fetched and triaged: rolls 2700-2830 (figure hits) and 2831-4317. The note above on `fx.py` is out of date:
  fx/terms were rerun over 2971-3564 on 22 Dec and the hits read in context (nothing new).
- Rolls with no OCR on the server (not triaged): 3705, 3767, 3981, 3987, and one of the two parts of 3937, 4109,
  4146, 4147.
- Rolls 1700-2699 (1914-19) skipped on the coordinator's instruction; the fetcher was stopped by its PID after
  roll 4317 and fetched none of them. No 1914-19 item was entered.

## Rolls 3565-4317 (added 22 Dec, afternoon)

Ready, five more records (ZSCR-GZH of May 1942, roll 3659, and Norddeich/Tokyo of May 1941, roll 3844, were added earlier and are not in the list above either):

9. Roll 4083 (second filming 4094 ff. 384-555): US Navy five-letter messages (NPO Cavite and others) taken down by
   the German B-Stelle in Tokyo and cabled to Berlin, Nov 1941-Jan 1942. Six entered (019-024), more on the film.
10. Roll 4083 ff. 164, 173, 224, 228: New Zealand Naval Board four-letter messages, Jan 1942 (025-028).
11. Roll 4083 ff. 243, 244, 264: messages to WGBC; f. 264 says one "konnte mit Hansa 1 nicht entschlüsselt werden"
    (029-032).
12. Roll 4089 f. 102: Seekriegsleitung to the attaché Buenos Aires, 29 Feb 1940: the supply-ship list in 45 groups,
    method in telegram Nr. 91 of 1 March 1940 (not found) (033).
13. Roll 4090 f. 823: Lisbon attaché war diary, Nov 1940 (not 1941): Germania's sailing order in 40 groups (034); moved to held.json, clear text on roll 1880 ff. 453-458.

Held, added: HGr Nord 27 Sep 1944 (3743), pan/lzqj (3793), SV 1213 (3794), IFZBU YHYRY (3845), Admiral Ostland
"Koralle" (3857), Flotte 1784 "Antilope" (3896/3905), Gruppe Nord 185/43 "Cicero" (3960), OKH Gen.Qu. Süd
(4022, two entries), 1936 telegram with its clear (4091 f. 282), Mosse-code telegram (4091 ff. 363-364).

Seen, not entered:
- Roll 4095 ff. 586-627: a second filming of the Ocean Island / Nauru material of roll 2941 (records 1 and 5).
- Roll 4190: August 1939 shipping-line telegrams (Woermann, Lloyd, Hapag, Feldmühle) in commercial and company
  codes, passed through the Abwehrstellen. Some are marked Mosse code (public); the rest were not checked against
  any codebook. A lead for a codebook check, not vetted.
- Roll 3899 ff. 514-515: the printed Enigma procedure example with its key (excluded). Roll 3964 f. 744: Hawaiian
  ship messages "nach Hansaschlüssel 1 nicht zu entschlüsseln", only five groups (too short).
- Roll 3885 f. 532, 3941 ff. 87-88, 3870 f. 367, 3873 f. 296, 3937 f. 21, 4083 ff. 97-98, 127, 153, 155, 204, 207,
  223, 225, 228 (Admiralty, two-column OCR): read in OCR only; not entered.

## Second reading and key trial (22 Dec 2026)

An independent second reader checked every record on the frames (`verified.json`). Havelland (roll 3391 ff. 877-878)
duplicates catalogue 707 and is in `held.json`. Every search line was rerun: `pairs.py` (every adjacent group pair
against catalogue.json, leads.json, the DECODE dumps and all research JSON; the only hit was nairl errjw = cat. 707) and
`known.py`. Lines that could not be rerun now say "not checked".

**U 35 / Dora key trial: no reading.** The "Dora" key for 6.3.1938 was read twice from the f. 526 image: II I III,
TAYB, FJNX/FTUQ (Admiralsverkehr), BGKH/SLJB (span.-ital.). Roll 3480 ff. 483-495 describe Dora. It carries English text
in five-letter groups, enciphered directly at the outer setting, with a settable fourth wheel (an Enigma K type) on the
Admiralswelle. German–German links used "M". Wiring D is from Weierud et al., Cryptologia 34:4 (2010), App. A.

The simulator was proved on the 1930 Enigma I example and on a planted Dora control, which was recovered at score
-2.5/-4.0. Results on FT 1132/1140:
- The day's key, direct, gave noise.
- A full search over 26^4 starts with wirings D, K, Swiss K, Railway and I gave noise (best -5.66).

The FTs are Funkschlüssel M by their form and by f. 41. That key is not held. Scripts: the session scratchpad, `n242c_v/`.

Second reading, later records (22 Dec, evening): the six Tokyo/Buenos Aires/Lisbon records were checked on the frames
(`verified.json` n 9-14). Two US Navy messages read in OCR only were corrected from the images (022: 58 groups;
024: 73 groups). The film identifies WGBC 2 as the Pacific merchant broadcast and "Hansa 1" as the B-Dienst's
name for a US merchant system it read (roll 4083 ff. 43, 132; roll 3964 f. 744). The Buenos Aires supply-ship
list (roll 4089 f. 102) was deciphered at the time by the attaché (f. 106). Its likely plaintext is the
distribution on f. 121, but the key, "Zahlenreihen Caesar", is not held. No reading was found by this hunt.

## Second reader, 22 Dec 2026 (third pass): Germania

`germania_fahrbefehl_194111` is moved to `held.json` as a reading found by this hunt (first seen by lane nara_242d). Roll
1880 f. 453 (OKW Ausland IV 2759/40 gKdos, 15 Nov 1940, image viewed) carries the same 40 groups as roll 4090 f. 823,
headed '15.11.' and stated to be Ziffer 4 of OKW 2718 of 10 Nov 1940 enciphered 'nach Schlüssel Germania'. Ziffer 4 is
on f. 458 (new sailing order: west to about 35° W, then south of 30° N to Las Palmas; Italian U-boats between 30° and
42° N east of 30° W); Skl's version for the ship, 14 Nov 1940, is on f. 457 (25° W). Group by group, 37 of 40 agree as
stored and f. 453 settles rsvmd, oslii, mmtzw. The message is of November 1940, not 1941. The Germania key is not
held, so the letter-for-letter text and the system are not established. Prior publication: one look, below.
