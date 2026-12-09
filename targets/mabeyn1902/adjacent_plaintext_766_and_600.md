# Contemporary Plaintexts & Glossed Duplicate: `HPBK 766` (for `550`) & `HPBK 600` (for `595`)

All scans from Koc University, Hilmi Pasa Belgeleri Koleksiyonu (`HPBK`, CC BY-NC-ND 3.0; IIIF URLs, dimensions, and SHA-256s in `frames.tsv`).

---

## 1. `HPBK 766` (`13 Apr 1902` / `31 Mart 1318`) — Contemporary Fair-Copy Decipherment of `HPBK 550`

Proof of 1-to-1 identity: `HPBK 766` reproduces two raw five-digit groups from `HPBK 550` inline in cipher — **`85596`** (`HPBK 550 L05 g1`, struck through on `550` in black ink, which shifts `+18 mod 81` to `E2_15596 = سي`) and **`(55398)`** (`HPBK 550 L05 g5`, annotated `(توجيه مفتوح)` by the 1902 clerk, left open as `E2_75398`). Note also that `HPBK 550 L05` has four groups (`85596 85568 71253 84356` = `سي + يه + چالشمسي + اولمسي`) before `{اراده و فرمان}`, whereas fair copy `HPBK 766` copies struck-through `85596` verbatim (`تأمين اداره ٨٥٥٩٦ يه چالشمسي`) and drops the redundant verbal noun `اولمسي` (`84356 -> E2_14356`).

### Diplomatic Ottoman Text (`HPBK 766`)
- **Heading (`H01`):**
  > مابين همايون ملوكانه باش كتابت جليله سندن شفره ٣١ مارت ٣١٨
- **Line 1 (`L01`):**
  > ج ٣٠ مارت ٣١٨ حديده كمركي وارداتنك يمن ولايتنه تركي مستحسن اولديغندن مشير پاشا حضرتلريله
- **Line 2 (`L02`):**
  > برلكده تدابير لازمه اتخاذيله تحصيلاتة كرمي ويريلوب كرك ذات والاي آصفانه لرينك و كرك مشير
- **Line 3 (`L03`):**
  > پاشانك صداقت و رويت جليله لري اقتضاسندن اولديغي اوزره تأمين اداره ٨٥٥٩٦ يه چالشمسي
- **Line 4 (`L04`):**
  > اراده و فرمان و بو بابده مشتركاً (٥٥٣٩٨) (توجيه مفتوح) عرض جواب ايدلمسنه انتظار بيورلديغي با ارادهء
- **Line 5 (`L05`):**
  > سنيهء جناب خلافتپناهي تبليغ اولنور اولبابده

### Standardized Ottoman Turkish Transliteration (`HPBK 766`)
> *Mabeyn-i Humayun-i Mulukane Baskitabet-i Celilesinden sifre, 31 Mart 1318:*
>
> *C. 30 Mart 1318. Hudeyde gumrugu varidatinin Yemen vilayetine terki mustahsen oldugundan Musir Pasa hazretleriyle birlikte tedabir-i lazime ittihaziyla tahsilata germi verilip gerek zat-i vala-yi asafanelerinin ve gerek Musir Pasa'nin sadakat ve reviyet-i celileleri iktizasindan oldugu uzere temin-i idare 85596-ye calismasi irade ve ferman ve bu babda mustereken (55398) (tevcih-i meftuh) arz-i cevap edilmesine intizar buyuruldugu ba-irade-i seniyye-i cenab-i hilafetpenahi teblig olunur, ol babda.*

### Token-by-Token Alignment (`HPBK 550` <-> `HPBK 766`, Ed.2 `Utarid-sabah` `+18 mod 81`)

