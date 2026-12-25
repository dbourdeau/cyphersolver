# jahring1792: Hofrat Jähring to Prince Georg Karl of Hesse-Darmstadt, 1792 (catalogue 2030)

Contributed by WAINUT (lccompany). Work of 12 Nov 2026 by AI language-model agents, from the archive's images.

Status: in progress. Not written up. Run 120.5 and the block of image 121 are now transcribed in full (569 letters, two
passes) and read in part (17 Dec 2026, see "Run 120.5 and image 121"); several gaps remain (see Remaining gaps).
Next step: a third reading, by a human if possible, of the stretches that do not decrypt (listed under Remaining gaps).

## Documents

HStAD (Hessisches Staatsarchiv Darmstadt), D 4 Nr. 487/4, "Chiffrierte Briefe", letters of Hofrat Jähring to Georg Karl
of Hesse-Darmstadt (1754-1830). The catalogue entry calls him Landgrave; he was a prince of the house of
Hesse-Darmstadt, not the reigning landgrave, and the clear text addresses him as "Ew. Hochfürstliche Durchlaucht".
226 images. Images used:

- **119** (both pages) and **120, left page**: a numbered business letter (items 4-11 seen), signed by Jähring and dated
  "Darmstadt 1 Juny 1792" on 120 left. Twelve short cipher runs on 119 (one at item 9 of the left page, eleven on the
  right page). Files `*_119.*`.
- **120, right page**, and **121, left page and the top of the right page**: a report headed "Unterthänigster Bericht"
  (marked "B R 12/5"), signed by Jähring on 121 right. Undated as far as read. Four cipher runs in the upper half of 120
  (files `*_120.*`), one long run at the foot of 120 (run 120.5) and a block of about 10 cipher lines on 121 (files
  `*_121.*`).
- 121, right page, lower half: a short note in French ("Voici des dépêches arrivées dans ce moment de B. de G. ...")
  in another hand. No cipher; not worked.

Image route (direct JPEG, no viewer, fetched one at a time with User-Agent WAINUT-research):
`https://digitalisate-he.arcinsys.de/hstad/d_4/487--4/hstad_d_4_nr_487--4_<NNN>.jpg` (NNN = 119, 120, 121, 122).
Unit page: https://arcinsys.hessen.de/arcinsys/showArchivalDescriptionDetails.action?archivalDescriptionId=4590816.
Scans are not in this folder.

## System

Porta table with a running keyword. The key letter picks one of 13 reciprocal alphabets (key pairs ab, cd, ..., yz).
The keyword is **constantinopolitanus**. It starts again at its first letter with each cipher run and runs on across line
breaks inside a run. The cipher is written in Latin lower-case letters inside clear German written in Kurrent; word
division is not kept. Two sign shapes needed values (key.tsv): the looped, upright d-shape is f, and the heavy dot that
opens two runs on 119 is a blotted o.

## Key source

The keyword is contemporary: a second hand wrote "constantinopolitanus" over every cipher letter of the long run at the
foot of image 120 and of the cipher block on image 121, with a stroke from each key letter to its cipher letter, and
wrote "chandeltsnt" under the run on 120. No plain-text decipherment is written anywhere on these pages.

The table is ours. Before any run was read, the triage note recorded that Vigenère, Beaufort and variant tables with this
keyword had failed. We tried Porta, Vigenère, Beaufort and variant on the first 22 letters of run 120.5 (line 1, as
transcribed in a first rough pass) at all 20 key offsets. Porta at offset 0 gave "ernicht..."; nothing else read. The key
(Porta + keyword, restart per run) was then frozen (key_frozen.tsv) and applied to the other runs. They are all held
out: none was used to choose the table.

## Held-out test

Every run in runs.json (12 on 119, 4 on 120) is held out. Per letter position we compare the mechanical decryption with
the final reading; holes are left out and every position under a marked change counts as wrong (scripts/heldout.py,
output in heldout_result.txt):

