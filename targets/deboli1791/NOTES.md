# Deboli → Stanisław August, cipher despatches from St Petersburg, 1791 (AGAD Zbiór Popielów 5; catalogue 420)

The 105 cipher despatches of 1791 were deciphered at the time. The decipherments are the items the AGAD inventory lists
as Deboli's clear Polish despatches of the same dates: a separate unit, **Zbiór Popielów 421** ("Korespondencja króla
z Debolim 1791"), which holds the cabinet's fair copies, each docketed "reçu le …". A sample of five despatches
(002, 032, 037, 039, 045; 3,082 cipher groups) was transcribed and aligned group by group against those decipherments.
The decipherment gives a value to 3,048 of the 3,082 groups (98.9%). The pairing was checked for the other years of
the series (catalogue 417–421): 1792 is confirmed, 1789–1790 are in the same code, and 1788 is in another code.

Outcome method: **read from existing decipherment** (the contemporary decipherment in ZbPop 421, transcribed and
checked against the cipher). The code tables in `align/` are rebuilt from the alignment and are partial.

## Sources

- **Cipher:** AGAD Warszawa, Zbiór Popielów (zesp. 12), sygn. 5 (old sygn. 303), "Deboli. 1791 (cyfry)". 105 items,
  4 Jan – 30 Dec 1791, k. 369. Letter list with image links: https://www.agad.gov.pl/inwentarze/ZbPop5.xml. Images:
  `http://agadd2.home.net.pl/metrykalia/12/album/5/slides/1_12_0_0_5_NNNN.jpg` (2480×3500; 463 images). Not
  committed. Every item is listed as "język: szyfr" with no note of a decipherment.
- **Decipherments:** AGAD Zbiór Popielów 421 (old sygn. 308), 115 items. List: https://www.agad.gov.pl/inwentarze/ZbPop421.xml.
  Images: `.../album/421/slides/1_12_0_0_421_NNNN.jpg`. The inventory calls them Deboli's letters, language Polish. Each
  is a fair copy headed "St Petersbourg ce … / reçu le …", with the despatch number, "Sire!", the text and "Deboli."
  The page layout copies the cipher original: half a page is left blank under "Sire!".
- **Keys** (not online): ZbPop 444 "Cyfra polska posłana do Petersburga Deboliemu" (8 III 1783); 451 "Chiffre François
  Nouveau envoyé a Monsieur Deboli" (1780); 453–454 the Cabinet's numbered keys 1772–1795. None has an album on agadd2
  or a letter list; the deciphered registers ZbPop 317/320 are not online either.

## Pairing of the two series (1791)

From 18 March both series carry the same despatch numbers (Nr 1, 2, 3, 3, 4 …, the duplicate "Nr 3" included). By
date, 99 of the 105 cipher items have a ZbPop 421 item of the same day. Four more pair by despatch number where one of
the two lists has a date slip:

| cipher item | ZbPop 421 item |
|---|---|
| 030 (Nr 8) | 010, dated 15 Apr |
| 091 (Nr 67) | 073, dated 9 Nov |
| 035, listed "05.29" (Nr 13) | 015, 29 Apr |
| 072 (Nr 49) | 054, listed under 2 Aug |

Only 014 (18 Feb) and 019 (8 Mar) have no partner found. The image counts of the pairs track each other: 443 cipher
images, 416 clear.

## The sample

| despatch | date | cipher (ZbPop 5) | decipherment (ZbPop 421) | code | groups | given a value by the decipherment |
|---|---|---|---|---|---|---|
| 002 | 7 Jan 1791 | k. 6–7, img 0008–0009 | item 090, k. 302–303, img 0380–0381 | A | 724 | 721 |
| 032 (Nr 10) | 22 Apr | k. 111–112, img 0158–0159 | k. 30–31, img 0040–0041 | A | 732 | 726 |
| 037 (Nr 15) | 6 May | k. 126, img 0178–0179 | k. 48, img 0060–0061 | B | 567 | 566 |
| 039 (Nr 17) | 13 May | k. 129, img 0182–0183 | k. 52, img 0065–0066 | B, then A | 417 | 409 + 2 indicators |
| 045 (Nr 23) | 31 May | k. 147, img 0206–0207 | k. 77–78, img 0098–0099 | A, then B | 642 | 622 + 2 indicators |
| total | | | | | 3,082 | 3,048 (98.9%) |

