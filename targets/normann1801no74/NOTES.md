# normann1801no74: Normann to the Duke of Württemberg, Paris, June 1801, No 74 and its annex, and the Duke to Batz, 31 July 1802, decoded with the Batz table

Status: decoded, not read. The table of `targets/normann1801` (HStA Stuttgart, A 16 a Bü 402) opens the ciphered passages of supplementary report No 74 and its annex (Bü 707, views 451-456), for which no clear was seen, and gives connected sentences in a second piece, No 5 to Batz of 31 July 1802 (Bü 404, views 11-12), where the announced test passed on one copy only. The images at hand are small screen captures, so many words rest on groups that two blind copyists read differently. By the strict count 59 of 133 cipher words of No 74 are sure (44 %) and 51 of 102 of the letter to Batz (50 %).

Contributed by Brice Dudout, with Claude Opus 5.6 agents, 25 Dec 2026. No human palaeographer checked the copies.

## Documents

Hauptstaatsarchiv Stuttgart, A 16 a (Gesandtschaftsberichte). No image is reproduced.

- **No 74**: Bü 707, record 13119627, views 451 right to 456. Report (451-452) and annex, "Anschluß zum U. Nebenbericht nr 74" (453-456). 493 cipher groups in copy A, 486 in copy B, among German and French in clear.
- **Date.** The heading has 16 June 1801. The foot of the report and the heading of the annex have 26 in ink; at the foot "16." stands above it in pencil, in another hand. No 75, the next piece of the bundle, is dated 18 June. So 16 June is the likely date; 26 would be a slip (our inference).
- **No 5 to Batz**: Bü 404, record 13119304, views 11 right and 12 left. A draft or copy in the hand of the Stuttgart side, Ludwigsburg, 31 July 1802. 186 groups in copy A, 187 in copy B. The date and number come from view 10, seen in the survey and not captured.

## Is there a clear?

- **No 74**: none seen. A survey of views 362-512 on the screen found clears for Nos 69-73 and 75-78, none for No 74, neither between the lines nor on a sheet of its own. View 457, which follows, begins No 75. The survey was made partly at small size, so a clear is not excluded. The report itself says that its enclosure is "mit Fleiß von den Nebenberichten abgesondert", purposely kept apart from the supplementary reports; that may be why no clear lies beside it (our inference).
- **No 5 to Batz**: view 11 left, in clear, was thought to be a possible decipherment. It is not: it is the preceding text of the same letter, which runs on into view 11 right. No clear was seen.

## Which table?

Rule and tables hashed before any table was applied (`frozen/PROTOCOL.md`, `frozen/MANIFEST.sha256`), test as in `seckendorf1801`: letter score above all of 10000 shuffled tables, 10 triples or more, 90 % of the groups in the table, and this on both blind copies.

| piece | table of Bü 402, copy A | copy B | verdict |
|---|---|---|---|
| No 74 | -2.71, best control -3.89, 100 % | -2.83, best control -3.89, 98 % | **pass** |
| No 5 to Batz | -2.84, best control -3.19, 100 % | -3.20, best control -2.91 (6 of 10000 at or above), 98 % | **not passed**: B fails |

The table of `normann1801ligny` and that of `abel1797` fail on all four (`score.txt`). The letter to Batz has only about 30 triples of letters. That the table is the right one there rests on the connected sentences and on its being the table filed with Batz's own instruction, not on the announced test.

The measure on letter codes named in the protocol says little: all 54 and 66 codes on which the copies agree are in the table, but nearly every pair of letters is.

**A mistake of ours in the first run.** The line numbers of the copies were left in and counted as groups, so every table failed on coverage. They were replaced by a dot and the test run again; program, tables, thresholds and copies are unchanged, and the letter scores are identical in both runs.

## Copies

Two agents copied both ciphers from the same enlarged captures by shape. Neither saw a table, the other copy or a word about the content. The captures are 731 px (Bü 707) and 1126 px (Bü 404) for a double page; on Bü 707 the ink of the other side shows through. 402 groups agree in order for No 74 (of 493 and 486), 148 for the letter to Batz (of 186 and 187).

Where the letters differ it is nearly always the same few shapes: q or g (`qk` der or `gk` sofern, `ql` die or `gl` solang), final h or k (`ayh` Person or `ayk` Pfullendorf), s or x, u or w.

## Count

