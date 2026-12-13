# dioikitikon1925: the Greek Ministry of the Interior code, key "Διοικητικόν 1925" (Crete, Epirus, Thrace, 1928-1929)

Status: in progress. Not read; the key is partial (266 of 973 groups placed on a page); not written up.

## What this is
Sixteen cipher telegrams of 1928-1929 in the Venizelos archive (National Research Foundation "Eleftherios K. Venizelos",
venizelosarchives.gr; Benaki Museum deposit, folders 173.103-173.106), sent to the Prime Minister's office by the
Governors-General of Crete (G. Katechakis), Epirus (A. Kalevras) and Thrace (F. Theofylaktos), the Prefect of Preveza and
one eparch. All are in one key, named in clear at the head of each telegram: "Διοικητικόν 1925 στοπ". Most carry the
clerks' pencil glosses above the code groups; one (b173-104-18) also has its written decipherment filed beside it.

This target documents the key: the dictionary it belongs to, the row order, and the page labels of the 1925 key, rebuilt
from the glosses and tested on telegrams held out from the build. The telegrams themselves are not read here.

## What stays open
- The documents are not read: the decode files give the page and a 23-entry window for each placed group, not a word,
  and only labels 00-09, 29-39 and 49-58 are placed (266 of 973 groups). The rest fall on pages after 35 of the
  dictionary, which are not online, or on runs no anchor has fixed (among them the frequent 72xx and 73xx groups, which
  probably hold common words and grammatical marks).
- The 1925 edition of the dictionary has not been found; the key was fitted to the 1937 printing, whose page breaks
  differ by up to about a dozen entries.
- The first held-out test (round 1) missed: two telegrams gave only 4 scorable glosses (3 hits) against a pass mark of 5.
  The second round, with the rule unchanged, passed on 11 more telegrams (41 scored, 28 hits, null 6.3%).
- Most glosses are fast pencil on 1500-pixel images; the blind helper rated 3 high, 137 medium and 387 low in round 2.
  Only medium and high glosses were scored.
- One build group does not fit: the first group of b173-104-18, read 3886 (0886 by the helper), deciphered
  Ἀδικαιολόγητος, sits on the right page (label 38 = page 2) but its row (86) is far from the word's place (row 06).
  The reading of the group or its alignment with the decipherment is doubtful.

## How much comes from the clerks and how much from the structure
- From the clerks (contemporary readings): every word linked to a group. The 11 build anchors (`KEY.md`), the code-book table
  (`key/codebook_glosses_build.tsv`, 137 entries from the build telegrams) and the scored held-out glosses are the
  clerks' pencil glosses or the written decipherment of 8 Dec 1928.
