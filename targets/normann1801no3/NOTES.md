# normann1801no3: the published Batz table also reads Bü 707: Normann to the Duke of Württemberg, Paris, January to April 1801, already known in clear

**The decisive measure announced beforehand failed**, through a mistake of ours in the order of the pages; it stands as failed (see Test).

Status: no write-up of its own: these pieces are on the page of `normann1801no74` (docs/normann1801no74.html). Already known in clear, for thirteen of the fourteen pieces. What this folder adds is that the table of `targets/normann1801` (HStA Stuttgart, A 16 a Bü 402), used unchanged, also opens the ciphered reports of January to April 1801 in Bü 707. No 3 is given with an edited reading (117 cipher words, all in the clear copy of the time). For the fourteenth piece, a seven-word postscript to No 17 (9 Feb 1801), no clear was seen; it is read in part (5 of 7).

Contributed by Brice Dudout, with Claude Opus 5.6 agents, 25 Dec 2026. No human palaeographer checked the copies.

## Documents

Hauptstaatsarchiv Stuttgart, A 16 a Bü 707 (reports of the envoy Philipp Christian von Normann from Paris), record 13119627. Views as numbered by the archive's viewer. No image is reproduced.

| piece | views | cipher groups | clear of the time in the bundle |
|---|---|---|---|
| **No 3**, Paris, 20 Jan 1801 | 9 right-10 | 252 | clear copy ("Copia"), 12 right-13 left |
| **Postscript to No 17**, 9 Feb 1801 | 81 left | 48 | none seen |
| Report, Lunéville, January 1801 | 2 | 106 | between the lines; clear copy 3-4 |
| No 2, 15 Jan | 5-7 | 146 | between the lines; clear copy 7-8 |
| No 5, 26 Jan | 22-23 | 161 | clear 24-25, clear copy 25-26 |
| No 6, 27 Jan | 27-30 left | 399 | clear copy 30-31 |
| Report of 3 Feb | 47 | 14 | slip, 48 right |
| Report of 18 Feb | 95-96 | 140 | slip, 98-99 |
| 20 Feb | 104 | 35 | between the lines |
| 22 Feb | 106-111 | 356 | slips, 113-115 |
| No 25, 27 Feb | 121-127 | 914 | clear, 129-132 |
| No 26, 1 Mar | 133-135 | 205 | slip, 135-136 |
| Report of 24 Mar | 216-217 | 140 | slip, 219-220 |
| Report of 3 Apr | 262-265 | 297 | slip, 266-267 |

The slips are small sheets in another hand that give the ciphered passages only. The other twelve pieces with a clear are given as cipher and unedited decryption (`others_cipher.tsv`, `others_decryption.txt`). Nothing is claimed for the content of the thirteen.

**The clear of No 3 was seen after the reading.** The reading was made and committed (first commit of this folder) from the cipher and the table, when views 12-21 had not been looked at. These views were captured afterwards and hold the clear copy. The reading is left as it was; it is compared with the copy below.

**The postscript belongs to No 17.** View 80 right, the last page of No 17 (heading on view 79: Paris, 9 Feb 1801), ends after the signature with the catchword *So eben* —, and view 81 left begins *So eben erfahre ich*. The signature and the catchword show through, reversed, on view 81 left: it is the back of the same leaf. Views 79 right (upper half), 80 and 82-93 were read through for a clear of it: none. They hold No 17, No 18, No 19 with its postscript, a letter of 9 February and No 20 with its postscript, all in clear and in Normann's hand, but for one passage: view 90 right (No 20, 15 Feb) has *wie selbst* `all fg aoi` *drey gegen eins*, by the table Talleyrand, said, null. It was read once by one agent and is not counted here.

## Copies

Every ciphered piece was copied twice by shape, by two agents who saw no table, no other copy and no separate clear (on views 2, 6-7 and 104 the gloss is on the sheet, so those are not blind). About 3210 groups each; 3200 agree in order. For No 3 all 252 agree. A third agent copied afresh the lines with a difference or a doubt. The clears were copied by other agents who were given no cipher, except the glossed sheets.

## Test

Rule, program and tables were hashed before any copy was made, the copies before the table was applied (`verification/PROTOCOL.md`, `MANIFEST.sha256`). The hashes were kept on our machine and not published beforehand. Measure: share of the decoded letters that stand in common blocks of four or more with the clear. Output in `verification/score.txt`.

- **Decisive, once: No 6 against its clear copy. FAIL.** 0.4498 on both copies; required 0.85 and 0.30 over the best control. Best of 2000 shuffled tables: 0.0655.
- **Why.** The pages were given in the order of the views. View 28 right is the last page of the folded sheet, not the third: view 30 left ends *vielleicht erhalte ich* and 28 right goes on *von Euer Herzoglichen Durchlaucht weitere gnädigste Befehle*. The measure needs the order of reading. With the pages put right it gives 0.9518 and 0.9498, but this was run after the result was known: it explains the failure and does not replace the test.
- **Announced as secondary, not decisive** (100 shuffled tables, best control 0.075 to 0.152):

| piece | copy A | copy B |
|---|---|---|
| No 2, clear copy | 0.9543 | 0.9541 |
| No 5, clear copy | 0.9528 | 0.9252 |
| No 25, clear | 0.9391 | 0.9396 |
| view 2, clear copy | 0.9635 | 0.9628 |
| view 104, gloss | 0.8931 | 0.8931 |

- The two other Württemberg tables (`normann1801ligny`, `abel1797`) give 0.0000 and 0.0104 on No 6.
- **Not announced**: the pieces with slips give 0.8875 to 0.9505, except 3 April, 0.6016 and 0.6030, again for the order of the pages (0.9394 and 0.9408 in reading order).

