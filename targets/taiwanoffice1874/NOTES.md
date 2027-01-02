# Taiwan Office code family, August–November 1874

Status: read in part, open avenues.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

30 December 2026: no. 39 set to read by the short-text floor of README Conventions (at most two holes in a text of under 40 cipher words). 7 of 8 words; the first sign of the ship group is illegible. No. 180 (9 of 10) stays read in part.

Six dispatches from three National Archives of Japan files preserve code and contemporary readings. This candidate compares the clerks’ readings with the April numerical grid, the May 14 expansion, the August mixed table, the September circular, and selected cells of the October successor.

| Number and date | Cipher | Separate period clear copy |
| --- | --- | --- |
| 180, 11 August | [A03030215800, frames 3–4](https://www.digital.archives.go.jp/img/662280#3) | [Frame 2](https://www.digital.archives.go.jp/img/662280#2) |
| 156, 20 August | [A03030221500, frames 1–2](https://www.digital.archives.go.jp/img/661818#1) | [Frame 2](https://www.digital.archives.go.jp/img/661818#2) |
| 35, 10 November | [A03030338200, frame 3](https://www.digital.archives.go.jp/img/663134#3) | [Frame 2](https://www.digital.archives.go.jp/img/663134#2) |
| 19, 10 November | [A03030338200, frame 5](https://www.digital.archives.go.jp/img/663134#5) | [Frame 4](https://www.digital.archives.go.jp/img/663134#4) |
| 12, 11 November | [A03030338200, frame 7](https://www.digital.archives.go.jp/img/663134#7) | [Frame 6](https://www.digital.archives.go.jp/img/663134#6) |
| 39, 11 November | [A03030338200, frame 9](https://www.digital.archives.go.jp/img/663134#9) | [Frame 8](https://www.digital.archives.go.jp/img/663134#8) |

The 08:00 coded and 08:10 clear relays of 156 cover the same underlying telegram attributed to Ōkubo. The four November clear versions are companion witnesses to their coded forms. The August 11 packet also contains an August 14–15 reply with a different heading. The Shinagawa reply after the November dispatches is another document.

## Historical context for no. 156

The [Nagasaki relay of 20 August](https://www.jacar.archives.go.jp/das/meta/A03030221500) mentions Charles W. Le Gendre (李仙得).
[US consular telegrams](https://history.state.gov/historicaldocuments/frus1874/d165) record the order to arrest him on 5 August and
Henderson’s report from Amoy on 6 August that he was in custody (FRUS 1874, no. 163, p. 331).
Seward ordered his release on 15 August and reported on 19 August that Le Gendre had been freed on arrival in Shanghai on 16 August
([no. 168, enclosures 5 and 7 in dispatch 811, p. 343](https://history.state.gov/historicaldocuments/frus1874/d170)).
The relay may refer to the end of his detention. Diplomatic correspondence continued after his release, as Shinagawa’s
letter of 18 August shows (enclosure 3, pp. 342–343).

## Reproduction

The commands use `-X utf8` because `-I` ignores the PYTHONUTF8 environment variable, and without UTF-8 mode the scripts that print kana fail on a cp1252 (Windows) console.

Run `python3 -X utf8 -BI decoder.py september ロ七 九八 九七` for a lookup and `python3 -X utf8 -BI score.py` for the [frozen comparison](BASE_REPLAY.txt). The fixed August and September tables each gave 17/23 beyond the pre-existing November no. 35 reading. That missed the 90% bar. Code and initial tables were hashed locally. The preceding survey's examples and readable office glosses were already available. This is a reproduction with a known archival key. The second comparison preserves the miss. [August Waseda manuscript](https://www.wul.waseda.ac.jp/kotenseki/html/i14/i14_a0172/index.html), [September circular and withdrawal](https://www.digital.archives.go.jp/img/662068).

Run `python3 -X utf8 -BI refined.py` to reproduce the [separate second comparison](REFINED_REPLAY.txt). The source recollation fills ネ5, which occurs twice, and corrects the Waseda ship name at ヘ1 to 高砂丸. The later October key gives 高雄丸 at キ1 and 河村海軍大輔 at キ2. Visible キ二 in no. 39 supports use of the October extension. The damaged ?一 group is counted as uncertain. With the documented clerk expansions, the selective October comparison covers 30/31 November positions, 27/31 literally. [October original](https://www.digital.archives.go.jp/img/661940#3).

The May 14 table has ハ as a column head, including departure at ハ5 and urgency at ハ9. The August revision uses モ5 and モ9. The spring numerical table, used in the May ship telegrams, agrees at all 81 numerical cells with the August base transcription. [May 14 table](https://www.wul.waseda.ac.jp/kotenseki/html/i14/i14_a0147/index.html), [spot checks](key/may14_spotchecks.tsv).

## Reading extent

The six readings contain 76 of 79 cipher words. The ledger counts each lexical word once, including words enciphered with several kana coordinates and several words represented by one phrase cell. It excludes plain kana, headings and clear-copy additions. A nearby period gloss counts when it supplies the exact word. Five such words occur in no. 180. With table evidence alone the count is 71 of 79. No short-text floor was used in that count; since 30 December 2026 it is used for the state of no. 39. Run `python3 -X utf8 -BI lexical.py` to check the marked readings and the profile. [Word ledger](witnesses/lexical-coverage.tsv), [sentence review](witnesses/reading-review.md)

`python3 -X utf8 -BI key_output.py --check` verifies the unedited key output against the selected layers and source transcriptions. `python3 -X utf8 -BI focused180.py` compares both digit orders and the saved May mixed-table alternatives. These are local known-key checks. In the Japanese reading files, ⟦ ⟧ encloses enciphered words and square brackets mark holes. Word divisions and punctuation are editorial.

## Remaining gaps

- No. 180's opening ロ二三, early numeral clusters, urgency head and final ト六 have `blocker: workable`. The clear witness supplies context. A securely dated early branch table or alternate numeric copy could resolve the uncertain values and segment boundaries.
- No. 156's isolated ト before ニテ has `blocker: workable`. Its spelling is sure. The separate relay inserts 上海 and still leaves the function of ト uncertain.
- No. 39's head before 一 has `blocker: illegible` on the available scan. October キ1 fits the separate clear copy. A sharper facsimile or parallel coded sheet could decide it.

The English readings distinguish code from clause additions in the office witnesses, including the Shanghai insertion in 156, the explicit alternatives in 35 and ship-name suffixes in 19 and 12.

## Transcription doubts

- No. 180 opener and first clusters, `read: ロ二三、八七、七七、七二六三`. `checked: image, decode and separate clear copy`. The glosses and clear copy explain the surrounding sense and leave some code marks unassigned.
- No. 180 urgency mark, `read: 八九, perhaps ハ九`. `checked: image, decode and separate clear copy`. The form glosses 大至急. The May table lists ハ9.
- No. 180 ending, `read: ト六`. `checked: image, decode and separate clear copy`. The period gloss gives 希望致候 and the later cell differs.
- No. 39 ship coordinate, `read: ?一`. `checked: image, decode and separate clear copy`. The clear copy and October キ1 point to 高雄丸. The head remains uncounted.

## Open avenues

An earlier Nagasaki office table or another coded copy could settle the early values in no. 180. The saved May table supports ハ9 as 大至急 and gives 我政府 at ロ2. The source still shows a third sign at the opener and a possible 八 before 九. Running the April grid in either order leaves the first numeral clusters unexplained. In no. 156 a related report from Ōkubo could explain the isolated ト. A darker scan or coded counterpart may restore the first sign of the ship group in no. 39.

## Escalation

- [x] siblings — Each coded leaf was compared with its accompanying period clear sheet. Adjacent reply drafts were checked for identity. The separately catalogued Amoy circular is a further source for the branch rollout.
- [x] clear-pages — The six clear witnesses are linked above and kept with their coded dispatches.
- [x] known-keys — Replayed the available August and September tables. The refinement compares selected October cells. An earlier exact branch table for no. 180 remains open.
- [x] print — The preceding research checked the relevant Ōno and Tomokiyo accounts. The exact six-body comparison is ours.
- [ ] key-rebuild — Several early marks in no. 180 remain open and the early branch row assignments need a separate witness.
- [x] retry — The prior erroneous head for no. 39 was withdrawn after a new image check. The recollated August and selective October tables were rerun with the gap retained.

## Write-up checks, 15 December 2026

The write-up session fetched the three coded files as PDFs from the National Archives of Japan Digital Archive and looked at frame 9 of A03030338200 again, enlarged: the sign before 一 in no. 39 cannot be made out, and the gap stays. The archive's secondary-use page (https://www.digital.archives.go.jp/secondary-use) allows free copying and redistribution of its digital images with the source named; the page crops three code leaves and leaves out the JACAR mark in the frame margin. `replay.py` for docs/_replay.py was not written (that script compares Latin letters only); `key_output.py --check` is the replay here.

## Credits and related work

Credit the contemporary office clerks for the glosses and clean copies, Tetsuya Ōno for the history of the numerical table and August column change, and Satoshi Tomokiyo for identifying and documenting the layer changes. The local access survey identified these three files and already read no. 156 and no. 35. Sol high collated the whole batch and prepared the fixed replay and the October comparison. [Ōno](https://ua-mis.mints.ne.jp/repository/nc2/html/htdocs/index.php?action=pages_view_main&active_action=repository_action_common_download&attribute_id=22&block_id=25&file_no=1&item_id=184&item_no=1&page_id=13), [Tomokiyo](https://cryptiana.web.fc2.com/code/meijijapan.htm).


An independent Sol high review on 12 December 2026 checked the marked passages on the local facsimiles, read all six as sentences and independently reran the frozen and later comparisons twice. The maintainers' reading reviews remain open. [Image checks](witnesses/cold-marks.tsv), [local sentence review](witnesses/reading-review.md)

Brice Dudout’s #386 covers the Army 1–7 square. #1970 covers Motono’s November London telegram and the separate Ōgaki cipher. This dossier’s frozen April-grid file is the same period-table transcription used by `motono1874`, with its original attribution intact. The six Taiwan Office dispatches are separate witnesses. [Army dossier](https://github.com/dbourdeau/cyphersolver/pull/386) · [Motono and Ōgaki](https://github.com/dbourdeau/cyphersolver/pull/1970)

## Unworked continuations

The August 14–15 reply draft and the 12 November Shinagawa document have different headings. Neither contributes a cipher word to this dossier. Seek coded counterparts before counting either separately. The Amoy circular records the August 20 rollout of the revised table and is a separate line of inquiry into branch delivery and variants. The parallel Diplomatic Archives file is another place to look for a securely dated branch key. [August reply draft](https://www.digital.archives.go.jp/img/662280#1) · [Shinagawa reply](https://www.digital.archives.go.jp/img/663134#10) · [Amoy circular](https://www.jacar.archives.go.jp/das/meta/A03030202400) · [Diplomatic Archives comparison](https://www.jacar.archives.go.jp/das/meta/B13080285000)

Reuse terms, read in Chrome on 15 December 2026 (https://www.digital.archives.go.jp/secondary-use, which refuses scripted requests): digital content may be copied, altered and redistributed, commercially or not, with no application; naming the source is recommended and alterations should be stated. The write-up's figures are crops of the National Archives of Japan's images, credited to it.
