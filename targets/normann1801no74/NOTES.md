# normann1801no74: Normann to the Duke of Württemberg, Paris, June 1801, No 74 and its annex, read with the Batz table; the Duke to Batz, 31 July 1802, read in part

Status: read in part, open avenues (214 of 226 cipher words, 94.7 %: No 74 125 of 129, No 5 to Batz 89 of 97, by the announced protocol; one group of No 74, `axi` or `axc`, stays open after two more blind copies on 28 Dec 2026: `second_pass/recheck-axc.md`). No 74 read, No 5 to Batz read in part. The table of `targets/normann1801` (HStA Stuttgart, A 16 a Bü 402) opens both. On larger captures 125 of 129 cipher words of No 74 (96.9 %) and 89 of 97 of the letter to Batz (91.8 %) are read. These figures come from a **second pass**; the first pass, on small captures, had 44 % and 50 % and is reported below unchanged.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Brice Dudout, with Claude Opus 5.6 agents, 25 Dec 2026. No human palaeographer checked the copies.

## Documents

Hauptstaatsarchiv Stuttgart, A 16 a (Gesandtschaftsberichte). No image is reproduced.

- **No 74**: Bü 707, record 13119627, views 451 right to 456. Report (451-452) and annex, "Anschluß zum U. Nebenbericht nr 74" (453-456). 495 cipher groups (copy A2; 496 in B2), among German and French in clear.
- **Date.** The heading has 16 June 1801. The foot of the report and the heading of the annex have 26 in ink; at the foot "16." stands above it in pencil, in another hand. No 75, the next piece of the bundle, is dated 18 June. So 16 June is the likely date; 26 would be a slip (our inference).
- **No 5 to Batz**: Bü 404, record 13119304, views 11 right and 12 left. A draft or copy in the hand of the Stuttgart side, Ludwigsburg, 31 July 1802. 185 groups. The date and number stand on view 10.

## Is there a clear?

- **No 74**: none seen. A survey of views 362-512 on the screen found clears for Nos 69-73 and 75-78, none for No 74, neither between the lines nor on a sheet of its own. View 457, which follows, begins No 75. The survey was made partly at small size, so a clear is not excluded. The report itself says that its enclosure is "mit Fleiß von den Nebenberichten abgesondert", purposely kept apart from the supplementary reports; that may be why no clear lies beside it (our inference).
- **No 68** (4 June 1801, views 404-411 left) does have its clear, "ad 68", on views 411 right to 414. It serves as control, below.
- **No 5 to Batz**: view 11 left, in clear, was thought to be a possible decipherment. It is not: it is the preceding text of the same letter, which runs on into view 11 right. No clear was seen.

## Second pass

Larger captures of the same views (1568 x 530 px a frame, two or three frames a double page). Rule, programs and tables were hashed before the new copies were made, the copies before the table was applied (`second_pass/PROTOCOL2.md`, `MANIFEST2.sha256`); the hashes were kept on our machine and not published beforehand. Whoever wrote the rule knew the result and the general sense of the first pass; the copyists did not.

**Table** (`second_pass/score2.txt`, test unchanged):

| piece | copy A2 | copy B2 | verdict |
|---|---|---|---|
| No 74 | -2.68, best control -4.10 | -2.67, best control -4.10 | **pass** |
| No 5 to Batz | -2.77, best control -3.69 | -2.77, best control -3.69 | **pass** |

No shuffled table of 10000 scores as high; every group is in the table. The two other tables fail on all four.

**Control on a pair.** No 68 was copied by one agent (2120 groups) and its clear by another, neither seeing the other sheet. 92.4 % of the 2939 letters decoded stand in common blocks of four or more with the clear, which is abridged in places; the best of 200 shuffled tables gives 5.0 %, the other two tables 3.5 % and 3.2 %. This controls the table, not the two pieces.

**Words** (`second_pass/graded2_*.tsv`, `grade2.py`). A2 and B2 agree on 486 groups in order for No 74 and 183 of 185 for the letter to Batz. A third agent copied afresh the 12 lines with a difference, without being told what differed; 10 differences were settled so, 2 stay open.

| | words | both copies | settled by the third copy | holes | read |
|---|---|---|---|---|---|
| No 74 | 129 | 119 | 6 | 4 | 96.9 % |
| No 5 to Batz | 97 | 87 | 2 | 8 | 91.8 % |

On two copies alone the shares are 92.2 % and 89.7 %. The words were cut, and their fit judged, by one agent who knew the text; the counts of words differ from the first pass because the cut differs. The copyists are the same model, so an error common to both is possible.