Files:
- `transcription/zbpop5_NNN.txt` (cipher) and `transcription/zbpop421_NNN_clear.txt` (decipherment). For 002 they are
  `zbpop5_001-003.txt` and `zbpop421_090_clear_1791-01-07.txt`.
- `transcription/groups_NNN.txt`: the bare groups, used for the counts above.
- `align/NNN.tsv`: one cipher group per line with its value.
- `align/pairs_all.tsv`: all five merged, with the code marked.
- `texts/NNN_en.md`: English translations.

Of the 3,082 groups, 34 have no place in the decipherment. About 660 values are syllable splits inside a spelled word
that the alignment could not fix exactly; they are marked [?]. In `scripts/consistency.py`, groups that occur more than
once carry their most common value in 83.3% of occurrences in code A (1,757 occurrences) and 84.4% in code B (762).
Most of the rest are split guesses and related forms (ie/nie, iak/jak, te/ta).

What the sample covers: the King's quarrel with the Sejm over the oath (Jan); Deboli's dislike of his office and
Spain's offer of a diversion in favour of Russia (Apr); Gálvez, Nassau and Ochakov (May); the Petersburg reaction to the
Constitution of 3 May 1791 and the Saxon succession (13 and 31 May). Summaries are in the profile, translations in `texts/`.

### Where the cipher and the decipherment differ

- 032: the cipher has "przyiechał" (1117 360 2107 1886) after "ze Srody na Czwartek"; the decipherment leaves it out.
- 037: the cipher has "na Morze Czarnym" (213 183 …); the decipherment has "się Czarnym".
- 039 A: the word order is "Niech będzie Bogu" in the cipher, "Niech Bogu będzie" in the decipherment. "cyfrowana cyfrą"
  is enciphered as "cy-cyfrowana" with no separate "cyfrą". In 039 B the decipherment adds "dałem" to "Ja tu się".
- 002: the decipherment adds "się" after "niedałbym", and the cipher's first "ani" in "ani smierdzi" is 1444, which is
  "tak" elsewhere.
- 002: the first transcription dropped a whole cipher line, 0009 right L09 ("skarżył na Komorę Połangowską, ktora
  wszystk-"). The alignment found the gap because the decipherment had text with no groups against it, and the line is
  now restored. Two clear-text misreadings in 002 were also corrected ("nareszcie", "żesmy").

## The system: two codes

Both are Polish syllabic codes (nomenclators) of about 2,200 groups and above. They have whole-word groups for common
words, titles and some names, syllables and single letters for the rest, and groups for punctuation. The clear frame
of every despatch is French: "Sire!" at the head, "Je suis avec le plus profond Respect … Deboli" with place and date
at the foot. The coded body is Polish.

**Code A** (January 1791; 001–003, 002, 032; 039 second paragraph; 045 to "dalsze rozkazy").
- Punctuation: 1786 = comma (the most frequent group), 1785 = semicolon, 1775 and 1782 = full stop, 1780/1781 = "/: :/".
- Words: 1944 = ani, 951 = od, 1578 = WKrM-, 21a 2152 = Deputacyi, 1353 = się, 1657 = y, 895 = nie, 1559 = w,
  782 = na, 948 = o, 1601 = że, 1433 = tu, 1654 = Xcia, 2148 = currentis, 1490 = by.
- Names spelled out: przysięgi = 1117 1353 212 (przy-się-gi; 1775 after it is the full stop); Stahremberg = 1307b 277 1258 686 1405 1255 207 (1307 = sta,
  also in przystaną and zastanie); Graff = 221 157; Helbig = 280 616 1907; Goltz = 213 616 1490.
- One-digit groups (8 = do, 5 = de, 3, 1, 9) are frequent.

**Code B** (037 throughout; 039 first paragraph; 045 last paragraph): the code of Deboli's 1792 Danzig letters (ZbPop 415
items 084, 086, transcribed with their clear copies in `transcription/zbpop415_1792_mixed.txt`).
- Each code-B run opens with a group above 3,000 (3283, 3285; 037 opens 3381z 3285; the Danzig runs open 3285). In 045
  the switch back reads "4000 1775 3285 1269", and in 039 the code-A paragraph opens with 4000. These look like
  code-change indicators.
