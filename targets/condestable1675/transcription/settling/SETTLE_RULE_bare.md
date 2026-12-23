# Settling rule for the Constable's bare letters of 28 Aug, 20 Nov and 19 Jun 1675 (BNE Mss/2410 ff. 169, 77, 304), written before the readings are compared

20 Dec 2026, lead agent (Claude Opus 5.5), fourth Villahermosa FINISH round. Nothing of these letters has been decoded by
anyone in this round; the lead has not transcribed them. Standing decision of 20 Dec 2026: a place is settled only when
two blind calls agree.

1. **Readers.** 0828 and 1120: reader P and reader Q (two blind helpers, Claude Opus 5.5; files `helper_P/`, `helper_Q/`,
   frozen with the sha256 in `*_cipher.sha256` before this rule). 0619: reader R and reader P (P's file frozen before P
   sees anything of R's). Neither reader opened a key, decode, reading or the other's folder (their briefs:
   `BRIEF_READER.md`, `NAMING_SHEET.md`).
2. **Normalising before the comparison** (names, not readings): doubt marks `?`, points, commas and colons ignored; `^`
   (a mark above) dropped; interlinear groups `\X/` kept as tokens in the place the reader put them; naming equivalences
   already settled in earlier rounds applied to both files: j = f, to = 10, b = 6, #paren = l, 2d = id. Clear words in
   braces are left out.
3. **Agreement settles.** Where the two readers' normalised sequences agree (difflib alignment of each page's whole
   cipher sequence), the group is settled.
4. **Disagreement goes to a third blind call.** Each differing place (including one reader `[lost]`/`??` against a
   reading) is cropped with its line context and given to a third reader who has not read that letter and is not shown
   either reading (0828 and 1120: reader R; 0619: reader Q). The third reader names the group(s) at the marked place.
   - The third call agrees with one reader's normalised reading: settled to it.
   - It agrees with neither, or the third reader cannot name it: the place stays **open**, written `[?A|B]` in the
     settled file. An open place decodes to nothing; a word that needs it is counted unread (or as a departure if the
     key value of either reading gives the word, marked so).
   - A struck group stays struck. A group both readers saw only in part at the gutter, read differently, follows the same
     third call; if the third reader cannot see it, it is `[lost]` (blocker: a better image of the gutter).
5. **The lead does not decide a reading on the image.** The lead only aligns, crops and applies 3-4.
6. The settled files are written, hashed and stamped before any decode. Then they are decoded once with the Constable key
   v5 (`verification/key_v5.tsv`, frozen and passed C7, 0.8180) unchanged, and read into words under the conventions of
   `reading/0913_reading_keyv5.md` and counted with `scripts/count_reading.py`.
