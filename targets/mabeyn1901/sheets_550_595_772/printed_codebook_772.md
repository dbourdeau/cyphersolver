# HPBK 772 read against the printed 1894 codebook (BOA A.d. 1074)

Contributor: gokalpselamet (with Claude Code, Anthropic). Catalogue 2575, claimed by gokalpselamet 7–21 Dec 2026.
Kind: a fuller reading of a partial one (fills the three open groups of 772 listed in `../NOTES.md` and
`adjacent_plaintext_727.md`) and a check of the other 23 groups against the period codebook.

## The codebook

- **Source:** Devlet Arşivleri Başkanlığı, Osmanlı Arşivi, **A.}d.. 1074** (BOA's fond code is written `A.}d..`, as in
  its catalogue): *Bilumum vilayat, müstakil mutasarrıflar ile emir-i Mekke ve Müfettiş Şakir Paşa ile olan şifre
  yazışmaların miftah defteri* (Mektubi Kalemi), printed 1311 (1894). 40 images in the BOA online catalogue; each image
  is a two-page spread.
- **Images are not committed.** BOA granted the contributor one year of online access to these images, for research
  use. They can be viewed in BOA's online catalogue but may not be shared. Every entry below is cited by printed book
  page and BOA image number, so anyone with access to the BOA online catalogue can view and check it.
