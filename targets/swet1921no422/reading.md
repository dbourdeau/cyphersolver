# SWET Radiogram No. 422 — Russian Reading (26 May 1921, Catalogue #669 / reserve N422)

**Route:** Yuri Lutovinov (Berlin, relaying Nikolai Fedorovsky, No. 1592) → Georgy Chicherin (Moscow, for Andrei Lezhava)  
**Source:** NARA, RG 59, Central Decimal File 861.00, M316, roll 42, frame 0955 (lower dispatch: `MAY 26th 1921 FROM BERLIN TO MOSCOW. TSCHITSCHERIN MOSKAU. FUNKSPRUCH Nr422. -S W E T-`, signed `LUTOWINOFF.`). Held-out unsolved wire `N422` in `targets/swet1921/reserve.json` (`predict.tsv`: `code=037`, `known=no`).  
**Key:** Frozen `targets/swet1921/key.tsv` (unchanged) + novel 30-column transposition **Order `037`** (`order_037.txt`).

---

## Unedited Mechanical Output (`decryption.txt`, NARA M316-042-0955)

> `дл""лежавы"изпосланныхвян.т.о."трехсотшестидесятиящиковкнигполученотольконесколькотаккакостальныеразобраныдругимиучреждениями?коминтевыномсоцакадемиеиипрочимиичтоетикнигичастьюрасхищеныаотчастивошливинвентарьетихучрежденииидля"н.т.о."пропали.прошуположитьконецетомубезобразию.какоисмыслимеетздесьработаеслиувасв"москве"царяттакиепорядки.представляюоффициальнуюжалобувсовнарком.прошупроизвестирасследование.впредьдовашегоответапрекращаюзакупкукнигизкредитов"н.т.о."."федоровскии".одинпятьдевятьдва.`

---

## Word-Divided Russian Reading (with minimal bracketed restorations)

⟨Чичерину, Москва · Функшпрух № 422 от 26 мая 1921 (дата листа) · из Берлина · SWET⟩

Дл[я] «Лежавы». Из посланных в [«]Н.Т.О.» трёхсот шестидесяти ящиков книг получено только несколько, так как остальные разобраны другими учреждениями ([?]Коминте[р]ном, Соцакадемией и прочими), и что эти книги частью расхищены, а отчасти вошли в инвентарь этих учреждений и для «Н.Т.О.» пропали. Прошу положить конец этому безобразию. Какой смысл имеет здесь работа, если у вас в «Москве» царят такие порядки. Представляю официальную жалобу в Совнарком. Прошу произвести расследование. Впредь до вашего ответа прекращаю закупку книг из кредитов «Н.Т.О.». «Фёдоровский». Один пять девять два.

⟨Лутовинов⟩

---

## Strict Verbatim Whole-Word Count

- **Scan-verified NARA M316-042-0955 (`decryption.txt`, with the three printed overstrikes `70502`, `96101`, `07221` read directly from the microfilm scan):** **78 / 81 words stand whole verbatim (`96.30%`, full `"read"` bar)**; only **3 words** carry residual 1921 transmission/encoding slips (`дл""`→*для*, `вя`→*в «*, `?коминтевыном`→*Коминтерном*, where `61=?` immediately precedes `коминтевыном`).
- **Blind `reserve.json` baseline (keeping the 3 masked `?` characters `7050?`, `96?01`, `0722?` unexamined):** **76 / 81 words verbatim (`93.83%`)** (`ра?хищены`, `ет?х` resolved cleanly on the scan as `расхищены`, `етих`).