| key | table | letters right |
|---|---|---|
| frozen key as frozen (looped d-shape read as d, dot dropped) | Porta | 305/346 = 0.882 |
| frozen key as frozen | Vigenère (control) | 1/346 = 0.003 |
| frozen key as frozen | Beaufort (control) | 4/346 = 0.012 |
| working key (looped d-shape = f, dot = o) | Porta | 333/348 = 0.957 |
| working key | Vigenère (control) | 0/348 = 0.000 |
| working key | Beaufort (control) | 3/348 = 0.009 |

These figures are after the five letter corrections of the blind review (see Review below) and the three r -> v
corrections of 14 Nov 2026 on image 119 (re-run of scripts/heldout.py at the integration, 14 Nov 2026). Before the
blind review the Porta figures were 298/346 = 0.861 (frozen key as frozen) and 325/348 = 0.934 (working key); after it
and before 14 Nov, 303/346 = 0.876 and 330/348 = 0.948; the controls did not change.
The reading against which the letters are scored was made by us, so the 0.957 is not independent of the reading. The
controls show what the same reading gives with the wrong table. The two sign values were set after the freeze, from the
held-out runs themselves: f for the looped d-shape fits at five places (gezogen, Miscredit, tausend twice, Casse), and o
for the dot at both runs it opens.

## Reading

Each run was decrypted mechanically (scripts/decrypt.py) and read with every departure marked ({x/y} changed letter,
{+a} added letter, [...] hole). scripts/check_marks.py rebuilds the decryption from the marked reading and fails on any
unmarked departure; it passes.

| text | runs | words | verbatim | marked change | hole | state |
|---|---|---|---|---|---|---|
| 119, letter of 1 June 1792 | 12 | 28 | 19 | 6 | 3 | not prose |
| 120 right, upper runs of the report | 4 | 37 | 29 | 7 | 1 | read in part |
| 120.5 and 121, rest of the report | 9 | 88 | 53 | 25 | 10 | read in part |

Most marked changes are one letter, and most of them are in the same few letter pairs: q, g and y (which differ only
in the tail in this hand), and y read where n is wanted. They are probably our transcription errors rather than the
writer's, but they are marked and counted as changes. The blind reviewer read g or y from the image at five of these
places (119.5, 119.13, 120.1, 120.2, 120.3); the transcription now follows the image there, and those five marked
changes fall away (counts above are after the correction; before it: 119 had 15 verbatim and 10 marked, 120 had 26
verbatim and 10 marked). The reading is the same.

What the runs say (with the clear text around them): the fair (probably the Frankfurt fair; the runs say only "Messe") ended "gloriously", instead of getting stuck as
Jähring had feared; "he" made a cash fund of 7,000 guilders for them at the fair; the prince is asked to say gracious
things to him when he sees him. The letter of 1 June complains of the building, the cash box, constant withdrawals of
credit and people trying to harm "our credit", which "we keep all the same"; the correspondents "are well disposed";
Jacobi and Kuppel are named.

Dan's reading checker (docs/_check_reading.py --file, run from a worktree of origin/main):

| file | clean share | sentences | note |
|---|---|---|---|
| reading_119.md (whole file) | 0.541 | 37 | the English header and notes count as sentences |
| reading_119.md, German sentences only | 0.70 | 10 | clear frame plus cipher runs |
| reading_120.md (whole file) | 0.500 | 28 | as above |
| reading_120.md, German sentences only | 0.857 | 7 | clear frame plus cipher runs |
| reading_121.md (whole file) | 0.286 | 21 | fragments |

The German sentences contain our working transcription of the clear text, which was not read word by word; the score
measures that frame as much as the cipher.

Run 120.5 and the block of 121 (read in part, 17 Dec 2026): see the section of that name below. The November figures
for the four fragments (52 of 98 letters) are kept in transcription_121_pass1.txt.