| Line | Pos | Raw (`550`) | Canonical (`+18`) | Aligned Text (`HPBK 766`) | Status | Edition 2 Base-9 Check |
|---|---|---|---|---|---|---|
| L01 | 1 | `79777` | `E2_99777` | `حديده` (*Hudeyde*) | anchored | Zero-free Base-9 page wrap: `(7,9)` idx `62 + 18 = 80` -> `(9,9)` (`95..99` geographic block alongside `95872 يمن`, `98149 روما`, `98313 صنعا`) |
| L01 | 2 | `19645` | `E2_39645` | `كمرك` (*gumruk*) | anchored | `(1,9)` -> `(3,9)` beside `39559 كرم`, `39662 كرو` |
| L01 | 3 | `86896` | `E2_16896` | `ي` (*-u*) | anchored | Pre-existing anchored 8x in `mabeyn1901` (`key.tsv`) |
| L01 | 4 | `98346` | `E2_28346` | `واردات` (*varidat*) | anchored | Page `28` (`و` block beside `27717 ولايت`, `27686 وقوعات`) |
| L01 | 5 | `85563` | `E2_15563` | `نك` (*-inin*) | anchored | Pre-existing anchored 5x in `mabeyn1901` (`key.tsv`) |
| L01 | 6 | `75872` | `E2_95872` | `يمن` (*Yemen*) | anchored | Pre-existing anchored from `HPBK 579` (`mabeyn1901`) |
| L02 | 1 | `97717` | `E2_27717` | `ولايت` (*vilayet*) | anchored | Page `27` (`27686 وقوعات < 27717 ولايت`) |
| L02 | 2 | `85561` | `E2_15561` | `نه` (*-ine*) | anchored | `15561 نه < 15562 ن < 15563 نك < 15564 ندن` |
| L02 | 3 | `48571` | `E2_68571` | `ترك` (*terk*) | anchored | `68645 تشبثات > 68571 ترك > 67456 تفصيلات` |
| L02 | 4 | `86896` | `E2_16896` | `ي` (*-i*) | anchored | Pre-existing anchored 8x |
| L02 | 5 | `14273` | `E2_34273` | `مستحسن` (*mustahsen*) | anchored | Reverse-alphabetical `36849 مجلس > 34273 مستحسن > 33812 مغاير` |
| L02 | 6 | `54374` | `E2_74374` | `بر` (*bir-*) | anchored | `74374 بر` + `15633 لك` + `15545 ده` = `برلكده` |
| L02 | 7 | `85633` | `E2_15633` | `لك` (*-lik-*) | anchored | Page 15 suffix block (`15619 در < 15633 لك < 15658 ين`) |
| L03 | 1 | `85545` | `E2_15545` | `ده` (*-de*) | anchored | Pre-existing anchored 8x in `mabeyn1901` (`key.tsv`) |
| L03 | 2 | `49977` | `E2_69977` | `تدابير لازمه` | anchored | Cross-confirmed on `766` and `732`/`579 L06` (beside `69971 تدابير`) |
| L03 | 3 | `85573` | `E2_15573` | `يله` (*-iyla*) | anchored | Pre-existing anchored 2x in `mabeyn1901` (`key.tsv`) |
| L03 | 4 | `49933` | `E2_69933` | `تحصيلات` (*tahsilat*) | anchored | `69955 تخريب > 69933 تحصيلات > 69893 تحت` |
| L03 | 5 | `86784` | `E2_16784` | `ه` (*-a*, dat.) | anchored | 12x zoom on `766 L02` confirms `تحصيلاته` (page 16 single-letter block) |
| L03 | 6 | `19559` | `E2_39559` | `كرم` (*germ-*) | anchored | `39559 كرم` + `16896 ي` = `كرمي` (*germi*) |
| L03 | 7 | `86896` | `E2_16896` | `ي` (*-i*) | anchored | Pre-existing anchored 8x |
| L04 | 1 | `51396` | `E2_71396` | `تامين` (*temin*) | anchored | Adjacent to `71398 تامينه` (`HPBK 579`) |
| L04 | 2 | `63836` | `E2_83836` | `اداره` (*idare*) | anchored | `83836 اداره > 83752 احوال > 83685 اجرا` |
| L05 | 1 | `85596` | `E2_15596` | `سي` (*-si*; `85596` in `766`) | anchored | Pre-existing anchored 5x in `mabeyn1901`; struck through on `550` and quoted raw in `766` |
| L05 | 2 | `85568` | `E2_15568` | `يه` (*-ye*) | anchored | Pre-existing anchored in `mabeyn1901` (`85596 يه` in `766`) |
| L05 | 3 | `71253` | `E2_91253` | `چالشمسي` (*calismasi*) | anchored | Ed.2 page `91` reverse-alphabetical verb block (`91 چ < 92 ب < 93 ا`) |
| L05 | 4 | `84356` | `E2_14356` | `اولمسي` (*olmasi*; omitted in `766`) | anchored | Pre-existing anchored from `HPBK 581 L06` |
| L05 | 5 | `55398` | `E2_75398` | `(55398) (توجيه مفتوح)` | **open** | Left undeciphered by 1902 clerk in `HPBK 766`; kept `[?E2_75398]` |
| L05 | 6 | `86963` | `E2_16963` | *(unmatched suffix on open `55398`, BEFORE clear `عرض جواب`)* | **open** | 20x zoom confirms BOTH `550 L05` and `766 L04` read `عرض جواب` (no `ه` on `عرض`); `86963` sits before `عرض`, so it is an unanchored Page-16 suffix on `E2_75398`, kept `[?E2_16963]` |

---

## 2. `HPBK 600` (`21 Feb 1901` / `8 Subat 1316`) — Glossed Yemen Vilayet Duplicate of Bare 7th Army `HPBK 595`

Both sheets share the exact same telegraph deposit metadata (`No du depot 6482`, `48 words`, `20 groups`, `8 Subat 316`, `4 hours`, `evening`, `from Yildiz`), with `HPBK 600` addressed to `يمن ولايت جليله سنه` (Yemen Province) and carrying the receiving clerk's black-ink interlinear glosses, while `HPBK 595` is the unglossed duplicate addressed to `يدنجي اردو همايون مشيريت جليله سنه` (7th Army Marshalcy).

