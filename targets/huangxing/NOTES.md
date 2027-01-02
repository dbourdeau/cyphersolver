# Huang Xing's three-kana telegrams, May 1916 (JACAR B03050731500, B03050089100, B03050731100)

Folder moved here from `targets/sunyatsen/` (HUANG_NOTES.md, huang.py) on 21 Oct 2026: the three-kana code is a
different system from the Swatow condensers, so it gets its own target (one key, one entry). Page: `docs/huangxing.html`.

Status: in progress (8 Dec 2026, owner's decision applied: read in part, 279 of 328 groups read from the cipher as
written, 0.851; telegram 1 85/108, telegram 2 97/121, the reply 46/46 and Wang Kan's telegram 51/53. The page stays up
and says so. Workable: a person's check of the 20 May stream on the images, and a search for a third copy. See
"Owner's decision, 8 Dec 2026" below.)

## Status (21 Oct 2026)

The counts in this section and the next are the October grading; the 8 Dec 2026 recount below replaces them.

Three telegrams in one code, all decoded with **S. Tomokiyo's three-kana formula** (Cryptiana,
chinesecrypto_e2.htm, added 23 Sept 2026): the standard Chinese telegraph code c written as three kana,

```
k1 = S1[c // 200]              S1 = the 46 kana column by column: a ka sa ta na ha ma ya ra wa / i ki shi chi ... wi / u ... / e ... we / o ... ro
k2 = S2[(c - 1) % 10]          S2 = a i u e o ka ki ku ke ko
k3 = S3[((c - 1) // 10) % 20]  S3 = ho he fu hi ha no ne nu ni na to te tsu chi ta so se su shi sa
```