## Review

One independent AI language-model agent reviewed the folder blind on 13 Nov 2026 (it did not make the result). It
copied about 230 cipher letters from its own crops before opening our transcription (120.1, 120.2, 120.3 and 120.4,
119.5, 119.6, 119.13 and the first 14 letters of 121 line 1) and found about 93% letter agreement. Every difference was
in the q/g/y, r/v, s/d and k/x shapes, and none created or removed a word. At five letters its reading gives the wanted
letter where ours needed a marked change; these were taken over (transcription_119.txt and transcription_120.txt state
them in their headers). At the other differences the decryption favours our transcription; one letter is undecided
(see Remaining gaps). The reviewer reproduced check_marks.py (16 of 16 runs pass), the decryption of 120.1-120.3 with
its own Porta code, and the held-out figures, and confirmed that run 120.5, which chose the table, is not among the 16
scored runs. It agreed the three states (not prose; read in part; decoded, not read), grade B for each. It read the
four sentences of image 120 against the translation: 4 of 4 hold, with one hole in the second.

## Second reading of image 119 (14 Nov 2026, Brice Dudout with Claude)

An independent Porta decoder was written from the statements of key.tsv only (table, keyword, restart per run, the two
sign rows) and run on transcription_119.txt and transcription_120.txt: 372 of 372 letters agree with
decryption_119.txt and decryption_120.txt. For every marked change in the 119 runs the cipher letter that would give the
wanted plaintext was computed, and the place was then looked at on the arcinsys image 119 (3500 x 2607, crops at 4x).
Three of the wanted letters are a v where the transcription has r, and the image shows v at all three; in this hand v is
an open pointed sign and r has a shoulder, and the same runs show both side by side (119.12 "amvr").

| run | letter | was | image | mechanical before | after |
|---|---|---|---|---|---|
| 119.1 | 10 | r | v | cassengeslhafte | cassengeschafte |
| 119.8 | 9 | r | v | sindgutgastimt | sindgutgestimt (the m left out by the writer stays marked) |
| 119.12 | 9 (the dot is letter 1) | r | v | ausmiscradit | ausmiscredit |

Two more places look the same way but are not changed, because the image does not settle them: 119.2 letter 11 (the
first sign of the second line, transcribed v; w would give "fürchterlich") and 119.6 letter 5 (transcribed s; the sign
seems to carry a cross-stroke, and f would give "doch"). Both stay marked changes. 119.10 letter 8 (q, where r would give
"aufkündigungen") is a clear q on the image, so that change is the writer's. In 120.2, letter 10 is a clear l, so
"operrtion" is the writer's slip, not ours. After the change, 119 has 19 words verbatim, 6 with a marked change and 3
holes; scripts/check_marks.py passes on all 16 runs. The state of 119 (not prose) is unchanged.

Integration check (14 Nov 2026): an own Porta decoder written from key.tsv gives 372 of 372 letters of
decryption_119.txt and decryption_120.txt; the three places were looked at on the arcinsys image 119 (plain GET, 3500 x
2607) and show the pointed v, not the shouldered r (runs 119.1, 119.8 and 119.12, 41 letters, all as now transcribed).
The corrections move the held-out figures, which the contribution had left as they were: scripts/heldout.py now gives
333/348 = 0.957 (working key) and 305/346 = 0.882 (frozen key as frozen), controls unchanged (heldout_result.txt updated).

## Transcription doubts

For run 120.5 and the 121 block (17 Dec 2026). Earlier doubts on images 119 and 120 (upper) are in Review and Second
reading of image 119 above. Positions are counted in cipher letters from the start of each run (transcription_121.txt).