- **Layout:** each printed page carries seven setting headers (شمس، قمر، مشترى، زحل، عطارد، مريخ، زهره) with a
  page number for each setting, and numbered entries (3 digits) in alphabetical order. 772 is headed `شمس صباح`, so a
  group is the two-digit **şems** page followed by the three-digit entry (this agrees with the folder's Ed.1 `+0`).
- **Page → image map** (şems page: printed page / BOA image, L = left page of the spread, R = right):
  14: 5/5L · 15: 6/6R · 35: 24/15R · 36: 25/15L · 37: 26/16R · 38: 27/16L · 44: 32/19R · 47: 35/20L · 49: 37/21L ·
  55: 42/24R · 63: 49/27L · 72: 57/31L · 77: 62/34R · 79: 64/35R · 84: 68/37R · 85: 69/37L.

## All 26 groups

Values are as printed in the şems column of A.d. 1074. "This folder" is `transcription_772.txt` / `decode_772.txt`
at commit 6c65aaf (10 Dec 2026).

| line | group (this folder) | printed codebook (şems page/entry → word; printed page / image) | this folder's value | verdict |
|---|---|---|---|---|
| L01 | 63336 | 63/336 **شقاوت مكرره**; 63/338 **شقى**; 63/339 شقى مشهور (49/27L) | شقي | see note 1 |
| L01 | 79472 | 79/472 **معهود** (64/35R) | معهود | agrees |
| L01 | 14722 | 14/722 **ك** (5/5L) | ك | agrees |
| L01 | 55394 | 55/394 **دخالت** (42/24R) | دخالت | agrees |
| L02 | 2639 | 36/392 **اطاعت** or 36/439 **اعانه ـ اعانات** (25/15L) | open `[?2639]` | **narrowed**, note 2 |
| L02 | 15118 | 15/118 **دن** (6/6R) | دن | agrees |
| L02 | 38612 | 38/612 **امتناع** (27/16L) | امتناع | agrees |
| L03 | 55469 | 55/469 **دردست اجرا**; 55/468 دردست (42/24R) | دردست | see note 3 |
| L03 | 14788 | 14/788 **ى** (5/5L) | ي | agrees |
| L03 | 85323 | 85/323 **لازم ـ لازمه** (69/37L) | لازمه | agrees |
| L03 | 15118 | 15/118 **دن** | دن | agrees |
| L03 | 72762 | 72/762 **قوه ـ قوا** (57/31L) | قوه | agrees |
| L04 | 49384 | 49/384 **جبر** (37/21L) | جبر | agrees |
| L04 | 15119 | 15/119 **يه** (6/6R) | يه | agrees |
| L04 | 77629 | 77/629 **مرقوم ـ مرقومه** (62/34R) | open `[?E1_77629]` | **fill**, note 4 |
| L04 | 14722 | 14/722 **ك** | ك | agrees |
| L04 | 44229 | 44/229 **بودفعه** (32/19R) | open `[?E1_44229]` | **fill**, note 4 |
| L05 | 37385 | 37/385 **ال** (26/16R) | ال | agrees |
| L05 | 15117 | 15/117 **ده** (6/6R) | ده | agrees |
| L05 | 84534 | 84/534 **ولايت** (68/37R) | ولايت | agrees |
| L05 | 15135 | 15/135 **جه** (6/6R) | جه | agrees |
| L05 | 38654 | 38/654 **امنيت** (27/16L) | امنيت | agrees |
| L06 | 35531 | 35/531 **آسايش** (24/15R) | اسايش | agrees |
| L06 | 14722 | 14/722 **ك** | ك | agrees |
| L06 | 47681 | 47/681 **تقرير** (35/20L) | تقرير | agrees |
| L06 | 45664 | 45/664 **تأمين ـ تأمينات** (33/19L) | تاسيس | **correction**, note 5 |

Result: 21 of the folder's 23 read groups agree with the printed book; two of the three open groups are filled
(77629, 44229) and the third (2639) is narrowed to two codebook words; one value (45664) is corrected and one gloss
(63336) does not match the book as transcribed.

## Notes

1. **63336.** The printed book gives 63/336 = شقاوت مكرره ("repeated brigandage") and 63/338 = شقى. The folder
   transcribes 63336 but glosses it شقي, which is the value of 338, and its order note (`63335 شقاوت < 63336 شقي <
   63338 شقي`) does not match the page. 727 has شقى. On the image the first four digits are ٦٣٣٣; the last
   digit is a z-form with a long tail that we read as ٨ (63338), not ٦. Either way the reading شقى stands only if the
   group is 63338; a second look at the fifth digit on 772 L01 is asked for.
2. **2639 (dropped digit).** The group has four digits. We read them `3 6 [3|4] 9`: the first is the same sign as
   the first digit of 38612 on this line (the folder reads it ٢); the third is a short angle with a top tick, a sign
   this clerk uses for both ٣ and ٤ (compare 79472 and 63336 on L01; the folder reads ٣). Page 26 has no entry that
   fits. On page 36 two entries are one dropped digit away: **392 اطاعت** (between 391 اطاره and 393 اطاله; the
   folder's suggestion) and **439 اعانه ـ اعانات**. Our reading of the fair copy 727 at this place is `و اعانه‌سنه`
   ("and his help"), which favours 36439; we list it as doubtful. A whole-word group with a missing digit does not
   count as read under the read bar, so it stays a hole: `[?2639: اعانه|اطاعت]`. The next group 15118 is دن in the
   book, while 727 has `سنه` here.
3. **55469.** The book prints 468 = دردست and 469 = دردست اجرا. With 14788 ى the group gives `دردست اجراى`, which
   construes with what follows (`لازمه‌دن بولنمسنه نظراً`, "since carrying out [his] seizure is necessary"); 727
   has `دردستى`. We report the book value and leave the choice to the reviewer; the word count is unchanged.
4. **77629 مرقوم and 44229 بودفعه.** 77629 is clear on the image; the printed entry is 77/629 **مرقوم ـ مرقومه**
   ("the aforesaid"). For 44229 we take the folder's digits; the fourth digit is the same ticked sign as in note 2,
   so 44239 and 44249 cannot be excluded from the ink alone. At 44229 the book prints **بودفعه** ("this time"; seen
   on the page, 32/19R); 44/239 is بوغازيچ, which does not construe. With 14722 ك the line reads `قوه جبريه
   استعماليله مرقومك بودفعه الده ايدلمسي` "that the aforesaid be captured this time by the use of armed force".
   727 is hard to read here (the folder reads `و قوت` and an illegible word). We see a word compatible with `مرقومك`
   and then a word that may be `بهمحال` ("by all means", 44/269 in the book). If 727 has بهمحال, the cipher has
   44229 for 44269, one digit off; we report the book value at the folder's digits and list 727's word as a
   variant.
5. **45664 = تأمين.** The printed entry 45/664 is **تأمين ـ تأمينات** (between 663 تام and 665 تأمل). 727 L05 has
   `تقرر و تأمينى`. The folder's `تاسيس` is not the book value.

## Proposed reading of 772 (holes filled from the codebook)

> ج ٦ كانون اول ٣١٤ شمس صباح ⟦شقى معهودك دخالت⟧ و ⟦[?2639: اعانه|اطاعت]دن امتناع⟧ ايلديكي عرض و اشعار والالرندن
> اكلاشلمش و كندوسنك ⟦دردستى لازمه‌دن⟧ بولنمسنه نظراً ⟦قوه جبريه⟧ استعماليله ⟦مرقومك بودفعه الده⟧
> ايدلمسي و ⟦ولايتجه امنيت⟧ و ⟦اسايشك⟧ تماميله ⟦تقرير تأمين⟧ قلنمسي مقتضاي ارادهء سنيهء جناب حضرت
> خلافتپناهيدن بولنديغي و مشيريت جليله يه ده تبليغ كيفيت ايدلديكي بيان اولنور

English: Since it is understood from the reports of the authorities that the notorious outlaw refused [our]
intervention and [?help|obedience], and since his capture is necessary, it is the definite will of His Majesty
the Caliph that the aforesaid be captured this time by the use of armed force and that security and order in the
province be fully established and assured; it is stated that the Marshal's office has also been informed.

Count: 16 of 17 cipher words read, one hole (2639, narrowed to two codebook words); against 14 of 17 before.

## Method and tools

The printed codebook was located in the BOA online catalogue and downloaded at the viewer's native size in the
contributor's session. Each entry above was read on the full-size page image by Claude Code (Anthropic) and the
digits of 772 were re-read on the Koç image at 6-8x; the page and image numbers are given so that a second reader can
check every value. No value here was fitted from 727: the three fills come from the printed book, and 727 is used only
as a check.