- Punctuation: 1280 = comma, 1269/1276 = full stop, 1279 = semicolon, 1272 = colon.
- Words: 756 = się, 1053 = w, 1682 = do, 1072 = WKrM-, 1151 = y, 213 = na, 281 = nie, 1172 = z, 1175 = że,
  1500 = będzie, 2191 = ktory, 1694 1646 = Deputacyi (4×), 1879 40 1134 720 = Galwez (5×).
- 144 of the 279 group types in 037 also occur in the Danzig letters; only 39 also occur in 032.

The same number means different things in the two codes (893 = nic in A, tu in B). Code tables:
`align/code_table.tsv` (A, from 002 and 032), `align/code_table_037.tsv` (B, from 037) and
`align/code_table_039_045.tsv` (both, keyed by code). Flags mark conflicts. Small a/b/c marks under groups occur in
both codes. They may distinguish values: 1307a and 1307b both align to "sta", but bare 1307 aligns once to "stro" and
once to "Rossyi". Their purpose is not established.

An earlier note here said the Danzig code does not occur in 1791. That was drawn from January only and is wrong: code B
is in use by May 1791.

## Scribe and digits

The looped θ = 8; an open o = 0; b-shape = 6; s-shape = 5; q-shape = 9. From 002 on the 4 is often closed like a q:
"1990" in 032 is 1490 (= by), as the decipherment shows. Doubtful readings are listed in the `{notes}` lines of each
transcription, and the decipherment settled several of them (1884 → 1084, 2418 → 2 418, 2039 → 2059, 1079 → 1879).

## Other years of the series (catalogue 417–421)

The cipher unit and the scanned "clear" unit of each year were paired by date (`pairings_1788-1792.txt`), and one pair
per year was looked at side by side:

| year | cipher unit | clear unit | same-date pairs | spot check |
|---|---|---|---|---|
| 1788 (cat. 417) | ZbPop 428, 112 items | ZbPop 417 | 98 + 12 within 3 days | 4 Jan: a different code (1970 981 2345 992 211 …); clear copy docketed "reçu le 15". Pairing by date only |
| 1789 (cat. 418) | ZbPop 17, 109 | ZbPop 419 | 100 + 3 | 6 Jan: same code family as code A (1559 1681 1353 1775 686 948); clear copy "reçu le 17". Not matched word by word |
| 1790 (cat. 419) | ZbPop 4, 109 | ZbPop 420 | 98 + 2 | 1 Jun: "do Deputacyi" twice in the clear text, 21a 2152 (code A Deputacyi) twice on the cipher page at matching places. Likely |
| 1792 (cat. 421) | ZbPop 416, 80 | ZbPop 415 | 74 + 4 by number | No. 114, 20 Apr: cipher 951 1145a 1520 782 637 1578 = "Odpisuiąc na list WKrMości" (951 = od, 1578 = WKrM-, as in code A). Confirmed |

The January 1790 cipher items (001–009) have no partner in ZbPop 420. The 1783–1787 units (ZbPop 9, 10, 11, 2, 3) are
not scanned.

A parallel session worked on the same series as target `deboli1790` (catalogue 419, landed on main 27 Oct 2026), and
reached the same pairing independently. Its `targets/deboli1790/NOTES.md` adds four things:
- **1790:** the January 1790 decipherments are in ZbPop 417 (k. 353–386), which accounts for the unpaired January items.
- **1788:** an older code runs until spring, and the code of 1789–91 then starts with a leading group 4000. 4000 marks
  a change of code, as it does in the 1791 despatches here.
- **1792:** No. 95 (17 Feb) does not fit on its opening lines, so catalogue 421 stays open there. No. 114 (20 Apr)
  does fit (above).