- 120.5/l4 16, 121.1b 51, 121.4 21 - read: l, g, t; checked: image (deskewed, 3x), decode; the first pass had k, d, l.
- 120.5/l2 11 and 40, 121.1a 20 and 41, 121.1b 20, 34 and 95, 121.4 4 and 11 - read: f, k, f, y, q, v, long s (= s), q, g; checked: image, decode, human reader on blind sheets JH/JH2 (see Human check); the first pass had s, x, t, r, g, x, f, g, q.
- 120.5/l4 1, 121.4 60, 121.4 72 - read: g, i, k (as transcribed); checked: image, human reader on blind sheets; the German would need q, long s, x, so these stay marked changes.
- 121.3 (whole run) - read: as in transcription_121.txt; checked: image sign by sign under the key letters, decode; the first pass gave German for 10 letters, this reading for 68 of 87.
- 121.1a 0 (d, German wants k for "Kuppel"), 120.5/l1 15, 23, 27, 120.5/l2 17, 20, 21, 31, 35, 121.1a 25, 60, 70, 87, 121.1b 41, 42, 44, 52, 58, 59, 121.2 0, 13, 121.3 30, 121.4 1, 34, 39, 74, 79, 90-92 - read: as transcribed; checked: image; the sign shows another letter than the German needs (or is blotted: 120.5/l2 31), so each stays a marked change in the reading.
- Holes: each [...] in reading_121.md is an unread stretch whose size in words is not known (extent unknown):
  120.5 line 2 start (7 letters) and line 3 (46 letters) and line 4 start; 121.1a letters 14-18; 121.1b letters 0-12
  and 60-85; 121.3 letters 23-25 ("k[önnte]") and 54-71; 121.4 letters 93-112. Ten hole marks in all.
- Independent transcription: Duet (a separate AI agent, 17 Dec 2026) transcribed parts of 121.1 and 121.3 from the images before seeing this folder; where they overlap it agrees with this reading on 121.3 (emtitru, nuxrr...). A blind pass of the stretches that do not read was asked of the Gemini agent and is not yet in.

## Human check (17 Dec 2026, blind sheets JH and JH2)

Claude looked at every marked letter of run 120.5 and the 121 block on the deskewed scans (46 letters in 35 words). Three
showed the wanted letter plainly and were corrected (120.5/l4 16 k>l, 121.1b 51 d>g, 121.4 21 l>t). Twelve were
look-alike pairs (g/q, f/long s/t, x/k, r/y, x/v, i/long s). These went to a human reader, William L. L. Williams V, on
two blind sheets: each crop showed the sign and the key letter joined to it, with the two letter choices and "can't
tell"; the sheet did not say which letter the German needs. The answer key (keys_JH.json, sha256 4ab6b7fd...c4b5) was
written before the sheet. JH2 redid three crops that were badly placed and added reference examples of a sure g and a
sure q from the same page.

Result: of 12 items, the reader chose the letter the German needs at 9 (120.5/l2 11 s>f and 40 x>k; 121.1a 20 t>f and
41 r>y; 121.1b 20 g>q, 34 x>v and 95 f>long s; 121.4 4 g>q and 11 q>g) and the transcribed letter at 3 (120.5/l4 1 g;
121.4 60 i; 121.4 72 k), which stay marked changes. The nine are corrected in transcription_121.txt (listed in its
header). The rest of the 46 show another letter clearly and stay marked as the writer's slips.

## Run 120.5 and image 121 (17 Dec 2026, William L. L. Williams V with Google Gemini and Anthropic Claude)

Added to lccompany's target with his key unchanged (key.tsv, Porta table, keyword constantinopolitanus); no earlier file
was changed except as listed. Images: arcinsys 120 (3500 x 2618) and 121 (3500 x 2655), plain GET as in Documents.

- Pass A (14 Dec 2026, Gemini and Claude): all 569 cipher letters of run 120.5 (four lines) and the 121 block (121.1a,
  121.1b, 121.2, 121.3, 121.4), each line's key offset taken from the second hand's key letters.