- Ours: the identification of the system and the dictionary (the 1937 printing in the Kerameianidis papers, with the
  Ministry's instructions), the fixed row order, the falling runs of page labels, and the rule that places any group in
  those runs on a page and window of the book without a gloss. The held-out test measures that rule against glosses it
  did not see.

## Sources
- Telegrams: Venizelos archive, Benaki deposit, folders 173.103 (items 22741, 22746, 22755, 22903, 22918, 22926, 22934,
  22937, 22993 and two without catalogue titles), 173.104 (23088, 23155, 23181), 173.105 (23669), 173.106 (23378);
  images open on venizelosarchives.gr. The decipherment of 8 Dec 1928 is Benaki 173.104.19 (item 23160). The archive's
  records on SearchCulture.gr and Europeana give the images and metadata of these items, and of the dictionary (95422),
  under CC BY-NC 4.0 (National Research Foundation "Eleftherios K. Venizelos"); no image is included here.
- Dictionary: Υπουργείον Εσωτερικών, Ελληνικόν Κρυπτογραφικόν Λεξικόν (Athens, Εθνικόν Τυπογραφείον, 1937), copy no. 68,
  key "Διοικητικόν 1946β" (Venizelos item 95422, Kerameianidis papers, Benaki 718.09.231; pp. 1-35 online).
  Instructions: item 95424 (718.09.232). Covering letters: items 107438, 107440 (May 1947).
- Earlier Greek code dictionaries ruled out for this key: A. A. Rizos Rangavis, Ελληνικόν Κρυπτογραφικόν Λεξικόν
  (Athens 1890; Academy of Athens repository item 235634) and G. N. Philaretos, Λεξικόν Κρυπτογραφικόν (Athens 1915,
  vol. 1; Anemi, University of Crete): no page numbering, row placement or additive puts καί (1127) and ἔναρξις (0486) on
  their printed rows in either.

## Method
1. Pair: the cipher original of decipherment 23160 was found as the image filed before it (173.104.18).
2. Identify: the opening words "Διοικητικόν 1925" match the Ministry's instructions for its "Διοικητικόν" keys (95424);
   the four-digit base plus a case digit matches the instructions and the glosses.
3. Build: clerk-glossed groups placed in the 1937 printing; the rows follow the book's printed row order with a small
   drift, and the labels fall by one per page in three runs (`KEY.md`, `key/anchors_build.tsv`).
4. Test: rule written, hashed and stamped before the held-out glosses were opened (`verification/README.md`).

## Strict count
- Groups: 973 in 16 telegrams (carbon duplicates left out); 266 placed by the key structure on a page and window of
  pages 1-35. No word is counted as read by this target; no document is claimed read.
- Held-out round 2: 41 scored glosses, 28 inside the predicted window (68.3%); counting each group once, 27 and 14
  (51.9%).

## Transcription doubts
- Transcriptions are by one blind helper agent (Claude Opus 5.5), from the archive's 1500-pixel images. The main agent
  re-read on the images the build telegrams b173-104-18 and b173-104-06 (groups and the legible glosses) and, after the
  round-2 freeze, 19 of the 41 scored round-2 groups and their glosses (pages 173.103.11-1, 12-1, 38-1, 40-1, 40-3,
  41-1, 47-3); the digits agree, and the glosses agree except as listed. The other 22 scored groups rest on the helper alone. Differences: b173-104-06 "10171"
  (helper "?0171", best 40171) and "0610" (helper "06?0"); b173-104-18 first group 3886 or 0886; b173-103-47 group 09373:
  the helper put the gloss "ποσόν" over it, the main agent reads "δραχμῶν" over 09373 and "ποσόν" over the next group
  (scored as the helper read it).
- Doubtful groups are marked "?" in the transcriptions, with the alternatives in the note column.
- Cold check (12 Dec 2026): a separate AI agent of ours (Claude Opus 5.5) that did not build the key read all 41 scored
  round-2 groups and their glosses on the images, including the 22 that rested on the helper alone. Digits agree.
  Glosses agree except: 0763 in b173-103-10 reads ἐάν, not καί (as the same group in b173-103-38); in b173-103-47
  "25" stands over 0647 and "000" over 1017, so 0647 is εἴκοσι πέντε (p. 25 row 65), not "25.000"; δραχμῶν stands over
  09373 and ποσοῦ over 86686. Each would be a hit (31 of 41); the registered figure keeps the helper's readings.
  Probable but not counted: in b173-103-34 the glosses drift one group to the right (792 is Ἰωαννίνων elsewhere), so
  5194 is δέν and 0615 εἶναι, as in b173-103-40 and b173-103-38; 0681 there is glossed with a word that looks like
  ἑκατόν (the build value), not εἶναι; 0335 in b173-103-11 looks like ἐξ (before ἀφορμῆς), not εἰς.
  It also re-read the 1937 positions from the printed row numbers: διά is row 84 (index 70), ἐπειδή row 21 (63), ἐπί
  row 54 (80), the syllable δι row 42 (22); score2.py has 71, 64, 83 and 23. No verdict changes.

## Remaining gaps
- Pages 36 onwards of the dictionary and the 1925 edition: not online (needs the archive or a library copy).
- Runs for labels 10-28, 40-48, 59-99: workable with more glossed telegrams of 1928-1932 (Benaki folders 173.102,
  173.107-173.113, the Thrace and Macedonia administrations).
- Readings of the sixteen telegrams: the clerks' glosses give most of them; a reading would need the glosses settled by
  a second reader and the unglossed groups placed.

## Escalation
- [x] siblings: the sixteen telegrams of folders 173.103-173.106 are all in this one key; the clerks' pencil glosses and the
  decipherment of 8 Dec 1928 (173.104.19) are the source of every word
- [ ] clear-pages: glossed telegrams of 1928-1932 in Benaki folders 173.102 and 173.107-173.113 not yet looked at
- [x] known-keys: Rangavis 1890 and Philaretos 1915 dictionaries tested and ruled out; the 1937 printing of the
  dictionary is the one used
- [ ] print: pages 36 onwards of the dictionary and the 1925 edition not online (needs the archive or a library copy)
- [x] key-rebuild: row order and page labels rebuilt from the glosses (`KEY.md`, `key/anchors_build.tsv`)
- [x] retry: round 1 of the held-out test missed (4 scorable glosses, pass mark 5); round 2 run with the rule unchanged

## Credits
Contemporary readings: the clerks of the Prime Minister's office who glossed the telegrams and wrote the decipherment of
8 Dec 1928. The archive's cataloguers, whose item titles and summaries already give the subject of several
telegrams (for example item 22993: the capture of the wife of N. Nicolescu, director of the Romanian School, by brigands
asking a ransom). Images: Venizelos archive (National Research Foundation "Eleftherios K. Venizelos" and Benaki Museum).
Rangavis 1890: Academy of Athens repository. Philaretos 1915: Anemi digital library, University of Crete.
Work: Andrew Beling (ajbeling), with AI agents (Claude Opus 5.5). No person has checked the transcriptions or the key.
