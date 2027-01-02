# S.M.S. Dresden to the Admiralstab ("Pugio"), radio telegram of 10 April 1913 (catalogue 3145)

Status: read in part. Key recovered here: old Stamm/End table, Default slider (Schieber I) **key 720**. Four of the
eight Verkehrsbuch groups read as attested entries (*Dresden*, *Mittelländisches Meer*, *Mittelmeer*, *Division*); the
other four fall between attested neighbours and need the codebook itself (TNA ADM 137/4374, not online).

Catalogue 3145; WWI Cipher Repository, [nara-rg242-t1022-r1126-0041-vb](https://www.ww1ciphers.com/message/nara-rg242-t1022-r1126-0041-vb)
("Not deciphered", "key of April 1913 missing"; checked 13 Dec 2026).

## 1. The document

- NARA RG 242, microfilm T1022 (German Navy records), roll 1126, frame 41
  ([TIFF](https://catalog.archives.gov/medialz/dc-metro/rg-242/315246058/T1022/T1022-1126/T1022-1126-00041.tif),
  [catalogue](https://catalog.archives.gov/id/336876644?objectPage=41)). A typed copy, "Abschrift zu C. 626 Ch. 2. Ang.":
  "Telegramm. Pugio Berlin. aus S S Neumünster S. M. S. "Dresden" 10 4 44 m radio." and eight ten-letter words.
- Frame 40: the Chef des Admiralstabes (Pohl), Berlin, 17 April 1913, C. 626 Ch. 1. Ang., "Ganz Geheim!", to the
  Kommando der Mittelmeerdivision: the radio telegram of S.M.S. Dresden came in on the 12th; using the peacetime cover
  address *Pugio* in a Marinecode telegram broke No. 27 and Annex 1 of the Chiffriervorschrift, since naval code
  telegrams are recognisable by their word formation; the address is compromised and must be changed.
- The roll is the High Seas Fleet's file on cipher regulations ("Gg" numbers). Related frames read in this session:
  - Frame 37 (Admiralstab C. 2016 Ch., 12 Dec 1912, to the Hochseeflotte): the fleet's radio officers had found "einen
    mit dem Kommando der Mittelmeerdivision verabredeten Sonderschlüssel" from the recurring groups that begin with 1 and
    end with 9 (the full stop, VB 10009); a Deckblatt to the VB third edition would add alternative groups for
    punctuation. Frame 38 continues: a special cipher key would be issued to senior commanders and ships abroad.
  - Frame 43 (Kommando der Hochseeflotte, Kiel, 28 April 1913): all commands to keep the cipher rules exactly and to
    train every officer in enciphering (cited on the ww1ciphers page).
  - Frame 44 (Befehlshaber der Aufklärungsschiffe, Helgoland, 18 May 1913): since 1911 cruisers were sent surprise
    exercise telegrams and had to report the time taken to decipher them; "In dem Falle Dresden liegt demnach ein nicht
    entschuldbarer Fehler vor." (signed Bachmann). It carries the file number Gg 1405, as frames 40-41 do, so it
    belongs to the same fleet file; whether this "Fall Dresden" (a deciphering-time report) concerns the telegram of
    10 April is not established, and the reading below does not show a time report.
- Context: on 6 April 1913 Dresden and Strassburg were sent from Kiel to the Adriatic, where Dresden joined the
  Mittelmeer-Division (Wikipedia, "SMS Dresden (1907)"; the division itself was formed by Goeben and Breslau, which
  reached Constantinople on 15 November 1912, Wikipedia, "Mediterranean Division"). On 10 April she was on passage and
  could still work the Neumünster radio station.

## 2. Transcription

`transcription.txt` (the typed copy, checked on the TIFF; it agrees with the ww1ciphers transcription), `cipher_groups.txt`
(the eight words). The typist put a full stop after six of the words; they are separators.
- **Word 3 is `cnipsedeld`, not `onipsedeld`** as on ww1ciphers: on the TIFF its first letter is open on the right like
  the *c* of `esferocliz`, unlike the closed *o* beside it. CNIPS is an attested stem (238).

## 3. The system

- Each ten-letter word is a five-letter stem (*Stammwort*, three figures, the VB page) and a five-letter end
  (*Endwort*, two figures, the entry): the "old Stamm/End table" of ww1ciphers. All seven stems and all eight ends are
  attested in decrypted messages there (`stems_ends.tsv`, with a source for each). AFTAT is 118, not between AFNIH 123
  and AGAZZ 124: the stem table is not strictly alphabetical, so an unattested stem could not be bracketed safely.
- Figures: 62006 21555 23850 11807 54533 11808 35115 63412.
- The Default slider (Schieber I) changes figures 2-4 with three strips (4709263581, 6273508194, 9083465271, as in
  `targets/ww1-vb-1914-10-19/deslide.py`, which reproduces the ww1ciphers tables for keys 376 and 237); figures 1 and 5
  are left as they are.

## 4. Finding the key

- A dictionary of 4,329 VB groups attested in the decrypted messages of ww1ciphers.com was harvested from its 432 VB
  message pages (13 Dec 2026, one request at a time). The compiled dictionary is not committed; `key_search.py`
  documents the search on it.
- Leave-one-out check of the dictionary: a message's groups hit groups attested in the other messages at a median
  rate of 0.77 (0.75 for messages of 15 groups or fewer).
- These searches were first run with the ww1ciphers reading ONIPS (614/615) for word 3 (section 2).
- Tried and rejected (no setting reaches more than 4 of 8 hits, the level of chance over that many hypotheses):
  Schieber I with every key (1000) in both directions; the period keys 469 (1909-May 1914, also S.M.S. Breslau of the
  Mittelmeerdivision on 12 May 1914), 376, 237, 718; Schieber II (figures 1-3-5) and Schieber I strips on 1-3-5;
  the 120 transpositions within a group; digit-wise and arithmetic additives (1000 each, both signs); a stem offset of
  -200..+200 with an end offset of -12..+12 (6 hits out of 8 occur by chance over 10 million hypotheses); the British
  "Marine Code A" numbering (offset -99/-100: groups below 10000).
- Crib from the file: frames 37 and 44 suggested an exercise-telegram report (*Stunde*, *Minuten*, numbers); keys
  putting group 5 on a *N. Minuten* entry (52680-52760) or scoring on time, number and telegram zones gave no coherent
  text.
- The structural test that found it: groups 4 and 6 share the stem AFTAT and have ends 07 and 08, so they are two
  consecutive VB entries under any slider key. Only 7 of the 1000 Schieber I keys put both on attested entries
  (009 *krau/kre*, 024 *line/ling*, 180 *Key indicator/,*, 187 two grammar signs, 410 *para/Para (Belem)*, 803
  *Atlantischer Ozean/Atlas*, 720). Only 720 also puts a third group on an attested entry, and it is the only one on
  the topic: **18507 Mittelländisches Meer, 18508 Mittelmeer Station, 36685 Division**.
- With word 3 read from the image as CNIPS 238 (figures 23850), key 720 gives **25550 Dresden**, the ship's own name,
  in the VB's section of German warships (25527 *Breslau*, 25583 *Goeben*). Rerun over all 1000 Schieber I settings
  with the corrected figures: 720 is the only setting with 4 of 8 groups on attested entries (11 settings have 3).
- Independent check: S.M.S. Breslau wrote "von der Mittelmeerdivision" on 1 August 1914 as 18507 *Mittelländisches
  Meer* + 36685 *Division* (ww1ciphers, [genoa-vb-w013](https://www.ww1ciphers.com/message/genoa-vb-w013)), the same
  two-group construction as groups 6-7 here (the VB of 1908 has no entry for the division, formed in 1912).
- The other four groups under 720 fall where the context wants them: a *Telegramm* phrase (63406), an *ab-* word
  (28355), a *Schiff* phrase (59323), *unter-st-* (65882, between *unterstehen* and *unterstützen*).
- Key 720 is not among the keys recorded on ww1ciphers (237, 376, 469, 522, 528, 624, 718, 970 and the Schieber II keys).
  Frame 37 shows the Mittelmeerdivision had its own key number in 1912; whether 720 is that number is not established.

## 5. The reading

`reading.tsv` (group by group, with the bracketing entries), `decryption.txt`, `reading.md`, `translation.md`.
Run `python decode.py` to decode with key 720 and check against `reading.tsv`.

Counted: [...] 1 Dresden Mittelländisches Meer [...] Mittelmeer- Division [...]. 5 of 8 groups read (0.625; group 2 added 31 Dec 2026, see the verification section).

Conjectured: *Habe Telegramm erhalten. 1 Dresden Mittelländisches Meer. Schiff [...] Mittelmeer-Division
unterstellt.* ("Have received telegram ... Dresden Mediterranean Sea. Ship ... placed under the Mediterranean
Division.") A report from a cruiser four days out of Kiel that she is now under the Mediterranean
Division fits the dispatch of 6 April.

## Transcription doubts

The other 79 letters are clear on the TIFF, agree with the ww1ciphers transcription and form attested table words.

- c of `cnipsedeld` (word 3, first letter) - read: c; checked: image, decode, transcription; the ww1ciphers transcription
  has o, but the letter is open on the right like the c of `esferocliz`; CNIPS is an attested stem (238), ONIPS is not,
  and CNIPS decodes with key 720 to 25550 *Dresden*

## Remaining gaps

- group 1 (63406), a Telegramm phrase, probably *habe Telegramm erhalten* - blocker: needs-physical-access; the VB
  third edition (TNA ADM 137/4374) is not online and the group occurs in no decrypted message available
- group 5 (59323), a phrase under *Schiff* - blocker: needs-physical-access; same codebook
- group 8 (65882), probably *unterstellt* - blocker: needs-physical-access; same codebook

## Escalation

- [x] siblings: the two other "Tsingtau and ships abroad" messages (1910, key 237; 1 Aug 1914, key 376) and all 432 VB
  messages on ww1ciphers were harvested for attested groups; none carries 63406, 28355, 59323 or 65882
- [x] clear-pages: frames 2-3, 34-46 of roll 1126 read; no decipherment or clear copy of the telegram; frame 40 is
  the Admiralstab's complaint, which does not give the content
- [x] known-keys: 469, 376, 237, 718 and every Schieber I and II setting tried; 720 is the only coherent one
- [x] print: no edition of the Dresden telegram found; the ww1ciphers page lists it as not deciphered
- [x] key-rebuild: n/a for a codebook: the slider key is complete; the missing piece is the codebook's entries, bracketed
  as far as the attested groups allow
- [x] retry: the open groups re-run against the full 4,329-group dictionary after the harvest of the year subpages;
  word 3 re-read on the image (CNIPS, not ONIPS), which turned group 3 into *Dresden*

## Files

- `transcription.txt`, `cipher_groups.txt`: the telegram.
- `stems_ends.tsv`: the stem and end values used, with sources.
- `decode.py`: decode with key 720, checked against `reading.tsv`.
- `key_search.py`: the key ranking and the consecutive-pair test, on a harvested dictionary.
- `reading.tsv`, `decryption.txt`, `reading.md`, `translation.md`: the reading.
- `img/` (git-ignored): frames 40-42 and thumbnails of frames 2-3, 34-39, 43-46 of roll 1126.

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts (fraction_read) are of our reading and are not raised by his.

- NARA, RG 242, T1022, roll 1126, frame 0041, April 12, 1913: https://www.ww1ciphers.com/m/8354 (Groups read: ww1ciphers 8, Cyphersolver 4 of 8, total 8). Credit asked: Modern decryption by Daniel Bourdeau (key 720 and four groups, Cyphersolver, 13 December 2026) and George Lasry (the other four groups, December 2026)

## Verification of George Lasry's readings (30 December 2026)

His four values for the open groups fit our brackets but none stands in a second telegram of ours or a clear copy, so
none is counted (`lasry_verification.tsv`, `lasry_verification.md`; ours before / his claim / verified: 4 / 8 / 0;
fraction_read stayed 0.5). A harvest of his VB message pages found 28355 = *1* in other messages there; it was not
counted at first, because his robots.txt asked AI agents not to use the site (`ai-input=no`), seen only after the
harvest. On 31 Dec 2026 George Lasry gave written leave to retrieve his pages to compare readings and allowed the match:
fetched again, 28355 = *1* stands in 18 other decrypted VB messages, 12 of them contemporary decryptions. It is counted
(consistency): 5 of 8 groups (0.625). Our guess of an *ab-* word there was wrong.

## Credit order (2 January 2027)

At George Lasry's request (R0006 of `research/ww1ciphers_lasry_2027-01-02/requests.md`): Daniel Bourdeau is credited with the first solution of 13 December 2026 (key 720 and four groups); George Lasry read the other four groups.