- Pass B (17 Dec 2026, Claude): the scan deskewed (1.8 degrees on 121, 1.2 on 120) and enlarged 2-3x; 121.3 read sign by
  sign under its key letters, and the doubtful places of 121.1a looked at. Changes against pass A are listed in the header
  of transcription_121.txt. Pass A gave German in 121.3 for its first 10 letters only; pass B gives 68 of 87.
- Key: the key restarts at c with each run and runs on across the clear figures 12000 and 10000, as the second hand's
  key letters show; after "12000" the second hand marks a restart with a star, which falls where the continuous count
  also gives c. A struck key letter on 120 (line 4) and one on 121 (line 8) take no cipher letter.
- decryption_121.txt is the output of scripts/replay_121.py (new); reading_121.md and translation_121.md are rewritten;
  transcription_121_pass1.txt (November) is kept.
- Counts: 88 cipher words, 53 verbatim, 25 marked changes, 10 holes. Most changes are in the pairs already seen in 119
  and 120 (g/q/y, f/s, y for n, z for r); 120.5 line 2 alone has six.
- Meaning: the report goes on from 120 (the fair, a cash fund of 7,000 guilders) with more sums: 12,000 again, 1,000 with
  Dietrich, about 10,000 within ten days "to have the Amsterdam Bedeckung" now that the fair is over. Bedeckung is taken
  as financial cover; that rests on a few words and is offered as a reading, not a finding.
- Independent check of the key: Claude Duet (a separate agent) found the same table and keyword on 17 Dec 2026 from the
  images alone, before it saw this folder.

## Images 117 and 122-125 (23 Dec 2026, Brice Dudout with Claude)

Added with lccompany's key unchanged. No earlier file was changed except this one, SIGN_CONVENTIONS.md and profile.json. An earlier version of
the Escalation section said that image 122 has no cipher; it has five runs.

- Images: 117 and 122-125 opened one page at a time in a browser, more than ten seconds apart, no script. The robots.txt of
  digitalisate-he.arcinsys.de (read the same day) disallows all robots; no page of conditions for the host was found, and the
  Nutzungsordnung of the Landesarchiv was not found or read. Screen captures at full size were used; no image is in this folder.
- Files: transcription_117_122_125.txt, runs_117_122_125.json, decryption_117_122_125.txt, reading_117_122_125.md,
  translation_117_122_125.md, scripts/check_117_122_125.py, and heldout_122_125_frozen/ (protocol, amendment, both copies, script, output;
  in French).
- Protocol: hashed before any of these images was opened by its author (sha256 e210e8af...). Two AI agents (Claude Opus) copied the signs
  from strips without the key, the language or each other's copy; both copies were hashed before any decryption. They hesitate or differ at 29
  of 866 letters. Both could see the second hand's key letters on the strips.
- Test, one measurement: the 26 runs of images 123-125 (image 122 left out, since an earlier trial had read some of its runs). Mean log
  probability per bigram of the mechanical decryption, German bigram model from Merian, Topographia Hassiae (1655). Disputed letters not
  scored.

| key | table | score (520 bigrams) |
|---|---|---|
| constantinopolitanus | Porta | -2.628 |
| 200 shuffles of the same 20 letters | Porta | mean -4.463, best -3.983 |
| constantinopolitanus | Vigenère | -4.870 |
| constantinopolitanus | Beaufort | -4.719 |

  No control reaches the true key. The amendment, written before the measurement, records one departure from the protocol: the corpus is of the 17th
  century, not the 18th. The score does not depend on our reading. The run numbers of 123-125 in the frozen script are the same as here.
- **The looped d reads d here.** key.tsv gives it the value f, from five places on image 119. In images 122-125 the shape occurs eight times and
  d gives the word each time (gewonnen, verwenden, Zeitpunct wo, haben wo, muthlos, verzeihen, uns zu, für), while f has its own crossed shape. The
  measurement was made with f, as the key says; the reading takes d. The five places on 119 were not re-opened.
