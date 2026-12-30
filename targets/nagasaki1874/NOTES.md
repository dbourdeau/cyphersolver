# Four Nagasaki ship telegrams, 3–6 May 1874

Status: read in part (state left to the maintainers). With the contemporary kana glosses written beside the cipher pairs on the same office copies, all 34 of 34 cipher words across the four primary witnesses count as read (1.000; see "Recount of 30 December 2026"). By the key alone, 31 of 34 cipher words (0.912) match character for character (125 of 130 glosses as written, 127 of 130 after normalizing two unvoiced glosses in the 13:40 wire). The first witness of Saigō’s no. 49 missed the stated 90 percent reproduction bar (15 of 17 pair values matched the contemporary gloss); its alternate has 16 of 17. The archived images preserve the figures of the surviving office copies. The reading of the compact `56` in the main copy remains probable.

## Documents

The National Archives of Japan holds the bound office copies in *Shoban shimatsu*, book 10, Japan Center for Asian Historical Records `A03030138100`. These are four dispatches. The second copy of no. 49 is a witness to the same dispatch. Frame numbers are one-based in the item PDF. The source PDF used for both passes has SHA-256 `f729af3cbf37f94d75f382d09910271dedaa979d9a2796ad1c7081c75f951c03`. [Catalogue](https://www.jacar.archives.go.jp/das/meta/A03030138100) · [Archive item and scans](https://www.digital.archives.go.jp/img/661162).

| Dispatch | Date and route | Frames | Exact as written | Exact normalized | Certain cipher words |
|---|---|---|---:|---:|---:|
| Saigō Tsugumichi to Sanjō Sanetomi, no. 49 | 3 May 1874, 08:40, Nagasaki to Tokyo | [1–2](https://www.digital.archives.go.jp/img/661162#1) | 15/17 | 15/17 | 2/4 |
| No. 49, alternate copy | Same dispatch | [5–6](https://www.digital.archives.go.jp/img/661162#5) | 16/17 | 16/17 | 3/4 |
| Sanjō to Ōkubo Toshimichi | 5 May 1874, 13:40, Tokyo to Nagasaki | [6, left](https://www.digital.archives.go.jp/img/661162#6) | 38/40 | 40/40 | 11/11 |
| Sanjō to Ōkuma Shigenobu, no. 6 | 5 May 1874, 16:05, Tokyo to Nagasaki | [8–9](https://www.digital.archives.go.jp/img/661162#8) | 40/41 | 40/41 | 10/11 |
| Ōkuma to Sanjō, no. 127 | 6 May 1874, 19:15, Nagasaki to Tokyo | [10, left](https://www.digital.archives.go.jp/img/661162#10) | 32/32 | 32/32 | 8/8 |
| **Four primary witnesses** | | | **125/130** | **127/130** | **31/34** |

## Recount of 30 December 2026

Daniel Bourdeau decided in PR #4889 (and PR #4993) that a cipher word spoilt by the clerk counts as read when a contemporary gloss written beside the cipher or a clear copy of the same message gives it. All three words held out of the key-alone count stand character for character in the contemporary kana glosses written beside the cipher pairs on the same office copies (and for no. 49 also in the contemporary clear rendering on frame 2; [clear_words_2026-12-30.tsv](clear_words_2026-12-30.tsv)).

| Primary witness | Cipher words | By the key alone | With the contemporary glosses |
|---|---:|---:|---:|
| Saigō to Sanjō, no. 49 (`saigo49`) | 4 | 2 (0.500) | **4 (1.000)** |
| Sanjō to Ōkubo (`sanjo_to_okubo`) | 11 | 11 (1.000) | **11 (1.000)** |
| Sanjō to Ōkuma, no. 6 (`sanjo6_to_okuma`) | 11 | 10 (0.909) | **11 (1.000)** |
| Ōkuma to Sanjō, no. 127 (`okuma127`) | 8 | 8 (1.000) | **8 (1.000)** |
| **Four primary witnesses** | **34** | **31 (0.912)** | **34 (1.000)** |

No image was opened for this recount; every word is verified against `words.tsv`, `key.tsv`, and the recorded `reading/*.gloss.txt` files by `python3 targets/nagasaki1874/recount.py --check`. `replay.py` and `docs/_replay.py nagasaki1874 --check` stay unchanged and pass. The states (`read in part`) and `reading_review` entries are left as they were. No person has checked this recount.

`words.tsv` records Japanese reading boundaries and which words count. Attached particles remain with their host, while lexical and predicate boundaries give separate words. Only words written in cipher count. The separately marked clear passages, docket, recipients, times and alternate copy are excluded. Square brackets mark the clerk’s gloss where the key gives a different value. The three words touched by these marks are excluded from the certain count. The English translations preserve the marks where these differences affect the reading. The literal outputs preserve every group, including repeated signs.

## Key and replay

The manuscript table is Yanagiwara Sakimitsu’s (柳原前光) `電信秘號九九格`, Waseda University Library, Ōkuma Shigenobu Papers `i14_a0133`, image 2. Image 3 describes the order. The first digit is the column and the second is the row. `key.tsv` gives the attested cells transcribed from that manuscript. The handwritten `子` at 32 represents ネ. The four dispatches use the alphabetic and voicing cells plus the pronoun 君. The multi-kana signs from the ninth column do not occur. [Waseda catalogue](https://www.wul.waseda.ac.jp/kotenseki/html/i14/i14_a0133/index.html).

The first local run used Ōno’s published table 1 and the period glosses already visible on the scans. Inputs, threshold and shuffled control rule were hashed locally before the run on 12 December 2026 at 14:53 Eastern time. The scans had already been opened. The results are a known-key reproduction. The published table replays to the same values as the attested manuscript cells. `initial_gloss_replay.tsv` preserves the first trial, including the no. 49 miss. `gloss_replay.tsv` shows both current counts and all five witness outcomes. The best of 1,000 shuffles for the four primary witnesses was 4, 6, 6 and 5 exact positions respectively under either count. The full period grid is available in `../motono1874/key/grid_1874.tsv`, and the native replay optionally uses it for the original controls. [Ōno 2009, table 1 on p. 12](https://ua-mis.mints.ne.jp/repository/nc2/html/htdocs/index.php?action=pages_view_main&active_action=repository_action_common_download&attribute_id=22&block_id=25&file_no=1&item_id=184&item_no=1&page_id=13#page=4).

From this folder, run `python3 replay.py` for the group and word counts. Run `python3 replay.py --controls ../motono1874/key/grid_1874.tsv` to reproduce the control figures. The repository’s `docs/_replay.py` adapter uses ASCII Unicode letter names for the kana in the counted segments so that its normalizer retains the letters. The native replay checks the original kana and the word boundaries directly.

## Readings and prior work

No. 49 requests two merchant vessels besides the *Ōsaka Maru*. The Sanjō wires relay Saigō’s request that a ship be sent and ask each recipient to report the prospects once he arrives. No. 127 acknowledges the four-o’clock telegram of the fifth and asks that the vessel be sent promptly. The exact identification of no. 6 as the telegram acknowledged follows from its 16:05 time, recipient and request. The reply gives the hour and date, without the incoming serial number.

An unnamed contemporary decipherer or clerical office supplied the kana in these copies. The contemporary clear copy on frame 2 independently supports the ship name and the merchant vessels. Ōno describes the table, the separate April 25 *Ōsaka Maru* wire and Ōkubo’s no. 69 of 4 May. His no. 69 reading can be compared to the numeric and clear copies `A03030138200` and `A03030138300`. The opening page of no. 69 overlaps frame 14 of this file. Satoshi Tomokiyo identifies the April system and its later revisions and discusses other dated uses. The sources checked supplied no modern reading of these exact four dispatches. [Ōno 2009, pp. 13–14](https://ua-mis.mints.ne.jp/repository/nc2/html/htdocs/index.php?action=pages_view_main&active_action=repository_action_common_download&attribute_id=22&block_id=25&file_no=1&item_id=184&item_no=1&page_id=13#page=6) · [Tomokiyo](https://cryptiana.web.fc2.com/code/meijijapan.htm) · [No. 69 numeric copy](https://www.digital.archives.go.jp/img/661037) · [No. 69 clear copy](https://www.digital.archives.go.jp/img/661164).

Brice Dudout’s `meiji1874`, pull request #386, covers the October and November Army telegrams using a 1–7 Army square. These May dispatches are from a separate series and use Yanagiwara’s 1–9 grid. `motono1874`, pull request #1970, uses the same April grid in a distinct November dispatch and documents its mixed digit order. The present target uses column first. [Pull request #386](https://github.com/dbourdeau/cyphersolver/pull/386) · [Pull request #1970](https://github.com/dbourdeau/cyphersolver/pull/1970).

The manuscript readings, translation and comparison were prepared by Sol at high reasoning effort for Andrew Beling on 12 December 2026. A separate Sol session froze its independent image transcription before seeing the first reading. Across all five witnesses it agreed initially on 142 of 147 digit pairs and 135 of 147 entries when gloss form or uncertainty was also compared. The [image adjudication](image-adjudication.tsv) retained the first digit transcript and recorded the two unvoiced glosses as written. A separate Sol high release reviewer rechecked the disputed 56/58, the double 66 and the voice marks in frames 6 and 8 on 12 December 2026. The archive publishes the source images and its conditions for reuse. The sources linked here include the original grid and the five office witnesses. [National Archives of Japan reuse conditions](https://www.digital.archives.go.jp/secondary-use?lang=en).

## Transcription doubts

- No. 49 group 3, frames 1 and 5. Read: `66`. Checked: image, decode, independent transcription and clear copy; both copies give a small サ, the table gives ザ, and the frame 2 clear version supplies 大坂丸.
- No. 49 group 10, frames 1 and 5. Read: probable `56` in frame 1, clear `58` in frame 5. Checked: image, decode, independent transcription and clear copy; both glosses are セ, `58` supplies セ, and frame 2 confirms 商船.
- The 13:40 wire, groups 7 and 17, frame 6. Read: `74` and `79` with glosses ヘ and ト. Checked: image, decode, independent transcription and later parallel; the key gives ベ and ド, with both voicing marks visible in the later copy.
- No. 6 groups 20–24, frame 8. Read: `18 18 41 39 39`. Checked: image, decode, independent transcription and earlier parallel; the numerals give チチヤクク while the last gloss is ノ. The 13:40 wire reads `18 41 39 38`, チヤクノ. The repeated 18 stays in the reading.
- No. 6 groups 16 and 33, frames 8–9. Read: `28` and `76`. Checked: image, decode and independent transcription; both groups split across columns. Group 33 starts with `7` at the foot of the first column on frame 9 and ends with `6` at the head of the next.
- No. 127 groups 5 and 7, frame 10. Read: `13` and `11`. Checked: image, decode and independent transcription; group 5 stacks 一 above 三 and has the corresponding gloss ハ. Group 7 has two separated single strokes.

## Remaining gaps

- Origin of the three digit slips in the office copies (no. 49 groups 3 and 10; no. 6 repeated 18 and anomalous 39) — the transmitted telegraph forms have not been located. Blocker: needs-physical-access.

Not gaps in the reading: the three words (`ヲフサカマル`, `シヤウセン` in no. 49; `チチヤクノ` in no. 6), which stand in the contemporary kana glosses beside the cipher pairs (`clear_words_2026-12-30.tsv`).

## Escalation

- [x] siblings — Compared both copies of no. 49, the Sanjō parallels, Ōkuma’s reply and the overlap with the separate no. 69.
- [x] clear-pages — Compared the period clear reading of no. 49 and the contemporary glosses on all five numeric witnesses.
- [x] known-keys — Replayed the surviving April manuscript grid and compared the results with the first known-key replay using Ōno’s table.
- [ ] print — Compared the published accounts of Ōno and Tomokiyo. The published *Shoban ruisan* digest remains to be searched for another witness.
- [n/a] key-rebuild — The historical grid gives explicit values for the disputed cells. The archive witnesses give competing figures or glosses at those positions.
- [x] retry — Rechecked the doubtful digits and voicing marks on the images and replayed the result with the documented alternatives.

## Unworked continuations

Frames 3–4 contain further mixed numeric material outside the four-wire replay. Identify its dispatch boundaries and look for its corresponding clear witnesses before counting more wires. Frame 14 begins the already published no. 69, whose continuation and clear copy are separately catalogued. The *Shoban ruisan* digest and separately bound telegraph forms remain candidates for another witness to no. 6. [Frames 3–4](https://www.digital.archives.go.jp/img/661162#3) · [No. 69](https://www.digital.archives.go.jp/img/661037)