- **WKrMci:** it reads the group as **1570**, where the transcription here has **1578**. The scribe writes two round
  figures, a small open o (as in 2107) and a barred loop (θ). This project reads the barred loop as 8 and the open o as
  0; that session reads the barred loop as 0. Both read the same repeat at the same place, so the pairing stands
  either way. Which figure is 0 is not settled; a key sheet (ZbPop 444, 453–454) would settle it.

## Remaining gaps

- Despatches other than the five of the sample and 019 (99 items) - blocker: not-attempted; their
  decipherments exist in ZbPop 421 for all but 014 and the pairing is established, but the cipher was not transcribed or checked
  against them in this session.
- Despatch 001 (4 Jan, 2,202 groups transcribed) and 003 (first page transcribed) - blocker: not-attempted; the ZbPop
  421 item for 4 Jan (088, k. 297, 301) is short for 2,202 groups; its continuation is the undated item 039 (matched by
  reading on 24 Dec 2026 and aligned group by group the same day, last section; groups 0-625 are not checked).
- Despatch 014 (18 Feb) - blocker: not-attempted; no ZbPop 421 partner found. The undated item 039 belongs to 001, and
  item 003 has only an envelope and scraps.
- Despatch 019 (8 Mar): 40 unread and 97 probable words of 1,285 - blocker: open-codes; read from the cipher on 24 Dec
  2026 without a clear copy (last section). Aligning 001 with item 039 would give more paired values.
- 34 groups of the sample have no place in the decipherment - blocker: open-codes; listed as "?" in `align/`.

## Escalation

- [x] siblings: the 1792 Danzig letters (ZbPop 415) have clear copies filed with them; their code is code B, which 1791 also uses.
- [x] clear-pages: done. This is how the decipherments were found (ZbPop 421).
- [x] known-keys: ZbPop 444/451/453/454 not online; not needed with the decipherments in hand. For 019, which has none,
  `key_K4.tsv` of deboli1788 was used with the key of this folder.
- [x] print: Zielińska & Danilczyk edit only 1780–1782; Szczygielski 2014 cites only the King's clear letters (ZbPop 420); nothing for 1791 in print.
- [n/a] key-rebuild: the text comes from the contemporary decipherment; the partial code tables are a by-product.
- [n/a] retry: the doubtful cipher readings of the sample were resolved against the decipherment. In 019, 20 values were
  added in a separate file (`key_additions_019.tsv`).

## Prior work

No decipherment of the 1791 cipher despatches is printed. The ZbPop 421 texts were already in historians' use, though:
- Rolnik 2025 (*Rocznik Filozoficzny Ignatianum* 31/3) quotes Deboli's 1790–92 despatches from ZbPop 415/420/421 and
  notes that this correspondence was in cipher. This comes from the deboli1790 notes; the article was not read here
  because the server refused the connection.
- Zielińska & Danilczyk print 1780–1782 from the cabinet's "deszyfry" (Archiwum Królestwa Polskiego 265).

What was missing was the link between these Polish texts and the cipher originals in ZbPop 5. The AGAD inventory lists
the originals as unread cipher and the decipherments as ordinary letters. The decipherments are contemporary (the
King's cabinet, 1791). This project found the link on 26 Oct 2026 while attempting the cipher; deboli1790 found it
independently on 27 Oct. The sample text comes from the decipherments.

## Despatch 019 read from the cipher (24 Dec 2026, KubaFracek)

Work by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). It uses the 1791 key of this folder and the
pairing with ZbPop 421, both from the work of Oct 2026 above, and `key_K4.tsv` of target `deboli1788` (Brice Dudout), which itself
extends the key of `deboli1789` (Daniel Bourdeau). Those files are unchanged. No human palaeographer has checked the new reading.

**Result.** The despatch of 8 March 1791 (ZbPop 5, img 0101-0106, code A throughout) is read in substance: 1,285 words, of which 1,148
are given as sure (89.3%), 97 as probable and 40 are unread. "Sure" is this reader's own mark, corrected in review (below). No clear copy was found, so the
reading has no outside check. Polish text `texts/019_pl.txt`, English `texts/019_en.md`.