| document | groups | how | result |
|---|---|---|---|
| Huang Xing → Lin Hu, Li Genyuan and others, 25 May 1916 (B03050731500 fr. 0246) | 46 | this project's transcription of 15 Sept 2026, Tomokiyo's one correction (O HI → CHI) | 46/46 |
| Military Affairs Council → Huang Xing, 20 May 1916 (B03050089100 fr. 0076–0078, groups 0–107) | 108 | Harumi-Matsuba (issue #48) | 60 as written, 43 spelling-corrected, 5 filled from the print; 102/107 against the 1916 print |
| Lin Hu, Li Genyuan and four others → Huang Xing, 20 May 1916 (same frames, groups 108–228) | 121 | Harumi-Matsuba (issue #48) | 73 as written, 43 spelling-corrected, 4 inferred, end mark |

Method: read with known key (Tomokiyo's formula). Provenance mixed: the reply from this project's own transcription,
the 20 May telegrams contributed. AI-only work throughout; no human has checked any transcription letter by letter.

### The reply, decoded from the cipher (`python threekana.py reply`)

> 隱印崧詔鬯行諸兄鑒：正寄函間，適接哿電，敬悉一切。護國軍能速入湘贑，甚好。行嚴何日東渡？望速啓行，先電示。興。徑

Run on this project's own transcription (huang.py, made 15 Sept 2026 before the formula was known), with the single
correction KONUOHIKE → KONUCHIKE. The "superfluous kana at position 106" of section 5 below was this misread CHI.
The cipher **corrects this project's reading of the cursive decode**: 詔 鬯 (not 誥/蕘 邕), 正寄函 (not 正發書), and no
章 before 行嚴 (the small 章 beside 行 on frame 0247 is a clerk's gloss, not enciphered). The addressees are courtesy
names: 隱 = Lin Hu (隱青), 印 = Li Genyuan (印泉), 崧 = Cheng Zikai (崧生), 詔 = Wen Qun (詔雲), 鬯 = Yang Yongtai
(暢卿/鬯卿), 行 = Zhang Shizhao (行嚴) (identification by Harumi-Matsuba from the 1916 staff lists in 軍務院考實; four of
them as in the footnote of 近代史資料 no. 50, which gives other names for the fourth and fifth). 近代史資料 no. 50
prints the reply without the 速 of 能速入湘.

### The 20 May telegrams (contributed, `sankana/`)

From Harumi-Matsuba's repository sankana-public (CC BY 4.0 for data; issue #48, 20 Oct 2026), copied here:
`sankana/romaji_raw.txt` (literal transcription, 126 words), `romaji_copy2.txt` (second copy), `corrections.csv`
(40 word and 9 group corrections with reasons and certainty), `groups.csv` (the final 229 groups), `worksheet.csv`
(the 1916 analysts' pencil notes against the reading).

Telegram 1 (groups 0–107), Military Affairs Council to Huang Xing, already printed in 1916 (護國軍紀事 no. 5,
軍政府歡迎黃克強電; the print was found by saberwatchmanga, 10 Oct 2026). A check, not a new reading:
> 黃克強先生鑒：奉删電，知公抵日，歡躍逾恆。堯等碌碌庸才，勉起討賊，正慮綆短，適逢公歸。願承不遺，俯賜提挈。公首倡共和，富有方略，各國情勢，考查復殷，將來內政外交，諸賴指導。大局所繫，惟公圖之。唐繼堯、岑春煊、梁啓超、劉顯世、陸榮廷、龍濟光、呂公望、蔡鍔、李烈鈞、陳炳焜。哿

Telegram 2 (groups 108–228), six at Zhaoqing to Huang Xing. No print; about 83 characters were pencilled on the 1916
worksheets. New as a continuous text:
> 公抵日，喜甚。潤輔當告公近形，以定進行方略。軍務院僅擁虛名，委員、代表等會皆未組織。協和軍旬內可齊，卽由韶入贑。非俟幹卿協和兵入湘贑，吾人恐難發言。馮段調停。此間暫置代理參謀事，源專任之。虎任第四師長，收集舊部約萬，亦卽出贑。楷調粤中湘軍卽出湘。釗擬來東，面達近情。虎、源、楷、羣、泰、釗。哿

**The correction rate is high.** 86 of the 229 groups (43 in each telegram) read only after a spelling correction
of the romaji, and 4 groups of telegram 2 are inferred (贑 164, 出 211, 楷 223, 泰 225). In telegram 1 the
corrections were made with the print in view, so their agreement with it is no test; the clean test is the 59
uncorrected groups of the printed passage, 54 of which match (the other 5 are wording differences). In telegram 2
there is no outside control beyond five spellings that appear as corrected in the second copy. The two copies agree in
114 of 126 words, so the misspellings were already in the transmission. Grade them M (corrected) and I (inferred).

### Checks made here (21 Oct 2026)

- `threekana.py` written from the formula alone, with this repository's code table (`../sunyatsen/tw.csv`), not the
  contributor's converter or Unihan extract.
- Reply: decoded from this project's own 15 Sept transcription, independent of Tomokiyo's and the contributor's
  romaji; 46/46 groups give exactly the contributor's text (`reply_out.txt`).
- Stream: all 219 coded groups of `sankana/groups.csv` decode to the contributor's character (219/219;
  `python threekana.py stream`, `stream_out.txt`). This checks the formula and table, not the 86 corrections or the
  transcription, which were not redone.
- Telegram 1 against the print (saberwatchmanga's transcription of 護國軍紀事 no. 5): 101 identical characters of
  107, plus 刪/删 (variant forms): 102/107, as claimed. Differences: 我 only in the print, 慮/憂, 提挈公/教言, 查/察.
- Their raw romaji run through this decoder unchanged: the stream loses alignment early (a misread kana shifts
  every later group), which is why the corrections matter; 634 of the 687 final kana are in the raw stream in order.
- B03050731100 fetched: images 24–26 (frames 0030–0032) are consul Ōta's telegram no. 42 from Zhaoqing, 21 May 1916,
  forwarding the stream at Cen Chunxuan's request ("（以下支那側暗號）"), romaji beginning *sokahokaet arakotsuka
  atauichire* as in B03050089100.

### Earlier repository

saberwatchmanga/sun-circle-cipher-1916 (published 10 Oct 2026; "an unfinished source audit") implemented the formula,
found the 1916 print of telegram 1 and compared it with the stream (107 characters), and left telegram 2 unresolved. It
is credited for the identification of the print; it did not publish a reading of telegram 2.

## Verification 4, 23 Oct 2026

The three texts entries pointed at decoder output (`reply_out.txt`, `stream_out.txt`, `sankana/groups.csv`), which the
v4 sweep cannot score (Chinese, unspaced streams). Each now has a punctuated reading and an English file in `texts/`
(`reply_`, `t1-0520_`, `t2-0520_reading.md` / `_en.md`). Telegram 1 follows the 1916 print's punctuation and names the
five print-filled groups; telegram 2 marks the four inferred groups `[?x]`. On the b21 rule (explicit holes, one
character = one word): 6/6, 7/7 and 11/12 sentences clean. Judged as a reader, all three hold: keep read, grade B.

## Owner's decision, 8 Dec 2026 (maintainer entry)

The owner decided that the read bar is applied strictly here. The October count took the 87 grade-M groups (the
reply's 1, 43 in each 20 May telegram) as read. Now an M group counts as read only if it meets the 14 Nov 2026
one-digit-slip rule in full (the period key actually surviving, a single change, the slip seen on the image, the whole
word spelled by the corrected groups). A misreading made here and corrected in the transcription needs no rule.
Every other M group is a hole, as are groups still waiting for an image check (the morris1813 precedent).

What was done (Claude Opus 5.5, AI agent, for the maintainers; no person checked):

- **Group by group, not word by word.** The kana of every group were aligned to the raw romaji
  (`sankana/romaji_raw.txt` with `corrections.csv` applied, compared letter by letter). The contributor graded every
  group touched by a corrected telegraph word as M. 39 of the stream's 86 M groups have their kana exactly as written
  and are regraded H. 47 M groups depend on a spelling change. So do two groups graded as written: 78 唐 (needs k → h in
  word 43) and 195 集 (needs i → e in word 108).
- **Images.** JACAR was reachable. B03050089100 fr. 0076-0078 (first copy), B03050731100 fr. 0030-0032 (second copy)
  and B03050731500 fr. 0246 (reply) were fetched and read at 250 dpi.
- **The reply.** The typed form reads KONUCHIKE, so this project's KONUOHIKE was a misreading of the typed C. That is a
  correction of our own transcription, with no rule needed. The reply stays at 46/46.
- **The 49 changed groups of the stream** (`mcheck_2026-12-08.csv`):
  - 11 read as written. In the second copy: 31 適 (noheenihek, frame 0030, looked at again after the claims review), 38 遺 (kotoakushoh), 82 春 (ietoriasac), 105 炳
    (coteriatsu), 224 羣 (hemukufunu). On the image of both copies, where the first transcription misread the hand:
    78 唐 (hifuketaha), 95 光 (aitataitek), 195 集 and 197 部 (eyuniheiso), 220 情 (the small o written above the a),
    222 源 (omiunanuku).
  - 38 are holes. In 34 of them, both copies carry the misspelling and the image shows it, so the corrected value is an
    emendation of what is written. Two of the 34 (115 當, 151 由) turn on an n/u this check could not decide on the image.
    In the other 4 (35 願, 88 顯, 152 韶, 155 非), a first-place e is taken as the old kana we, which is a second value
    chosen for the sign.
  - **None qualifies under the 14 Nov rule.** In the Chinese telegraph code one group is one character and so one word
    (README, 19 Nov 2026). The rule excludes a group that stands for a whole word (jqa's 669), so condition (3) fails for
    every group. Several also change more than one letter or insert or delete one. Whether Tomokiyo's formula counts as
    the "actual surviving key of the period" (condition 1) was not settled, because (3) already decides.
- **Recount** (kana triples, one group = one word): reply 46/46 (1.0, read). Telegram 1: 85/108 (0.787, read in part;
  holes: 18 emended plus 5 print-filled). Telegram 2: 97/121 counting the end mark, which is 96/120 characters (0.800,
  read in part; holes: 20 emended plus 4 inferred). Wang Kan: 51/53 (0.962, read). Target: 279 of 328 (0.851), **read
  in part**. Grades: H 279, M 39 (18 + 20 + Wang Kan's 內), I 5, and 5 print-filled.
- In telegram 1, the emended groups agree with the 1916 print. That is why they were made, and it is no test of them.
  The readings `texts/t1-0520_reading.md` and `t2-0520_reading.md` now mark each hole `[x]`.

## Remaining gaps
- telegram 1, groups 48, 49, 50, 52, 58 - blocker: illegible; garbled in transmission (out-of-rule or transposed kana), filled from the 1916 print
- telegram 1, 16 emended groups (24, 32, 34, 37, 45, 51, 53, 59, 64, 70, 81, 83, 89, 101, 102, 104) - blocker: illegible; both copies carry the misspelling, seen on the image; the emendation is not admitted by the 14 Nov rule (a group is a whole word)
- telegram 1, groups 35, 88 - blocker: illegible; first-place e read as the old kana we, a second value chosen for the sign
- telegram 2, 18 emended groups (115, 121, 129, 144, 149, 151, 158, 159, 160, 161, 167, 169, 177, 179, 182, 192, 196, 227) - blocker: illegible; as for telegram 1; 115 and 151 turn on an n/u not decided on the image
- telegram 2, groups 152, 155 - blocker: illegible; first-place e read as the old kana we
- telegram 2, groups 164, 211, 223, 225 - blocker: illegible; garbled groups (6381 has no character, others one kana off), inferred from context and the reply, grade I
- Wang Kan's telegram, groups 29 ([?併]) and 37 (內) - blocker: illegible; see the maintainer review above
- a person's check of the 20 May stream against the images (the 8 Dec checks are an AI agent's), first of all groups 115 and 151 - blocker: not-attempted
- a third copy of the 20 May stream (a Tokyo delivery copy, another Gaimusho file) - blocker: not-attempted; a copy that spells a group correctly would make it read as written

## Escalation
- [x] siblings: B03050731100 second copy compared (contributor), and on 8 Dec 2026 checked on the image group by group (5 groups read as written there); the reply B03050731500 decoded
- [x] clear-pages: frames 0079-0081 worksheets compared (sankana/worksheet.csv); frame 0247 decode corrected by the cipher
- [x] known-keys: Tomokiyo's formula; the Swatow condenser family does not apply
- [x] print: 護國軍紀事 no. 5 (telegram 1), 近代史資料 no. 50 (reply); no print of telegram 2 found (contributor, saberwatchmanga); Chinese printed collections not consulted for telegram 2 (a print would supply plaintext, which counts as a hole here, as for telegram 1)
- [n/a] key-rebuild: the key is a fixed published formula, nothing to rebuild
- [x] retry: the four inferred groups tried against one-kana and one-digit neighbours by the contributor (corrections.csv); on 8 Dec 2026 all 49 changed groups re-checked on the images of both copies
- [ ] a person's check of the images; a search for a third copy (open, see Remaining gaps)

---

# Earlier work (15 Sept 2026): Huang Xing to Lin Hu and Li Genyuan, 25 May 1916 (JACAR B03050731500)

Superseded by the status above: the "private codebook", the free-vowel reading and the superfluous kana were wrong;
the cursive transcription below is corrected by the cipher (詔 鬯, 正寄函, no 章).

Catalogue status on cryptiana: **"Solved but Specific Scheme Unknown"**. Tomokiyo found a memo that the
Japanese Foreign Ministry had filed a decode with the telegram, but reported he could not read the
handwritten Chinese and could not identify the encryption scheme. This note supplies both.

## 1. The file

JACAR **B03050731500** = Gaimushō record 1.6.1.75-1_015, reel 1-0955, frames 0244–0302 (59 images).
Fetched as a PDF from `…/content/item/aj12/C200138859200/raw/B03050731500.b10148.1-0955.00000244.pdf`
(the viewer is a single-page app; the `raw` path is in the page's `data-src`/JSON).

Covering note (frame 0244–0245), 電送第一九八〇号, cipher, **25 May 1916, 4.35 p.m.**, Foreign Minister
**Ishii** → Consul **Ōta at Zhaoqing (肇慶)**, no. 22:

> 黄興ヨリ林虎李根源宛電報依頼アリタルニ付同人ニ伝達アリタシ　内容ハ先日来電ノ挨拶ナリ（以下支那側暗号）

"Huang Xing has asked that a telegram be sent to Lin Hu and Li Genyuan; please pass it to them. The content
is an acknowledgement of the telegram received the other day. (Chinese-side cipher follows.)"

| frame | content |
|---|---|
| 0246 | the telegram itself, on an **Imperial Government Telegraphs** forwarded-message form |
| 0247 | **電稿** — the decoded Chinese text, cursive, five columns |
| 0248 | the clerk's **annotated reading** in Japanese word order, on 外務省 ruled paper |

## 2. The plaintext

From frames 0247 and 0248 together. The clerk's own glosses are in brackets.

> 隱印崧蕘邕行諸兄鑒　〔林虎・李根源等ノ字ナラン＝probably the courtesy names of Lin Hu, Li Genyuan and others〕
> 正發書翰之際，適接哿〔二十日〕電，敬悉一切。
> 護國軍能速入湘贛〔＝湖南江西〕甚好。
> 章行嚴〔Zhang Shizhao〕何日東渡〔日本ニ来ルヤ〕？速令出發，並望預電。
> 興　徑〔二十五日〕

"To brothers Yin, Yin, Song, Yao and Yongxing: just as I was sending a letter, your telegram of the 20th
arrived, and I have respectfully noted it all. It would be excellent if the National Protection Army could
move quickly into Hunan and Jiangxi. What day does Zhang Xingyan cross to Japan? Have him start at once,
and please wire me in advance. — Xing, the 25th."

Both date characters are 韻目代日 rhyme-codes: **哿 = 20**, **徑 = 25**, and 徑 matches the dispatch date
on the covering note exactly. Several characters of the cursive are still uncertain; the column lengths are
2 + 12 + 11 + 12 + 11, i.e. **46 characters** of message after the 電稿 heading. (Tomokiyo's note gives the
same column lengths but sums them as 68; they add to 48.)

## 3. The scheme

139 kana, no voicing marks, packed into ten-letter telegraph words. 46 characters into 138 kana is
**three kana per character**, with one kana left over at the end.

The gojūon syllabary is a 10 × 5 grid: ten consonant rows (—, k, s, t, n, h, m, y, r, w) by five vowels.
Group the kana in threes and ask which part carries the information (`huang.py`):

| reading | collisions in 46 groups | expected by chance | permutation p |
|---|---|---|---|
| consonant row | **7** | 1.03 | **0.006** |
| vowel | 8 | 8.28 | 0.70 |
| literal kana | 1 | — | — |

**Each kana carries one decimal digit in its consonant row; the vowel is a free homophone.** Every digit can
be written five ways, which is what makes the cipher look like pronounceable Japanese and why the surface
text almost never repeats. The repeated triples show the mechanism directly — the same character written
two different ways:

```
S K N   at 4, 35    SE-KA-NA  /  SHI-KO-NU
R - H   at 9, 13    RE-U-HO   /  RE-O-HI
T - H   at 2, 22    TA-U-HO   /  TE-U-HI
S K H   at 12, 18   SA-KU-FU  /  SHI-KI-HE
```

Three digits per character means a **private codebook of at most 1000 entries** — not the four-digit
standard Chinese telegraph code, and not Yamada's 20 × 5 condenser used in the Swatow telegram
(`NOTES.md`), which packs two digits into each kana-like syllable. This is a different and simpler design.

## 4. What is left

* the permutation mapping the ten consonant rows to the ten digits (10! but heavily constrained once any
  codebook is assumed, and constrained already by the repeat pattern);
* the codebook itself. With 46 characters of known plaintext aligned to 46 code triples, 46 entries of it
  are directly recoverable — the blocker is an exact character-by-character transcription of the cursive
  on frame 0247, where several glyphs remain uncertain.

Reproduce: `python huang.py` (no data files needed; ciphertext is in the script).

## 5. Corrections from the frames themselves (2026-09-15, second session)

The JACAR PDF was re-fetched (`jacar/f0244.pdf`, 59 pages; the raw path is
`/content/item/aj12/C200138859200/raw/B03050731500.b10148.1-0955.00000244.pdf` under www.jacar.archives.go.jp) and
frame 0247 was read at 500 dpi (`jacar/f0247_top.png`, `f0247_bot.png`). Four columns of 12, 11, 12 and 11
characters after the 電稿 heading, 46 in all, which is the number of kana triples:

> 隱印崧誥邕行諸兄鑒正發書 · 間適接哿電敬悉一切護國 · 軍能速入湘贛甚好[章]行嚴何日 · 東渡望速啓行先電示興徑

Section 2 above followed the clerk's Japanese paraphrase on frame 0248 (書翰ヲ發セルノ際, 速ニ出發セシメ且ツ豫メ電報アランコトヲ望ム)
and so had 50 characters; the cursive on 0247 has 46. 章 is a small interlinear addition beside 行 and is not
enciphered. The second character of column 2 (間 here) and 誥 in column 1 remain uncertain.

**One transmission error, located.** The plaintext repeats 行 (6, 32, 41), 速 (26, 39) and 電 (17, 43). Under the
grouping of section 3 only 行 6 = 32 matched. If one kana is dropped at position 106 (the O of OHIKE, the first kana of
character 36), every triple from 36 on shifts by one and all three repeats become **identical kana**: 行 = KE-KI-NI
three times, 速 = HE-U-HA twice, 電 = RE-U-SA twice, and the spare SU at the end completes character 46 (徑 = RA-KI-SU).
So the telegram as filed carries one superfluous kana, and the code is deterministic: the same character is always
written with the same three kana.

**This overturns the free-vowel reading of section 3.** The seven consonant-row collisions counted there are not
the same character written with different vowels; after the shift they are pairs of *different* characters (印/護
T-H, 誥/日 SKN, 鑒/間 R-H, 書/敬 SKH, 國/嚴 NKT, 甚/何 -KT, 諸/示 S-S) that share a row triple and differ only in
vowels. The vowels therefore carry information. What stands: 3 kana per character, a private code, the row of
the kana correlated with but not equal to the code value (the excess of row collisions over chance, p = 0.006, is
what the correlation looks like from outside).

**Row-to-digit test, negative.** If the rows were the digits of a 3-digit codebook compiled in dictionary order,
some permutation of the ten rows would make the 42 distinct characters' code numbers monotone in standard
telegraph-code (radical) order. Over all 3,628,800 permutations the best Spearman rho is 0.524; for the same test on
twelve shuffles of the plaintext the null gives mean 0.468 and max 0.614. No signal.

**Status.** Solved as far as one telegram allows: the scheme (three kana per character, deterministic, private
codebook of at most 50³ but presumably 10³ entries), the transmission error, and 42 codebook entries (character to
kana triple, listed by `huang.py` alignment). The kana-to-digit table and the rest of the book need a second
telegram in the same code. `python -c "import huang"`; the alignment table is in the session transcript and
reproducible from `huang.CT` with kana 106 dropped.

## Wang Kan's telegram of 23 May 1916 (B03050731200 view 30), added 8 Dec 2026

A fourth telegram in the same three-kana code, from the same days and the same relay: JACAR B03050731200, view 30,
a typed sheet headed by hand "別電 No. 20", 3 columns × 11 rows = 33 groups of romanised kana, stamped 電送第一九五八號.
The covering minute on view 29 was reported to this project as a telegram of Wang Kan (王侃) to Cen Chunxuan, relayed
by the Japanese Foreign Ministry through the consul at Zhaoqing, 23 May 1916; the dispatch stamp of view 30
is transcribed 五年五月廿[二]日 in the frozen transcription (second digit uncertain), which does not confirm 23 May. The minute was not transcribed here. Folder `wangkan0523/`; `python wangkan0523/wangkan.py`.

**The pre-registered test failed.** PREREG-731200 (RFC 3161, DigiCert, 8 Dec 2026 01:21:42 GMT) asked whether the
sheet is in Huang Xing's three-kana code and fixed as its bar that the decoding must contain at least one of four
expected terms (張勳, 李烈鈞, 林虎, 江西). A blind transcription was frozen (01:24:05) and decoded once:
`kana=165 triplets=55 reste=0 avec_caractere=31 part=0.5636 termes=0/4`, controls 0/4 and 0.53 on average. Verdict by
the bar: **other code**. The bar was badly designed: the telegram uses courtesy names (協和, 隱青) and 贑 for Jiangxi,
and the decoder had no rule for the syllable "yi". The verdict is kept as it is.

**Reading made afterwards** (`texts/wangkan-0523_reading.md`), with two conventions chosen after the test: "yi" is
the kana i, and the hand-drawn circle before the first group of the inserted row is the letter o. With them the 33
groups give 159 kana, 53 triples, 53 characters, none without a value:

> 請轉協和、隱青二公鑒：有贑人陽謀獨立，暗引張軍。萬望二公分途速進，[?併]肩注力萍鄉，準備內應。贑微二公莫治，異口同聲，望風翹企。侃。

The group as typed gives 佛肩; 併 (one letter off) is a conjecture. Wang Kan, in Japan, asks that Li Liejun (協和)
and Lin Hu (隱青) be told to advance quickly on Pingxiang: men of Jiangxi feign independence while bringing in
"Zhang's army". This agrees with telegram 2 of 20 May above (協和軍旬內可齊，卽由韶入贑) and with the Japanese summary
of the minute as reported.

What supports the reading, and its limits:
- two independent AI transcriptions (`validation/TRANSCRIPTION-frozen-L731200-v30.txt`, made blind before the test,
  and `validation/TRANSCRIPTION-second-independent.txt`, made afterwards by an agent that had not seen the first)
  agree on all 33 groups; both leave the circle out of the group and note it as doubtful;
- the strict run (`python wangkan0523/wangkan.py strict`) is the failed test: 31 of 55 triples have a character;
- the conventions were chosen after seeing the output; 8 of the 53 characters depend on them, 1 is a conjecture;
- prior work: the telegram was not found in this repository, in its issues and pull requests, or on Cryptiana
  (chinesecrypto_e and _e2, as last modified 12 Nov 2026). Chinese printed collections (近代史資料, 護國文獻, the
  collected papers of Li Liejun) were not consulted, so nothing is claimed about earlier publication;
- AI only; no person has checked the transcription or the reading. The JACAR image is not reproduced.

### Maintainer review of PR #1481 (round 23, 8 Dec 2026)

- Cherry-picked with its author kept. The three RFC 3161 tokens were re-read with `openssl ts -reply`: each imprint
  matches the file it stamps (PREREG-731200.sha256 01:21:42, GEL-731200.sha256 01:24:05, RESULTAT-731200.txt
  01:24:06 GMT); the certificate chain was not verified. These are the contributor's own kit, not `tools/holdout`,
  and no freeze was posted to the registry issue: a timestamped notice, not a registered held-out test.
- `python wangkan0523/wangkan.py strict` gives the failed test's run (31 of 55 triples with a character);
  the default run gives 53 of 53, as in `wangkan_out.txt`.
- **The test failed and stays failed.** One more flaw in its design: the "same code" branch also required at least 60
  triples, and the sheet holds 53 to 55, so only "other code" or "indeterminate" could ever have been reached. The
  identification of the code rests on the reading made afterwards (every triple gives a character, the addressees are
  named by the courtesy names of telegram 2), not on the test.
- **Holes, recounted strictly.** The "yi" rule is treated as a stated romanisation: `threekana.py` already reads the
  typed "ye" as the kana e, "yi" is the same spelling of the kana i, and all 7 characters that use it make sense in
  place. The circle is not: it is a hand-drawn mark that both transcribers left out of the group, read as o only after
  the test, so 內 (group 37) counts as unread, with [?併] (group 29). Wang Kan's telegram: 51 of 53 read (0.962,
  document read); target 317 of 328 (0.9665), recounted the same day to 279 of 328 under the owner's decision (above). Grades H 51, M 1 (內), I 1 (併).
- Not checked here: the covering minute on view 29, the date (the stamp is transcribed 廿[二], second digit uncertain, so it does not confirm 23 May), and the image itself (JACAR
  scans kept private by the contributor). "Zhang's army" stays unidentified in the telegram; the minute's summary (Zhang Xun's army, Jiangxi feigning independence) and nine sample groups were known before the test (PREREG-731200), so the reading's agreement with the minute is not an independent check.

## Transcription doubts

Listed for Wang Kan's telegram only (added 8 Dec 2026). The earlier telegrams' doubts are in the sections above and in
`sankana/corrections.csv`; this page was first built before 21 Nov 2026.

- `s` (typed group 2 `sesakushi`, third letter, view 30 row 1) - read: s (gives 協 in 協和); checked: image, decode, transcription; both AI transcriptions read s and note k, h or t as possible; 協和 is Li Liejun's courtesy name, as in telegram 2. Not seen by a person.
- `c` (typed group 20 `hikichisa`, fifth letter) - read: c (gives 注 in 注力); checked: image, decode, transcription; both AI transcriptions read c and note o as possible; 注力萍鄉 reads. Not seen by a person.
- circle (hand-drawn, before typed group 24 `soyikehe`, the inserted row) - read: o (gives 內 in 內應); checked: image, decode, transcription; both AI transcriptions leave it out of the group and note it; without it the triples lose their alignment from character 37. Unresolved: 內 counted as unread.
- `so` (typed group 19 `yesomuyeta`, triple 29 `a-ye-so`, 佛) - read: [?併] (a-ye-se); checked: image, decode, transcription; both AI transcriptions read so; 佛肩 makes no sense, 併肩 does. Unresolved: conjecture, counted as unread.
- `n` (20 May stream, word 63 `echinashit`, group 115 當) - read: hole (the reading needs u); checked: image, decode, transcription; both copies transcribed n; on the image of both copies the letter could be n or u (8 Dec 2026, AI check). Unresolved: counted as unread until a person looks.
- `n` (20 May stream, word 83 `tauhenotae`, group 151 由) - read: hole (the reading needs u); checked: image, decode, transcription; both copies transcribed n; n or u on the image (8 Dec 2026, AI check). Unresolved: counted as unread until a person looks.
- the other 47 spelling-dependent groups of the 20 May stream - read: 11 as written (second copy or image), 36 holes; checked: image of both copies, decode, transcription (8 Dec 2026, AI check); verdict and evidence per group in `mcheck_2026-12-08.csv`.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Military Affairs Council, Zhaoqing, to Huang Xing, Tokyo, 20 May 1916](https://www.ww1ciphers.com/m/4062). 96% of the words of his text stand without brackets. Our own key on our own transcription gives 6% letter for letter. State kept.