- Word division: a second AI agent divided the mechanical text without seeing our reading or the clear text. It agrees on all runs except the
  division of "muthlos werden" (taken over), "Dienst" (it left the word open) and the end of "Fatalitaeten" (it gave it as possible). It also
  could not read 123.1.
- The second hand's notes were copied by a further agent (annotations.tsv). They give 26 letters of plain text on image 117 and "nicht mehr
  glaube" in part on 125; these agree with our decryption, except that the note writes "quelque" where the signs give "quelgue".
- Not done: no human reader has checked these signs; the clear text was read once; the writer of the French postscript on 117 is not
  established; the bride is not named in the runs read.
- Prior art, 23 Dec 2026: DECODE public search "Darmstadt", "487/4" and "Jähring": no records. Two web searches: finding-aid entries
  only. No biography or printed correspondence of Georg Karl was searched. No open pull request found on these images.

## Remaining gaps

One line per open piece, with its blocker type.

- Run 120.5 and the block of 121: the stretches that do not read - blocker: illegible; overwritten by the key letters and strokes; transcribed in two passes,
  but the decryption does not read in 120.5 line 3 (46 letters), the first 13 and letters 60-85 of 121.1b, letters 56-71
  of 121.3, the last 20 of 121.4 and letters 14-18 of 121.1a. All 46 marked letters were looked at on the image (see Human
  check); the 25 marked changes that remain are signs that show another letter, or are blotted. Images 122-126 (where the Duet
  pass of 17 Dec numbered its viewer images one higher) were not re-opened for further cipher.
- Holes in 119L.2 (6 letters), the middle of 119.7 (6), the end of 119.13 (3) and 120.2 (9) - blocker: not-attempted;
  the decryption does not read there, and these letters have not been re-checked on the image.
- 120.1, line 2, fourth letter - blocker: needs-physical-access; s (ours) or the looped d-shape (the reviewer's first
  reading) is undecided on this image; the original or a sharper image would settle it. s gives the a of "anstatt"; the looped d-shape would give x. Kept as s.
- Second reading of 9 of the 16 runs - blocker: not-attempted; the two transcription passes were made by the same
  agent. The blind reviewer checked about 230 letters in 7 of the 16 runs and the first 14 letters of 121 line 1 (see
  Review); 119L.1, 119L.2, 119.3 and 119.7 were checked by no second reader; 119.1, 119.2, 119.6, 119.8, 119.10 and 119.12 were looked at on the image at the places of their marked changes on 14 Nov 2026 (see above), not letter by letter.
- The clear text around the runs - blocker: not-attempted; it is a working transcription only, weak in places on 119
  ("geben mir immer fürchterlich gut"; "liege ich Kuppels Speyer und stellen unsern Correspondenten"), as the reviewer
  also noted.