`words/words_*.txt` gives for each cipher word the groups it needs and what each copy has; `words/grade.py` checks that every group of both copies that is not a null stands in one word, in order, and grades it (`words/graded_*.tsv`).

| | words | sure: both copies | spelled, one copy or one digit off | holes |
|---|---|---|---|---|
| No 74 | 133 | 59 (44.4 %) | 21 | 53 |
| No 5 to Batz | 102 | 51 (50.0 %) | 6 | 45 |

The protocol counts only the first column. The words themselves were chosen by one agent who knew the table, after decoding; a proposal in a hole is a guess from the sense and is marked as such. The grading program was written after the text was known.

## What the text says

`reading_no74.md`, `reading_batz1802.md` and the two translations are provisional.

- **No 74, annex.** Normann says he has learnt how business is done by the persons named in his report of 4 June: Talleyrand, Durand, Saint-Foix and a fourth whose name we take to be Laforet. Whoever wants an indemnity must set aside a sum; part is paid, the rest after the matter is carried out. The sums go from five times a hundred thousand livres to two million. Hesse-Darmstadt is given as the example, with a promise and a third paid. He asks for the Duke's orders. Point d) takes something as only an opening to obtain larger sums. This is Normann's report of what he was told; we checked nothing of it against other sources.
- **No 5 to Batz.** Three questions to put in Berlin: whether what was concluded in Paris should simply go to ratification; how an Imperial commissioner could be forestalled; and whether other princes should follow the Prussian example, a provisional occupation, before the Russian ratification.
- Sure words that carry this: *Talleyrand, Durand* (written duerand), *Saint-Foix, Indemnisation, Opfer, fünf, zwey, Hessen-Darmstadt, Einfluß, größere Summen zu erhalten*; for Batz *Ratification, Preussisch, Berlin, Russische Ratification*.
- Who Durand, Saint-Foix and Laforet were is not settled here.

## The table

Nothing was added to it. `normann1801` lists its supplement (Bild 22-25) as untested. Here 16 of its codes stand in both copies where the sense wants them: `ard` Absicht, `asu` aus, `ate` befördern, `aty` bestimmen, `awe` Geschäft, `awh` günstig, `awn` hiesig, `axa` lange, `ayd` Opfer, `ayh` Person, `ayp` rechnen, `avb` da, `awt` immer, `axh` liegen, `axv` Name, `ayn` rathsam (`ard` and `asu` in both pieces). So the table was in use from January 1801 to July 1802 at least, in Paris and towards Berlin.

## Prior art

Checked on 25 Dec 2026 in this repository: targets, catalogue, leads, pull requests and issues. Bü 707 occurs in `normann1801ligny` (three pieces of April and May 1801, with their clears), No 74 nowhere; Bü 404 nowhere. The day before, the public DECODE search and the web had given no edition or study of Bü 707; one more web search today gave none. Hölzle, *Württemberg im Zeitalter Napoleons* (1937), was not seen. No first reading is claimed.

## Images

Screen captures from the archive's viewer, made page by page in the contributor's browser during the survey of 25 Dec 2026. Nothing was fetched for this work. The images are kept privately.

## Remaining gaps

- 74 cipher words of No 74 and 51 of the letter to Batz are not sure on the small captures - blocker: workable; larger views of 451-456 (Bü 707) and 10-12 (Bü 404) would settle q/g, h/k and most digits
- Codes with no fitting value in No 74: `adk` or `adh`, `xi` or `xin`, `acn`, `adp` or `avg`, `ayp` or `og`; in the letter to Batz: `sl`, `avn`, `afr`, `aca` or `aea`, `auo`, `avz`, `afa`, `h`, `aan` - blocker: workable
- Text in clear copied from small captures, several words uncertain; view 10 and the clear of view 11 left not given - blocker: not-attempted
- Clears of Nos 69-73 and 75-78 not copied; not needed for the table, which is complete - blocker: not-attempted
- Normann's report of 4 June 1801, which No 74 refers to for the names, not looked for - blocker: not-attempted

## Escalation

- [ ] siblings: the report of 4 June and Nos 69-78 not copied
- [x] clear-pages: none seen in views 362-512 of Bü 707, nor on views 11-12 of Bü 404
- [x] known-keys: three Württemberg tables tried, that of Bü 402 fits
- [ ] print: Hölzle 1937 not seen
- [n/a] key-rebuild: the original table survives
- [ ] retry: larger images needed