**Words marked down in review** (maintainers, 24 Dec 2026, after Brice Dudout's review of PR #3555). The reading had 1,165 sure words (90.7%).
Seventeen of them are now probable, because the decode does not give them: *woyska*; *Rozenkrantz* (4 places) and the first *Goltz*; *prawa*,
*prawo*, *Polszcze* and one *Krol*; *1ma*, *2do*, *3tio*, *6to*; *y* twice and *a* once. They are listed with the decode in
`reading_changes_019.tsv`. The two names have support in the keys: 483 is *kra* in key K4 (12 of 13 places) and 1490 is *tz* at five places
of the pairs 032, 039 and 045, but the script takes the other values, *iednak* and *by*. Of the 1,148 words left as sure, 1,008 have every
letter in the decode; in most of the others the code gives the stem or another form and the ending is the reader's (*Pol* for *Polski*, *sposo*
for *sposobem*, *Dwo* for *Dworem*, *w szawie* for *w Warszawie*). By a strict count, where every supplied letter makes a hole, the share is
1,008 of 1,285 (78.4%).

**Order of work** (our own record, `verification_kubafracek/hash_log.txt`; SHA-256 there). This NOTES.md, with the values it prints, was
read first. Image 0101 was transcribed and hashed (6bf33ba5...) before the key tables were opened, then decoded. Images 0102-0106 were
transcribed after that decode had been seen, so for them the transcription is not blind to the key. The whole transcription
(7c87e1f0...) and the frozen reading (420aae55...) were hashed before clear copies and prints were searched. Three later corrections
of the transcription are in `corrections_019.tsv`; the changes to the frozen reading are in `reading_changes_019.tsv`.

**Coverage and control** (`python scripts/decode_019.py`):

| text | groups | in key A, unchanged | key A + K4 | with the 20 additions |
|---|---|---|---|---|
| image 0101, as first transcribed | 255 | 219 (85.9%) | 252 (98.8%) | 252 (98.8%) |
| whole, as first transcribed | 2,439 | 2,002 (82.1%) | 2,397 (98.3%) | 2,398 (98.3%) |
| whole, corrected | 2,439 | 2,003 (82.1%) | 2,397 (98.3%) | 2,398 (98.3%) |

In the last two columns a group with a mark letter may take the value of the unmarked group. The additions mostly replace values; they
cover 72 occurrences. Coverage does not test a key, so the values were also shuffled among the groups 500 times and scored with a
letter model made from the clear texts of 1789 and 1791 (log-probability per letter; higher is better):

| text and key | true key | shuffles, mean | best shuffle | shuffles at or above |
|---|---|---|---|---|
| image 0101, key A | -2.410 | -2.600 | -2.391 | 2 of 500 |
| whole, key A | -2.411 | -2.612 | -2.420 | 0 |
| whole, A + K4 | -2.466 | -2.786 | -2.589 | 0 |
| whole, with additions | -2.464 | -2.802 | -2.601 | 0 |

A second pass over image 0104 gave the same number for 386 of 388 groups. It was made by the same reader after the decode, from new
crops, so it is not independent. Both differences are one question: `907b`/`906` here is probably **90b** (dzi in K4).