- **No 3 against its clear copy**, found later and transcribed by an agent who knew nothing of the reading: 0.9415 on both copies, best of 200 shuffled tables 0.0890. Not announced either; run once.

That the table is the right one rests on these pairs, not on the announced decisive test.

## Count

`words_no3.tsv` (made by `words.py`) gives each cipher word with its groups. Before the clear was seen, 116 of 117 were graded sure and *Vollziehung* probable, because the pointer of the capture half hides one figure (125, or 25). The words were cut, and their fit judged, by one agent who knew the text.

**Against the clear copy** (`compare_no3.py`, `compare_no3.txt`): all 117 cipher words stand in it, *Vollziehung* included. 110 are found in order by the program; the other seven were compared by eye and differ only in the order or cut of the words or in inflection (*Consul Bonaparte* for the table's *Bonaparte Consul*, twice; *viel mehr*; *Erbfürsten*; *spricht*; *Römische* and *Russische Kaiser*). Over the whole text the differences are:

- in the ciphered words: reading *verzieht*, copy *verziehe*, an ending we had supplied. It is the word *delay*: our first translation, "holding something back", was wrong and is corrected;
- in the words that stand in clear on the original: *Jene würden* / copy *würde*; *im Ausdruck* / copy *den Ausdruck*; the copy adds *Der* before *Consul Bonaparte*; older endings (*stehet*, *beziehet*); the closing formula is cut to *pp*. These are differences between the original and its copy, or slips in our copy of the clear words, not settled.



`words_ps.tsv`: 5 of 7. In *persönlich* the group `apz` is not in the table. The first group of the last line is `o` (wegen) in one copy and the figure 0 in two. The first group, `akr` in both copies, is *Sprengporten*; the third copy saw `atzs` or `aks` there. The cipher of this sheet is in another hand than the rest. With so few words the share means little.

## What the text says

Full text in `no3_reading.md` and `ps_reading.md`, with translations.

- **No 3.** Talleyrand tells Normann that France is ready to believe in Württemberg's losses. No general congress is to be expected, only commissioners to settle the indemnities, because Paris wants no second Rastatt. In the separate peace with Austria the wording is to spare the Emperor, who opposes secularisation: the text would only say that the hereditary princes and estates are to be indemnified. France is delaying somewhat, probably because of the negotiation with Russia, on which the favour shown to Württemberg depends. This is what Normann reports; nothing of it was checked against other sources.
- **Postscript.** Sprengporten, the Russian general in Paris, is said to hate Abel for his principles.

## Groups outside the table

Nothing was added to `key.tsv`.

- `aps` (No 6, twice), `apo` (22 Feb), `apt` (24 Mar): in all four places the clear of the time has no word for them. They look like nulls, like `apf`-`apl` in the table. `aps` was left open in `normann1801` (report I). `apz` on view 81 stands inside a complete word and may be another.
- `mbt` (No 25, view 125 right): the clear has *Trautmansdorff*. One occurrence.
- `lqy` (No 25) and `kpq` (No 26): the clear has *Kalitschef* in both places. The table has `lgy` and `xpq` for Kalitschew; the copies read the sheet as `lqy` and `kpq`.

## Transcription doubts

Copies A | B | third.

- tk | th | th (view 2 right, line 10) - read: `th`; checked: image, transcription; settled against the gloss, which has *allgemeine*, the value of `tk`
- 112 | 42 | 112 (view 7 left, line 2) - read: 112; checked: image, transcription; pointer on the figure
- ro | rv | ro (view 23 right, line 1) - read: `ro`; checked: image, transcription; settled
- 66 | bb | bb (view 96 left, line 7) - read: `bb`; checked: image, transcription; settled, the slip has *Vereinigung*
- 99 | qq | qq (view 122 right, line 8) - read: `qq`; checked: image, transcription; settled
- 51 | 57 | 51 (view 123 right, line 3) - read: 51; checked: image, transcription; settled
- awt | awb | awt (view 133 right, line 12) - read: `awt`; checked: image, transcription; settled
- 91 | 191 | 191 (view 263 left, line 1) - read: 191; checked: image, transcription; pointer on the figure
- o | 0 | 0 (view 81 left, line 5) - read: open; checked: image, transcription; counted as a hole
- insertions of the writer above the line, put in their place in `others_cipher.tsv`: 134 (23 right), 33 (30 left), `zim` (106 right), 13 (262 right)

## Prior art

Checked on 25 Dec 2026 in this repository: targets, leads, pull requests. Bü 707 occurs in `normann1801ligny` (three pieces of April and May 1801), and in PR #3749 (`normann1801no74`, June 1801, same table); none of the pieces given here occurs there. Bü 706 (`normann1801`) holds reports I and II of the same January. The searches of 24 and 25 Dec for those folders (public DECODE search, web) had found no edition of Bü 707; they were not repeated. Hölzle, *Württemberg im Zeitalter Napoleons* (1937), was not seen.

## Images

Screen captures from the archive's viewer, made page by page in the contributor's browser on 25 Dec 2026. Kept privately; none is reproduced.

## Remaining gaps

- Postscript: `apz`, and `o` or 0 - blocker: open-codes
- A clear of the postscript elsewhere in the bundle or in the Stuttgart drafts - blocker: not-attempted
- `all fg aoi` in No 20, view 90 right, read once - blocker: workable
- No edited reading of the twelve other pieces with a clear - blocker: not-attempted

## Escalation

- [ ] siblings: Bü 707 between the views listed here and in the two other folders not surveyed
- [x] clear-pages: clears found for thirteen of fourteen pieces and used as the check
- [x] known-keys: three Württemberg tables tried, that of Bü 402 fits
- [ ] print: Hölzle 1937 not seen
- [n/a] key-rebuild: the original table survives
- [x] retry: third blind copy of the doubtful lines