- Run 123.1 (17 letters) - blocker: workable; the signs are clear and two copies agree, but the decryption builds no words. Starting the keyword at each of its 20 letters gives none either (review of #3368, 23 Dec 2026).
- Images 1-116, 118 and 126-226 of 487/4, and 487/6 - blocker: not-attempted; not paged through in full for further cipher. About 30 of them were looked at on 23 Dec 2026, mostly at reduced size, and no cipher was seen; that is not conclusive. The
  vetting saw short runs elsewhere only on contact sheets. 487/6 (the second link in the catalogue entry) was not
  opened.
- The date of the report (120 right - 121) - blocker: not-attempted; "B R 12/5" may be a filing mark or a date.

img120_bericht_upper and img120_121_bericht_block are one report, split by state in November; both are now "read in
part" and could be merged into one document.

## Escalation

- [x] siblings: images 119-122 opened; the keyword on 120-121 is what gave the key; images 122-125 and 117 opened on 23 Dec 2026 and read; the other images of 487/4 and 487/6 not opened
- [x] clear-pages: the French note on 121 right checked; it is not a decipherment. No plain-text decipherment on 119-121
- [ ] known-keys: no other Hesse-Darmstadt key of the 1790s tried (none was needed: the keyword is on the leaves)
- [ ] print: two web searches and the vetting of 3 Nov 2026 (DECODE, Tomokiyo, Lasry); no printed edition searched
- [ ] key-rebuild: not needed for the letters (Porta table and keyword complete); the ð and dot values rest on 5 and 2 places
- [ ] retry: the holes in 119L.2, 119.7, 119.13 and 120.2 not retried on the image

## Prior art

Checked 12 Nov 2026: two web searches (Jähring, Georg Karl, Hessen-Darmstadt, chiffrierte Briefe; Jähring, Darmstadt,
1792, Messe, Chiffre) found only archive finding-aid entries for the Jähring letter series (Arcinsys, Archivportal-D,
DDB) and no edition or decipherment. The vetting of 3 Nov 2026 (catalogue entry) found nothing in DECODE, Tomokiyo or
Lasry. The only decipherment work on the leaves is the contemporary second hand's keyword alignment.

## Collision check

12 Nov 2026: no folder under targets/ and no PR or issue on dbourdeau/cyphersolver covers HStAD D 4 487/4, Jähring,
"constantinopolitanus" or catalogue 2030 (searched open and closed PRs and issues; origin/main and the live main
7dcbe3f). Issue #207 (closed) concerns other Hesse-Darmstadt keys of 1652/1658. Re-checked 13 Nov 2026 on main
65cdcd9d5, after the PRs merged on 12 Nov: still no target folder, open PR or issue on these names, the shelfmark or
catalogue 2030; targets hesse1603, hesse1672 and hesse1824 are other documents.

## Integration check (13 Nov 2026)

Done by the integrating session after an independent verification (report R7_north). Contributed by WAINUT (PR #518). The folder
is merged as it came, with `Status: in progress` and no page, ledger row or catalogue change (catalogue 2030 stays an open lead).

- `scripts/check_marks.py` re-run: all 16 runs "OK", all marks accounted for. An own Porta decoder (keyword
  constantinopolitanus, key letter restarted per run, signs ð = f and dot = o) written from `runs.json` reproduces the
  mechanical decryption of every one of the 16 runs; the runs read as German chancery prose with marked one-letter changes
  (mechanical output of 120.1: "wirdiemesseglorreichgeendigt...", of 120.2: "hauptoper?tionhabeich...", of 120.3: "...einecassevonsiebe...").
- Held-out figures not re-run in full (the scripts were read; the working-key Porta result 330 of 348 = 0.948 against 0 of 348
  and 3 of 348 for Vigenère and Beaufort is what heldout_result.txt prints). Not independent of the reading: the reading was made
  with the key in view, and the two sign values (ð = f, dot = o) were set after the freeze from the held-out runs; the frozen
  key as frozen gives 303 of 346 = 0.876.
- **Image check.** The arcinsys image 120 (`https://digitalisate-he.arcinsys.de/hstad/d_4/487--4/hstad_d_4_nr_487--4_120.jpg`,
  3500 x 2618, HTTP 200 for a plain GET) was compared with transcription_120.txt for runs 120.1-120.4 (about 160 letters): they
  agree except for one q/g-shape place at the end of 120.3. The other runs were not compared.
- The catalogue entry calls the addressee "Landgrave Georg Karl"; he was a prince of the house of Hesse-Darmstadt (the clear
  text says "Ew. Hochfürstliche Durchlaucht"). Not a page, so this correction stays here until the target is written up.
- Why no page: five gaps are `not-attempted` and three escalation boxes are open; the work that would close them is open to
  the session (a careful transcription of 120.5 and 121 using the keyword the second hand wrote over them, a second reading of
  nine runs, the other images of 487/4 and 487/6).
