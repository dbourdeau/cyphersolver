# HPBK 533 page 2 (Koç image 532): proposed reading, decoded, not read

Contributor: gokalpselamet. Page 2 of HPBK 533 (System B, Cat. 2575). Page 1 is read in
`../impossiblebearclaw/reading.md` (HPBK:533). This page continues its last sentence.

- Transcription: `transcription_533_page2.txt`, 18 rows, 158 cells, in this folder's digit convention.
- Decryption: `decode_533_page2.txt`, the unedited output of `../impossiblebearclaw/key.tsv` on it, line by line.
- Key: `../impossiblebearclaw/key.tsv`, unchanged. No value is added to it here.

**State: decoded, not read.** The words below are split from the key's output. The page reads as two sentences on
the same matter as page 1, but every sentence keeps at least one hole: 31 of 47 cipher words read, 16 holes (0.660).

## Conventions

Cipher words are inside `⟦...⟧`. A word with `[` or `?` in it is a hole:
- `[724]` is a code open in the key;
- `[?word]` is the key's output where it does not construe here (`[?711]` and the like: a code whose
  value in the key does not construe; the value is given under Doubtful spots);
- `[x>y]` is the key's `x` where the sense wants `y`;
- `[عل]` is a supply from page 1.

Every word outside these marks is the key's output, letter for letter.

## Reading

Page 1 ends `… بونلرك اهل اسلامي [206] ي اسلاميه و [206] عل` (L11–L13 of HPBK:533). Page 2 continues:

> ⟦[عل]هنه تحريك و تشويقه جالشدقلري [?مواخبار] قلنديغندن⟧
>
> ⟦او مقوله مقسد كلمك اوزره وار[سي>سه] همان منع و [?اعيلرده] اله برابر بعدما بو [689]لر[248]ه دخوللرينه زنهار ميدان [?ويرمك] [?اولديغي]⟧
>
> ⟦[724] و [429]نك مايذونيتيله كلمك [742] اول[سي>سه] بيله عتبه‌ي عليانه [?م]كي[ق>ف]يتله جواب عالي اعطا بيورلمس [?711] [?712] [?714] جه[445]ك⟧

Word count: 47 cipher words in `⟦...⟧`, 16 of them holes.

## English translation (same holes)

> … that they have been working to incite and urge [the people of Islam] against [the Caliphate and the
> Sultanate], [?it having been] reported:
>
> if there are any of that kind coming for that purpose, they are to be stopped at once and [?…] together with,
> and from now on [such people] are by no means to be given room to enter [?…];
>
> and even if they come with the permission of [the Sublime Porte?] [?…], [the matter] with its circumstances
> [having been laid] before the Sublime Threshold, an exalted reply be granted [?…].

## Doubtful spots

- **`[?مواخبار]` (L03–L04, cells `38 36 67 | 58 66 67 55`).** `اخبار قلنديغندن` ("it having been reported")
  reads. The first two cells (`مو`) do not make a word with it.
- **`[سي>سه]` (L06 and L14, code 682).** The key gives 682 = `سي` (as in `واعضاسي` on page 1). Here the sense wants
  `سه` twice: `وارسه` ("if there are") and `اولسه بيله` ("even if"). This is one code used for both, or a wrong
  key value. It is marked, not changed.
- **`[?اعيلرده]` (L07).** The key's letters do not make a word between `منع و` and `اله برابر`.
- **`[?ويرمك] [?اولديغي]` (777, 722).** The key's values give `ميدان ويرمك اولديغي`, where `زنهار` ("by no means")
  wants a negative. The clerk's words over these two codes on this page are hard to read (see `NOTES.md`). On page
  493 of HPBK 495 the clerk wrote over 777 a word that reads `ويرلك` or `ويرمك`.
- **`مايذونيتيله` (L12–L13).** Read as `مأذونيتيله` ("with the permission of"), spelled here with `ي` as the hamza
  seat. It is counted as read and listed as a doubt.
- **`[?م]كي[ق>ف]يتله` (L16).** `كيفيتله` needs `ف`, where the key gives 42 = `ق`. The first cell is unsure in our
  transcription (`38?`). On this page the clerk's letter over 42 reads `ف` in 5 cells, where the key's `ق` gives
  the word in 4 of them (`تشويقه`, `جالشدقلري`, `مقوله`, `مقسد`).
- **`[?711] [?712] [?714] جه[445]ك` (L18).** After `اعطا بيورلمس[ي]` the key's values for 711 (`مرسول عرضي`),
  712 (`نقص علامتي`) and 714 (`اولوب`) do not construe. On the image, one clerk's word runs across the cells of 757, 711 and 712, so
  the glosses do not settle them.
- **Codes open in the key:** 689 (the clerk writes `كبى` over it: `بو كبيلر`, "such people", fits), 248, 724, 429
  (the clerk writes `باب عالى` over it, which fits `[429]نك مأذونيتيله`), 742 and 445.

## Method and tools

The words were split from the key's output by Claude Code (Anthropic), reading the decode against the Koç image of
page 532 and the clerk's interlinear letters. No key value was changed. Each doubtful spot above is marked in the
reading rather than repaired.