**ZbPop 421 item 039 belongs to despatch 001, not to 019 or 014.** The undated item 039 (k. 113-114, img 0142-0144, "z Portą. Czystą to iest
kontradykcyą...") is the continuation of the decipherment of 001 (4 Jan 1791). It follows `groups_001.txt` from about group 630
("z por | Pol | . | 2169 | ą | to | iest | kon | tra | dy | k | cyą") to near the end (Igelstrom's starosties in Samogitia). This explains why
item 088 looked short for 2,202 groups. It was matched by reading, not aligned group by group. Item 003 (img 0009-0011) shows only an
envelope and scraps. So 014 and 019 remain without a partner in ZbPop 421.

**Key additions** (`key_additions_019.tsv`). 13 values are shown by 001 against item 039 (among them 1385 = st, 1260 = ri, 130 = enie,
110 = ę, 2162a = czn, 645 = Litewsk beside "my"). 7 rest on two or more places of 019 only, which is context and weaker (1043 = osob,
1404o = szcze, 1127 = Pan and others). Several replace values that `align/` marks [?]; `align/` itself is not changed.

**What it says.** Surprise that the King did not confirm Rosenkrantz's news of preliminaries at Sistova; Potemkin expected; praise for the project
submitted by the Vice-Chancellor (Podkanclerzy), in six numbered points: the end of the liberum veto, a quick settlement of
government, taxes and army, the two Deputations and a bishop Deboli distrusts, a man of many "metamorphoses" who may make a Marshal
vanish, and doubts on a royal sanction. Bernstorff has written that Prussia, England and Holland mean to obtain Danzig from Poland. A postscript in another hand reports
Potemkin's entry to Moscow and Goltz's wish to break the Austrian alliance. The groups for the bishop's name (456a) are unread.

**Search for prints.** Kalinka, *Sejm Czteroletni*, was searched by keyword in the archive.org text of three volumes (names and the
date): no quotation of this despatch was found; it does quote Deboli's report of 15 March 1791. The archive.org text of Kalinka's *Ostatnie lata*, vol. I, is
only a fragment, so that book was **not** checked. One web search found nothing. The King's letters of March 1791 and Łojek's edition were not checked.

**Left undone.** Despatch 014; a group-by-group alignment of 001 with item 039, which would give further paired values; a second
independent reader for 019.

## Despatch 001 aligned with ZbPop 421 k. 113-114 (24 December 2026)

Brice Dudout with Claude agents (PR #3642) aligned groups 626-2201 of 001 with item 039: `verification_dudout_001/`. The 1791 key alone
is exact at 868 of 1,156 valued groups (0.751; shuffles at most 0.056); a key learned on groups 626-1571 is exact at 275 of 334 in the last
630 groups (0.823). The groups valued only by the 1788 key are exact at 120 of 223 (0.538), under the bar of 0.60 set in advance. 3 new
values and 17 corrections are listed there and are not yet in a key file; 312 loose groups were not checked by hand.

## Front of despatch 001 against ZbPop 421 item 088, and new values for 019 (25 December 2026, KubaFracek)

Work by Claude (Anthropic) through Claude Code, directed by Jakub Frackiewicz (KubaFracek). Files: `verification_kubafracek/001_front/`. The step
named in the sections above, 001 against item 039, had been done by Brice Dudout (PR #3642) for groups 626-2201. This section does the part
he left, groups 0-625, whose clear text is item 088 (k. 301-301v, img 0378-0379). No human palaeographer has checked it.

**Order of work** (our own record, `hash_log.txt`). Images 0002 and 0003 (861 groups) were transcribed by shape and hashed (ddb1b4f4...) before
`groups_001.txt` was opened. The protocol (410be9eb...) was hashed before the clear copy was opened, and our copy of the clear text (934b125b...)
before any decode or alignment. Not fully blind: this NOTES.md and the evidence columns of the earlier value lists had been read, and an
earlier session of ours had looked at item 088 to match it. The first two runs of the test stopped before the first score was printed;
the method was not changed.

**Held-out test** (`front.py`, Dudout's score and normalisation, his aligner rewritten in Python; pass: 0.60 and 0.30 above the best shuffle):

| key, no value taken from these pages | exact | best of 500 shuffles | |
|---|---|---|---|
| F1 the 1791 key alone | 377 of 481 (0.784) | 0.065 | passes |
| F2 with K4 and our 20 additions, as merged | 432 of 579 (0.746) | 0.051 | passes |
| F3 only the values of groups 626-2201 of 001 | 357 of 420 (0.850) | 0.100 | passes |

With the end left free, the clear text ends at group 625 or 626, where Dudout's alignment begins. Item 088 and item 039 together are the whole of 001.

**`groups_001.txt` needs correction.** On these two images it differs from our transcription at 151 places in 861 groups (`compare.py -v`); 73 are 9
against 4 and 25 are 8 against 0. In the scribe's hand the 4 is open and the 9 is a q. Under the same merged key, groups_001.txt gives 392 exact groups and
ours 432. In two places it was right and we were wrong (`corrections_001.tsv`: 1117, 2004). Not every difference was re-read singly; 624/68 (token 422) and
1324/1314 (token 536) stay open. The file itself is unchanged. The rest of 001 was not re-read and probably has the same confusions.
- Two of Dudout's three new values are known groups at the places we read: `?60` (token 761) is 360 = ie, and 1305 (token 785) is 1385 = st.
- His 483 = kra, 109 = e, 117 = ego, 1054 = owa and 870 = nas fit the front. 1488 = bo, 1307 = stro and 1367 = wi do not: here the older values tylko, Rossya and
  śl fit. *bo* is probably 1988, read as 1488.

**483 = kra and 1490 = tz.** Both are shown three times in the front (Ro-ze-n-kra-n-tz). On the images, the other values are misreadings:
- 1490 = by came from 002. The image has **1990** at all seven places, and 1990 is *by* (K4, 79 of 79). The note above, "1990 in 032 is 1490 (= by)",
  is wrong: they are two groups. 1490 = tz also stands in 002 (Rozenkrantz, transcribed 1440), 032 (Schultz, Goltz twice, Potzdamie), 039 and 045 (Goltz).
- 483 = iednak came from 032 (img 0158, last line). The image has **403**, which is *iednak* in K4.

**Key additions** (`key_additions_001.tsv`; `key_additions_019.tsv` and `align/` are unchanged): 51 values, each with its count and places.
12 stand at two or more places of the front, 36 at one place (weaker), 3 by the run of numbers. The numerals run as 1791 + n: 1812 = 21 and 1813 = 22 are the dates in item 088, and
1792-1809, 1815, 1816 and 1820 fit in K4. So 1811 = 20 and 1814 = 23, which no pair shows. `align_001_front.tsv` gives the 626 groups with their
clear letters; 81 are marked "differs", mostly a syllable cut one letter earlier or later. That alignment uses the new values and is not a test.

**Despatch 019, counted again** (`apply_019.py`; changes in `reading_changes_019_v2.tsv`, the text before in `019_pl_before.txt`):

| text | sure | probable | unread | sure with every letter in the decode |
|---|---|---|---|---|
| as merged | 1,148 of 1,285 (89.3%) | 97 | 40 | 1,008 (78.4%) |
| with 483 and 1490 only | 1,153 (89.7%) | 92 | 40 | 1,013 (78.8%) |
| with the values of 001 as well | 1,167 (90.8%) | 82 | 36 | 1,029 (80.1%) |

- Of the seventeen words marked down in review, five are sure again: *Rozenkrantz* four times and *Goltz*. The other twelve stay probable, because the
  decode still does not give them (*woyska*, *1ma*, *2do*, *3tio*, *6to*, *prawa*, *prawo*, *Krol*, *Polszcze*, *y* twice, *a*).
- The values of 001 make eleven probable words and three unread ones sure (*mieliśmy nawet*, *po staremu*, *Bułhakow* twice, *nastręcili*, *formy*, ...).
- They also correct words that we had marked **sure and wrong**: *u* is *ten* (twice), *naybardziey* is *nadto*, *się* is *siebie*, *czasem* is *czasu*.
- The end changes its sense. There is no Sweden in it: 1395 is *swe*, so Goltz offers "his own" (*swego*) alliance, and "today they would abandon the
  Turks [?], if they gained [?] their end". *Turkow* and *dopięli* are probable only: the cipher gives *Tur* and *do..li*.
- Two of the sure words, *20* and *23*, rest on the run of numbers.

`decode_019.py` and its figures are unchanged. `support_019.py` reads the current text with the older keys, so its count follows the new text and it now lists *ten* and
*Bułhakowa*; `apply_019.py` prints the old count from the old text.

**Left undone.** Images 0004-0007 of 001 (groups 861-2201) re-read by shape, and the alignment of 626-2201 run again on corrected numbers; the same check for
002; a second reader for 019; despatch 014.