### Diplomatic Transcription of `HPBK 600` (with Interlinear Clerk Glosses in Parentheses)
- **Addressee (`L00`):** `يمن ولايت جليله سنه`
- **L01:** `{شمس صباح}` `22866` *(purple `12866` corrected in black ink to `22866`, gloss `صنعا`)* `15117` *(`ده`)* `76337` *(`محبوس`)* `{بولنان}` `71912` *(`قصيده`, 20x confirmed)* `15136` *(`جي`, 20x confirmed)*
- **L02:** `58586` *(`زاده`)* `65526` *(`ضيا`, 20x confirmed)* `{جلبي}` `61487` *(`سعيد`)* `43841` *(`بك`, 20x confirmed)* `{اسباب}` `69294` *(`فرار`)* `16314` *(`لري`)*
- **L03:** `{بعض طرفدن}` `46414` *(`تسهيل`)* `{ايدلمكده اولديغي عرض و اخبار قلنمش و}` `77631` *(`مرقومان`)* `14722` *(`ك`)*
- **L04:** `{و}` `15272` *(`انده`)* `15152` *(`له`)* `{برابر بولنان}` `69292` *(`فر`)* `14447` *(`د`, confirmed at 15x zoom)* `14788` *(`ي`, confirmed at 15x zoom)* `15127` *(`نك`)*
- **L05:** `{بونلر}` `69294` *(`فرار`)* `14788` *(`ي`, confirmed at 15x zoom)* `81779` *(`موجب`)* `78347` *(`مسيوليت`)* `62774` *(`شديده`)* `{اوله جغندن}` `76326` *(`محافظه`)*
- **L06:** `16348` *(`لرينه`)* `{صوك درجه اعتنا ايله برابر}` `65617` *(`طرف`)* `14777` *(`ه`)* `28753` *(`حادثه`)* `{اوله مامسنه}`
- **L07:** `{دقت ايدلمسي بر منطوق ارادهء سنيهء جناب پادشاهي تبليغ اولنور اولبابده}`
- **Signature (`L08–L09`):** `{سركاتب حضرت شهرياري}` / `{تحسين}`

### 12x/15x Zoom Audit (`HPBK 595` vs `HPBK 600`)

1. **`L01 g1` (`12866` on `595` vs `22866` on `600`):** At 12x zoom, `HPBK 600` originally had purple-ink `١٢٨٦٦` (`12866`), and the Yemen Vilayet clerk added a black-ink horizontal top hook converting `١ -> ٢` (`22866 = صنعا`). Bare `HPBK 595` preserves untouched purple-ink `12866`. Transcribed verbatim as `12866` and annotated as an `unread` hole `[?E1_12866:صنعا]` in `reading.md`.
2. **`L02 g5` (`14314` on `595` vs `16314` on `600`):** At 12x zoom, `HPBK 595` genuinely shows `٤` (`14314`), whereas `HPBK 600` shows `١٦٣١٤` (`16314`, glossed `لري`, matching `HPBK 565 L01`). Transcribed verbatim as `14314` and annotated as an `unread` hole `[?E1_14314:لري]` in `reading.md`.
3. **`L05 g4` (`62774` on BOTH `595` and `600`):** At 12x zoom, BOTH `HPBK 595` and `HPBK 600` write `٦٢٧٧٤` (`62774`, crisp `٢`), NOT `64774`, fixing Edition 1 alphabetical order (`62649 سوء < 62774 شديده < 63335 شقاوت`).
4. **Stage 08 15x zoom on `L04 g3–g4` (`14447`, `14788`) and `L05 g1` (`14788`):** Unmistakably confirms `E1_14447 = د` and `E1_14788 = ي`, giving **`فردينك`** (*Ferdi'nin*, matching the archival catalogue title *"Ziya, Said ve Ferdi'nin"*) and **`فراري`** (*firari*), matching `HPBK 772 L03` **`دردستي`** (*derdesti*) and strict Edition 1 Page 14 *elifba* order (`14339 ت < 14447 د < 14722 ك < 14726 ل < 14777 ه < 14779 لا < 14788 ي < 14791 ء`).

5. **Stage 09 20x zoom on `HPBK 600 L01–L02` (`71912`, `15136`, `65526`, `43841`):** Resolves all four previously misread proper-name glosses: `E1_71912 = قصيده` (two-dot bar of `ي` visible under `صـد`), `E1_15136 = جي` (cursively written *riq'a* `-ci`, adjacent to `E1_15135 = جه`), `E1_65526 = ضيا` (*Ziya*, strict Edition 1 order `64768 صرف < 65526 ضيا < 65617 طرف`), and `E1_43841 = بك` (*Bey*, final *riq'a* `ك` with serkes, strict order `41764 اهميت < 43841 بك < 45549 پوسته`), yielding **`قصيده جي زاده ضيا جلبي سعيد بك`** (*Kasidecizade Ziya Celebi [and] Said Bey*).