**Holes.** `wn` (twice), `afn` and `avn` stand clearly on the sheet to Batz as *wieder*, *Landschaft*, *erläutern*, where the sentence wants the neighbours in the table `wm` wie, `afm` Kaiserlich and perhaps `avm` erfüllen: probably slips of the writer. They are counted as holes, as announced. In No 74 two copies have `axi` (Mäßigung) and one has `axc` (lassen); the protocol counts it as a hole. A later re-check of the sign, not blind, read `axc`. Two more blind copies of 28 December 2026 differ, `axc?` and `axi?`, and both mark the sign as doubtful (`second_pass/recheck-axc.md`, issue #4791). By the rule set for them the word stays a hole.

## First pass: which table?

Rule and tables hashed before any table was applied (`frozen/PROTOCOL.md`, `frozen/MANIFEST.sha256`), test as in `seckendorf1801`: letter score above all of 10000 shuffled tables, 10 triples or more, 90 % of the groups in the table, and this on both blind copies.

| piece | table of Bü 402, copy A | copy B | verdict |
|---|---|---|---|
| No 74 | -2.71, best control -3.89, 100 % | -2.83, best control -3.89, 98 % | **pass** |
| No 5 to Batz | -2.84, best control -3.19, 100 % | -3.20, best control -2.91 (6 of 10000 at or above), 98 % | **not passed**: B fails |

The table of `normann1801ligny` and that of `abel1797` fail on all four (`score.txt`). The letter to Batz has only about 30 triples of letters. That the table is the right one there rests on the connected sentences and on its being the table filed with Batz's own instruction, not on the announced test.

The measure on letter codes named in the protocol says little: all 54 and 66 codes on which the copies agree are in the table, but nearly every pair of letters is.

**A mistake of ours in the first run.** The line numbers of the copies were left in and counted as groups, so every table failed on coverage. They were replaced by a dot and the test run again; program, tables, thresholds and copies are unchanged, and the letter scores are identical in both runs.

## First pass: copies

Two agents copied both ciphers from the same enlarged captures by shape. Neither saw a table, the other copy or a word about the content. The captures are 731 px (Bü 707) and 1126 px (Bü 404) for a double page; on Bü 707 the ink of the other side shows through. 402 groups agree in order for No 74 (of 493 and 486), 148 for the letter to Batz (of 186 and 187).

Where the letters differ it is nearly always the same few shapes: q or g (`qk` der or `gk` sofern, `ql` die or `gl` solang), final h or k (`ayh` Person or `ayk` Pfullendorf), s or x, u or w.

## First pass: count

`words/words_*.txt` gives for each cipher word the groups it needs and what each copy has; `words/grade.py` checks that every group of both copies that is not a null stands in one word, in order, and grades it (`words/graded_*.tsv`).

| | words | sure: both copies | spelled, one copy or one digit off | holes |
|---|---|---|---|---|
| No 74 | 133 | 59 (44.4 %) | 21 | 53 |
| No 5 to Batz | 102 | 51 (50.0 %) | 6 | 45 |

The protocol counts only the first column. The words themselves were chosen by one agent who knew the table, after decoding; a proposal in a hole is a guess from the sense and is marked as such. The grading program was written after the text was known.

## What the text says

Full text in `reading_no74.md` and `reading_batz1802.md`, with translations.

- **No 74, annex.** Normann has learnt by what system business is conducted by "the four persons named in my report of 4 June, namely Talleyrand, Durand, Saint-Foix and Laforet". Whoever wants an indemnity must set aside a sum as a sacrifice; a third or fourth part is paid, the rest after the matter is carried out. The sums go from five times a hundred thousand livres to two million. Hesse-Darmstadt promised nine hundred thousand and paid a third. Normann has avoided naming a sum and asks for orders. This is what Normann was told; we checked nothing of it against other sources.
- **The four persons in No 68.** Its clear says who they are: Monsieur de Sainte Foix, formerly minister to the Duke of Zweibrücken, now living privately in Paris, an intimate friend of Talleyrand; Laforet, secretary of legation "and really counsellor" at Lunéville; Durand, head of a bureau in the Department of foreign affairs, in charge of German business. In No 74 the group after *lafore* is read 111, a null, by two copies and 101 (t) by one; No 68 spells *laforet* in cipher and in clear.
- **No 5 to Batz.** Three questions to put in Berlin: whether the convention concluded in Paris should not simply be laid before it for ratification; how an Imperial commissioner could be forestalled or made harmless; and whether other princes should follow the Prussian example and take possession, as Berlin is said to have advised the Elector of Bavaria. It would be a provisional occupation, not before the Russian ratification. Of that ratification the letter says that it *immer noch nicht vermißt wird*, "still is not missed"; the negation is in the cipher (`mu`) and is kept in the translation, with a note. An earlier version of the translation had lost it ("is still missing").

## The table

Nothing was added to it. `normann1801` lists its supplement (Bild 22-25) as untested. Here 22 of its codes stand in words counted as read. In No 74: `avp` erste, `ayf` Ordnung, `awn` hiesig, `awe` Geschäft, `ayh` Person, `axa` lange, `awh` günstig, `awk` halten, `ayp` rechnen, `ayd` Opfer, `aty` bestimmen, `asu` aus, `atz` Bestimmung, `ard` Absicht, `ate` befördern. In No 5: `axh` liegen, `avb` da, `atv` Besiz, `axv` Name, `ayn` rathsam, `auo` billigen, `awt` immer, and again `ard` and `asu`. So the table was in use from January 1801 to July 1802 at least, in Paris and towards Berlin.

## Prior art

Checked on 25 Dec 2026 in this repository: targets, catalogue, leads, pull requests and issues. Bü 707 occurs in `normann1801ligny` (three pieces of April and May 1801, with their clears), No 74 nowhere; Bü 404 nowhere. The day before, the public DECODE search and the web had given no edition or study of Bü 707; one more web search today gave none. Hölzle, *Württemberg im Zeitalter Napoleons* (1937), was not seen. No first reading is claimed.

## Images

Screen captures from the archive's viewer, made page by page in the contributor's browser on 25 Dec 2026. The images are kept privately; none is reproduced.

## Transcription doubts

Copies A2 | B2 | T2; "settled" = the third blind copy agrees with one of the two.

- 9 | g | g (No 74, view 451 right) - read: `g`; checked: image, decode, transcription; settled
- 183 | 123 | 123 (view 453 right, *Laforet*) - read: 123; checked: image, decode, transcription; settled
- 111 | 101 | 111 (view 453 right, after *lafore*) - read: 111, a null; checked: image, decode, transcription; settled, but the middle stroke is clogged and 101 (t) would complete the name
- 94 | qp | qp and 90 | qo | qo (view 453 right) - read: `qp`, `qo`; checked: image, decode, transcription; settled
- vi | rc | vc (view 454 left) - read: open; checked: image, decode, transcription; `vi` bald would fit
- pk | pb | pb (view 454 right) - read: `pb`; checked: image, decode, transcription; settled
- nothing | 31 | 37 (view 454 right, *Livres*) - read: open; checked: image, decode, transcription; 37 (i) would fit
- axi | axc | axi (view 455 left) - read: `axi`; checked: image, decode, transcription; settled against the sense, which wants `axc`; counted as a hole under protocol 2; re-read `axc` on 27 Dec 2026, not blind; two blind copies of 28 Dec 2026 give `axc?` and `axi?`, so it stays open (`second_pass/recheck-axc.md`)
- tm | bm | bm (view 455 right) - read: `bm`; checked: image, decode, transcription; settled
- vv | w | vv and ara | aca | aca (No 5, views 11 right and 12 left) - read: `vv`, `aca`; checked: image, decode, transcription; settled

## Remaining gaps

- No 74: `tl` with an open group (alsbald), a digit of *Livres*, `axi` or `axc` (not settled, see `second_pass/recheck-axc.md`; it needs the sheet at full zoom and two new readers), a digit of *Ganze* - blocker: workable
- No 5 to Batz: `wn` twice, `afn`, `avn`, `oi`, `avz`, `afa`, and the letter *o* after *zur* - blocker: open-codes
- Clear of views 10 and 11 left of Bü 404 not given - blocker: workable
- Report No 68: copied once for the control (`second_pass/no68_cipher.tsv`, `no68_clear.tsv`), not given as a reading - blocker: workable
- Nos 69-73 and 75-78 and their clears not copied - blocker: workable

## Escalation

- [x] siblings: No 68 opened, copied and compared with its clear (92.4 % of the letters); Nos 69-73 and 75-78 surveyed for clears, not copied; the pieces of January to April 1801 are in `normann1801no3`
- [x] clear-pages: none seen for No 74 in views 362-512 of Bü 707, nor for No 5 on views 10-12 of Bü 404; No 68 has its clear
- [x] known-keys: three Württemberg tables tried, that of Bü 402 fits
- [x] print: web searches of 24 and 25 December 2026, no edition of Bü 707 or Bü 404 found; Hölzle 1937 not seen
- [n/a] key-rebuild: the original table survives
- [x] retry: second pass on larger images
