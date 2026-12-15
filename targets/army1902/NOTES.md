# Japanese Army numeric kana cipher, 1902–04 (JACAR, NIDS holdings)

**1 Dec 2026: two June 1901 telegrams added (decision by Daniel Bourdeau, 1 Dec 2026).** C09122800900 (6 Jun 1901,
Tachibana, Taku) and C09122815900 (General Staff draft, June 1901) are now in the table of telegrams and the counts;
C09122814000 is not (its digits are incomplete). The table is in use from June 1901 to January 1904. See the section
"1 Dec 2026" below.

**23 Oct 2026, re-read (REREAD_BRIEF, b24): C03020059400 read.** The JACAR item (23 frames, fetched as one PDF through
the viewer's `raw/` path) has the **filed translation** of the telegram on frame 0118: 「辛碇泊場司令部ニ要スル下士以下及器具材料ハ
門司補給廠支廠長ニ交付済。[…]ノ結了ハ支廠長ヨリ直接報告ノ筈」 (大臣宛 井上師団長). The 12 cipher pairs are the unit name
(Anchorage Command Shin), re-read on frame 0119: pair 5 ends in a glyph unlike the 九 above it (九 or a cursive 四), pair
7 is written 八八 where ジ needs 六八. Reading `texts/C03020059400_reading.md`, English `_en.md`; fraction_read 0.836
(61 of 73 pairs). Helper: `research/reading_audit/reread_b24_army.py`.

**22 Oct 2026, reading audit** (George Lasry's test): C09122911500 and C09123116600 read as sentences. C09122909900 is a twelve-kana noun phrase ("observation of the naval exercise"), *not prose*; C03020059400 is a twelve-kana phrase with two signs off the table whose sense (an anchorage command) is a guess: *decoded, not read*. Claim read -> read in part, 49 of 73 pairs in telegrams that read.

Contributed by Harumi-Matsuba (GitHub issue #58, 20 Oct 2026; repository
https://github.com/Harumi-Matsuba/kagigo1901-public, code MIT, documents and data CC BY 4.0). Checked here 21 Oct 2026.
Page: `docs/army1902.html`. Outside the LLM paper's scope (Japanese, not a European classical cipher); contributed.

## The cipher

Domestic telegrams of the Imperial Japanese Army in which two digits stand for one kana. A coordinate table:

| first digit | second digit (consonant column, reverse gojūon) |
|---|---|
| vowel row a 0, i 1, u 2, e 3, o 4; +5 for a voiced kana | a 9, ka 8, sa 7, ta 6, na 5, ha 4, ma 3, ya 2, ra 1, wa 0; voiced ga 9, za 8, da 7, ba 6 |

ン = 10; a final 80 is taken as an end mark (conjecture). カ = 08, シ = 17, ガ = 59, ブ = 76. The same table appears from
March 1902 (Osaka) to January 1904 (Kokura, Moji). Whether it is the Army's 鑰号 (Yakugō, 1900–04) used without its key,
or the numeric part of 特号 (Tokugō), is not settled (contributor's METHOD §6); not claimed here either.

## The telegrams (one table, four telegrams)

| JACAR | frame | date, route | pairs | reading | against |
|---|---|---|---|---|---|
| C09122911500 | 0110 (translation 0108) | 27 Mar 1902, Osaka: Chief of Staff Ōyama → Lt-Gen. Terauchi | 35 + 80 | ホンシヨクキキヨウマデホンブノジムハキクワンヨロシクトリハカラハレタシ (本職帰京迄本部ノ事務ハ貴官宜シク取計ハレタシ) | 35/35 |
| C09123116600 | 0026 (reply draft 0025) | 25 Jan 1904, Kokura → Maj.-Gen. Iguchi, General Staff | 13 | ヨヨウノカンコクチズダイヨ + clear サレタシ ヲハラ (要用ノ韓国地図貸与サレタシ) | no translation; reply draft sends maps of Korea |
| C09122909900 | 0079 (translation 0078) | 28 Mar 1902, Osaka: Ōyama → Maj.-Gen. Fukushima | 12 | カシグンエンシウケンガク (カイグン…, naval exercise observation) | 11/12: イ written 17 (シ), table 19 |
| C03020059400 | 0119 | Jan 1904, Div. commander Inoue → War Minister | 12 | シンテイハクゼウシレイブ (辛碇泊場司令部) | 12/12: pair 5 04 (ハ) per Tomokiyo 24 Oct 2026; ゼウ = 場 (issue #97) |
| C09122800900 | 0152 | 6 Jun 1901, Taku: Maj. Tachibana → General Staff (added 1 Dec 2026) | 7 | タイスウノ … ジン (隊数ノ変化上デ人事ハ如何) | 7/7 with the translation on the form |
| C09122815900 | (contributor's READING1901C) | June 1901, General Staff draft, romaji telegram on the merit survey (added 1 Dec 2026) | 15 | クンセキチヨウシ / [85]キンチウザイ (勲績調査, 北京駐在) | 13/15 with the kana glosses: 17 シ glossed サ; 85 (ペ) not in the table as stated |

Not included: C09122806100 (18 Feb 1901, Hiroshima, Manabe → Tamura), 15 pairs in four runs that the 1902 table does
not read (the same ニ is 91 and 69). A different method, so by the one-key rule it is not part of this target; the
contributor's OPEN.md lists what was tried. Unread with this table. **10 Nov 2026:** decoded in part with the 1901
serial table (issue #371): テンシヨク, ンチワ, フクム, with 91 and 69 off that table; see `targets/army1901in/`.

## How the table was found (contributor)

From C09122909900's 12 pairs and the furigana of its outgoing draft C09122909800 (カイグン, エンシウ): ン = 10 three
times, the first digit mod 5 follows the vowel, ≥ 5 only for voiced kana, ア 9 カ 8 サ 7, so reverse gojūon columns.
Then C09122911500 (found afterwards) agreed on all 35 pairs; only the ba column (6) was fixed from its ブ = 76.
So the 35/35 is not wholly independent of the table: the table's shape was completed with it in view, though
only one column value came from it. **C09123116600 is the real test**: 13 pairs, found by searching the catalogue
for digit runs, no translation, and it reads as a request that fits the reply draft in the same file. Two spellings in
it are irregular (ヨヨウ for ヨウヨウ 要用, ダイヨ for タイヨ 貸与); the contributor takes them as the sender's.

Method category: key recovered based on adjacent plaintext (the outgoing draft's furigana and the filed
translations beside the cipher). Provenance contributed. AI-only work (Claude Opus 5.5 transcription and table;
Codex and Claude Sonnet blind second transcriptions, lowest agreements 97.2%, 100%, 84.6%, 87.5%); no human check.

## Checks made here (21 Oct 2026)

- `decode.py` written from the stated table only. All four telegrams decode as the contributor says (`decode_out.txt`):
  35/35, 11/12, 10/12, and ヨヨウノカンコクチズダイヨ.
- Permutation control (`python decode.py control`, seed 1902, row and column digits shuffled, 1,000 tables):
  C09122911500 max 16 against 35; C09122909900 max 6 against 11; C03020059400 max 6 against 10; none reaches the
  real score (`control_out.txt`). Matches the contributor's figures (max 16 for 0110).
- JACAR images fetched (C09122911500, C09123116600, C09122909900 PDFs). Every digit of frame 0110 and frame 0026 read
  here against the transcription, column by column (columns right to left, top to bottom): all agree. One glyph,
  column 3 row 10 of frame 0110, looks like 九 but is read 五 (45 = ノ in ホンブノ), as the contributor has it.
- **Discrepancy in the contributor's repository**: `data/transcription.txt` and `data/telegrams.tsv` give
  C09122911500 with 34 pairs (column 2 = 一八四二…, reading ホンシヨクキヨウ…, "34/34"), while README and READING.md
  give 35 pairs (一八一八四二…, キキヨウ = 帰京, 35/35). The image shows 一八一八 at the head of column 2, and 35 pairs + 80
  = 72 digits matches the form's count of 72 characters. READING.md is right; the two data files are stale (the
  JACAR catalogue's own transcription drops the 18, per READING.md). `ct_C09122911500.txt` here has 35 pairs.
- C09122909900 was not re-read here; C03020059400 re-read 23 Oct 2026 (b24).

## Verification 4, 23 Oct 2026

C09122911500 and C09123116600 pointed at `texts/readings.md`, the shared table of unspaced kana decodes, which the v4
sweep cannot score (Japanese, no word list). Each now has its own `texts/<id>_reading.md` and `_en.md`: the kana divided
into words with the kanji text under them (C09122911500 from its filed translation, frame 0108, 35/35 pairs;
C09123116600 with the sender's spellings ヨヨウ, ダイヨ kept). Judged as a reader: each is one complete, coherent
sentence with no hole. Both keep read, grade B. C03020059400 (its reading already written, 22-23 Oct) judged the same way: two sentences from the filed translation, one hole of three characters; keeps read.

## 25 Oct 2026: issue #97 (Harumi-Matsuba)

- C03020059400: pair 5 is 04 (ハ), as Tomokiyo reads the image (cryptiana meijiarmy2.htm, 24 Oct 2026); with ゼウ taken
  as a spelling of 場 the run is シンテイハクゼウシレイブ, 12/12 against the translation (11/12 with 09). The contributor keeps
  it a partial reading because the lowest independent second transcription agrees 87.5%.
- C09122911500: the contributor's digit list now has 35 pairs + 80 = 72 digits, the form we had already checked on the
  image (21 Oct 2026); `ct_C09122911500.txt` unchanged.
- C09122909900: Tomokiyo reads the 2nd pair 14 (ヒ, カヒグン) where every AI reading has 17; not イ (19) either way, so
  11/12 stands; recorded, transcription unchanged.

## 14 Nov 2026: issue #611 (Brice Dudout), the table reported in use in June 1901

Brice Dudout reports from his own transcription of 28 Oct 2026 (digits and readings sent, no images): JACAR C09122800900,
Tachibana, Taku, 6 Jun 1901 (frame 0152), `06192 72945 … 6810` beside 「隊数ノ変化上デ人事ハ如何」. Checked here with the
table of `decode.py`: 06 19 27 29 45 = タイスウノ (隊数ノ) and 68 10 = ジン (人), 7 of 7; the 1901 serial table
(`targets/army1901in/`) gives ダジウグテ and nothing for 68. If the digits stand on the image, the table was in use more
than nine months before this target's earliest telegram (27 Mar 1902), and after the last serial-table telegram (22 Apr 1901), so
the change of table would fall between late April and early June 1901. Not checked: the digits on the image. JACAR
answered 403 with its access-restriction page (アクセス制限のお知らせ) on 14 Nov 2026 and was left alone. Until the frame
is seen the telegram is not added to this target's four, the dates on the page stay 1902-04, and the middle of the
telegram (the `…`) is not transcribed here.

## 21 Nov 2026: C09122800900 transcribed in full, and the June 1901 drafts in this table (issue #611, after close)

Harumi-Matsuba, comment of 21 Nov 2026 on https://github.com/dbourdeau/cyphersolver/issues/611 (commit 12d2730 of
`kagigo1901-public`: row in `data/telegrams.tsv`, last section of `docs/READING1901C.en.md`) [contributor's report, not
checked here except as said]:

- C09122800900 (6 Jun 1901, Maj. Tachibana, Taku, frame 0152) transcribed from the JACAR image: `06192 72945` henk..jote
  `6810` / jiwaikani tachibana. These are the only digits (14 digits, 7 pairs), so the "…" of Brice Dudout's report hides
  romaji, not cipher. 06 19 27 29 45 = タイスウノ, 68 10 = ジン, 7 of 7 against the translation on the form
  (隊数ノ変化上デ人事ハ如何); 0 of 1,000 tables with permuted row and column digits reach 7 (maximum 4). The digits agree in
  his first reading (Claude Fable 5.2), a Claude Sonnet 5.5 reading given neither the answer nor the table (which
  hesitated between 0 and 6 for the first digit) and Brice Dudout's transcription; Codex was not used; no human check.
- The "third table" he reported on 11 Nov 2026 (issue #374) for the General Staff drafts C09122814000 (3 Jun 1901, Vice-Chief
  Terauchi to Maj. Tachibana) and C09122815900 (June 1901, romaji telegram on the merit survey), `src/table1901c.py`, is
  this table: all 65 cells present in both agree, and his adds the パ column (ペ = 85 in 北京). So the table is in use on
  3 June 1901, and the 1901 serial table (`targets/army1901in/`) is last seen on 31 May (C09122813500, to Lt.-Gen.
  Yamaguchi). For the Tientsin traffic the change falls between 31 May and 3 June 1901, with the caveat that the two
  drafts have different addressees.
- Checked here (1 Dec 2026), on the contributor's figures only, not the images: `decode.py`'s table gives the kana he
  reports for every pair of the two June drafts, 28 10 37 18 16 42 29 17 クンセキチヨウシ, 18 10 16 29 58 19 キンチウザイ
  (85, the パ column, is not in `decode.py`), 49 47 オソ, 28 43 クモ, 48 29 06 19 コウタイ, 99 41 ゴロ, 37 17 23 21 セシムル,
  and 06 19 27 29 45 / 68 10 タイスウノ / ジン for C09122800900. The 17 of C09122815900 is glossed like サ on the form, by
  his report, where the table gives シ. ゴロ and セシムル rest on the JACAR catalogue transcription only (contributor).
- Not done here: the three telegrams are not added to this target's four, `ct_` files are not made, and the dates on the
  page are not changed; that waits for a decision (the condition named on #611, the full digit runs, is now met for
  C09122800900; the project has not seen any of the three frames).

## 1 Dec 2026: C09122800900 and C09122815900 taken into the telegrams (decision by Daniel Bourdeau, 1 Dec 2026)

Decision: take the fully transcribed telegram C09122800900 into the telegram table and the counts, and C09122814000 and
C09122815900 only if their digits are in the repository and decode; update the date range on the page if the June 1901
drafts are counted. The contributor's `data/telegrams.tsv` and `docs/READING1901C.en.md` (kagigo1901-public commit
12d2730) were fetched and read on 1 Dec 2026 for the digits.

- C09122800900 (6 Jun 1901, Tachibana, Taku, fr. 0152): taken in. `06192 72945` and `6810` are the only digits (contributor,
  21 Nov 2026; the same in Brice Dudout's transcription). `ct_C09122800900.txt`; 7 of 7 against the translation on the form
  (隊数ノ変化上デ人事ハ如何); one sentence with its clear romaji: read. Seeded control (`decode.py control`, seed 1901 for the
  added telegrams): 1,000 shuffled tables max 5 against 7 (the contributor: max 4).
- C09122815900 (June 1901, General Staff draft, romaji telegram on the merit survey): taken in. Its two runs, `28 10 37 18 16
  42 29 17` and `85 18 10 16 29 58 19`, are its whole cipher by the contributor's report and were already in this NOTES
  (21 Nov section). `ct_C09122815900.txt`; 13 of 15 against the kana glosses on the form (クンセキチヨウサ 勲績調査,
  ペキンチウザイ 北京駐在): 17 gives シ where the gloss has サ, and 85 has no value in this table as stated (the contributor's
  version adds a パ column, 85 = ペ). The glosses were not used to build this table (it was fixed in October 2026 from other
  telegrams), so this is an independent check. The romaji text of the telegram is not in the repository, so the two noun
  phrases are recorded as not prose, like C09122909900. Control: max 7 of 1,000 shuffled tables against 13.
- C09122814000 (3 Jun 1901, Vice-Chief Terauchi to Maj. Tachibana): not taken in. Its digits are not all known: the place
  of 十月 holds 93 and digits the contributor could not read, and ゴロ (99 41) and セシムル (37 17 23 21) come from the JACAR
  catalogue transcription only. The readable pairs decode with the table (オソ, クモ, コウタイ, ゴロ, セシムル, 14 of 14), and
  the draft still dates the table to 3 June 1901 by the contributor's report.

`decode.py` now reads text after "|" in a `ct_` file as clear (none of the old files has any) and scores the added
telegrams in a separate dictionary, so the seeded control figures of the first three are unchanged; `decode_out.txt` and
`control_out.txt` regenerated. The regenerated `decode_out.txt` also catches up with the 25 Oct correction of
C03020059400 pair 5 (04): 11/12 against the reference spelling ジウ, 12/12 with ゼウ taken as 場, as recorded above.

Recount. Pairs: before 73 in four telegrams, after 95 in six. Pairs in telegrams that read as sentences (fraction_read):
before 61 of 73 (0.836), after 68 of 95 (0.716); the fall comes from C09122815900, whose 15 pairs are counted but which
is not prose, as C09122909900's 12 already were. Cipher pairs that agree with a contemporary rendering or give sense
(fraction_coherent, end mark not counted): before 69 of 72 (0.958), after 89 of 94 (0.947). Neither crosses the read bar
upward; the class stays read in part. Dates: the table is in use from 6 June 1901 (3 June by C09122814000) to January 1904;
the page's dates are changed to 1901–04, the slug and title kept. None of the 1901 frames has been seen here.

## Remaining gaps
- C09122909900 pair 2 (17 for イ) - blocker: needs-physical-access; the image shows 七, writer's or transmission error; binarised JBIG2 scan cannot settle the head of column 2 either
- C03020059400 three cramped characters of the translation (frame 0118) - blocker: illegible; re-read on the JACAR scan 23 Oct 2026. Pairs 5 and 7 settled 25 Oct 2026: pair 5 = 04 (ハ) on Tomokiyo's reading of the image, pair 7 八八 (ゼ) read as ゼウ = 場 (Harumi-Matsuba, issue #97); 12/12 against the translation
- C09122800900 and C09122815900, counted since 1 Dec 2026, and C09122814000 (not counted: digits incomplete, the place of 十月 illegible, two runs from the JACAR catalogue only) - blocker: needs-physical-access; none of the three images has been seen here (JACAR access-restriction page, 14 Nov 2026)
- C09122815900 pairs 17 (シ, glossed サ) and 85 (ペ by the gloss, not in the table as stated) - blocker: needs-physical-access; the gloss and the digits cannot be compared without the image; 85 needs the パ column the contributor adds from this one occurrence

Closed (taken out of the open list, 23 Oct 2026): b24, 23 Oct 2026: C03020059400 decoded, not read (read with its filed translation, frame 0118)

## Escalation
- [x] siblings: the contributor viewed about 420 items (1,088 frames) of the 1901-02 telegram files and 235 items of the 1904 Daijiki; C09123116600 found by a catalogue search for digit runs
- [x] siblings, 14 Nov 2026: C09122800900 (6 Jun 1901) reported by Brice Dudout (issue #611) as an earlier telegram in this table, 7 of 7 pairs by his digits; image not seen here
- [x] siblings, 21 Nov 2026 (contributor): C09122800900 transcribed in full from the image; the General Staff drafts C09122814000 (3 Jun 1901) and C09122815900 (June 1901) found to be in this table
- [x] clear-pages: the filed translations (fr. 0108, 0078, the Daijiki text) and the outgoing draft C09122909800 used as cribs
- [x] known-keys: Cryptiana's 1874 and 1894 Army coordinate ciphers (iroha order) do not fit; the 1902 table does not read C09122806100
- [x] print: contributor's prior-work check (PRIOR_CHECK.md, 20 Oct 2026) found no earlier reading
- [x] key-rebuild: table complete for the observed values; unobserved cells inferred from the rule
- [x] retry: the discordant digits judged blind by Codex and Sonnet (4 runs); none overturned the first reading

## Files

- `ct_<JACAR>.txt`: the digit pairs per telegram (from READING.md; 0110 and 0026 checked on the images; `ct_C09122800900.txt` and `ct_C09122815900.txt` from kagigo1901-public commit 12d2730, added 1 Dec 2026, not checked on the images)
- `decode.py`, `decode_out.txt`, `control_out.txt`
- Images are not committed (JACAR PDFs fetched into the scratchpad); crops for the site: `docs/army1902_f0110.jpg`, `docs/army1902_f0026.jpg`
